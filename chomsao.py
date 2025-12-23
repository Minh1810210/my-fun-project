import pygame
import numpy as np
import pandas as pd
import math

# --- 1. CẤU HÌNH GIAO DIỆN ---
DEFAULT_WIDTH, DEFAULT_HEIGHT = 1280, 720
FPS = 60

COLOR_BG = (10, 12, 15)           
COLOR_GRID = (35, 40, 50)         
COLOR_STAR = (230, 230, 230)      
COLOR_LINE = (0, 255, 200)        
COLOR_AXIS_N = (0, 100, 255)      # Bắc (Xanh Dương)
COLOR_AXIS_S = (200, 50, 50)      # Nam (Đỏ)
COLOR_AXIS_EW = (50, 200, 50)     # Đông Tây (Lá Cây)
COLOR_TEXT = (150, 160, 170)      
COLOR_HIGHLIGHT = (255, 255, 0)   

# --- TỪ ĐIỂN TÊN TIẾNG VIỆT ---
VN_NAMES = {
    'Scorpius': 'BỌ CẠP (THIÊN YẾT)',
    'Orion': 'LẠP HỘ (THỢ SĂN)',
    'Ursa Major': 'GẤU LỚN (ĐẠI HÙNG)',
    'Ursa Minor': 'GẤU NHỎ (TIỂU HÙNG)',
    'Gemini': 'SONG TỬ',
    'Cassiopeia': 'THIÊN HẬU'
}

# --- 2. DỮ LIỆU SAO (RA, Dec, Size, Bayer Symbol) ---
RAW_DATA = {
    'Scorpius': {
        'stars': {
            'Antares': (16.49, -26.43, 6, 'α'),  
            'Graffias': (16.08, -19.80, 3, 'β'), 
            'Dschubba': (16.00, -22.62, 3, 'δ'), 
            'Pi': (15.97, -26.11, 3, 'π'),       
            'Tau': (16.59, -28.21, 3, 'τ'),
            'Epsilon': (16.83, -34.29, 3, 'ε'),
            'Mu': (16.86, -38.04, 3, 'μ'),
            'Zeta': (16.90, -42.36, 3, 'ζ'),
            'Eta': (17.20, -43.23, 3, 'η'),
            'Sargas': (17.62, -42.99, 4, 'θ'),   
            'Iota': (17.79, -40.12, 3, 'ι'),
            'Kappa': (17.70, -39.03, 3, 'κ'),
            'Shaula': (17.56, -37.10, 5, 'λ'),   
        },
        'lines': [
            ('Antares', 'Graffias'), ('Antares', 'Dschubba'), ('Antares', 'Pi'),
            ('Antares', 'Tau'), ('Tau', 'Epsilon'), ('Epsilon', 'Mu'),
            ('Mu', 'Zeta'), ('Zeta', 'Eta'), ('Eta', 'Sargas'),
            ('Sargas', 'Iota'), ('Iota', 'Kappa'), ('Kappa', 'Shaula')
        ]
    },

    'Orion': {
        'stars': {
            'Rigel': (5.242, -8.201, 6, 'β'),       
            'Betelgeuse': (5.919, 7.407, 6, 'α'),   
            'Bellatrix': (5.418, 6.349, 4, 'γ'),    
            'Saiph': (5.795, -9.669, 4, 'κ'),       
            'Alnilam': (5.603, -1.201, 4, 'ε'),     
            'Alnitak': (5.679, -1.942, 3, 'ζ'),     
            'Mintaka': (5.533, -0.299, 3, 'δ'),     
            'Meissa': (5.583, 9.934, 3, 'λ'),       
        },
        'lines': [
            ('Betelgeuse', 'Alnitak'), ('Bellatrix', 'Mintaka'), 
            ('Mintaka', 'Alnilam'), ('Alnilam', 'Alnitak'),
            ('Rigel', 'Mintaka'), ('Saiph', 'Alnitak'),
            ('Rigel', 'Saiph'),
            ('Meissa', 'Betelgeuse'), ('Meissa', 'Bellatrix'),
        ]
    },

    'Ursa Major': {
        'stars': {
            'Dubhe': (11.06, 61.75, 5, 'α'),    
            'Merak': (11.03, 56.38, 4, 'β'),    
            'Phecda': (11.90, 53.69, 4, 'γ'),   
            'Megrez': (12.25, 57.03, 3, 'δ'),   
            'Alioth': (12.90, 55.95, 5, 'ε'),   
            'Mizar': (13.40, 54.92, 4, 'ζ'),    
            'Alkaid': (13.79, 49.31, 5, 'η'),   
        },
        'lines': [
            ('Dubhe', 'Merak'), ('Merak', 'Phecda'), 
            ('Phecda', 'Megrez'), ('Megrez', 'Dubhe'),
            ('Megrez', 'Alioth'), ('Alioth', 'Mizar'), ('Mizar', 'Alkaid')
        ]
    },

    'Gemini': {
        'stars': {
            'Castor': (7.57, 31.88, 4, 'α'),    
            'Pollux': (7.75, 28.02, 5, 'β'),    
            'Alhena': (6.62, 16.39, 4, 'γ'),    
            'Wasat': (7.34, 21.98, 3, 'δ'),     
            'Mebsuta': (6.73, 25.13, 3, 'ε'),   
            'Tejat': (6.24, 22.50, 3, 'μ'),     
            'Propus': (6.25, 22.5, 3, 'η'),     
            'Kappa': (7.73, 24.39, 3, 'κ')
        },
        'lines': [
            ('Castor', 'Pollux'),
            ('Castor', 'Mebsuta'), ('Mebsuta', 'Tejat'), ('Mebsuta', 'Propus'),
            ('Pollux', 'Kappa'), ('Kappa', 'Wasat'), ('Wasat', 'Alhena')
        ]
    },
    
    'Ursa Minor': {
        'stars': {
            'Polaris': (2.53, 89.26, 5, 'α'),    
            'Kochab': (14.84, 74.15, 4, 'β'),    
            'Pherkad': (15.34, 71.83, 3, 'γ'),   
            'Yildun': (17.53, 86.58, 2, 'δ'),    
            'Epsilon': (16.76, 82.03, 2, 'ε'),
            'Zeta': (15.73, 77.79, 2, 'ζ'),
            'Eta': (16.29, 75.75, 2, 'η')
        },
        'lines': [
            ('Polaris', 'Yildun'), ('Yildun', 'Epsilon'), ('Epsilon', 'Zeta'),
            ('Zeta', 'Eta'), ('Eta', 'Pherkad'), ('Pherkad', 'Kochab'), ('Kochab', 'Zeta')
        ]
    },

    'Cassiopeia': {
        'stars': {
            'Schedar': (0.67, 56.53, 4, 'α'), 
            'Caph': (0.15, 59.15, 4, 'β'),    
            'Gamma': (0.94, 60.71, 4, 'γ'),   
            'Ruchbah': (1.43, 60.23, 3, 'δ'), 
            'Segin': (1.90, 63.67, 3, 'ε')    
        },
        'lines': [
            ('Caph', 'Schedar'), ('Schedar', 'Gamma'), ('Gamma', 'Ruchbah'), ('Ruchbah', 'Segin')
        ]
    }
}

