
"""
Project Name: Coin Collector Game
Buildathon 2 - Pygame Project

Controls:
Arrow Keys = Move player
SPACE = Start / Restart
"""

import random
import pygame

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Collector Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours
BG = (20, 25, 45)
WHITE = (255, 255, 255)
PLAYER_COLOR = (50, 200, 255)
GOLD = (255, 210, 0)
RED = (255, 70, 70)
GREEN = (50, 220, 120)

PLAYER_SPEED = 7

# ---------- Game Variables ----------

def reset_game():
    global player, score, coins, enemies, lives

    player = pygame.Rect(
        WIDTH // 2 - 25,
        HEIGHT - 80,
        50,
        50
    )

    score = 0
    lives = 3

    coins = []
    enemies = []

    # Create coins
    for i in range(5):
        x = random.randint(0, WIDTH - 25)
        y = random.randint(-500, -30)

        coins.append(
            pygame.Rect(x, y, 25, 25)
        )

    # Create enemies
    for i in range(3):
        x = random.randint(0, WIDTH - 35)
        y = random.randint(-600, -50)

        enemies.append(
            pygame.Rect(x, y, 35, 35)
        )


def draw_text(text, the_font, color, center_y):
    surface = the_font.render(text, True, color)
    screen.blit(
        surface,
        surface.get_rect(center=(WIDTH // 2, center_y))
    )


reset_game()

state = "start"
running = True

# ---------- Game Loop ----------

while running:

    # ===== EVENTS =====
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                if state in ("start", "game_over"):
                    reset_game()
                    state = "playing"

    # ===== UPDATE =====

    if state == "playing":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED

        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED

        player.clamp_ip(screen.get_rect())

        # Move coins
        for coin in coins:

            coin.y += 4

            if coin.y > HEIGHT:
                coin.x = random.randint(0, WIDTH - 25)
                coin.y = random.randint(-150, -30)

            # Collect coin
            if player.colliderect(coin):
                score += 10

                coin.x = random.randint(0, WIDTH - 25)
                coin.y = random.randint(-200, -30)

        # Move enemies
        for enemy in enemies:

            enemy.y += 5

            if enemy.y > HEIGHT:
                enemy.x = random.randint(0, WIDTH - 35)
                enemy.y = random.randint(-200, -30)

            # Enemy collision
            if player.colliderect(enemy):
                lives -= 1

                enemy.x = random.randint(0, WIDTH - 35)
                enemy.y = random.randint(-300, -50)

        # Game over condition
        if lives <= 0:
            state = "game_over"

    # ===== DRAW =====

    screen.fill(BG)

    if state == "start":

        draw_text(
            "COIN COLLECTOR",
            big_font,
            GOLD,
            220
        )

        draw_text(
            "Collect coins and avoid enemies!",
            font,
            WHITE,
            300
        )

        draw_text(
            "Use Arrow Keys to Move",
            font,
            GREEN,
            350
        )

        draw_text(
            "Press SPACE to Start",
            font,
            WHITE,
            410
        )

    elif state == "playing":

        # Draw player
        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            player,
            border_radius=10
        )

        # Draw coins
        for coin in coins:
            pygame.draw.ellipse(
                screen,
                GOLD,
                coin
            )

        # Draw enemies
        for enemy in enemies:
            pygame.draw.rect(
                screen,
                RED,
                enemy,
                border_radius=8
            )

        # Display score
        score_text = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(score_text, (10, 10))

        # Display lives
        lives_text = font.render(
            f"Lives: {lives}",
            True,
            WHITE
        )

        screen.blit(lives_text, (650, 10))

    elif state == "game_over":

        draw_text(
            "GAME OVER",
            big_font,
            RED,
            220
        )

        draw_text(
            f"Final Score: {score}",
            font,
            WHITE,
            300
        )

        draw_text(
            "Press SPACE to Restart",
            font,
            GOLD,
            370
        )

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
