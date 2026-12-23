
import pygame
import mne
import numpy as np

from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline

# ------------------------------------------
# PART 1: Train and evaluate the EEG model
# ------------------------------------------

print("Loading recorded EEG data...")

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
raw.rename_channels(lambda name: name.rstrip("."))
raw.filter(8., 30., verbose=False)

events, event_id = mne.events_from_annotations(raw)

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
    picks=["C3", "Cz", "C4"],
    baseline=None,
    preload=True,
    reject_by_annotation=True,
    verbose=False,
)

X = epochs.get_data(copy=True)
y = epochs.events[:, 2]

print(f"Usable motor-imagery trials: {len(y)}")
print("Training the classifier...")

model = make_pipeline(
    CSP(n_components=2, log=True, norm_trace=False),
    LinearDiscriminantAnalysis()
)

cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

scores = cross_val_score(
    model, X, y, cv=cv, scoring="accuracy"
)

print(f"Cross-validation mean: {scores.mean() * 100:.1f}%")

# Fit on all available trials for this demonstration.
# These predictions are exploratory, not independent test results.
model.fit(X, y)

# ------------------------------------------
# PART 2: Replay predictions through the robot
# ------------------------------------------

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("EEG-to-Robot Recorded Data Demo")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 25)

x, y_pos = WIDTH // 2, HEIGHT // 2
speed = 35
trial_index = 0
running = True
last_command = "Waiting"
message = "SPACE = replay next EEG trial | Arrows/WASD = manual control"

print("\nRobot ready.")
print("Press SPACE in the robot window to replay the next EEG trial.")
print("Press R to reset the robot. Close the window to quit.")

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Cycle through the recorded trials.
                trial_index = (trial_index + 1) % len(X)
                prediction = model.predict(X[trial_index:trial_index + 1])[0]

                if prediction == motor_events["left_fist"]:
                    last_command = "LEFT-FIST prediction"
                    x -= speed
                else:
                    last_command = "RIGHT-FIST prediction"
                    x += speed

                x = max(25, min(WIDTH - 25, x))
                print(
                    f"Trial {trial_index + 1}/{len(X)}: "
                    f"{last_command}"
                )

            elif event.key == pygame.K_r:
                x, y_pos = WIDTH // 2, HEIGHT // 2
                last_command = "Reset"

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w] or keys[pygame.K_UP]:
        y_pos -= 4
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        y_pos += 4
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        x -= 4
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        x += 4

    x = max(25, min(WIDTH - 25, x))
    y_pos = max(25, min(HEIGHT - 25, y_pos))

    screen.fill((245, 242, 255))

    pygame.draw.rect(
        screen, (45, 55, 85),
        (x - 22, y_pos - 16, 44, 32),
        border_radius=8
    )
    pygame.draw.circle(
        screen, (255, 210, 90), (x, y_pos - 8), 5
    )

    screen.blit(
        font.render(message, True, (35, 35, 45)),
        (20, 20)
    )
    screen.blit(
        font.render(f"Last prediction: {last_command}", True, (35, 35, 45)),
        (20, 55)
    )
    screen.blit(
        font.render(f"Trial: {trial_index}/{len(X)}", True, (35, 35, 45)),
        (20, 90)
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
print("Robot demo closed.")

