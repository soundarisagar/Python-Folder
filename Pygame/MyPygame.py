import pygame

# Initialize pygame
pygame.init()

# Create the game screen
screen = pygame.display.set_mode((800, 600))

# Set the title of the game
pygame.display.set_caption("My First Game")

# Set background colour
WHITE = (255, 255, 255)

# Game loop
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the screen with white colour
    screen.fill(WHITE)

    # Update the display
    pygame.display.update()

# Quit pygame
pygame.quit()