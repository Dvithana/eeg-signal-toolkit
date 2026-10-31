import mne
from mne.datasets import eegbci

# Select one participant and one motor imagery run
subject = 1
runs = [4]

print("Downloading real EEG data...")

# Download the EEG recording
files = eegbci.load_data(
    subject,
    runs,
    update_path=False
)

print("\n=== Downloaded EEG Files ===")
for file in files:
    print(file)

# Load EDF recording using MNE
raw = mne.io.read_raw_edf(files[0], preload=True)

print("\n=== Real EEG Recording ===")
print(raw)
print("Number of channels:", len(raw.ch_names))
print("Sampling rate:", raw.info["sfreq"])
print("Duration:", raw.n_times / raw.info["sfreq"], "seconds")
print("Data shape:", raw.get_data().shape)
