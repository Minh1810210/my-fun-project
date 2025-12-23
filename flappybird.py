# import pygame
# import random

# # Initialize Pygame
# pygame.init()

# # Set up display
# WIDTH, HEIGHT = 500, 600
# win = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Flappy Bird")

# # Colors
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)

# # Bird properties
# bird_width, bird_height = 50, 50
# bird_x = 50
# bird_y = HEIGHT // 2 - bird_height // 2
# bird_vel = 0
# gravity = 0.25
# jump = -7

# # Pipe properties
# pipe_width = 70
# pipe_gap = 200
# pipe_vel = 4
# pipes = []

# # Fonts
# font = pygame.font.SysFont(None, 50)

# # Score
# score = 0

# # Functions
# def draw_bird(x, y):
#     pygame.draw.rect(win, BLACK, (x, y, bird_width, bird_height))

# def draw_pipes(pipes):
#     for pipe in pipes:
#         pygame.draw.rect(win, BLACK, (pipe[0], pipe[1], pipe[2], pipe[3]))

# def move_pipes(pipes):
#     for pipe in pipes:
#         pipe[0] -= pipe_vel  # Move pipes to the left
#     return pipes

# def generate_pipes():
#     gap_y = random.randint(100, HEIGHT - 300)  # Random position for the gap
#     top_pipe = [WIDTH, 0, pipe_width, gap_y, False]  # Add False to track scoring
#     bottom_pipe = [WIDTH, gap_y + pipe_gap, pipe_width, HEIGHT - gap_y - pipe_gap, False]
#     return [top_pipe, bottom_pipe]

# def check_collision(bird, pipes):
#     bird_rect = pygame.Rect(bird_x, bird_y, bird_width, bird_height)
#     for pipe in pipes:
#         pipe_rect = pygame.Rect(pipe[0], pipe[1], pipe[2], pipe[3])
#         if bird_rect.colliderect(pipe_rect):
#             return True
#     if bird_y < 0 or bird_y + bird_height > HEIGHT:  # Check ground and ceiling collision
#         return True
#     return False

# # Main loop
# clock = pygame.time.Clock()
# running = True
# while running:
#     clock.tick(60)

#     # Event handling
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#         if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left mouse click
#             bird_vel = jump

#     # Update bird movement
#     bird_vel += gravity
#     bird_y += bird_vel

#     # Generate pipes if needed
#     if len(pipes) == 0 or pipes[-1][0] < WIDTH - 250:
#         pipes.extend(generate_pipes())

#     # Move pipes
#     pipes = move_pipes(pipes)

#     # Check collision
#     if check_collision((bird_x, bird_y, bird_width, bird_height), pipes):
#         running = False  # End game if collision detected

#     # Remove off-screen pipes
#     pipes = [pipe for pipe in pipes if pipe[0] + pipe_width > 0]

#     # Update score when bird passes pipes
#     for pipe in pipes:
#         if bird_x > pipe[0] + pipe_width and not pipe[4]:  # Check if bird passed a pipe
#             score += 1
#             pipe[4] = True  # Mark pipe as counted

#     # Draw everything
#     win.fill(WHITE)
#     draw_bird(bird_x, bird_y)
#     draw_pipes(pipes)

#     # Display score
#     score_text = font.render(f"Score: {score // 2}", True, BLACK)  # Divide by 2 since two pipes count as one point
#     win.blit(score_text, (10, 10))

#     pygame.display.update()

# pygame.quit()






# import pygame
# import random

# # Khởi tạo Pygame
# pygame.init()

# # Cấu hình màn hình
# WIDTH, HEIGHT = 500, 600
# win = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Flappy Bird")

# # Màu sắc
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)

# # Font chữ
# font_big = pygame.font.SysFont(None, 80)
# font_medium = pygame.font.SysFont(None, 50)
# font_small = pygame.font.SysFont(None, 40)

# # Cấu hình chim
# bird_width, bird_height = 50, 50
# bird_x = 50
# gravity = 0.25
# jump = -7

# # Cấu hình ống
# pipe_width = 70
# pipe_gap = 200
# pipe_vel = 4

# # Hàm vẽ nút bấm
# def draw_button(text, x, y, width, height):
#     rect = pygame.Rect(x, y, width, height)
#     pygame.draw.rect(win, BLACK, rect, border_radius=10)
#     label = font_small.render(text, True, WHITE)
#     win.blit(label, (x + width // 4, y + height // 4))
#     return rect

# # Màn hình Lobby
# def lobby_screen():
#     while True:
#         win.fill(WHITE)
        
#         # Hiển thị tiêu đề game
#         title_text = font_big.render("! Pipe !", True, BLACK)
#         win.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 150))

