
import mne
import numpy as np

from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline

print("Loading EEG motor-imagery recording...")

files = mne.datasets.eegbci.load_data(
    subjects=[1],
    runs=[4]
)

raw = mne.io.read_raw_edf(
    files[0],
    preload=True,
    verbose=False
)

raw.pick("eeg")

# Remove trailing periods from EEG channel names.
raw.rename_channels(
    lambda name: name.rstrip(".")
)

raw.filter(8., 30., verbose=False)

events, event_id = mne.events_from_annotations(raw)

print("Available labels:", event_id)

# Keep only the three central motor-cortex channels.
channels = ["C3", "Cz", "C4"]
missing = [ch for ch in channels if ch not in raw.ch_names]

if missing:
    raise ValueError(
        f"Expected EEG channels not found: {missing}. "
        f"Available channels: {raw.ch_names}"
    )

# T1 = imagined left fist; T2 = imagined right fist.
motor_events = {
    "left_fist": event_id["T1"],
    "right_fist": event_id["T2"],
}

epochs = mne.Epochs(
    raw,
    events,
    event_id=motor_events,
    tmin=0.5,
    tmax=3.5,
    picks=channels,
    baseline=None,
    preload=True,
    reject_by_annotation=True,
    verbose=False,
)

X = epochs.get_data(copy=True)
y = epochs.events[:, 2]

print("\n--- EEG DATASET ---")
print("Trials:", len(epochs))
print("Channels:", epochs.ch_names)
print("Data shape:", X.shape)
print("Class counts:", {
    name: int(np.sum(y == code))
    for name, code in motor_events.items()
})

# Common Spatial Patterns extracts spatial EEG features.
# LDA learns to distinguish the two classes.
model = make_pipeline(
    CSP(n_components=2, log=True, norm_trace=False),
    LinearDiscriminantAnalysis()
)

cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

print("\nTraining and evaluating the classifier...")

scores = cross_val_score(
    model,
    X,
    y,
    cv=cv,
    scoring="accuracy"
)

print("Fold accuracies:", np.round(scores, 3))
print(f"Mean accuracy: {scores.mean() * 100:.1f}%")
print("Standard deviation:", round(scores.std() * 100, 1), "percentage points")
print("\nExperiment complete!")
print("This evaluates prerecorded EEG, not live brain control.")
