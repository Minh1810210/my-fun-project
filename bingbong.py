import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Set up the game window
WINDOW_WIDTH = 1300
WINDOW_HEIGHT = 700
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Bing Bong Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (192, 192, 192)
RED = (255, 0, 0)

# Fonts
font_large = pygame.font.Font(None, 64)
font_medium = pygame.font.Font(None, 32)

# Game variables
score = 0
lives = 5
game_over = True
show_lobby = True
game_paused = False
show_level_select = False
high_score = 0

# Ball properties
ball_radius = 10
ball_color = WHITE
ball_x = WINDOW_WIDTH // 2
ball_y = WINDOW_HEIGHT // 2

# Racket properties
racket_width = 100
racket_height = 20
racket_color = WHITE
racket_x = (WINDOW_WIDTH - racket_width) // 2
racket_y = WINDOW_HEIGHT - 50
racket_speed = 10  # Initial racket speed

# Boom properties
boom_radius = 15
boom_color = RED
boom_x = random.randint(0, WINDOW_WIDTH)
boom_y = random.randint(0, WINDOW_HEIGHT)
boom_speed_x = random.choice([-5, 5])  # Random initial speed for boom
boom_speed_y = random.choice([-5, 5])  # Random initial speed for boom

# Levels
levels = [
    {"ball_speed_x": 4, "ball_speed_y": 4, "racket_speed": 9, "obstacles": []},  # Decreased ball and racket speed for all levels
    {"ball_speed_x": 5, "ball_speed_y": 5, "racket_speed": 11, "obstacles": [pygame.Rect(200, 200, 100, 20)]},
    {"ball_speed_x": 6, "ball_speed_y": 6, "racket_speed": 13, "obstacles": [pygame.Rect(200, 200, 100, 20), pygame.Rect(500, 400, 150, 20)]},
    {"ball_speed_x": 7, "ball_speed_y": 7, "racket_speed": 15, "obstacles": [pygame.Rect(200, 200, 100, 20), pygame.Rect(500, 400, 150, 20), pygame.Rect(800, 150, 200, 20)]},
    {"ball_speed_x": 8, "ball_speed_y": 8, "racket_speed": 17, "obstacles": [pygame.Rect(300, 300, 150, 20), pygame.Rect(600, 450, 200, 20)]},
    {"ball_speed_x": 9, "ball_speed_y": 9, "racket_speed": 19, "obstacles": [pygame.Rect(400, 400, 100, 20), pygame.Rect(700, 500, 150, 20)]},
    {"ball_speed_x": 10, "ball_speed_y": 10, "racket_speed": 21, "obstacles": [pygame.Rect(250, 250, 100, 20), pygame.Rect(550, 350, 150, 20), pygame.Rect(850, 450, 200, 20)]},
    {"ball_speed_x": 11, "ball_speed_y": 11, "racket_speed": 23, "obstacles": [pygame.Rect(350, 350, 100, 20), pygame.Rect(650, 450, 150, 20)]},
    {"ball_speed_x": 12, "ball_speed_y": 12, "racket_speed": 25, "obstacles": [pygame.Rect(150, 150, 100, 20), pygame.Rect(450, 250, 150, 20), pygame.Rect(750, 350, 200, 20), pygame.Rect(1050, 450, 250, 20)]},
    {"ball_speed_x": 10.5, "ball_speed_y": 10.5, "racket_speed": 20.5, "obstacles": [pygame.Rect(200, 200, 100, 20), pygame.Rect(500, 300, 150, 20), pygame.Rect(800, 400, 200, 20), pygame.Rect(1100, 500, 250, 20)]},
]

current_level = 0

