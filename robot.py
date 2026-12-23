
import pygame
from queue import Queue, Empty

WIDTH, HEIGHT = 800, 500

# Other Python scripts can place commands in this queue.
# Supported commands: "left", "right", "forward", "stop"
eeg_commands = Queue()

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brain-Controlled Robot — EEG Demo")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 25)

x, y = WIDTH // 2, HEIGHT // 2
speed = 3
running = True
eeg_mode = False
eeg_command = "stop"

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                eeg_mode = not eeg_mode

    # Read the newest available EEG-demo command.
    try:
        while True:
            eeg_command = eeg_commands.get_nowait()
    except Empty:
        pass

    keys = pygame.key.get_pressed()

    # Keyboard controls always work as a backup.
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        y += speed
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        x += speed

    # In EEG mode, the latest command moves the robot.
    if eeg_mode:
        if eeg_command == "left":
            x -= speed
        elif eeg_command == "right":
            x += speed
        elif eeg_command == "forward":
            y -= speed
        # "stop" leaves the robot stationary.

    x = max(20, min(WIDTH - 20, x))
    y = max(20, min(HEIGHT - 20, y))

    screen.fill((245, 242, 255))

    pygame.draw.rect(
        screen, (45, 55, 85),
        (x - 22, y - 16, 44, 32),
        border_radius=8
    )
    pygame.draw.circle(
        screen, (255, 210, 90), (x, y - 8), 5
    )

    instructions = font.render(
        "WASD/arrows: move | E: toggle EEG demo | X: close",
        True, (35, 35, 45)
    )
    screen.blit(instructions, (20, 20))

    status = font.render(
        f"EEG demo: {'ON' if eeg_mode else 'OFF'} | Command: {eeg_command}",
        True, (35, 35, 45)
    )
    screen.blit(status, (20, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
