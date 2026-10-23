import numpy as np
import matplotlib.pyplot as plt

sampling_rate = 250
duration = 2

time = np.arange(0, duration, 1 / sampling_rate)

# Simulated C3 Mu rhythm: 10 Hz
# Left-hand trial: larger amplitude
left_signal = 20 * np.sin(2 * np.pi * 10 * time)

# Right-hand trial: smaller amplitude
right_signal = 10 * np.sin(2 * np.pi * 10 * time)

plt.figure(figsize=(12, 5))

plt.plot(time, left_signal, label="Left-hand trial (C3)")
plt.plot(
    time,
    right_signal,
    label="Right-hand trial (C3)",
    linestyle="--"
)

plt.xlim(0, 0.5)
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (µV)")
plt.title("Simulated Motor Imagery Mu Rhythm Differences")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("motor_imagery_patterns.png", dpi=150)

print("Motor imagery pattern graph saved!")
from analysis import calculate_welch_band_power

# Mu frequency band: 8-13 Hz
left_mu_power = calculate_welch_band_power(
    left_signal, sampling_rate, 8, 13
)

right_mu_power = calculate_welch_band_power(
    right_signal, sampling_rate, 8, 13
)

print("\n=== Mu Band Power Comparison ===")
print(f"Left-hand Mu Power: {left_mu_power:.4f} µV²")
print(f"Right-hand Mu Power: {right_mu_power:.4f} µV²")

power_ratio = left_mu_power / right_mu_power

print(f"Power Ratio (Left/Right): {power_ratio:.2f}")

# Compare Mu power between our two simulated classes
power_reduction = (
    (left_mu_power - right_mu_power) / left_mu_power
) * 100

print("\n=== Relative Mu Power Comparison ===")
print(f"Power Reduction: {power_reduction:.2f}%")