# Function to draw text on screen
def draw_text(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (x, y)
    window.blit(text_surface, text_rect)

# Function to reset game
def reset_game():
    global score, lives, game_over, ball_x, ball_y, ball_speed_x, ball_speed_y, racket_x, racket_speed, boom_x, boom_y, high_score
    level = levels[current_level]
    score = 0
    lives = 5
    game_over = False
    ball_x = WINDOW_WIDTH // 2
    ball_y = WINDOW_HEIGHT // 2
    ball_speed_x = level["ball_speed_x"]
    ball_speed_y = level["ball_speed_y"]
    racket_x = (WINDOW_WIDTH - racket_width) // 2
    racket_speed = level["racket_speed"]
    
    # Randomly place boom
    boom_x = random.randint(0, WINDOW_WIDTH)
    boom_y = random.randint(0, WINDOW_HEIGHT)

    # Randomly generate obstacles
    obstacles = []
    for _ in range(random.randint(1, 4)):  # Random number of obstacles (1 to 4)
        obstacle_width = random.randint(50, 150)  # Random width of obstacle
        obstacle_height = random.randint(10, 30)  # Random height of obstacle
        obstacle_x = random.randint(0, WINDOW_WIDTH - obstacle_width)  # Random x position
        obstacle_y = random.randint(50, WINDOW_HEIGHT - obstacle_height - 50)  # Random y position
        obstacles.append(pygame.Rect(obstacle_x, obstacle_y, obstacle_width, obstacle_height))
    levels[current_level]["obstacles"] = obstacles

    # Update high score if current score is higher
    if score > high_score:
        high_score = score

# Main game loop
while True:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if show_lobby:
                if WINDOW_WIDTH // 2 - 100 <= mouse_x <= WINDOW_WIDTH // 2 + 100 and WINDOW_HEIGHT // 2 - 50 <= mouse_y <= WINDOW_HEIGHT // 2 + 50:
                    show_lobby = False
                    show_level_select = True
                elif WINDOW_WIDTH // 2 - 100 <= mouse_x <= WINDOW_WIDTH // 2 + 100 and WINDOW_HEIGHT // 2 + 50 <= mouse_y <= WINDOW_HEIGHT // 2 + 100:
                    pygame.quit()  # Exiting the game when exit button is clicked in the lobby
                    sys.exit()
            elif show_level_select:
                for i in range(10):
                    level_x = WINDOW_WIDTH // 2 - 200 + (i % 5) * 100
                    level_y = 200 + (i // 5) * 100
                    if level_x <= mouse_x <= level_x + 80 and level_y <= mouse_y <= level_y + 80:
                        current_level = i
                        reset_game()
                        show_level_select = False
            elif game_over:
                if WINDOW_WIDTH // 2 - 100 <= mouse_x <= WINDOW_WIDTH // 2 + 100 and WINDOW_HEIGHT // 2 + 50 <= mouse_y <= WINDOW_HEIGHT // 2 + 100:
                    reset_game()
                    show_lobby = False
                elif WINDOW_WIDTH // 2 - 100 <= mouse_x <= WINDOW_WIDTH // 2 + 100 and WINDOW_HEIGHT // 2 + 150 <= mouse_y <= WINDOW_HEIGHT // 2 + 200:
                    reset_game()
                    show_lobby = True
            else:
                if WINDOW_WIDTH - 150 <= mouse_x <= WINDOW_WIDTH - 30 and 20 <= mouse_y <= 60:
                    game_paused = not game_paused

    # Update game
    if not show_lobby and not show_level_select and not game_over and not game_paused:
        if not game_over:
            ball_x += ball_speed_x
            ball_y += ball_speed_y
            boom_x += boom_speed_x  # Cập nhật vị trí của quả boom
            boom_y += boom_speed_y  # Cập nhật vị trí của quả boom

            # Check collision with obstacles
            ball_rect = pygame.Rect(ball_x - ball_radius, ball_y - ball_radius, ball_radius * 2, ball_radius * 2)
            for obstacle in levels[current_level]["obstacles"]:
                if obstacle.colliderect(ball_rect):
                    ball_speed_y *= -1
                    break

            # Bounce off walls for ball
            if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WINDOW_WIDTH:
                ball_speed_x *= -1
            if ball_y - ball_radius <= 0:
                ball_speed_y *= -1
            elif ball_y + ball_radius >= racket_y and ball_x >= racket_x and ball_x <= racket_x + racket_width:
                ball_speed_y *= -1
                score += 1
                ball_speed_x *= 1.05
                ball_speed_y *= 1.05
                racket_speed *= 1.03
            elif ball_y + ball_radius >= WINDOW_HEIGHT:
                lives -= 1
                if lives <= 0:
                    game_over = True
                else:
                    ball_x = WINDOW_WIDTH // 2
                    ball_y = WINDOW_HEIGHT // 2
                    ball_speed_x = levels[current_level]["ball_speed_x"]
                    ball_speed_y = levels[current_level]["ball_speed_y"]

            # Bounce off walls for boom
            if boom_x - boom_radius <= 0 or boom_x + boom_radius >= WINDOW_WIDTH:
                boom_speed_x *= -1
            if boom_y - boom_radius <= 0 or boom_y + boom_radius >= WINDOW_HEIGHT:
                boom_speed_y *= -1

            # Move racket
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                racket_x -= racket_speed
            if keys[pygame.K_RIGHT]:
                racket_x += racket_speed

            # Ensure racket stays within window boundaries
            if racket_x < 0:
                racket_x = 0
            elif racket_x + racket_width > WINDOW_WIDTH:
                racket_x = WINDOW_WIDTH - racket_width

            # Check collision with boom
            if ball_x - ball_radius <= boom_x <= ball_x + ball_radius and ball_y - ball_radius <= boom_y <= ball_y + ball_radius:
                lives -= 1
                # Reset boom position
                boom_x = random.randint(0, WINDOW_WIDTH)
                boom_y = random.randint(0, WINDOW_HEIGHT)

                # Reset ball position
                ball_x = WINDOW_WIDTH // 2
                ball_y = WINDOW_HEIGHT // 2
                ball_speed_x = levels[current_level]["ball_speed_x"]
                ball_speed_y = levels[current_level]["ball_speed_y"]

                # Reset racket speed
                racket_speed = levels[current_level]["racket_speed"]

            # Check collision between boom and racket
            if racket_x <= boom_x <= racket_x + racket_width and racket_y <= boom_y + boom_radius:
                lives -= 1
                # Reset boom position
                boom_x = random.randint(0, WINDOW_WIDTH)
                boom_y = random.randint(0, WINDOW_HEIGHT)

                # Reset racket speed
                racket_speed = levels[current_level]["racket_speed"]

    # Clear the screen
    window.fill(BLACK)

    # Draw game elements
    def draw_level_selection():
        draw_text("Select Level", font_large, WHITE, WINDOW_WIDTH // 2, 100)
        for i in range(10):
            level_x = WINDOW_WIDTH // 2 - 200 + (i % 5) * 100
            level_y = 200 + (i // 5) * 100
            pygame.draw.rect(window, GRAY, (level_x, level_y, 80, 80))
            draw_text(f"{i+1}", font_medium, BLACK, level_x + 40, level_y + 40)

    if show_lobby:
        draw_text("Bing Bong", font_large, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100)
        pygame.draw.rect(window, GRAY, (WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 - 50, 200, 100))
        draw_text("Play", font_medium, BLACK, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        pygame.draw.rect(window, GRAY, (WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 50, 200, 100))
        draw_text("Exit", font_medium, BLACK, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 100)
    elif show_level_select:
        draw_level_selection()
    elif game_over:
        draw_text("Game Over", font_large, RED, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100)
        draw_text(f"Final Score: {score}", font_medium, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        pygame.draw.rect(window, WHITE, (WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 50, 200, 50))
        draw_text("Play Again", font_medium, BLACK, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 75)
        pygame.draw.rect(window, WHITE, (WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 + 150, 200, 50))
        draw_text("Menu", font_medium, BLACK, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 175)
    else:
        pygame.draw.circle(window, ball_color, (ball_x, ball_y), ball_radius)
        pygame.draw.rect(window, racket_color, (racket_x, racket_y, racket_width, racket_height))
        pygame.draw.circle(window, boom_color, (boom_x, boom_y), boom_radius)
        for obstacle in levels[current_level]["obstacles"]:
            pygame.draw.rect(window, WHITE, obstacle)
        draw_text(f"Score: {score}", font_medium, WHITE, 100, 50)
        draw_text(f"Lives: {lives}", font_medium, WHITE, 200, 50)

        # Pause button
        pygame.draw.rect(window, WHITE, (WINDOW_WIDTH - 150, 20, 120, 40))
        draw_text("Pause", font_medium, BLACK, WINDOW_WIDTH - 75, 40)

    # Update display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(60)

