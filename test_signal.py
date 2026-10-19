from signals import generate_signal
import matplotlib.pyplot as plt

# Signal parameters
frequency = 10
sampling_rate = 250
duration = 2

# Generate signal
time, signal = generate_signal(
    frequency=frequency,
    sampling_rate=sampling_rate,
    duration=duration
)

print("Number of samples:", len(signal))

# Plot signal
plt.figure(figsize=(12, 4))
plt.plot(time, signal)

plt.title("Simulated 10 Hz EEG-like Signal")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (arbitrary units)")
plt.grid(True)

# Save graph
plt.savefig("eeg_signal.png", dpi=150)

print("Signal plot saved as eeg_signal.png")
