# Methodology

## 1. Research objective

Explore whether EEG motor-imagery recordings can be transformed into reliable discrete classes that could eventually serve as commands in a brain–computer interface.

## 2. Signal and event inspection

Before preprocessing, record:

- Dataset/source and permission or licence.
- Sampling frequency and recording hardware, if known.
- Channel names and electrode montage.
- Event annotations and the mapping from event codes to labels.
- Number of participants, sessions, and trials.
- Any excluded channels, trials, or segments, with reasons.

Development notes currently mention `C3`, `Cz`, and `C4`, event annotations `T0`, `T1`, and `T2`, and an exploratory set of 15 trials (8 left-fist and 7 right-fist). Verify these against the actual data and scripts before treating them as final dataset metadata.

## 3. Preprocessing

Document every preprocessing choice in the experiment log. Depending on the dataset and task, this may include channel selection, filtering, bad-channel handling, artifact inspection, epoch definition, baseline handling, and rejection criteria. Do not present a particular filter or preprocessing parameter as used until it is confirmed in the code.

## 4. Feature extraction and classification

The initial baseline under exploration is Common Spatial Patterns (CSP) followed by Linear Discriminant Analysis (LDA).

For a defensible evaluation:

- Keep training and test data separate.
- Fit CSP and every learned preprocessing step on training folds only.
- Use stratified cross-validation where appropriate.
- Keep trials from the same recording/session together when needed to avoid leakage.
- Compare against a simple baseline, such as majority-class performance.
- Report balanced accuracy and a confusion matrix in addition to accuracy when class counts differ.
- Report variability across folds or repeated runs; do not report only the best result.

## 5. Robot environment

A Pygame virtual robot environment has been explored with keyboard (WASD) controls. This is currently a separate simulation/control component. The intended future interface is a clearly defined command layer that can receive classifier outputs, but an EEG-to-simulation connection should only be described as implemented after it is actually integrated and tested.

## 6. Evaluation questions

- Can the classifier distinguish the selected motor-imagery classes above a baseline?
- How sensitive are results to preprocessing and epoch choices?
- Do results remain stable across sessions or recording conditions?
- What latency and confidence threshold would be needed for safe command generation?
- How should uncertain predictions and loss of signal be handled?

## 7. Reporting

For each experiment, record the date, code version/commit, dataset version, preprocessing, split strategy, model parameters, metrics, and limitations in `results/experiment-log-template.md`.
