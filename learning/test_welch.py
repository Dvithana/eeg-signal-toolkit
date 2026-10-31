from signals import generate_signal
from analysis import calculate_welch_band_power

sampling_rate = 250
duration = 2

# Generate two signals
_, mu_signal = generate_signal(10, sampling_rate, duration)
_, beta_signal = generate_signal(20, sampling_rate, duration)

# Combine signals
combined_signal = mu_signal + beta_signal

# Calculate band powers
mu_power = calculate_welch_band_power(
    combined_signal, sampling_rate, 8, 13
)

beta_power = calculate_welch_band_power(
    combined_signal, sampling_rate, 13, 30
)

print("=== Welch Band Power Test ===")
print(f"Mu Power: {mu_power:.4f}")
print(f"Beta Power: {beta_power:.4f}")