#         # Vẽ nút Play
#         play_button = draw_button("Play", WIDTH // 2 - 75, 250, 150, 50)
#         exit_button = draw_button("Exit", WIDTH // 2 - 75, 320, 150, 50)

#         pygame.display.update()

#         # Xử lý sự kiện
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 return False
#             if event.type == pygame.MOUSEBUTTONDOWN:
#                 if play_button.collidepoint(event.pos):
#                     return True
#                 if exit_button.collidepoint(event.pos):
#                     pygame.quit()
#                     return False

# # Màn hình Death
# def death_screen(score):
#     while True:
#         win.fill(WHITE)

#         # Hiển thị chữ "Oops!"
#         title_text = font_big.render("Oops!", True, BLACK)
#         win.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 150))

#         # Hiển thị điểm số
#         score_text = font_medium.render(f"Score: {score}", True, BLACK)
#         win.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 250))

#         # Vẽ nút Restart và Exit
#         restart_button = draw_button("Restart", WIDTH // 2 - 75, 320, 150, 50)
#         exit_button = draw_button("Exit", WIDTH // 2 - 75, 390, 150, 50)

#         pygame.display.update()

#         # Xử lý sự kiện
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 return False
#             if event.type == pygame.MOUSEBUTTONDOWN:
#                 if restart_button.collidepoint(event.pos):
#                     return True  # Chơi lại
#                 if exit_button.collidepoint(event.pos):
#                     pygame.quit()
#                     return False

# # Chơi game
# def play_game():
#     global bird_x

#     bird_y = HEIGHT // 2 - bird_height // 2
#     bird_vel = 0
#     pipes = []
#     score = 0

#     clock = pygame.time.Clock()
#     running = True

#     while running:
#         clock.tick(60)

#         # Xử lý sự kiện
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 return False
#             if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
#                 bird_vel = jump

#         # Cập nhật chim
#         bird_vel += gravity
#         bird_y += bird_vel

#         # Sinh ống
#         if len(pipes) == 0 or pipes[-1][0] < WIDTH - 250:
#             gap_y = random.randint(100, HEIGHT - 300)
#             pipes.append([WIDTH, 0, pipe_width, gap_y, False])  # Ống trên
#             pipes.append([WIDTH, gap_y + pipe_gap, pipe_width, HEIGHT - gap_y - pipe_gap, False])  # Ống dưới

#         # Di chuyển ống
#         for pipe in pipes:
#             pipe[0] -= pipe_vel

#         # Kiểm tra va chạm
#         bird_rect = pygame.Rect(bird_x, bird_y, bird_width, bird_height)
#         for pipe in pipes:
#             pipe_rect = pygame.Rect(pipe[0], pipe[1], pipe[2], pipe[3])
#             if bird_rect.colliderect(pipe_rect) or bird_y < 0 or bird_y + bird_height > HEIGHT:
#                 running = False  # Chuyển sang màn hình Death

#         # Xóa ống đã đi qua
#         pipes = [pipe for pipe in pipes if pipe[0] + pipe_width > 0]

#         # Cập nhật điểm
#         for pipe in pipes:
#             if bird_x > pipe[0] + pipe_width and not pipe[4]:
#                 score += 1
#                 pipe[4] = True

#         # Vẽ màn hình
#         win.fill(WHITE)
#         pygame.draw.rect(win, BLACK, (bird_x, bird_y, bird_width, bird_height))  # Chim
#         for pipe in pipes:
#             pygame.draw.rect(win, BLACK, (pipe[0], pipe[1], pipe[2], pipe[3]))  # Ống

#         # Hiển thị điểm số
#         score_text = font_medium.render(f"Score: {score // 2}", True, BLACK)
#         win.blit(score_text, (10, 10))

#         pygame.display.update()

#     # Khi thua, chuyển đến màn hình Death
#     return death_screen(score // 2)

# # Chạy trò chơi
# while True:
#     if not lobby_screen():  # Nếu nhấn Exit ở màn hình Lobby, thoát game
#         break
#     if not play_game():  # Nếu nhấn Exit ở màn hình Death, thoát game
#         break









import pygame
import random

# Khởi tạo Pygame
pygame.init()

# Cấu hình màn hình
WIDTH, HEIGHT = 500, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Màu sắc
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Font chữ
font_big = pygame.font.SysFont(None, 80)
font_medium = pygame.font.SysFont(None, 50)
font_small = pygame.font.SysFont(None, 40)

# Cấu hình chim
bird_x = 50
bird_size = 25  # Kích thước chim
gravity = 0.25
jump = -7

# Cấu hình ống
pipe_width = 70
pipe_gap = 200
pipe_vel = 4

