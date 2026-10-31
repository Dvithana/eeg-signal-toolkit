import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from signals import generate_signal

# Signal settings
sampling_rate = 250
duration = 2

# Generate two signals
time, mu_signal = generate_signal(10, sampling_rate, duration)
_, beta_signal = generate_signal(20, sampling_rate, duration)

# Combine signals
combined_signal = mu_signal + beta_signal

# Calculate PSD using Welch method
frequencies, psd = welch(
    combined_signal,
    fs=sampling_rate,
    nperseg=250
)

# Plot PSD
plt.figure(figsize=(12, 4))
plt.plot(frequencies, psd)

plt.title("EEG-like Signal - Power Spectral Density")
plt.xlabel("Frequency (Hz)")
plt.ylabel("PSD (Power/Hz)")
plt.xlim(0, 40)
plt.grid(True)

plt.savefig("psd_spectrum.png", dpi=150)

print("PSD graph saved successfully!")
# Select Mu and Beta frequency ranges
mu_mask = (frequencies >= 8) & (frequencies < 13)
beta_mask = (frequencies >= 13) & (frequencies < 30)

# Frequency resolution
df = frequencies[1] - frequencies[0]

# Calculate band power
mu_power = np.sum(psd[mu_mask]) * df
beta_power = np.sum(psd[beta_mask]) * df

print(f"Mu Band Power (Welch): {mu_power:.4f}")
print(f"Beta Band Power (Welch): {beta_power:.4f}")
