# Results: 104 subjects, 4680 trials

Balanced accuracy (%). *Within* = leave-one-run-out inside each person. *Cross* = leave-one-subject-out (new user, no calibration).

| Protocol | Pipeline | Mean ± SD | Median | Lowest 20% of users | Users below 70% |
|---|---|---|---|---|---|
| cross | RA-TS+LR | 69.9 ± 11.6 | 68.8 | 53.9 | 54% |
| cross | CSP+LDA | 63.3 ± 13.0 | 59.6 | 48.0 | 68% |
| cross | TS+LR | 62.2 ± 10.8 | 59.7 | 50.3 | 76% |
| within | TS+LR | 66.2 ± 13.1 | 64.6 | 50.0 | 64% |
| within | RA-TS+LR | 66.0 ± 13.1 | 64.3 | 50.0 | 65% |
| within | CSP+LDA | 62.7 ± 12.5 | 59.8 | 47.7 | 72% |

**Paired Wilcoxon signed-rank tests (cross-subject, per user):**

- CSP+LDA vs TS+LR: mean difference +1.1 points, p = 0.4906
- CSP+LDA vs RA-TS+LR: mean difference -6.5 points, p = 0.0000
- TS+LR vs RA-TS+LR: mean difference -7.6 points, p = 0.0000

**Own-EEG vs new-user gap (RA-TS+LR):** mean shortfall -3.9 points; Spearman ρ between within- and cross-subject accuracy = 0.66 (p = 0.0000).

![Per-user accuracy](per_user_cross_subject.png)

![Within vs cross](within_vs_cross.png)

Seed 0, Python 3.12.3, runtime 82.8 min.
