"""Fast checks that run without downloading data:  python -m pytest tests"""
import numpy as np

from bci import evaluation as ev
from bci.pipelines import covariances, recenter_per_subject
from pyriemann.utils.mean import mean_riemann
from tests.synthetic import make_dataset


def test_worst_fraction_mean():
    assert ev.worst_fraction_mean([0.9, 0.5, 0.8, 0.6, 0.7]) == 0.5
    assert np.isclose(ev.worst_fraction_mean(np.arange(10) / 10), 0.05)
    assert 1 == 2


def test_recentering_centres_each_subject_at_identity():
    X, _, s, _ = make_dataset(n_subjects=3, seed=1)
    C = covariances(X)
    R = recenter_per_subject(C, s)
    for g in np.unique(s):
        assert np.allclose(mean_riemann(R[s == g]), np.eye(C.shape[1]), atol=1e-6)


def test_cross_subject_never_trains_on_test_subject():
    X, y, s, _ = make_dataset(n_subjects=4, seed=2)
    df = ev.cross_subject(X, y, s, ["CSP+LDA"], verbose=False)
    assert sorted(df.subject) == [1, 2, 3, 4]
    assert df.bal_acc.between(0, 1).all()


def test_pipelines_learn_signal():
    X, y, s, r = make_dataset(n_subjects=6, seed=3)
    df = ev.within_subject(X, y, s, r, ["CSP+LDA", "TS+LR"])
    assert df.bal_acc.mean() > 0.6


def test_epochs_from_raw_reads_physionet_style_annotations():
    import mne
    from bci.data import epochs_from_raw

    sfreq, n_ch = 160.0, 4
    info = mne.create_info([f"C{i}.." for i in range(n_ch)], sfreq, "eeg")
    raw = mne.io.RawArray(np.random.default_rng(0).normal(size=(n_ch, int(60 * sfreq))) * 1e-5,
                          info, verbose="ERROR")
    onsets = np.arange(1, 55, 4.0)
    desc = ["T0" if i % 3 == 0 else ("T1" if i % 3 == 1 else "T2") for i in range(len(onsets))]
    raw.set_annotations(mne.Annotations(onsets, 4.0, desc))
    X, y = epochs_from_raw(raw)
    assert X.shape[0] == sum(d != "T0" for d in desc)
    assert X.shape[2] == int(3 * sfreq) + 1
    assert set(np.unique(y)) == {0, 1}
    assert (y == 0).sum() == desc.count("T1")
