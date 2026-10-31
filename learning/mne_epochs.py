import numpy as np
import mne

# Recording settings
sampling_rate = 250
duration = 12
time = np.arange(0, duration, 1 / sampling_rate)

# Simulated EEG-like signals (volts)
c3 = 20e-6 * np.sin(2 * np.pi * 10 * time)
cz = 15e-6 * np.sin(2 * np.pi * 12 * time)
c4 = 25e-6 * np.sin(2 * np.pi * 20 * time)

data = np.array([c3, cz, c4])

info = mne.create_info(
    ch_names=["C3", "Cz", "C4"],
    sfreq=sampling_rate,
    ch_types="eeg"
)

raw = mne.io.RawArray(data, info)

# Event format: [sample index, previous value, event ID]
events = np.array([
    [1000, 0, 1],  # Left hand at 4s
    [2250, 0, 2]   # Right hand at 9s
])

event_id = {
    "left_hand": 1,
    "right_hand": 2
}

# Extract 2 seconds after each event
epochs = mne.Epochs(
    raw,
    events,
    event_id=event_id,
    tmin=0,
    tmax=2,
    baseline=None,
    preload=True
)

print("\n=== EEG Epoch Information ===")
print("Number of epochs:", len(epochs))
print("Epoch data shape:", epochs.get_data().shape)
print("Event labels:", epochs.event_id)
# Select epochs by event label
left_epochs = epochs["left_hand"]
right_epochs = epochs["right_hand"]

print("\n=== Motor Imagery Epoch Selection ===")

print("Left-hand trials:", len(left_epochs))
print("Left-hand data shape:", left_epochs.get_data().shape)

print("Right-hand trials:", len(right_epochs))
print("Right-hand data shape:", right_epochs.get_data().shape)
import matplotlib.pyplot as plt

# Extract C3 from each motor imagery trial
left_c3 = left_epochs.get_data(picks=["C3"])[0, 0] * 1e6
right_c3 = right_epochs.get_data(picks=["C3"])[0, 0] * 1e6

# Time points relative to event onset
epoch_times = epochs.times

plt.figure(figsize=(12, 5))

plt.plot(
    epoch_times,
    left_c3,
    label="Left-hand trial (C3)",
    alpha=0.8
)

plt.plot(
    epoch_times,
    right_c3,
    label="Right-hand trial (C3)",
    linestyle="--",
    alpha=0.8
)

plt.xlabel("Time after event (seconds)")
plt.ylabel("Amplitude (µV)")
plt.title("C3 Signal: Left vs Right Motor Imagery Labels")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("left_right_c3_comparison.png", dpi=150)

print("Left vs Right C3 comparison graph saved!")
