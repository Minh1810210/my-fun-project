import pygame
import math

# Khởi tạo Pygame
pygame.init()

# Các tham số của con lắc
g = 9.81  # gia tốc trọng trường (m/s^2)
l = 180   # chiều dài của con lắc (pixel)
theta = math.pi / 4  # góc ban đầu (radian)
omega = 3  # tốc độ góc ban đầu (radian/s) - tăng tốc độ góc ban đầu
dt = 0.005  # khoảng thời gian giữa các khung hình (s) - giảm dt để chuyển động mượt mà hơn
friction = 0.00001  # hệ số ma sát - giảm ma sát để con lắc không chậm lại quá nhanh
dragging = False  # Cờ kiểm tra trạng thái kéo thả

# Kích thước cửa sổ
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Mô phỏng Con lắc đơn")

# Màu sắc
background_color = (255, 255, 255)
pendulum_color = (0, 0, 0)
hook_color = (0, 0, 255)
line_color = (200, 200, 200)

def draw_pendulum(theta):
    x = int(width / 2 + l * math.sin(theta))
    y = int(height / 2 + l * math.cos(theta))
    pygame.draw.line(screen, pendulum_color, (width // 2, height // 2), (x, y), 2)
    pygame.draw.circle(screen, pendulum_color, (x, y), 10)
    return (x, y)

def draw_hook():
    pygame.draw.circle(screen, hook_color, (width // 2, height // 2), 5)

def draw_plane():
    # Vẽ mặt phẳng nằm ngang qua điểm móc
    hook_x = width // 2
    hook_y = height // 2
    pygame.draw.line(screen, line_color, (0, hook_y), (width, hook_y), 2)

def get_angle_from_mouse(mouse_x, mouse_y):
    # Tính toán góc theta từ vị trí con trỏ chuột
    dx = mouse_x - width / 2
    dy = mouse_y - height / 2
    angle = math.atan2(dx, dy)
    
    # Giới hạn góc trong khoảng [-π/2, π/2] để con lắc chỉ ở dưới mặt phẳng
    if angle > math.pi / 2:
        angle = math.pi / 2
    elif angle < -math.pi / 2:
        angle = -math.pi / 2
    return angle

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Bắt đầu kéo thả nếu chuột trái được nhấn
            if event.button == 1:
                pendulum_x, pendulum_y = draw_pendulum(theta)
                mouse_x, mouse_y = pygame.mouse.get_pos()
                # Kiểm tra chuột có nhấn vào con lắc không
                if math.hypot(mouse_x - pendulum_x, mouse_y - pendulum_y) <= 10:
                    dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            # Kết thúc kéo thả khi thả chuột trái
            if event.button == 1:
                dragging = False

    if dragging:
        # Khi kéo thả, cập nhật góc theta theo vị trí chuột
        mouse_x, mouse_y = pygame.mouse.get_pos()
        theta = get_angle_from_mouse(mouse_x, mouse_y)
        omega = 0  # Khi kéo thả, dừng chuyển động
    else:
        # Tính toán gia tốc góc với ma sát
        alpha = - (g / l) * math.sin(theta) - friction * omega

        # Cập nhật tốc độ góc và góc
        omega += alpha * dt
        theta += omega * dt

        # Giới hạn góc dao động của con lắc trong khoảng [-π/2, π/2]
        if theta > math.pi / 2:
            theta = math.pi / 2
            omega = 0  # Dừng lại khi chạm giới hạn
        elif theta < -math.pi / 2:
            theta = -math.pi / 2
            omega = 0  # Dừng lại khi chạm giới hạn

        # Ma sát làm giảm dần tốc độ góc
        omega *= (1 - friction)

    # Vẽ
    screen.fill(background_color)
    draw_plane()
    draw_hook()
    draw_pendulum(theta)

    pygame.display.flip()
    pygame.time.delay(int(dt * 100))  # Điều chỉnh thời gian delay để khớp với tốc độ khung hình

pygame.quit()
