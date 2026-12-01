"""Cross-subject motor imagery benchmark on PhysioNet EEGMMIDB.

Reports average accuracy AND worst-user accuracy, because averages hide the
users a BCI fails for. Preliminary experiment for the FYP "Robust Motor
Imagery EEG Decoding Under Cross-Subject and Cross-Session Distribution
Shifts".

Examples
--------
    python run_cross_subject.py --n-subjects 20        # quick run (a few minutes)
    python run_cross_subject.py                        # all 104 usable subjects
    python run_cross_subject.py --synthetic            # smoke test, no download
"""
from __future__ import annotations

import argparse
import json
import platform
import time
from pathlib import Path

import numpy as np

from bci import evaluation as ev
from bci import plots
from bci.data import ALL_SUBJECTS, load_many
from bci.pipelines import PIPELINES, compute_inputs


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--n-subjects", type=int, default=None, help="use the first N usable subjects")
    p.add_argument("--out", default="results", help="output folder")
    p.add_argument("--cache", default="cache", help="folder for preprocessed .npz files")
    p.add_argument("--pipelines", nargs="+", default=list(PIPELINES), choices=list(PIPELINES))
    p.add_argument("--synthetic", action="store_true", help="use synthetic data (smoke test)")
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()

    np.random.seed(args.seed)
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    if args.synthetic:
        from tests.synthetic import make_dataset
        X, y, subjects, runs = make_dataset(n_subjects=args.n_subjects or 12, seed=args.seed)
    else:
        subs = ALL_SUBJECTS[: args.n_subjects] if args.n_subjects else ALL_SUBJECTS
        print(f"Loading {len(subs)} subjects (downloads on first run)...")
        X, y, subjects, runs = load_many(subs, cache_dir=args.cache)
    print(f"Data: {X.shape[0]} trials, {X.shape[1]} channels, {X.shape[2]} samples, "
          f"{len(np.unique(subjects))} subjects")

    print("\nComputing per-trial covariance matrices (once)...")
    inputs = compute_inputs(X, subjects, args.pipelines)
    print("Within-subject (leave-one-run-out)...")
    df_w = ev.within_subject(X, y, subjects, runs, args.pipelines, inputs=inputs)
    print("Cross-subject (leave-one-subject-out)...")
    df_c = ev.cross_subject(X, y, subjects, args.pipelines, inputs=inputs)
    df = __import__("pandas").concat([df_w, df_c], ignore_index=True)
    df.to_csv(out / "per_subject_scores.csv", index=False)

    summary = ev.summarise(df)
    summary.to_csv(out / "summary.csv", index=False)
    print("\n=== SUMMARY (balanced accuracy) ===")
    print(summary.to_string(index=False, float_format=lambda v: f"{v:.3f}"))

    best = summary[summary.protocol == "cross"].iloc[0]["pipeline"]
    tests = [ev.paired_test(df, a, b) for i, a in enumerate(args.pipelines)
             for b in args.pipelines[i + 1:]]
    print("\n=== Paired Wilcoxon tests, cross-subject ===")
    for t in tests:
        print(f"  {t['a']} vs {t['b']}: mean diff {t['mean_diff']:+.3f}, p = {t['p']:.4f} (n={t['n']})")

    short, corr = ev.shortfall_table(df, best)
    short.to_csv(out / f"shortfall_{best}.csv")
    print(f"\n=== Own-EEG vs new-user gap ({best}) ===")
    print(f"  mean shortfall {short['shortfall'].mean():+.3f}; "
          f"Spearman rho(within, cross) = {corr['spearman_rho']:.2f} (p = {corr['p']:.4f})")
    print("  largest shortfalls:\n" + short.head(5).to_string(float_format=lambda v: f"{v:.3f}"))

    plots.per_user_bars(df, best, out / "per_user_cross_subject.png")
    plots.within_vs_cross(short, best, out / "within_vs_cross.png")

    meta = dict(
        n_subjects=int(len(np.unique(subjects))), n_trials=int(len(y)), synthetic=args.synthetic,
        best_cross_pipeline=best, wilcoxon=tests, shortfall_corr=corr, seed=args.seed,
        python=platform.python_version(), packages=package_versions(),
        runtime_min=round((time.time() - t0) / 60, 1),
    )
    (out / "run_info.json").write_text(json.dumps(meta, indent=2, default=float))
    write_results_md(out / "RESULTS.md", summary, tests, short, corr, best, meta)
    print(f"\nSaved results to {out}/ in {meta['runtime_min']} min")


def package_versions():
    """Versions of the packages that affect results, saved with every run."""
    from importlib.metadata import PackageNotFoundError, version

    out = {}
    for pkg in ("numpy", "scipy", "mne", "scikit-learn", "pyriemann", "pandas"):
        try:
            out[pkg] = version(pkg)
        except PackageNotFoundError:
            out[pkg] = None
    return out


def write_results_md(path, summary, tests, short, corr, best, meta):
    """Markdown summary that can be linked or pasted into the README."""
    pct = lambda v: f"{100 * v:.1f}"
    lines = [
        f"# Results: {meta['n_subjects']} subjects, {meta['n_trials']} trials"
        + (" (SYNTHETIC DATA - not real results)" if meta["synthetic"] else ""),
        "",
        "Balanced accuracy (%). *Within* = leave-one-run-out inside each person. "
        "*Cross* = leave-one-subject-out (new user, no calibration).",
        "",
        "| Protocol | Pipeline | Mean ± SD | Median | Lowest 20% of users | Users below 70% |",
        "|---|---|---|---|---|---|",
    ]
    for _, r in summary.iterrows():
        lines.append(f"| {r.protocol} | {r.pipeline} | {pct(r['mean'])} ± {pct(r['std'])} | "
                     f"{pct(r['median'])} | {pct(r.worst_20pct_mean)} | {r.pct_below_70:.0f}% |")
    lines += ["", "**Paired Wilcoxon signed-rank tests (cross-subject, per user):**", ""]
    for t in tests:
        lines.append(f"- {t['a']} vs {t['b']}: mean difference {100 * t['mean_diff']:+.1f} points, "
                     f"p = {t['p']:.4f}")
    lines += [
        "",
        f"**Own-EEG vs new-user gap ({best}):** mean shortfall "
        f"{100 * short['shortfall'].mean():+.1f} points; Spearman ρ between within- and "
        f"cross-subject accuracy = {corr['spearman_rho']:.2f} (p = {corr['p']:.4f}).",
        "",
        "![Per-user accuracy](per_user_cross_subject.png)",
        "",
        "![Within vs cross](within_vs_cross.png)",
        "",
        f"Seed {meta['seed']}, Python {meta['python']}, runtime {meta['runtime_min']} min.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
