

import pygame
import random

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Set up the game screen
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Collision Game")

# Define colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Load background image
background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Load sounds
pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)  # Loop music continuously

collect_sound = pygame.mixer.Sound("collect.wav")
collect_sound.set_volume(0.7)

# Create player sprite
player = pygame.Rect(375, 275, 50, 50)

# Create seven enemy sprites at random positions
enemies = []

for i in range(7):
    x = random.randint(0, WIDTH - 40)
    y = random.randint(0, HEIGHT - 40)
    enemy = pygame.Rect(x, y, 40, 40)
    enemies.append(enemy)

# Initialize score
score = 0

# Set up font and clock
font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()

# Game loop
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move player using arrow keys
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    # Keep player inside the screen
    player.clamp_ip(screen.get_rect())

    # Check collision with enemies
    for enemy in enemies[:]:
        if player.colliderect(enemy):
            score += 1
            enemies.remove(enemy)
            collect_sound.play()

    # Draw background image
    screen.blit(background, (0, 0))

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    # Display score
    score_text = font.render("Score: " + str(score), True, BLACK)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.update()

    clock.tick(60)

# Stop music and quit
pygame.mixer.music.stop()
pygame.quit()