class StarSystem:
    def __init__(self):
        self.stars_df = pd.DataFrame(columns=['name', 'constellation', 'ra', 'dec', 'x', 'y', 'z', 'size', 'bayer'])
        self.connections = [] 
        self.constellation_centers = {}
        self._load_data()

    def _load_data(self):
        star_list = []
        idx_counter = 0
        star_indices = {}

        for const_name, data in RAW_DATA.items():
            c_stars = []
            for name, coords in data['stars'].items():
                ra, dec, size_val, bayer_char = coords
                
                alpha = (ra / 24.0) * 2 * np.pi 
                delta = np.radians(dec)         

                x = np.cos(delta) * np.cos(alpha)
                y = np.cos(delta) * np.sin(alpha)
                z = np.sin(delta)

                star_list.append({
                    'name': name, 'constellation': const_name,
                    'x': x, 'y': y, 'z': z, 
                    'size': size_val, 
                    'bayer': bayer_char, 
                    'global_idx': idx_counter
                })
                star_indices[name] = idx_counter
                c_stars.append(np.array([x, y, z]))
                idx_counter += 1
            
            if c_stars:
                self.constellation_centers[const_name] = np.mean(c_stars, axis=0)

            for start, end in data['lines']:
                if start in star_indices and end in star_indices:
                    self.connections.append((star_indices[start], star_indices[end], const_name))

        self.stars_df = pd.DataFrame(star_list)
        
        # Sao nền 
        for i in range(300):
            ra = np.random.uniform(0, 24)
            dec = np.random.uniform(-90, 90)
            alpha = (ra / 24.0) * 2 * np.pi
            delta = np.radians(dec)
            x = np.cos(delta) * np.cos(alpha)
            y = np.cos(delta) * np.sin(alpha)
            z = np.sin(delta)
            new_row = {'name': '', 'constellation': None, 'x':x, 'y':y, 'z':z, 'size': 1, 'bayer': '', 'global_idx': -1}
            self.stars_df = pd.concat([self.stars_df, pd.DataFrame([new_row])], ignore_index=True)

