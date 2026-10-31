"""Load left/right-hand motor imagery trials from the PhysioNet EEG Motor
Movement/Imagery dataset (EEGMMIDB), one subject at a time.

Runs 4, 8 and 12 are the imagined left-fist (T1) vs right-fist (T2) runs.
MNE downloads the EDF files automatically on first use and caches them.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

MI_RUNS = (4, 8, 12)

# Subjects with a different sampling rate or truncated runs; commonly excluded
# in published PhysioNet MI benchmarks.
EXCLUDED_SUBJECTS = (88, 89, 92, 100, 104)
ALL_SUBJECTS = tuple(s for s in range(1, 110) if s not in EXCLUDED_SUBJECTS)


def load_subject(
    subject: int,
    l_freq: float = 8.0,
    h_freq: float = 30.0,
    tmin: float = 0.0,
    tmax: float = 3.0,
    data_path: str | None = None,
):
    """Return (X, y, run_ids) for one subject.

    X: (n_trials, n_channels, n_times) float32, band-pass filtered
    y: (n_trials,) with 0 = left hand, 1 = right hand
    run_ids: (n_trials,) recording run of each trial (4, 8 or 12)
    """
    import mne
    from mne.datasets import eegbci
    from mne.io import read_raw_edf

    mne.set_log_level("ERROR")
    files = eegbci.load_data(subject, list(MI_RUNS), path=data_path, update_path=False)

    X_parts, y_parts, run_parts = [], [], []
    for run, fname in zip(MI_RUNS, files):
        raw = read_raw_edf(fname, preload=True)
        X, y = epochs_from_raw(raw, l_freq, h_freq, tmin, tmax)
        X_parts.append(X)
        y_parts.append(y)
        run_parts.append(np.full(len(y), run))

    return np.concatenate(X_parts), np.concatenate(y_parts), np.concatenate(run_parts)


def epochs_from_raw(raw, l_freq=8.0, h_freq=30.0, tmin=0.0, tmax=3.0):
    """Filter one EEGMMIDB run and cut T1 (left) / T2 (right) epochs.

    Returns X (n_trials, n_channels, n_times) float32 and y (0 = left, 1 = right).
    """
    import mne
    from mne.datasets import eegbci

    eegbci.standardize(raw)
    raw.filter(l_freq, h_freq, fir_design="firwin", skip_by_annotation="edge")
    events, _ = mne.events_from_annotations(raw, event_id=dict(T1=1, T2=2))
    epochs = mne.Epochs(raw, events, event_id=dict(left=1, right=2), tmin=tmin, tmax=tmax,
                        picks="eeg", baseline=None, preload=True)
    return epochs.get_data(copy=False).astype(np.float32), epochs.events[:, 2] - 1


def load_many(subjects, cache_dir: str | Path = "cache", **kwargs):
    """Load several subjects, caching each one as .npz so reruns are fast.

    Returns X, y, subject_ids, run_ids stacked over all subjects.
    """
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    Xs, ys, subs, runs = [], [], [], []
    for i, s in enumerate(subjects, 1):
        f = cache_dir / f"S{s:03d}.npz"
        if f.exists():
            d = np.load(f)
            X, y, r = d["X"], d["y"], d["runs"]
        else:
            X, y, r = load_subject(s, **kwargs)
            np.savez_compressed(f, X=X, y=y, runs=r)
        print(f"  [{i}/{len(subjects)}] S{s:03d}: {len(y)} trials", flush=True)
        Xs.append(X); ys.append(y); runs.append(r); subs.append(np.full(len(y), s))
    return np.concatenate(Xs), np.concatenate(ys), np.concatenate(subs), np.concatenate(runs)
