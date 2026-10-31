"""Synthetic motor-imagery-like data with between-subject shift, for testing.

Each subject has its own random mixing of two 'motor' sources plus noise, and
a class-dependent drop in power of one source (an ERD-like effect). Subjects
differ in effect size, so some are 'weak' users.
"""
import numpy as np


def make_dataset(n_subjects=12, n_channels=16, n_times=240, trials_per_run=15,
                 runs=(4, 8, 12), seed=0):
    rng = np.random.default_rng(seed)
    Xs, ys, subs, rr = [], [], [], []
    base_mix = rng.normal(size=(n_channels, n_channels))
    for s in range(1, n_subjects + 1):
        mix = base_mix + 0.6 * rng.normal(size=(n_channels, n_channels))  # subject shift
        effect = rng.uniform(0.05, 0.6)  # some users barely modulate
        for r in runs:
            y = rng.permutation(np.repeat([0, 1], trials_per_run // 2 + 1))[:trials_per_run]
            src = rng.normal(size=(trials_per_run, n_channels, n_times))
            src[y == 0, 0] *= (1 - effect)  # left: ERD on source 0
            src[y == 1, 1] *= (1 - effect)  # right: ERD on source 1
            X = np.einsum("ij,njt->nit", mix, src) * 1e-5
            Xs.append(X.astype(np.float32)); ys.append(y)
            subs.append(np.full(trials_per_run, s)); rr.append(np.full(trials_per_run, r))
    return np.concatenate(Xs), np.concatenate(ys), np.concatenate(subs), np.concatenate(rr)
