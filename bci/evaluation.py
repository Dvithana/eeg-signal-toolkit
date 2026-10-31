"""Evaluation protocols and the per-user metrics the FYP cares about.

- within-subject: leave-one-run-out inside one person (an estimate of what
  that person's own EEG allows when calibration data exists)
- cross-subject: leave-one-subject-out; the test person is never used for
  training or tuning (the "new user, zero calibration" setting)
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon
from sklearn.metrics import balanced_accuracy_score

from .pipelines import PIPELINES, compute_inputs


def within_subject(X, y, subjects, runs, pipeline_names, inputs=None):
    inputs = inputs if inputs is not None else compute_inputs(X, subjects, pipeline_names)
    rows = []
    for s in np.unique(subjects):
        m = subjects == s
        ys, rs = y[m], runs[m]
        for name in pipeline_names:
            factory, kind = PIPELINES[name]
            Z = inputs[kind][m]
            preds = np.empty_like(ys)
            for r in np.unique(rs):
                tr, te = rs != r, rs == r
                preds[te] = factory().fit(Z[tr], ys[tr]).predict(Z[te])
            rows.append(dict(subject=s, pipeline=name, protocol="within",
                             bal_acc=balanced_accuracy_score(ys, preds)))
    return pd.DataFrame(rows)


def cross_subject(X, y, subjects, pipeline_names, inputs=None, verbose=True):
    inputs = inputs if inputs is not None else compute_inputs(X, subjects, pipeline_names)
    rows = []
    ids = np.unique(subjects)
    for i, s in enumerate(ids, 1):
        te = subjects == s
        tr = ~te
        for name in pipeline_names:
            factory, kind = PIPELINES[name]
            Z = inputs[kind]
            pred = factory().fit(Z[tr], y[tr]).predict(Z[te])
            rows.append(dict(subject=s, pipeline=name, protocol="cross",
                             bal_acc=balanced_accuracy_score(y[te], pred)))
        if verbose:
            last = {r["pipeline"]: r["bal_acc"] for r in rows[-len(pipeline_names):]}
            print(f"  test subject {i}/{len(ids)} S{s:03d}: "
                  + "  ".join(f"{k} {v:.2f}" for k, v in last.items()), flush=True)
    return pd.DataFrame(rows)


def worst_fraction_mean(scores, frac=0.2):
    """Mean score of the lowest `frac` of users (at least one user)."""
    s = np.sort(np.asarray(scores))
    k = max(1, int(round(frac * len(s))))
    return s[:k].mean()


def summarise(df, threshold=0.70):
    """One row per (protocol, pipeline) with average- and worst-user metrics."""
    out = []
    for (proto, name), g in df.groupby(["protocol", "pipeline"]):
        a = g["bal_acc"].to_numpy()
        out.append({
            "protocol": proto, "pipeline": name, "n_users": len(a),
            "mean": a.mean(), "std": a.std(ddof=1) if len(a) > 1 else 0.0,
            "median": np.median(a), "worst_20pct_mean": worst_fraction_mean(a),
            f"pct_below_{int(threshold*100)}": 100 * (a < threshold).mean(),
        })
    return pd.DataFrame(out).sort_values(["protocol", "mean"], ascending=[True, False])


def paired_test(df, a, b, protocol="cross"):
    """Wilcoxon signed-rank test on per-user scores of pipelines a vs b."""
    d = df[df.protocol == protocol].pivot(index="subject", columns="pipeline", values="bal_acc")
    stat, p = wilcoxon(d[a], d[b])
    return dict(a=a, b=b, mean_diff=(d[a] - d[b]).mean(), W=stat, p=p, n=len(d))


def shortfall_table(df, pipeline):
    """Per-user gap between own-EEG (within) and new-user (cross) accuracy.

    A large shortfall marks people the cross-subject model serves worse than
    their own EEG would allow -- the users the FYP's re-weighting targets.
    """
    d = df[df.pipeline == pipeline].pivot(index="subject", columns="protocol", values="bal_acc")
    d["shortfall"] = d["within"] - d["cross"]
    rho, p = spearmanr(d["within"], d["cross"])
    return d.sort_values("shortfall", ascending=False), dict(spearman_rho=rho, p=p)
