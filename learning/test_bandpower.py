from signals import generate_signal
from analysis import calculate_band_power

sampling_rate = 250

time, mu_signal = generate_signal(10, sampling_rate, 2)
_, beta_signal = generate_signal(20, sampling_rate, 2)

combined_signal = mu_signal + 1.0 * beta_signal

mu_power = calculate_band_power(
    combined_signal, sampling_rate, 8, 13
)

beta_power = calculate_band_power(
    combined_signal, sampling_rate, 13, 30
)

print(f"Mu Band Power: {mu_power:.4f}")
print(f"Beta Band Power: {beta_power:.4f}")
