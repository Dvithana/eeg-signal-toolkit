import numpy as np
from mne.decoding import CSP

# Import the real EEG data prepared earlier
from prepare_poc_data import X, y, run_ids

# Use Runs 4 and 8 for training
train_mask = np.isin(run_ids, [4, 8])

X_train = X[train_mask]
y_train = y[train_mask]

print("\n=== CSP TRAINING DATA ===")
print("Training EEG shape:", X_train.shape)
print("Training labels shape:", y_train.shape)

# Create CSP feature extractor
csp = CSP(
    n_components=4,
    reg=None,
    log=True,
    norm_trace=False
)

# Fit CSP only on training data
X_train_features = csp.fit_transform(X_train, y_train)

print("\n=== CSP FEATURES ===")
print("Feature matrix shape:", X_train_features.shape)
print("First trial features:", X_train_features[0])
