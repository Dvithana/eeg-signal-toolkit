# EEG Signal Toolkit — Cross-Subject Motor Imagery Decoding

[![CI](https://github.com/Dvithana/eeg-signal-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Dvithana/eeg-signal-toolkit/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23854821.svg)](https://doi.org/10.5281/zenodo.23854821)

Preliminary experiments for my final-year research project:

> **Robust Motor Imagery EEG Decoding Under Cross-Subject and Cross-Session
> Distribution Shifts for Brain–Computer Interfaces**

Motor imagery BCIs decode imagined left- or right-hand movement from EEG. A model
trained on some people usually works worse for a new person, who then has to
record calibration data first. Papers mostly report **average** accuracy, which
hides the users a BCI fails for. This repository measures both: the average and
the **lowest 20% of users**.

## What the experiment does

| Step | Detail |
|---|---|
| Data | PhysioNet EEG Motor Movement/Imagery (EEGMMIDB): runs 4, 8, 12 (imagined left vs right fist), 64 channels, 160 Hz, ~45 trials per person. 104 usable subjects (88, 89, 92, 100, 104 excluded for differing sampling rate / truncated runs). |
| Preprocessing | 8–30 Hz band-pass (mu + beta), 0–3 s epochs after cue |
| Pipelines | **CSP+LDA** (CSP on OAS-shrunk trial covariances, 6 filters) · **TS+LR** (Riemannian tangent space + logistic regression) · **RA-TS+LR** (same, with per-subject Riemannian re-centering using only *unlabelled* trials of each person, Zanini et al. 2018) |
| Within-subject | Leave-one-run-out inside each person: an estimate of what that person's own EEG allows |
| Cross-subject | Leave-one-subject-out: the test person is never used for training or tuning |
| Covariances | One OAS-shrunk spatial covariance per trial, computed once (uses only that trial, so no leakage) |
| Metrics | Balanced accuracy: mean ± SD, median, **mean of lowest 20% of users**, % of users below 70%, paired Wilcoxon tests, and each user's *shortfall* (within − cross) |

The **shortfall** is the link to the FYP: users who score well below what their
own EEG allows are the ones the proposed training re-weighting will target.

## Results

See **[results/RESULTS.md](results/RESULTS.md)** for the full table and figures.

![Per-user new-user accuracy](results/per_user_cross_subject.png)

## Run it

**Option A: Docker (same environment on any computer)**

```bash
docker build -t eeg-signal-toolkit .
docker run --rm eeg-signal-toolkit python -m pytest -q          # tests
docker run --rm -v "$PWD/docker-data:/data" eeg-signal-toolkit  # 5 real subjects
```

Downloaded EEG and results are written to `docker-data/` on your computer.

**Option B: Python virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-lock.txt   # exact tested versions

make test        # fast checks on synthetic data, no download
make smoke       # whole experiment on synthetic data, a few seconds
make run-small   # real data, 5 subjects (~40 MB download)
make run-all     # all 104 subjects (~800 MB download, long run)
```

`make help` lists all commands. Without `make` (e.g. plain Windows), run the
equivalent commands directly: `python -m pytest`,
`python run_cross_subject.py --n-subjects 5`, `python run_cross_subject.py`.

Every push runs the tests, a synthetic end-to-end run and a Docker build on
GitHub Actions (badge above). Each run also saves the exact package versions in
`results/run_info.json`.

The EEG files download automatically through MNE on the first run (≈ 2.5 MB per
file, 3 files per subject) and preprocessed trials are cached in `cache/`.
Outputs go to `results/`: per-subject scores, summary table, statistical tests,
figures and `RESULTS.md`.

## Repository layout

```
bci/                    reusable package
  data.py               download + preprocess PhysioNet MI trials
  pipelines.py          CSP+LDA, TS+LR, RA-TS+LR
  evaluation.py         within/cross-subject protocols, worst-user metrics, stats
  plots.py              figures
run_cross_subject.py    main experiment
tests/                  synthetic-data tests (pytest)
Dockerfile              container with the exact environment
Makefile                one-word commands (make test, make run-small, ...)
requirements-lock.txt   exact package versions (requirements.txt = minimums)
.github/workflows/      CI: tests + smoke run + Docker build on every push
poc/                    first proof of concept (one subject, leave-one-run-out)
learning/               signal-processing exercises built while learning
                        (FFT, Welch PSD, filtering, ERD/ERS, MNE basics)
```

### Earlier proof of concept (`poc/`)

The first version decoded one participant (S001) with CSP+LDA and
leave-one-run-out validation: **66.7% accuracy / 66.3% balanced accuracy** on
45 trials. To rerun it, place `S001R04.edf`, `S001R08.edf` and `S001R12.edf`
inside `poc/` and run `python evaluate_poc.py` from that folder.

## Limitations

- PhysioNet has a single session per person, so this measures **cross-subject**
  shift only. Cross-session (day-to-day) shift will be studied in the FYP on
  OpenBMI (54 people, two days each).
- ~45 trials per person makes per-user accuracy noisy; per-user values should be
  read together with the group statistics.
- Re-centering (RA-TS+LR) uses the new user's *unlabelled* trials; it needs no
  labels but is not strictly zero-data.
- Hyperparameters are fixed defaults, not tuned, to avoid any leakage from test
  users.

## Next steps (FYP)

1. EEGNet baseline (PyTorch) under the same protocol.
2. Shortfall-based re-weighting of training users, compared with GroupDRO, VREx
   and removing weak training users.
3. Calibration budget curve: accuracy with 0, 10, 20 and 40 trials from a new user.
4. Move to OpenBMI for cross-session evaluation.

## References

- Goldberger et al. (2000). PhysioBank, PhysioToolkit, and PhysioNet. *Circulation* 101(23).
- Schalk et al. (2004). BCI2000: a general-purpose brain-computer interface system. *IEEE TBME* 51(6).
- Zanini et al. (2018). Transfer learning: a Riemannian geometry framework with applications to brain–computer interfaces. *IEEE TBME* 65(5).
- Barachant et al. (2012). Multiclass brain–computer interface classification by Riemannian geometry. *IEEE TBME* 59(4).
