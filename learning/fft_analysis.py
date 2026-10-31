import numpy as np
import matplotlib.pyplot as plt
from signals import generate_signal

sampling_rate = 250

time, signal_10hz = generate_signal(
    frequency=10,
    sampling_rate=sampling_rate,
    duration=2
)

_, signal_20hz = generate_signal(
    frequency=20,
    sampling_rate=sampling_rate,
    duration=2
)

signal = signal_10hz + 0.5 * signal_20hz
# Calculate FFT
fft_values = np.fft.rfft(signal)

# Find frequency values
frequencies = np.fft.rfftfreq(
    len(signal),
    d=1 / sampling_rate
)

# Calculate magnitude
magnitude = np.abs(fft_values)

plt.plot(frequencies, magnitude)
plt.title("FFT Frequency Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("FFT Magnitude")
plt.xlim(0, 40)
plt.grid(True)

plt.savefig("fft_spectrum.png", dpi=150)

print("FFT spectrum saved successfully!")
