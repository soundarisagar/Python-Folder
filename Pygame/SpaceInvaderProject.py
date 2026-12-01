import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 60, 60)
BLUE = (50, 150, 255)
YELLOW = (255, 255, 0)
PURPLE = (180, 50, 255)

# Fonts
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 72)

# Player settings
player_width = 50
player_height = 35
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 70
player_speed = 6

# Bullet settings
bullets = []
bullet_speed = 8

# Enemy settings
enemy_width = 40
enemy_height = 30
enemy_speed = 2
enemy_direction = 1

# Game variables
score = 0
lives = 3
game_over = False
win = False

# Create enemies
enemies = []

for row in range(4):
    for col in range(8):
        enemy_x = 80 + col * 80
        enemy_y = 60 + row * 60

        enemies.append(
            pygame.Rect(enemy_x, enemy_y, enemy_width, enemy_height)
        )

# Background stars
stars = []

for i in range(80):
    stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT)
    ])


# Draw player spaceship
def draw_player(x, y):
    pygame.draw.polygon(
        screen,
        BLUE,
        [
            (x + player_width // 2, y),
            (x, y + player_height),
            (x + player_width, y + player_height)
        ]
    )

    # Cockpit
    pygame.draw.circle(
        screen,
        WHITE,
        (x + player_width // 2, y + 15),
        8
    )


# Draw enemy
def draw_enemy(enemy):
    pygame.draw.rect(screen, GREEN, enemy)

    # Enemy eyes
    pygame.draw.circle(screen, BLACK, (enemy.x + 10, enemy.y + 10), 4)
    pygame.draw.circle(screen, BLACK, (enemy.x + 30, enemy.y + 10), 4)

    # Enemy mouth
    pygame.draw.line(
        screen,
        BLACK,
        (enemy.x + 10, enemy.y + 22),
        (enemy.x + 30, enemy.y + 22),
        3
    )


# Draw text
def draw_text(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))


# Reset game
def reset_game():
    global player_x, bullets, enemies, score, lives
    global enemy_speed, enemy_direction, game_over, win

    player_x = WIDTH // 2 - player_width // 2
    bullets = []

    enemies = []

    for row in range(4):
        for col in range(8):
            enemy_x = 80 + col * 80
            enemy_y = 60 + row * 60

            enemies.append(
                pygame.Rect(enemy_x, enemy_y, enemy_width, enemy_height)
            )

    score = 0
    lives = 3
    enemy_speed = 2
    enemy_direction = 1
    game_over = False
    win = False


# Main game loop
running = True

while running:

    clock.tick(60)

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Shoot bullet
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                bullet = pygame.Rect(
                    player_x + player_width // 2 - 5,
                    player_y,
                    10,
                    20
                )

                bullets.append(bullet)

            # Restart game
            if event.key == pygame.K_r and game_over:
                reset_game()

    # Game logic
    if not game_over:

        # Player movement
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= player_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += player_speed

        # Keep player inside screen
        player_x = max(0, min(WIDTH - player_width, player_x))

        # Move bullets
        for bullet in bullets[:]:
            bullet.y -= bullet_speed

            if bullet.y < 0:
                bullets.remove(bullet)

        # Move enemies
        move_down = False

        for enemy in enemies:
            enemy.x += enemy_speed * enemy_direction

            # Check screen edges
            if enemy.right >= WIDTH or enemy.left <= 0:
                move_down = True

        # Reverse direction and move down
        if move_down:
            enemy_direction *= -1

            for enemy in enemies:
                enemy.y += 20

        # Bullet collision with enemies
        for bullet in bullets[:]:
            for enemy in enemies[:]:

                if bullet.colliderect(enemy):

                    if bullet in bullets:
                        bullets.remove(bullet)

                    if enemy in enemies:
                        enemies.remove(enemy)

                    score += 10
                    break

        # Enemy reaches player
        for enemy in enemies:

            if enemy.bottom >= player_y:
                game_over = True

        # Win condition
        if len(enemies) == 0:
            win = True
            game_over = True

        # Increase difficulty
        if score > 0 and score % 100 == 0:
            enemy_speed = min(6, 2 + score // 100)

    # Drawing
    screen.fill(BLACK)

    # Draw stars
    for star in stars:
        pygame.draw.circle(
            screen,
            WHITE,
            (star[0], star[1]),
            1
        )

    # Draw player
    if not game_over:
        draw_player(player_x, player_y)

    # Draw bullets
    for bullet in bullets:
        pygame.draw.rect(screen, YELLOW, bullet)

    # Draw enemies
    for enemy in enemies:
        draw_enemy(enemy)

    # Draw score
    draw_text(f"Score: {score}", font, WHITE, 20, 20)

    # Draw lives
    draw_text(f"Lives: {lives}", font, RED, WIDTH - 130, 20)

    # Game over screen
    if game_over:

        if win:
            message = "YOU WIN!"
            message_color = GREEN
        else:
            message = "GAME OVER"
            message_color = RED

        message_surface = big_font.render(message, True, message_color)

        screen.blit(
            message_surface,
            (
                WIDTH // 2 - message_surface.get_width() // 2,
                HEIGHT // 2 - 70
            )
        )

        score_surface = font.render(
            f"Final Score: {score}",
            True,
            WHITE
        )

        screen.blit(
            score_surface,
            (
                WIDTH // 2 - score_surface.get_width() // 2,
                HEIGHT // 2
            )
        )

        restart_surface = font.render(
            "Press R to Restart",
            True,
            YELLOW
        )

        screen.blit(
            restart_surface,
            (
                WIDTH // 2 - restart_surface.get_width() // 2,
                HEIGHT // 2 + 60
            )
        )

    pygame.display.update()

pygame.quit()
sys.exit()