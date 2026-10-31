import mne

# Load the downloaded EEG recording
raw = mne.io.read_raw_edf(
    "S001R04.edf",
    preload=True
)

print("\n=== REAL EEG RECORDING ===")
print("Channels:", len(raw.ch_names))
print("Sampling Rate:", raw.info["sfreq"], "Hz")
print("Duration:", raw.n_times / raw.info["sfreq"], "seconds")
print("Data Shape:", raw.get_data().shape)
print("First 10 Channels:", raw.ch_names[:10])
print("Annotations:", raw.annotations)

print("\n=== REAL EEG ANNOTATIONS ===")

print("Total annotations:", len(raw.annotations))

for onset, duration, description in zip(
    raw.annotations.onset,
    raw.annotations.duration,
    raw.annotations.description
):
    print(
        f"Time: {onset:.2f}s | "
        f"Duration: {duration:.2f}s | "
        f"Event: {description}"
    )
# Convert real EEG annotations into MNE events
events, event_id = mne.events_from_annotations(
    raw,
    event_id={
        "T0": 1,
        "T1": 2,
        "T2": 3
    }
)

print("\n=== MNE Events ===")
print("Event ID mapping:", event_id)
print("Events shape:", events.shape)
print("First 5 events:")
print(events[:5])

# Count events by class
print("Rest events:", sum(events[:, 2] == 1))
print("Left-hand events:", sum(events[:, 2] == 2))
print("Right-hand events:", sum(events[:, 2] == 3))
