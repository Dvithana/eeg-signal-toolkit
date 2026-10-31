import numpy as np
from scipy.signal import butter, sosfiltfilt, welch
from signals import generate_signal
import matplotlib.pyplot as plt
sampling_rate = 250
duration = 2

# Generate clean 10 Hz signal
_, clean_signal = generate_signal(
    10, sampling_rate, duration
)

# Generate 50 Hz noise
_, noise = generate_signal(
    50, sampling_rate, duration
)

# Combine signal and noise
noisy_signal = clean_signal + 0.5 * noise

# Filter settings to compare
filter_ranges = [
    (3, 30),
    (5, 30),
    (6, 30),
    (8, 30),
    (10, 30)
]
results = []
for low_freq, high_freq in filter_ranges:

    # Create band-pass filter
    sos = butter(
        4,
        [low_freq, high_freq],
        btype="bandpass",
        fs=sampling_rate,
        output="sos"
    )

    # Apply filter
    filtered_signal = sosfiltfilt(sos, noisy_signal)

    # Calculate MSE
    mse = np.mean(
        (clean_signal - filtered_signal) ** 2
    )

    # Calculate PSD
    frequencies, psd = welch(
        filtered_signal,
        fs=sampling_rate,
        nperseg=250
    )

    # Calculate 10 Hz signal power
    signal_mask = (
        (frequencies >= 9) &
        (frequencies <= 11)
    )

    df = frequencies[1] - frequencies[0]
    signal_power = np.sum(psd[signal_mask]) * df

    print(f"\nFilter: {low_freq}-{high_freq} Hz")
    print(f"MSE: {mse:.6f}")
    print(f"10 Hz Power: {signal_power:.6f}")
    results.append((low_freq, high_freq, mse))
best_filter = min(results, key=lambda result: result[2])

print("\n=== Best Filter by MSE ===")
print(f"Frequency Range: {best_filter[0]}-{best_filter[1]} Hz")
print(f"Lowest MSE: {best_filter[2]:.6f}")
# Extract labels and MSE values
labels = [f"{low}-{high} Hz" for low, high, mse in results]
mse_values = [mse for low, high, mse in results]

# Create comparison graph
plt.figure(figsize=(9, 5))
plt.bar(labels, mse_values)
plt.yscale("log")

plt.xlabel("Band-pass Filter Range")
plt.ylabel("Mean Squared Error (MSE)")
plt.title("Filter Comparison by MSE")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("filter_mse_comparison.png", dpi=150)

print("\nFilter comparison graph saved!")
