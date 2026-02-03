import pygame
import random
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Burn Out Fire Dodge Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Colors
BLACK = (10, 10, 30)
WHITE = (255, 255, 255)
RED = (255, 80, 0)
YELLOW = (255, 200, 0)
BLUE = (0, 200, 255)

# Player (spaceship)
player_x = 380.0
player_y = 500
player_speed = 7

# Fireballs settings
fireballs = []
BALL_RADIUS = 20
BALL_COUNT = 5
base_speed = 4

# Create fireballs
for _ in range(BALL_COUNT):
    fireballs.append({
        "x": random.randint(20, WIDTH - 20),
        "y": random.randint(-600, -40),
        "speed": base_speed
    })

score = 0
game_over = False

# Game Loop
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not game_over:
        # Smooth movement
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - 40:
            player_x += player_speed

        # Increase difficulty
        speed_bonus = score * 0.1

        # Fireballs movement
        for ball in fireballs:
            ball["y"] += ball["speed"] + speed_bonus

            if ball["y"] > HEIGHT:
                ball["y"] = random.randint(-200, -40)
                ball["x"] = random.randint(20, WIDTH - 20)
                score += 1

            # Collision
            player_rect = pygame.Rect(player_x, player_y, 40, 40)
            ball_rect = pygame.Rect(
                ball["x"] - BALL_RADIUS,
                ball["y"] - BALL_RADIUS,
                BALL_RADIUS * 2,
                BALL_RADIUS * 2
            )

            if player_rect.colliderect(ball_rect):
                game_over = True

    # Background
    screen.fill(BLACK)

    # Draw fireballs (burning effect)
    for ball in fireballs:
        pygame.draw.circle(screen, RED, (int(ball["x"]), int(ball["y"])), BALL_RADIUS)
        pygame.draw.circle(
            screen,
            YELLOW,
            (int(ball["x"] - 6), int(ball["y"] - 6)),
            8
        )

    # Draw player (spaceship)
    pygame.draw.polygon(
        screen,
        BLUE,
        [
            (player_x + 20, player_y),
            (player_x, player_y + 40),
            (player_x + 40, player_y + 40)
        ]
    )

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Game Over
    if game_over:
        over_text = font.render("GAME OVER", True, RED)
        restart_text = font.render("Press R to Restart", True, WHITE)
        screen.blit(over_text, (320, 260))
        screen.blit(restart_text, (280, 300))

        if keys[pygame.K_r]:
            score = 0
            game_over = False
            for ball in fireballs:
                ball["y"] = random.randint(-600, -40)

    pygame.display.update()

pygame.quit()
sys.exit()
