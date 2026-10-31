import numpy as np
import matplotlib.pyplot as plt
from signals import generate_signal

sampling_rate = 250
duration = 2

# Useful 10 Hz signal
time, clean_signal = generate_signal(
    10, sampling_rate, duration
)

# Unwanted 50 Hz interference
_, noise = generate_signal(
    50, sampling_rate, duration
)

# Combine useful signal and noise
noisy_signal = clean_signal + 0.5 * noise

# Plot the signals
plt.figure(figsize=(12, 5))

plt.plot(time, clean_signal, label="Clean 10 Hz Signal")
plt.plot(time, noisy_signal, label="Noisy Signal", alpha=0.7)

plt.xlim(0, 0.3)
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Clean vs Noisy EEG-like Signal")
plt.legend()
plt.grid(True)

plt.savefig("noisy_signal.png", dpi=150)

print("Noisy signal graph saved!")
from scipy.signal import butter, sosfiltfilt

# Design an 8-30 Hz band-pass filter
sos = butter(
    4,
    [5, 30],
    btype="bandpass",
    fs=sampling_rate,
    output="sos"
)

# Apply filter to the noisy signal
filtered_signal = sosfiltfilt(sos, noisy_signal)

# Compare clean, noisy and filtered signals
plt.figure(figsize=(12, 5))

plt.plot(time, clean_signal, label="Original Clean Signal")
plt.plot(time, noisy_signal, label="Noisy Signal", alpha=0.4)
plt.plot(time, filtered_signal, label="Filtered Signal", linewidth=2)

plt.xlim(0, 0.3)
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("EEG-like Signal: Before and After Filtering")
plt.legend()
plt.grid(True)

plt.savefig("filtered_signal.png", dpi=150)

print("Filtered signal graph saved!")
# Measure filtering performance using MSE
mse_noisy = np.mean((clean_signal - noisy_signal) ** 2)
mse_filtered = np.mean((clean_signal - filtered_signal) ** 2)

print(f"MSE Before Filtering: {mse_noisy:.6f}")
print(f"MSE After Filtering: {mse_filtered:.6f}")

improvement = (1 - mse_filtered / mse_noisy) * 100
print(f"MSE Reduction: {improvement:.2f}%")
from scipy.signal import welch

# PSD before filtering
frequencies, psd_before = welch(
    noisy_signal,
    fs=sampling_rate,
    nperseg=250
)

# PSD after filtering
_, psd_after = welch(
    filtered_signal,
    fs=sampling_rate,
    nperseg=250
)

plt.figure(figsize=(12, 5))

plt.plot(frequencies, psd_before, label="Before Filtering")
plt.plot(frequencies, psd_after, label="After Filtering")

plt.xlim(0, 70)
plt.xlabel("Frequency (Hz)")
plt.ylabel("PSD (Power/Hz)")
plt.title("PSD Before vs After Filtering")
plt.legend()
plt.grid(True)

plt.savefig("filter_psd_comparison.png", dpi=150)

print("PSD comparison saved!")
# Select the 49-51 Hz frequency range
noise_mask = (frequencies >= 49) & (frequencies <= 51)

# Frequency resolution
df = frequencies[1] - frequencies[0]

# Calculate noise-band power
noise_power_before = np.sum(psd_before[noise_mask]) * df
noise_power_after = np.sum(psd_after[noise_mask]) * df

# Calculate percentage reduction
noise_reduction = (
    (noise_power_before - noise_power_after)
    / noise_power_before
) * 100

print(f"50 Hz Noise Power Before: {noise_power_before:.6f}")
print(f"50 Hz Noise Power After: {noise_power_after:.6f}")
print(f"50 Hz Noise Power Reduction: {noise_reduction:.2f}%")
# Select useful 10 Hz frequency range
signal_mask = (frequencies >= 9) & (frequencies <= 11)

# Calculate useful signal power
signal_power_before = np.sum(psd_before[signal_mask]) * df
signal_power_after = np.sum(psd_after[signal_mask]) * df

# Calculate retained power percentage
signal_preservation = (
    signal_power_after / signal_power_before
) * 100

print("\n=== Useful Signal Preservation ===")
print(f"10 Hz Power Before: {signal_power_before:.8f}")
print(f"10 Hz Power After: {signal_power_after:.8f}")
print(f"10 Hz Power Retained: {signal_preservation:.2f}%")
