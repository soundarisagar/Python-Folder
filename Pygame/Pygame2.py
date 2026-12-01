import pygame

# Initialize pygame
pygame.init()

# Create the game window
screen = pygame.display.set_mode((640, 480))

# Set the caption
pygame.display.set_caption("My first game screen")

# Set colours
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Set background colour
screen.fill(WHITE)

# Create a blue rectangle at the center
pygame.draw.rect(screen, BLUE, (270, 190, 100, 100))

# Create text
font = pygame.font.Font(None, 36)
text = font.render("My First Game!", True, BLUE)

# Display text on the screen
screen.blit(text, (220, 100))

# Update the display
pygame.display.update()

# Keep the window open
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

# Quit pygame
pygame.quit()