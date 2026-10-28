import numpy as np
from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix

from prepare_poc_data import X, y, run_ids

# Separate runs before training
train_mask = np.isin(run_ids, [4, 8])
test_mask = run_ids == 12

X_train = X[train_mask]
y_train = y[train_mask]

X_test = X[test_mask]
y_test = y[test_mask]

print("\n=== TRAIN / TEST SPLIT ===")
print("Training trials:", len(y_train))
print("Test trials:", len(y_test))

# Build CSP + LDA pipeline
model = make_pipeline(
    CSP(
        n_components=4,
        reg=None,
        log=True,
        norm_trace=False
    ),
    LinearDiscriminantAnalysis()
)

# Train only on Runs 4 and 8
model.fit(X_train, y_train)

# Predict unseen Run 12
predictions = model.predict(X_test)

print("\n=== HELD-OUT RUN 12 RESULTS ===")
print("Actual labels:", y_test)
print("Predicted labels:", predictions)

print("Accuracy:", accuracy_score(y_test, predictions))
print(
    "Balanced Accuracy:",
    balanced_accuracy_score(y_test, predictions)
)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions, labels=[1, 2]))
