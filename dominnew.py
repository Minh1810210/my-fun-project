import pygame
import random
import sys
from pygame.locals import *

# Khởi tạo pygame
pygame.init()

# Màu sắc
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
RED = (255, 0, 0)
GREEN = (0, 128, 0)
DARK_GREEN = (0, 100, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
LIGHT_BLUE = (173, 216, 230)
DARK_RED = (139, 0, 0)

# Font chữ
try:
    FONT_SMALL = pygame.font.SysFont('segoeuiemoji', 20)
    FONT_MEDIUM = pygame.font.SysFont('segoeuiemoji', 30)
    FONT_LARGE = pygame.font.SysFont('segoeuiemoji', 40)
    EMOJI_SUPPORTED = True
except:
    FONT_SMALL = pygame.font.SysFont('Arial', 20)
    FONT_MEDIUM = pygame.font.SysFont('Arial', 30)
    FONT_LARGE = pygame.font.SysFont('Arial', 40)
    EMOJI_SUPPORTED = False

class Minesweeper:
    def __init__(self):
        self.rows = 0
        self.cols = 0
        self.bomb_count = 0
        self.remaining_flags = 0
        self.cell_size = 30
        self.margin_top = 60
        self.screen_width = 0
        self.screen_height = 0
        self.screen = None
        self.bombfield = []
        self.revealed = []
        self.flagged = []
        self.game_over = False
        self.game_won = False
        self.difficulty = ""
        self.first_click = True
        
    def start_game(self, rows, cols, bomb_count, difficulty):
        self.rows = rows
        self.cols = cols
        self.bomb_count = bomb_count
        self.remaining_flags = bomb_count
        self.difficulty = difficulty
        self.game_over = False
        self.game_won = False
        self.first_click = True
        
        # Tính toán kích thước màn hình
        self.cell_size = 30 if difficulty != "extreme" else 25
        self.screen_width = self.cols * self.cell_size
        self.screen_height = self.rows * self.cell_size + self.margin_top
        
        # Khởi tạo màn hình
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Minesweeper")
        
        # Tạo bảng rỗng (sẽ được tạo sau click đầu tiên)
        self.bombfield = [[0 for _ in range(cols)] for _ in range(rows)]
        self.revealed = [[False for _ in range(cols)] for _ in range(rows)]
        self.flagged = [[False for _ in range(cols)] for _ in range(rows)]
        
        self.run_game()
    
    def generate_bombfield(self, safe_row, safe_col):
        """Tạo bảng bom đảm bảo ô click đầu tiên an toàn"""
        # Tạo bảng tạm thời
        bombfield = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        
        # Tính toán vùng an toàn (3x3 quanh click đầu tiên)
        safe_zone = []
        for i in range(-1, 2):
            for j in range(-1, 2):
                r, c = safe_row + i, safe_col + j
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    safe_zone.append((r, c))
        
        # Chuẩn bị vị trí bom (loại trừ vùng an toàn)
        possible_positions = [
            (r, c) for r in range(self.rows) 
            for c in range(self.cols) 
            if (r, c) not in safe_zone
        ]
        
        # Đặt bom ngẫu nhiên
        bomb_positions = random.sample(possible_positions, min(self.bomb_count, len(possible_positions)))
        for r, c in bomb_positions:
            bombfield[r][c] = 9
        
        # Tính toán số bom xung quanh
        for i in range(self.rows):
            for j in range(self.cols):
                if bombfield[i][j] == 9:
                    continue
                count = 0
                for di in range(-1, 2):
                    for dj in range(-1, 2):
                        if (0 <= i + di < self.rows and 
                            0 <= j + dj < self.cols and 
                            bombfield[i + di][j + dj] == 9):
                            count += 1
                bombfield[i][j] = count
        
        return bombfield
    
    def run_game(self):
        """Vòng lặp chính của game"""
        clock = pygame.time.Clock()
        
        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == MOUSEBUTTONDOWN and not self.game_over and not self.game_won:
                    mouse_x, mouse_y = event.pos
                    
                    if mouse_y >= self.margin_top:
                        col = mouse_x // self.cell_size
                        row = (mouse_y - self.margin_top) // self.cell_size
                        
                        if 0 <= row < self.rows and 0 <= col < self.cols:
                            if event.button == 1:  # Click trái
                                self.handle_left_click(row, col)
                            elif event.button == 3:  # Click phải
                                self.handle_right_click(row, col)
                elif event.type == MOUSEBUTTONDOWN and (self.game_over or self.game_won):
                    self.show_lobby()
            
            self.draw()
            pygame.display.update()
            clock.tick(30)
    
    def handle_left_click(self, row, col):
        """Xử lý click trái với ô đầu tiên an toàn"""
        if self.revealed[row][col] or self.flagged[row][col]:
            return
            
        if self.first_click:
            # Tạo bảng bom sau click đầu tiên
            self.bombfield = self.generate_bombfield(row, col)
            self.first_click = False
            
            # Chỉ mở ô được click, không mở cả vùng 3x3
            self.reveal_square(row, col)
            return
            
        if self.bombfield[row][col] == 9:  # Click vào bom
            self.revealed[row][col] = True
            self.game_over = True
            self.reveal_all_bombs()
        else:
            self.reveal_square(row, col)
            self.check_game_status()
    
    def handle_right_click(self, row, col):
        """Xử lý click phải (cắm/gỡ cờ)"""
        if not self.revealed[row][col]:
            if self.flagged[row][col]:
                self.flagged[row][col] = False
                self.remaining_flags += 1
            elif self.remaining_flags > 0:
                self.flagged[row][col] = True
                self.remaining_flags -= 1
    
    def reveal_square(self, row, col):
        """Mở ô và các ô xung quanh đệ quy"""
        if (row < 0 or row >= self.rows or 
            col < 0 or col >= self.cols or 
            self.revealed[row][col] or 
            self.flagged[row][col]):
            return
            
        self.revealed[row][col] = True
        
        if self.bombfield[row][col] == 0:
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if i != 0 or j != 0:  # Không kiểm tra chính ô đó
                        self.reveal_square(row + i, col + j)
    
    def reveal_all_bombs(self):
        """Mở tất cả bom khi thua"""
        for row in range(self.rows):
            for col in range(self.cols):
                if self.bombfield[row][col] == 9:
                    self.revealed[row][col] = True
    
    def check_game_status(self):
        """Kiểm tra điều kiện thắng (tất cả ô không bom đã mở)"""
        for row in range(self.rows):
            for col in range(self.cols):
                if self.bombfield[row][col] != 9 and not self.revealed[row][col]:
                    return
        self.game_won = True
        # Tự động cắm cờ các bom còn lại khi thắng
        for row in range(self.rows):
            for col in range(self.cols):
                if self.bombfield[row][col] == 9 and not self.flagged[row][col]:
                    self.flagged[row][col] = True
                    self.remaining_flags -= 1
    
    def draw(self):
        """Vẽ bảng game"""
        self.screen.fill(WHITE)
        
        # Vẽ header
        pygame.draw.rect(self.screen, LIGHT_BLUE, (0, 0, self.screen_width, self.margin_top))
        
        # Vẽ tiêu đề và số cờ
        title = FONT_MEDIUM.render("Minesweeper", True, DARK_RED)
        self.screen.blit(title, (self.screen_width//2 - title.get_width()//2, 10))
        
        flags = FONT_SMALL.render(f"Flags: {self.remaining_flags}", True, BLACK)
        self.screen.blit(flags, (self.screen_width//2 - flags.get_width()//2, 40))
        
        # Vẽ các ô
        for row in range(self.rows):
            for col in range(self.cols):
                rect = pygame.Rect(
                    col * self.cell_size,
                    row * self.cell_size + self.margin_top,
                    self.cell_size,
                    self.cell_size
                )
                
                # Màu nền ô
                bg_color = WHITE if self.revealed[row][col] else (
                    GREEN if (row + col) % 2 == 0 else DARK_GREEN
                )
                pygame.draw.rect(self.screen, bg_color, rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)
                
                # Nội dung ô
                if self.revealed[row][col]:
                    if self.bombfield[row][col] == 9:  # Bom
                        text = "💣" if EMOJI_SUPPORTED else "B"
                        color = RED if self.game_over else BLACK
                        cell_text = FONT_SMALL.render(text, True, color)
                        self.screen.blit(cell_text, (
                            rect.centerx - cell_text.get_width()//2,
                            rect.centery - cell_text.get_height()//2
                        ))
                    elif self.bombfield[row][col] > 0:  # Số
                        colors = [BLUE, GREEN, RED, DARK_RED, BLACK, BLACK, BLACK, BLACK]
                        cell_text = FONT_SMALL.render(str(self.bombfield[row][col]), True, colors[self.bombfield[row][col]-1])
                        self.screen.blit(cell_text, (
                            rect.centerx - cell_text.get_width()//2,
                            rect.centery - cell_text.get_height()//2
                        ))
                elif self.flagged[row][col]:  # Cờ
                    text = "🚩" if EMOJI_SUPPORTED else "F"
                    cell_text = FONT_SMALL.render(text, True, RED)
                    self.screen.blit(cell_text, (
                        rect.centerx - cell_text.get_width()//2,
                        rect.centery - cell_text.get_height()//2
                    ))
        
        # Thông báo game over/win
        if self.game_over or self.game_won:
            self.draw_message("You Win!" if self.game_won else "Game Over!", 
                            BLUE if self.game_won else RED)
    
    def draw_message(self, message, color):
        """Vẽ thông báo kết thúc game"""
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        msg = FONT_MEDIUM.render(message, True, color)
        restart = FONT_SMALL.render("Click to return to lobby", True, WHITE)
        
        box_width = max(msg.get_width(), restart.get_width()) + 40
        box_height = 100
        box_x = (self.screen_width - box_width) // 2
        box_y = (self.screen_height - box_height) // 2
        
        pygame.draw.rect(self.screen, DARK_GRAY, (box_x, box_y, box_width, box_height))
        pygame.draw.rect(self.screen, BLACK, (box_x, box_y, box_width, box_height), 2)
        
        self.screen.blit(msg, (
            self.screen_width//2 - msg.get_width()//2,
            box_y + 30
        ))
        self.screen.blit(restart, (
            self.screen_width//2 - restart.get_width()//2,
            box_y + 60
        ))

    def show_lobby(self):
        """Hiển thị màn hình lobby"""
        lobby = Lobby(self)
        lobby.run()

class Lobby:
    def __init__(self, game):
        self.game = game
        self.screen = pygame.display.set_mode((400, 500))
        pygame.display.set_caption("Minesweeper - Lobby")
        
        self.buttons = [
            {"text": "Easy", "color": GREEN, "action": lambda: self.game.start_game(8, 8, 10, "easy")},
            {"text": "Normal", "color": (128, 0, 128), "action": lambda: self.game.start_game(12, 12, 30, "normal")},
            {"text": "Hard", "color": RED, "action": lambda: self.game.start_game(15, 15, 50, "hard")},
            {"text": "Extreme", "color": (165, 42, 42), "action": lambda: self.game.start_game(20, 20, 100, "extreme")},
            {"text": "Exit Game", "color": BLACK, "action": lambda: [pygame.quit(), sys.exit()]}
        ]
    
    def run(self):
        """Vòng lặp chính của lobby"""
        clock = pygame.time.Clock()
        
        while True:
            mouse_pos = pygame.mouse.get_pos()
            mouse_clicked = False
            
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == MOUSEBUTTONDOWN and event.button == 1:
                    mouse_clicked = True
            
            self.draw(mouse_pos, mouse_clicked)
            pygame.display.update()
            clock.tick(30)
    
    def draw(self, mouse_pos, mouse_clicked):
        """Vẽ màn hình lobby"""
        self.screen.fill(LIGHT_BLUE)
        
        # Tiêu đề
        title = FONT_LARGE.render("Minesweeper", True, DARK_RED)
        self.screen.blit(title, (200 - title.get_width()//2, 60))
        
        subtitle = FONT_SMALL.render("Select Difficulty", True, BLACK)
        self.screen.blit(subtitle, (200 - subtitle.get_width()//2, 110))
        
        # Các nút
        button_y = 160
        for button in self.buttons:
            rect = pygame.Rect(100, button_y, 200, 50)
            
            # Màu nút (hiệu ứng hover)
            color = GRAY if rect.collidepoint(mouse_pos) else WHITE
            
            # Vẽ nút
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, BLACK, rect, 2)
            
            # Chữ trên nút
            text = FONT_MEDIUM.render(button["text"], True, button["color"])
            self.screen.blit(text, (
                200 - text.get_width()//2,
                button_y + 25 - text.get_height()//2
            ))
            
            # Xử lý click
            if mouse_clicked and rect.collidepoint(mouse_pos):
                button["action"]()
            
            button_y += 70

if __name__ == "__main__":
    game = Minesweeper()
    lobby = Lobby(game)
    lobby.run()