# Hàm vẽ nút bấm
def draw_button(text, x, y, width, height):
    rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(win, BLACK, rect, border_radius=10)
    label = font_small.render(text, True, WHITE)
    win.blit(label, (x + width // 4, y + height // 4))
    return rect

# Hàm vẽ chim theo phong cách Twitter
def draw_bird(x, y):
    # Thân chim (hình tròn)
    pygame.draw.circle(win, BLACK, (x, y), bird_size)

    # Cánh chim (hình tam giác)
    wing_points = [(x - 10, y - 5), (x - 25, y), (x - 10, y + 5)]
    pygame.draw.polygon(win, BLACK, wing_points)

    # Mắt chim (hình tròn nhỏ màu trắng)
    pygame.draw.circle(win, WHITE, (x + 8, y - 8), 4)

# Màn hình Lobby
def lobby_screen():
    while True:
        win.fill(WHITE)
        
        # Hiển thị tiêu đề game
        title_text = font_big.render("! Pipe !", True, BLACK)
        win.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 150))

        # Vẽ nút Play
        play_button = draw_button("Play", WIDTH // 2 - 75, 250, 150, 50)
        exit_button = draw_button("Exit", WIDTH // 2 - 75, 320, 150, 50)

        pygame.display.update()

        # Xử lý sự kiện
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.collidepoint(event.pos):
                    return True
                if exit_button.collidepoint(event.pos):
                    pygame.quit()
                    return False

# Màn hình Death
def death_screen(score):
    while True:
        win.fill(WHITE)

        # Hiển thị chữ "Oops!"
        title_text = font_big.render("Oops!", True, BLACK)
        win.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 150))

        # Hiển thị điểm số
        score_text = font_medium.render(f"Score: {score}", True, BLACK)
        win.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 250))

        # Vẽ nút Restart và Exit
        restart_button = draw_button("Restart", WIDTH // 2 - 75, 320, 150, 50)
        exit_button = draw_button("Exit", WIDTH // 2 - 75, 390, 150, 50)

        pygame.display.update()

        # Xử lý sự kiện
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_button.collidepoint(event.pos):
                    return True  # Chơi lại
                if exit_button.collidepoint(event.pos):
                    pygame.quit()
                    return False

# Chơi game
def play_game():
    global bird_x

    bird_y = HEIGHT // 2
    bird_vel = 0
    pipes = []
    score = 0

    clock = pygame.time.Clock()
    running = True

    while running:
        clock.tick(60)

        # Xử lý sự kiện
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                bird_vel = jump

        # Cập nhật chim
        bird_vel += gravity
        bird_y += bird_vel

        # Sinh ống
        if len(pipes) == 0 or pipes[-1][0] < WIDTH - 250:
            gap_y = random.randint(100, HEIGHT - 300)
            pipes.append([WIDTH, 0, pipe_width, gap_y, False])  # Ống trên
            pipes.append([WIDTH, gap_y + pipe_gap, pipe_width, HEIGHT - gap_y - pipe_gap, False])  # Ống dưới

        # Di chuyển ống
        for pipe in pipes:
            pipe[0] -= pipe_vel

        # Kiểm tra va chạm
        bird_rect = pygame.Rect(bird_x - bird_size, bird_y - bird_size, bird_size * 2, bird_size * 2)
        for pipe in pipes:
            pipe_rect = pygame.Rect(pipe[0], pipe[1], pipe[2], pipe[3])
            if bird_rect.colliderect(pipe_rect) or bird_y < 0 or bird_y + bird_size > HEIGHT:
                running = False  # Chuyển sang màn hình Death

        # Xóa ống đã đi qua
        pipes = [pipe for pipe in pipes if pipe[0] + pipe_width > 0]

        # Cập nhật điểm
        for pipe in pipes:
            if bird_x > pipe[0] + pipe_width and not pipe[4]:
                score += 1
                pipe[4] = True

        # Vẽ màn hình
        win.fill(WHITE)

        # Vẽ các ống màu đen
        for pipe in pipes:
            pygame.draw.rect(win, BLACK, (pipe[0], pipe[1], pipe[2], pipe[3]))

        # Vẽ chim kiểu Twitter
        draw_bird(bird_x, bird_y)

        # Hiển thị điểm số
        score_text = font_medium.render(f"Score: {score // 2}", True, BLACK)
        win.blit(score_text, (10, 10))

        pygame.display.update()

    # Khi thua, chuyển đến màn hình Death
    return death_screen(score // 2)

# Chạy trò chơi
while True:
    if not lobby_screen():  # Nếu nhấn Exit ở màn hình Lobby, thoát game
        break
    if not play_game():  # Nếu nhấn Exit ở màn hình Death, thoát game
        break














