# NEUROBOTICS-01

An experimental project exploring EEG-based motor imagery classification and robotic control through brain–computer interface techniques.

## Overview

NEUROBOTICS-01 investigates the computational translation of EEG signals into machine-interpretable commands. The project combines EEG signal processing, motor imagery classification and a virtual robotic control environment.

The current implementation uses prerecorded EEG motor imagery data to train and evaluate a classification pipeline, followed by trial replay within a Pygame-based robotic simulation.

## Technical implementation

- EEG data acquisition and handling using MNE-Python and the EEGBCI dataset.
- EEG preprocessing and event annotation.
- Common Spatial Patterns (CSP) for feature extraction.
- Linear Discriminant Analysis (LDA) for classification.
- Stratified cross-validation for model evaluation.
- Pygame-based virtual robotic environment.
- Command-queue architecture for directional robot control.

## Experimental results

The current classification experiment uses 15 prerecorded EEG trials across three EEG channels: C3, Cz and C4.

| Parameter | Result |
|---|---|
| Total trials | 15 |
| Left-fist trials | 8 |
| Right-fist trials | 7 |
| Cross-validation folds | 3 |
| Mean accuracy | 93.3% |
| Standard deviation | 9.4 percentage points |

These results represent an initial experiment on a small dataset. They should not be interpreted as evidence of generalisation to unseen participants or real-time BCI performance.

## Project documentation and outputs

### 01. EEG classification

![EEG classifier results](media/01-eeg-classifier-results.png)

### 02. EEG signal visualisation

![EEG signal visualisation](media/02-eeg-signal-visualisation.png)

### 03. Recorded EEG and robotic simulation

![Recorded EEG robot demo](media/03-recorded-eeg-robot-demo.png)

The simulation supports replay of prerecorded EEG trials. Keyboard controls are also available independently.

### 04. Robotic control architecture

![Robot control logic](media/04-robot-control-logic.png)

## Technology stack

Python · MNE-Python · NumPy · scikit-learn · Pygame

## Current limitations

- Classification is based on prerecorded EEG data.
- The experiment uses a limited number of trials.
- The current simulation is not connected to a live EEG acquisition system.
- Physical robotic hardware integration remains a future development objective.

## Future development

- Expand the EEG dataset and evaluate model robustness.
- Investigate real-time EEG acquisition and classification.
- Improve the neural signal-to-command interface.
- Explore integration with a physical microcontroller-based robotic platform.

## Project status

Experimental prototyping and development.

This repository documents the implementation, methodology, experimental outputs and ongoing development of NEUROBOTICS-01.
