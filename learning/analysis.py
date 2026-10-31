import numpy as np

def calculate_statistics(eeg_data):
    means = np.mean(eeg_data, axis=1)
    stds = np.std(eeg_data, axis=1)
    minimums = np.min(eeg_data, axis=1)
    maximums = np.max(eeg_data, axis=1)

    return means, stds, minimums, maximums
def calculate_band_power(signal, sampling_rate, low_freq, high_freq):
    n = len(signal)

    # Remove the mean (DC component)
    signal = signal - np.mean(signal)

    # Calculate frequency spectrum
    fft_values = np.fft.rfft(signal)
    frequencies = np.fft.rfftfreq(n, d=1 / sampling_rate)

    # Calculate power per frequency bin
    power = np.abs(fft_values) ** 2 / (n ** 2)

    # Account for negative-frequency energy
    if n % 2 == 0:
        power[1:-1] *= 2
    else:
        power[1:] *= 2

    # Select frequencies inside the band
    band_mask = (frequencies >= low_freq) & (frequencies < high_freq)

    return np.sum(power[band_mask])
from scipy.signal import welch

def calculate_welch_band_power(
    signal, sampling_rate, low_freq, high_freq
):
    frequencies, psd = welch(
        signal,
        fs=sampling_rate,
        nperseg=min(250, len(signal))
    )

    df = frequencies[1] - frequencies[0]

    band_mask = (
        (frequencies >= low_freq) &
        (frequencies < high_freq)
    )

    band_power = np.sum(psd[band_mask]) * df

    return band_power
