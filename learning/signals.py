import numpy as np

def generate_signal(frequency, sampling_rate, duration):
    time = np.arange(0, duration, 1 / sampling_rate)

    signal = np.sin(2 * np.pi * frequency * time)

    return time, signal
