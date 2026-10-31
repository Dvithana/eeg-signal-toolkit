import numpy as np
from analysis import calculate_welch_band_power

sampling_rate = 250
duration = 2

time = np.arange(0, duration, 1 / sampling_rate)

# Simulated 10 Hz Mu rhythm
baseline_signal = 20 * np.sin(2 * np.pi * 10 * time)
imagery_signal = 10 * np.sin(2 * np.pi * 10 * time)

# Calculate Mu band power (8-13 Hz)
baseline_power = calculate_welch_band_power(
    baseline_signal, sampling_rate, 8, 13
)

imagery_power = calculate_welch_band_power(
    imagery_signal, sampling_rate, 8, 13
)

# Calculate ERD / ERS
erd = (
    (imagery_power - baseline_power)
    / baseline_power
) * 100

print("=== Signal-Based ERD Analysis ===")
print(f"Baseline Mu Power: {baseline_power:.4f} µV²")
print(f"Imagery Mu Power: {imagery_power:.4f} µV²")
print(f"ERD/ERS: {erd:.2f}%")
# Create a simulated signal with increased Mu amplitude
ers_signal = 30 * np.sin(2 * np.pi * 10 * time)

# Calculate Mu band power
ers_power = calculate_welch_band_power(
    ers_signal, sampling_rate, 8, 13
)

# Calculate relative power change
ers_percent = (
    (ers_power - baseline_power)
    / baseline_power
) * 100

print("\n=== ERS Analysis ===")
print(f"Baseline Mu Power: {baseline_power:.4f} µV²")
print(f"Increased Mu Power: {ers_power:.4f} µV²")
print(f"ERD/ERS: {ers_percent:.2f}%")
