
import pygame
import random

# Initialize pygame
pygame.init()

# Create the game window
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Two Sprites - Custom Event")

# Define colours
WHITE = (255, 255, 255)

# Sprite colours
colour1 = (255, 0, 0)
colour2 = (0, 0, 255)

# Create two sprites (rectangles)
sprite1 = pygame.Rect(150, 150, 80, 80)
sprite2 = pygame.Rect(350, 150, 80, 80)

# Create a custom event
CHANGE_COLOUR = pygame.USEREVENT + 1

# Main game loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Custom event to change sprite colours
        if event.type == CHANGE_COLOUR:
            colour1 = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

            colour2 = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

        # Press SPACE to trigger custom event
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                pygame.event.post(
                    pygame.event.Event(CHANGE_COLOUR)
                )

    # Fill background
    screen.fill(WHITE)

    # Draw the two sprites
    pygame.draw.rect(screen, colour1, sprite1)
    pygame.draw.rect(screen, colour2, sprite2)

    # Update display
    pygame.display.update()

# Quit pygame
pygame.quit()
