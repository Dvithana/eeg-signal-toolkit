import numpy as np
import matplotlib.pyplot as plt
from analysis import calculate_welch_band_power

sampling_rate = 250
duration = 2
time = np.arange(0, duration, 1 / sampling_rate)

# Three simulated experimental periods
periods = ["Rest", "Imagery", "Recovery"]
amplitudes = [20, 10, 30]

mu_powers = []

for amplitude in amplitudes:
    signal = amplitude * np.sin(2 * np.pi * 10 * time)

    power = calculate_welch_band_power(
        signal, sampling_rate, 8, 13
    )

    mu_powers.append(power)

# Use Rest as the baseline
baseline_power = mu_powers[0]

relative_changes = [
    (power - baseline_power) / baseline_power * 100
    for power in mu_powers
]

print("=== ERD/ERS Visualization Data ===")

for period, power, change in zip(
    periods, mu_powers, relative_changes
):
    print(
        f"{period}: Mu Power = {power:.2f} µV², "
        f"Change = {change:+.2f}%"
    )

# Plot relative power changes
plt.figure(figsize=(9, 5))
plt.bar(periods, relative_changes)

plt.axhline(0, color="black", linewidth=1)
plt.ylabel("Mu Power Change (%)")
plt.xlabel("Experimental Period")
plt.title("Simulated Mu ERD/ERS Relative to Rest")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("erd_ers_comparison.png", dpi=150)

print("\nERD/ERS comparison graph saved!")
