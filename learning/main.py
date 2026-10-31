import numpy as np
from analysis import calculate_statistics

# Simulated EEG data: 4 channels, 5 samples each
eeg_data = np.array([
    [10, 12, 15, 13, 11],
    [20, 22, 19, 21, 23],
    [5, 7, 6, 8, 9],
    [30, 28, 32, 31, 29]
])

print("=== EEG Signal Analysis Toolkit ===")
print("EEG Data:")
print(eeg_data)
channels, samples = eeg_data.shape

print("Number of channels:", eeg_data.shape[0])
print("Samples per channel:", eeg_data.shape[1])


# Calculate statistics for all channels
means, stds, minimums, maximums = calculate_statistics(eeg_data)

print("\n=== Channel Statistics ===")

for i in range(channels):
    print(f"\nChannel {i + 1}")
    print(f"Mean: {means[i]:.2f}")
    print(f"Standard Deviation: {stds[i]:.2f}")
    print(f"Minimum: {minimums[i]}")
    print(f"Maximum: {maximums[i]}")
