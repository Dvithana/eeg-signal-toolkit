# EEG Signal Processing Toolkit

A Python-based toolkit for learning and experimenting with EEG signal processing techniques, developed as a foundation for motor imagery Brain–Computer Interface (BCI) research.

## Project Status

**Work in Progress — Signal Processing and Simulated EEG Analysis**

The toolkit currently supports fundamental signal processing,
multi-channel EEG data structures, event and epoch handling,
and simulated Mu rhythm ERD/ERS analysis.

All current EEG experiments use synthetic signals.
Real EEG dataset integration, motor imagery classification,
and cross-subject/cross-session evaluation are planned.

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
### EEG Analysis with MNE-Python

- Multi-channel simulated EEG recording using MNE RawArray
- EEG channel selection and time cropping
- Simulated motor imagery event creation
- EEG epoch extraction and class-based epoch selection
- Left-hand and right-hand trial visualization
- Simulated Mu rhythm analysis (8–13 Hz)
- Mu band-power feature extraction
- ERD/ERS percentage calculation
- ERD/ERS visualization relative to baseline
