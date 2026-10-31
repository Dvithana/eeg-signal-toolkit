"""Classification pipelines compared in the cross-subject experiment.

For speed, every pipeline works on per-trial spatial covariance matrices,
which are computed ONCE for the whole dataset (see `compute_inputs`) instead of
inside every cross-validation fold. Computing a trial's covariance uses only
that trial, so precomputing it leaks nothing between training and test users.
"""
from __future__ import annotations

import numpy as np
from pyriemann.estimation import Covariances
from pyriemann.spatialfilters import CSP
from pyriemann.tangentspace import TangentSpace
from pyriemann.utils.base import invsqrtm
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

try:  # pyriemann >= 0.13
    from pyriemann.geometry.mean import mean_riemann
except ImportError:  # older pyriemann
    from pyriemann.utils.mean import mean_riemann

# Riemannian map, but the faster closed-form log-Euclidean mean as reference point
TS_METRIC = {"mean": "logeuclid", "map": "riemann"}


def csp_lda():
    """Classic baseline: CSP (6 filters, log-variance) + LDA."""
    return make_pipeline(CSP(nfilter=6, metric="euclid", log=True), LinearDiscriminantAnalysis())


def ts_lr():
    """Riemannian baseline: tangent space + logistic regression."""
    return make_pipeline(TangentSpace(metric=TS_METRIC), LogisticRegression(C=1.0, max_iter=1000))


def covariances(X):
    """Per-trial spatial covariance with OAS shrinkage (stable for 64 channels)."""
    return Covariances(estimator="oas").fit_transform(X)


def recenter_per_subject(C, subjects):
    """Riemannian re-centering (Zanini et al., 2018).

    Each subject's covariances are whitened by that subject's own Riemannian
    mean, so every subject is centred at the identity matrix. This removes much
    of the between-subject shift and needs only *unlabelled* trials of a
    subject, so a new user can be aligned without any labels.
    """
    out = np.empty_like(C)
    for s in np.unique(subjects):
        m = subjects == s
        W = invsqrtm(mean_riemann(C[m]))
        out[m] = W @ C[m] @ W
    return out


# name -> (model factory, which precomputed input it uses)
PIPELINES = {
    "CSP+LDA": (csp_lda, "cov"),
    "TS+LR": (ts_lr, "cov"),
    "RA-TS+LR": (ts_lr, "cov_recentered"),
}


def compute_inputs(X, subjects, pipeline_names):
    """Precompute the inputs each requested pipeline needs."""
    kinds = {PIPELINES[n][1] for n in pipeline_names}
    C = covariances(X)
    inputs = {"cov": C}
    if "cov_recentered" in kinds:
        inputs["cov_recentered"] = recenter_per_subject(C, subjects)
    return inputs