class Camera:
    def __init__(self):
        self.yaw = 0.0      
        self.pitch = 0.0    
        self.zoom = 600.0   
        self.dragging = False
        self.last_mouse = (0, 0)

    def handle_input(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: self.dragging = True
            elif event.button == 4: self.zoom = min(self.zoom * 1.1, 3000) 
            elif event.button == 5: self.zoom = max(self.zoom * 0.9, 100)  
            self.last_mouse = event.pos
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1: self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                dx, dy = event.pos[0] - self.last_mouse[0], event.pos[1] - self.last_mouse[1]
                self.yaw += dx * 0.005
                self.pitch += dy * 0.005
                self.pitch = max(-math.pi/2 + 0.1, min(math.pi/2 - 0.1, self.pitch))
                self.last_mouse = event.pos

    def get_rotation_matrix(self):
        cy, sy = np.cos(self.yaw), np.sin(self.yaw)
        cp, sp = np.cos(self.pitch), np.sin(self.pitch)
        row1 = [cy, 0, sy]
        row2 = [sp*sy, cp, -sp*cy]
        row3 = [-cp*sy, sp, cp*cy]
        return np.array([row1, row2, row3])

def project_3d_to_2d(points, rotation_matrix, zoom, current_w, current_h):
    rotated = np.dot(points, rotation_matrix.T)
    x_2d = rotated[:, 0] * zoom + current_w / 2
    y_2d = -rotated[:, 1] * zoom + current_h / 2
    return x_2d, y_2d, rotated[:, 2]

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((DEFAULT_WIDTH, DEFAULT_HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Scientific Star Map (Full Features)")
    clock = pygame.time.Clock()
    
    font = pygame.font.SysFont("Arial", 14)
    font_bold = pygame.font.SysFont("Arial", 16, bold=True)
    font_title = pygame.font.SysFont("Arial", 26, bold=True)

    star_system = StarSystem()
    camera = Camera()
    
    all_points = star_system.stars_df[['x', 'y', 'z']].to_numpy()
    is_fullscreen = False

    running = True
    while running:
        current_w, current_h = screen.get_size()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f:
                    is_fullscreen = not is_fullscreen
                    if is_fullscreen:
                        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((DEFAULT_WIDTH, DEFAULT_HEIGHT), pygame.RESIZABLE)

            camera.handle_input(event)

        rot_matrix = camera.get_rotation_matrix()
        screen_x, screen_y, depth_z = project_3d_to_2d(all_points, rot_matrix, camera.zoom, current_w, current_h)
        
        mouse_pos = pygame.mouse.get_pos()
        hovered_constellation = None
        min_dist = 150 

        for name, center_pos in star_system.constellation_centers.items():
            center_rot = np.dot(center_pos, rot_matrix.T)
            if center_rot[2] > 0: 
                cx = center_rot[0] * camera.zoom + current_w / 2
                cy = -center_rot[1] * camera.zoom + current_h / 2
                dist = math.hypot(mouse_pos[0] - cx, mouse_pos[1] - cy)
                if dist < min_dist:
                    hovered_constellation = name
                    min_dist = dist

        screen.fill(COLOR_BG)

        # 1. Vẽ lưới (Grid)
        equator_points = []
        for i in range(37): 
            ra = np.radians(i * 10)
            equator_points.append([np.cos(ra), np.sin(ra), 0])
        eq_x, eq_y, eq_z = project_3d_to_2d(np.array(equator_points), rot_matrix, camera.zoom, current_w, current_h)
        for i in range(len(eq_x) - 1):
            if eq_z[i] > 0 and eq_z[i+1] > 0:
                pygame.draw.aaline(screen, COLOR_GRID, (eq_x[i], eq_y[i]), (eq_x[i+1], eq_y[i+1]))

        # 2. Vẽ Trục (Axes) - ĐÃ CẬP NHẬT ĐỦ BẮC/NAM/ĐÔNG/TÂY
        center_x, center_y = current_w // 2, current_h // 2
        
        # Bắc (N) - Màu Xanh Dương
        np_x, np_y, np_z = project_3d_to_2d(np.array([[0,0,1.5]]), rot_matrix, camera.zoom, current_w, current_h)
        if np_z[0] > 0:
            pygame.draw.line(screen, COLOR_AXIS_N, (center_x, center_y), (np_x[0], np_y[0]), 2)
            screen.blit(font_bold.render("N (Bac)", True, COLOR_AXIS_N), (np_x[0], np_y[0]))
        
        # Nam (S) - Màu Đỏ
        sp_x, sp_y, sp_z = project_3d_to_2d(np.array([[0,0,-1.5]]), rot_matrix, camera.zoom, current_w, current_h)
        if sp_z[0] > 0:
            pygame.draw.line(screen, COLOR_AXIS_S, (center_x, center_y), (sp_x[0], sp_y[0]), 2)
            screen.blit(font_bold.render("S (Nam)", True, COLOR_AXIS_S), (sp_x[0], sp_y[0]))

        # Đông (E) - Màu Lá (RA = 6h)
        ep_x, ep_y, ep_z = project_3d_to_2d(np.array([[0, 1.5, 0]]), rot_matrix, camera.zoom, current_w, current_h)
        if ep_z[0] > 0:
            pygame.draw.line(screen, COLOR_AXIS_EW, (center_x, center_y), (ep_x[0], ep_y[0]), 2)
            screen.blit(font_bold.render("E (Dong)", True, COLOR_AXIS_EW), (ep_x[0], ep_y[0]))

        # Tây (W) - Màu Lá (RA = 18h)
        wp_x, wp_y, wp_z = project_3d_to_2d(np.array([[0, -1.5, 0]]), rot_matrix, camera.zoom, current_w, current_h)
        if wp_z[0] > 0:
            pygame.draw.line(screen, COLOR_AXIS_EW, (center_x, center_y), (wp_x[0], wp_y[0]), 2)
            screen.blit(font_bold.render("W (Tay)", True, COLOR_AXIS_EW), (wp_x[0], wp_y[0]))


        # 3. Vẽ Sao
        for i in range(len(screen_x)):
            if depth_z[i] > 0: 
                s_const = star_system.stars_df.iloc[i]['constellation']
                is_hovered = (hovered_constellation and s_const == hovered_constellation)
                base_size = star_system.stars_df.iloc[i]['size']
                color = COLOR_HIGHLIGHT if is_hovered else COLOR_STAR
                draw_size = base_size + 2 if is_hovered else base_size

                pygame.draw.circle(screen, color, (int(screen_x[i]), int(screen_y[i])), draw_size)
                
                name = star_system.stars_df.iloc[i]['name']
                bayer = star_system.stars_df.iloc[i]['bayer']
                
                if name and is_hovered:
                    label = f"{name} ({bayer})" if bayer else name
                    screen.blit(font.render(label, True, COLOR_HIGHLIGHT), (screen_x[i]+10, screen_y[i]-10))

        # 4. Vẽ đường nối & Tiêu đề
        if hovered_constellation:
            for idx1, idx2, c_name in star_system.connections:
                if c_name == hovered_constellation:
                    if depth_z[idx1] > 0 and depth_z[idx2] > 0:
                        start_pos = (screen_x[idx1], screen_y[idx1])
                        end_pos = (screen_x[idx2], screen_y[idx2])
                        pygame.draw.line(screen, COLOR_LINE, start_pos, end_pos, 2)
            
            vn_name = VN_NAMES.get(hovered_constellation, "")
            full_title = f"{hovered_constellation.upper()} - {vn_name}"
            title_surf = font_title.render(full_title, True, COLOR_LINE)
            title_rect = title_surf.get_rect(center=(current_w // 2, current_h - 50))
            screen.blit(title_surf, title_rect)

        # 5. Hướng dẫn
        ui_texts = [
            f"Zoom: {int(camera.zoom)}% | Yaw: {math.degrees(camera.yaw):.0f}°",
            "[Mouse Drag] Xoay  |  [Scroll] Phong to",
            "[F] Toan man hinh (Fullscreen)"
        ]
        for idx, t in enumerate(ui_texts):
            screen.blit(font.render(t, True, COLOR_TEXT), (15, 15 + idx*20))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()