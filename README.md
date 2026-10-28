
# EEG Signal Processing Toolkit

## Technical Feasibility Proof of Concept

A Python-based EEG signal processing and motor imagery classification toolkit developed as a technical feasibility demonstration for a final-year research project.

### Research Context

**Proposed FYP:** Robust Motor Imagery EEG Decoding Under Cross-Subject and Cross-Session Distribution Shifts for Brain–Computer Interfaces.

This toolkit demonstrates the practical implementation of fundamental EEG preprocessing, feature extraction, classification, and evaluation techniques.

It is an initial proof of concept, not the completed FYP research system.

## Dataset

- Source: PhysioNet EEG Motor Movement/Imagery Dataset
- Participant: S001
- Recording runs: 4, 8, and 12
- EEG channels: 64
- Sampling frequency: 160 Hz
- Motor imagery trials: 45
- Classes: Left-hand and right-hand motor imagery

Dataset: https://physionet.org/content/eegmmidb/1.0.0/

Raw EDF recordings are excluded from Git.

## Processing Pipeline

1. Load real EEG recordings using MNE-Python.
2. Apply 8–30 Hz band-pass filtering.
3. Extract 0–3 second motor imagery epochs.
4. Extract features using Common Spatial Patterns (CSP).
5. Classify motor imagery using Linear Discriminant Analysis (LDA).
6. Evaluate using leave-one-run-out validation.
7. Generate classification performance metrics and a confusion matrix.

CSP and LDA are fitted only on training runs within each evaluation fold.

## Preliminary Results

| Held-out Run | Accuracy | Balanced Accuracy |
|---|---:|---:|
| Run 4 | 73.33% | 71.43% |
| Run 8 | 66.67% | 66.07% |
| Run 12 | 60.00% | 60.71% |
| Overall | 66.67% | 66.30% |

Overall confusion matrix:

| Actual / Predicted | Left | Right |
|---|---:|---:|
| Left | 19 | 4 |
| Right | 11 | 11 |

![Motor Imagery Confusion Matrix](poc_confusion_matrix.png)

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Download `S001R04.edf`, `S001R08.edf`, and `S001R12.edf` from the PhysioNet EEG Motor Movement/Imagery Dataset and place them in the project directory.

## Run the Evaluation

```bash
python evaluate_poc.py
```

The script loads the recordings, preprocesses EEG signals, trains CSP + LDA models, evaluates held-out recording runs, and saves a confusion matrix visualization.

## Limitations

- The experiment uses only one participant.
- The dataset contains 45 motor imagery trials across three runs.
- The evaluation measures generalization across recording runs, not across participants or independently recorded sessions.
- Results are preliminary and do not demonstrate robust cross-subject or cross-session decoding.
- Further experimentation, artifact handling, statistical analysis, and larger datasets are required.

## Purpose

This proof of concept demonstrates the ability to implement core EEG signal processing and machine learning techniques required for the proposed FYP.

It provides a practical foundation for future research into motor imagery EEG decoding under distribution shifts.
