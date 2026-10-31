import mne

# Load the real EEG recording
raw = mne.io.read_raw_edf(
    "S001R04.edf",
    preload=True
)

# Standardize EEG channel names
mne.datasets.eegbci.standardize(raw)

# Convert annotations into events
events, event_id = mne.events_from_annotations(
    raw,
    event_id={
        "T1": 1,
        "T2": 2
    }
)

# Extract motor imagery epochs
epochs = mne.Epochs(
    raw,
    events,
    event_id={
        "left_hand": 1,
        "right_hand": 2
    },
    tmin=0,
    tmax=3,
    baseline=None,
    preload=True
)

print("\n=== REAL MOTOR IMAGERY EPOCHS ===")
print("Total epochs:", len(epochs))
print("Left-hand epochs:", len(epochs["left_hand"]))
print("Right-hand epochs:", len(epochs["right_hand"]))
print("Data shape:", epochs.get_data().shape)
print("First 10 channels:", epochs.ch_names[:10])
