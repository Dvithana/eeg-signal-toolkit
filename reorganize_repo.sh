#!/usr/bin/env bash
# One-time tidy-up of eeg-signal-toolkit: moves the learning exercises into
# learning/ and the one-subject proof of concept into poc/, keeping git history.
# Run from the repository root (works in Git Bash on Windows too):
#   bash reorganize_repo.sh
set -e

mkdir -p learning poc

# Learning exercises (synthetic signals, FFT/PSD, filtering, ERD/ERS, MNE basics)
for f in signals.py analysis.py main.py test_signal.py test_bandpower.py test_welch.py \
         fft_analysis.py psd_analysis.py filtering.py compare_filters.py \
         erd_basics.py erd_ers_visualization.py erd_signal_analysis.py \
         simulate_motor_imagery.py mne_basics.py mne_events.py mne_epochs.py \
         eeg_signal.png fft_spectrum.png psd_spectrum.png noisy_signal.png \
         filtered_signal.png filter_psd_comparison.png filter_mse_comparison.png \
         erd_ers_comparison.png motor_imagery_patterns.png mne_channels.png \
         left_right_c3_comparison.png; do
  [ -e "$f" ] && git mv "$f" learning/ && echo "learning/ <- $f"
done

# First proof of concept on subject S001 (run from inside poc/ with the EDF files there)
for f in load_real_eeg.py verify_real_eeg.py real_eeg_epochs.py prepare_poc_data.py \
         csp_features.py train_poc_classifier.py evaluate_poc.py poc_confusion_matrix.png; do
  [ -e "$f" ] && git mv "$f" poc/ && echo "poc/ <- $f"
done

echo
echo "Done. Files left in the root:"
ls
