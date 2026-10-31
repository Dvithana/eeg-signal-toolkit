import numpy as np
import mne

# Recording settings
sampling_rate = 250
duration = 5

# Create time points
time = np.arange(0, duration, 1 / sampling_rate)

# Generate three simulated signals (in volts)
c3 = 20e-6 * np.sin(2 * np.pi * 10 * time)
cz = 15e-6 * np.sin(2 * np.pi * 12 * time)
c4 = 25e-6 * np.sin(2 * np.pi * 20 * time)

# Combine signals into one array
data = np.array([c3, cz, c4])

# Define channel information
info = mne.create_info(
    ch_names=["C3", "Cz", "C4"],
    sfreq=sampling_rate,
    ch_types=["eeg", "eeg", "eeg"]
)

# Create MNE Raw object
raw = mne.io.RawArray(data, info)

print("\n=== EEG Recording Information ===")
print(raw)
print("Channel names:", raw.ch_names)
print("Sampling rate:", raw.info["sfreq"])
print("Data shape:", raw.get_data().shape)
import matplotlib.pyplot as plt

# Get EEG data in microvolts for visualization
eeg_data = raw.get_data() * 1e6

# Create a graph for each channel
fig, axes = plt.subplots(3, 1, figsize=(12, 7), sharex=True)

for i, channel_name in enumerate(raw.ch_names):
    axes[i].plot(raw.times, eeg_data[i])
    axes[i].set_ylabel(f"{channel_name} (µV)")
    axes[i].grid(True)

axes[-1].set_xlabel("Time (seconds)")
fig.suptitle("Simulated Multi-Channel EEG Signals")

plt.tight_layout()
plt.savefig("mne_channels.png", dpi=150)

print("Multi-channel EEG graph saved!")
# Select only the C3 channel
c3_data = raw.get_data(picks=["C3"])

print("\n=== C3 Channel Selection ===")
print("Selected channel: C3")
print("Data shape:", c3_data.shape)
print("First 5 samples (microvolts):", c3_data[0, :5] * 1e6)
# Create a copy and select the time interval
cropped_raw = raw.copy().crop(tmin=1.0, tmax=3.0)

print("\n=== Time Selection ===")
print("Original data shape:", raw.get_data().shape)
print("Cropped data shape:", cropped_raw.get_data().shape)
print("Cropped duration:", cropped_raw.times[-1], "seconds")
print("Channels:", cropped_raw.ch_names)
# Select C3 and C4 channels and crop time
selected_raw = raw.copy().pick(["C3", "C4"]).crop(
    tmin=1.0,
    tmax=3.0
)

print("\n=== Channel and Time Selection ===")
print("Selected channels:", selected_raw.ch_names)
print("Selected data shape:", selected_raw.get_data().shape)
print("Selected time duration:", selected_raw.times[-1])
