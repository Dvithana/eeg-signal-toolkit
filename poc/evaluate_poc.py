import numpy as np

from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix
)

from prepare_poc_data import X, y, run_ids

print("\n=== LEAVE-ONE-RUN-OUT EVALUATION ===")

all_true = []
all_pred = []

for test_run in [4, 8, 12]:

    train_mask = run_ids != test_run
    test_mask = run_ids == test_run

    X_train = X[train_mask]
    y_train = y[train_mask]

    X_test = X[test_mask]
    y_test = y[test_mask]

    # New model for every fold
    model = make_pipeline(
        CSP(
            n_components=4,
            reg=None,
            log=True,
            norm_trace=False
        ),
        LinearDiscriminantAnalysis()
    )

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    balanced = balanced_accuracy_score(y_test, predictions)

    print(f"\nHeld-out Run {test_run}")
    print(f"Training trials: {len(y_train)}")
    print(f"Testing trials: {len(y_test)}")
    print(f"Accuracy: {accuracy:.2%}")
    print(f"Balanced Accuracy: {balanced:.2%}")

    all_true.extend(y_test)
    all_pred.extend(predictions)

print("\n=== OVERALL RESULTS ===")
print(f"Accuracy: {accuracy_score(all_true, all_pred):.2%}")
print(
    f"Balanced Accuracy: "
    f"{balanced_accuracy_score(all_true, all_pred):.2%}"
)
print("Confusion Matrix:")
print(confusion_matrix(all_true, all_pred, labels=[1, 2]))
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

# Overall confusion matrix
cm = confusion_matrix(
    all_true,
    all_pred,
    labels=[1, 2]
)

# Create visualization
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Left Hand", "Right Hand"]
)

fig, ax = plt.subplots(figsize=(7, 6))

display.plot(
    ax=ax,
    cmap="Blues",
    values_format="d",
    colorbar=False
)

plt.title("Motor Imagery Classification - Held-Out Runs")
plt.tight_layout()

plt.savefig(
    "poc_confusion_matrix.png",
    dpi=150
)

print("\nConfusion matrix graph saved!")
