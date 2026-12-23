# Roadmap

## Phase 1 — Make the analysis reproducible

- [ ] Confirm dataset source, permissions, and metadata.
- [ ] Consolidate the working EEG loading and preprocessing scripts.
- [ ] Document event labels and channel mapping.
- [ ] Add a reproducible CSP + LDA evaluation pipeline.
- [ ] Add leakage-safe validation and baseline comparisons.
- [ ] Record metrics, uncertainty, and failure cases.

## Phase 2 — Formalise the simulation interface

- [ ] Define a small command vocabulary (for example: left, right, neutral/stop).
- [ ] Separate classifier output from robot movement logic.
- [ ] Add confidence thresholds and a safe neutral state.
- [ ] Test command handling with synthetic inputs before connecting EEG.
- [ ] Record a clearly labelled simulation demonstration.

## Phase 3 — Explore live integration

- [ ] Confirm the EEG acquisition setup and real-time data interface.
- [ ] Measure end-to-end latency and prediction stability.
- [ ] Add signal-loss handling, emergency stop, and conservative movement limits.
- [ ] Test in simulation before any physical actuation.

## Phase 4 — Physical prototype (future work)

- [ ] Select a microcontroller and motor driver appropriate to the robot.
- [ ] Design a safe, low-speed test setup with a physical emergency stop.
- [ ] Keep the robot elevated or wheels-off-ground during initial electrical tests.
- [ ] Validate command mapping independently of the EEG model.
- [ ] Integrate only after the software and hardware interfaces are independently tested.
