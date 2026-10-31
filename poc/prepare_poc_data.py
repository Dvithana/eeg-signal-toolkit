import mne
import numpy as np

runs = [4, 8, 12]

all_epochs = []
all_labels = []
all_run_ids = []

for run in runs:
    filename = f"S001R{run:02d}.edf"

    print(f"\nProcessing Run {run}: {filename}")

    raw = mne.io.read_raw_edf(
        filename,
        preload=True
    )

    mne.datasets.eegbci.standardize(raw)

    # Apply same preprocessing to every run
    raw.filter(l_freq=8, h_freq=30)

    events, _ = mne.events_from_annotations(
        raw,
        event_id={"T1": 1, "T2": 2}
    )

    epochs = mne.Epochs(
        raw,
        events,
        event_id={"left": 1, "right": 2},
        tmin=0,
        tmax=3,
        baseline=None,
        preload=True
    )

    X = epochs.get_data()
    y = epochs.events[:, 2]

    all_epochs.append(X)
    all_labels.append(y)
    all_run_ids.extend([run] * len(y))

    print(f"Trials: {len(y)}")
    print(f"Shape: {X.shape}")

X = np.concatenate(all_epochs, axis=0)
y = np.concatenate(all_labels)
run_ids = np.array(all_run_ids)

print("\n=== COMBINED DATASET ===")
print("EEG data shape:", X.shape)
print("Labels shape:", y.shape)
print("Run IDs shape:", run_ids.shape)

print("Left trials:", np.sum(y == 1))
print("Right trials:", np.sum(y == 2))

for run in runs:
    print(f"Run {run} trials:", np.sum(run_ids == run))
