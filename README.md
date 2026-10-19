# EEG Signal Processing Toolkit

A Python-based toolkit for learning and experimenting with EEG signal processing techniques, developed as a foundation for motor imagery Brain–Computer Interface (BCI) research.

## Project Status

**Work in Progress — Initial Signal Processing Foundation**

Currently uses simulated EEG-like signals. Real EEG dataset integration and motor imagery decoding are planned.

## Features Implemented

- Synthetic signal generation using NumPy
- Time-domain signal visualization
- Fast Fourier Transform (FFT) analysis
- Power Spectral Density (PSD) estimation using Welch's method
- Frequency band-power calculation
- Butterworth band-pass filtering
- Noise reduction evaluation using Mean Squared Error (MSE)
- Automated comparison of different filter settings
- Filter performance visualization

## Technologies

- Python
- NumPy
- SciPy
- Matplotlib

## Getting Started

Install dependencies:

```bash
python -m pip install numpy scipy matplotlib
```

Run the filter comparison experiment:

```bash
python compare_filters.py
```

## Example Results

In a simulated experiment using a 10 Hz sine wave with added 50 Hz interference, a 6–30 Hz Butterworth band-pass filter achieved the lowest MSE among five tested configurations.

**Lowest MSE:** 0.000994

These results apply to the simulated experiment and should not be interpreted as performance on real EEG recordings.

## Example Visualization

![Filter Comparison](filter_mse_comparison.png)

## Planned Improvements

- Multi-channel EEG processing with MNE-Python
- Real EEG dataset loading
- Event detection and epoch extraction
- Mu and Beta rhythm analysis
- Motor imagery feature extraction
- Machine learning classification
- Cross-subject and cross-session evaluation

## Research Direction

Robust Motor Imagery EEG Decoding Under Cross-Subject and Cross-Session Distribution Shifts for Brain–Computer Interfaces.
