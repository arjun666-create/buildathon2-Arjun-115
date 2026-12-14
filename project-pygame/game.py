"""
Star Dodger - Buildathon 2 Project (Pygame)

Run (terminal inside the project-pygame folder):
    python game.py

Game states: "start" -> SPACE -> "playing" -> (0 lives) -> "game_over" -> SPACE -> "playing"
"""

import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Dodger")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B)
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
ENEMY_COLOR = (255, 80, 80)

PLAYER_SPEED = 7
ENEMY_SPEED = 5
STAR_SPEED = 4


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, lives, enemies, stars, spawn_timer
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0
    lives = 3
    enemies = []
    stars = []
    spawn_timer = 0


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    # ===== 2. UPDATE =====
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
        player.clamp_ip(screen.get_rect())  # stay inside the window

        # Spawn enemies and stars periodically
        spawn_timer += 1
        if spawn_timer % 30 == 0:  # Every 0.5 seconds at 60 FPS
            enemy_x = random.randint(0, WIDTH - 40)
            enemies.append(pygame.Rect(enemy_x, -40, 40, 40))

        if spawn_timer % 75 == 0:  # Every 1.25 seconds
            star_x = random.randint(0, WIDTH - 25)
            stars.append(pygame.Rect(star_x, -25, 25, 25))

        # Move enemies and check collisions
        for enemy in enemies[:]:
            enemy.y += ENEMY_SPEED
            if enemy.top > HEIGHT:
                enemies.remove(enemy)
            elif player.colliderect(enemy):
                enemies.remove(enemy)
                lives -= 1

        # Move stars and check collisions
        for star in stars[:]:
            star.y += STAR_SPEED
            if star.top > HEIGHT:
                stars.remove(star)
            elif player.colliderect(star):
                stars.remove(star)
                score += 10

        # Game-over rule
        if lives <= 0:
            state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("STAR DODGER", big_font, GOLD, 210)
        draw_text("Arrow keys to move", font, WHITE, 290)
        draw_text("Collect gold stars (+10) & dodge red meteors!", font, WHITE, 335)
        draw_text("Press SPACE to start", font, PLAYER_COLOR, 410)

    elif state == "playing":
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)

        for enemy in enemies:
            pygame.draw.rect(screen, ENEMY_COLOR, enemy, border_radius=6)

        for star in stars:
            pygame.draw.rect(screen, GOLD, star, border_radius=12)

        screen.blit(font.render(f"Score: {score}", True, WHITE), (15, 15))
        screen.blit(font.render(f"Lives: {lives}", True, ENEMY_COLOR), (15, 50))

    else:  # game_over
        draw_text("GAME OVER", big_font, ENEMY_COLOR, 230)
        draw_text(f"Final Score: {score}", font, WHITE, 310)
        draw_text("Press SPACE to play again", font, GOLD, 370)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
