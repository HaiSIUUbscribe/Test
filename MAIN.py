#pylint: disable=all
import pygame
import random
import os
import math
from background import *
from TauHoa import *
from canon import *
from sankhau import *
from human import *
from hoa import *
from leu import *
#from background import *

# Khởi tạo Pygame
pygame.init()
pygame.font.init()
width, height = 1000, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Đêm Ca Nhạc Hội Chợ")
clock = pygame.time.Clock()

current_dir = os.path.dirname(os.path.abspath(__file__))

# Màu sắc
BLACK = (0, 0, 0)
DARK_BLUE = (10, 10, 30)
DARK_GREEN = (5, 50, 20)
MOON_YELLOW = (255, 255, 180)
BLUE = (180, 220, 240)
GRAY = (180, 180, 180)

animation_paused = False

font = pygame.font.SysFont('Impact', 15)
font2 = pygame.font.SysFont('Impact', 12)

def draw_text(text, font, text_col, x,y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x,y))
    
group_people = [
    {"x": 280, "y": 360, "scale": 0.4},
    {"x": 350, "y": 400, "scale": 0.4},
    {"x": 400, "y": 400, "scale": 0.4},
    {"x": 550, "y": 390, "scale": 0.4},
    {"x": 650, "y": 390, "scale": 0.4},
    {"x": 700, "y": 360, "scale": 0.4},
]
group_kid = [
    {"x": 750, "y": 520, "scale": 0.4},
    {"x": 830, "y": 550, "scale": 0.4},
    {"x": 910, "y": 520, "scale": 0.4},
]

def draw_menu(surface, objects):
    menu_width = 200
    menu_height = len(objects) * 30 + 10  # Tính chiều cao dựa trên số lượng vật
    menu_surface = pygame.Surface((menu_width, menu_height))
    menu_surface.fill((200, 200, 200))  # Màu nền của menu

    # Vẽ thông tin tọa độ
    for i, obj in enumerate(objects):
        text = font.render(f"{obj['name']}: ({obj['x']}, {obj['y']})", True, (0, 0, 0))
        menu_surface.blit(text, (10, i * 30 + 5))

    # Hiển thị menu trên màn hình
    surface.blit(menu_surface, (10, 10))  # Vị trí menu ở góc trên bên trái

# Vẽ sân khấu
bg = Background(screen, width, height)

canon1 = Cannon(screen, 0, 280, scale=0.4)
canon2 = Cannon(screen, 0, 280, scale = 0.4)
shapes = ["hoa", "kitty", "kuromi"]
cannon1_index = 0
cannon2_index = 1
fire_cannon1 = True
fire_cannon2 = True

san_khau = SanKhau(screen, 250, 80, scale=0.6)
tauhoa = TauHoa(screen, width, 400, 0.5, 4)
running = True
start_time = pygame.time.get_ticks()  # Lấy thời gian bắt đầu

# Thêm danh sách các vật để hiển thị tọa độ
objects = [
    {"name": "Canon1", "x": canon1.x, "y": canon1.y},
    {"name": "Canon2", "x": canon2.x, "y": canon2.y},
    {"name": "San Khau", "x": san_khau.x, "y": san_khau.y},
    {"name": "Tau Hoa", "x": tauhoa.x, "y": tauhoa.y},
]

def draw_Button(screen, x, y, width, height, text, color):
    pygame.draw.rect(screen, color, (x, y, width, height))
    text_surface = font.render(text, True, WHITE)
    screen.blit(text_surface, (x + width // 2 - text_surface.get_width() // 2, y + height // 2 - text_surface.get_height() // 2))
    
while running:
    mouse_x, mouse_y = pygame.mouse.get_pos()  # Lấy tọa độ chuột
    # Cập nhật tọa độ của các vật
    objects[0]["x"], objects[0]["y"] = canon1.x, canon1.y
    objects[1]["x"], objects[1]["y"] = canon2.x, canon2.y
    objects[2]["x"], objects[2]["y"] = san_khau.x, san_khau.y
    objects[3]["x"], objects[3]["y"] = tauhoa.x, tauhoa.y
    bg.draw()
    draw_tent(screen,760, 460, 0.8)
    time = pygame.time.get_ticks() * 0.005
    swing_angle = 90 * math.sin(time) 
    for person in group_people:
        draw_person(screen, person["x"], person["y"], person["scale"], arm_angle=swing_angle)
    san_khau.draw()
    draw_single(screen,485, 285 ,0.5)
    san_khau.draw_micro()
    
    for kid in group_kid:
        draw_kid(screen, kid["x"], kid["y"], kid["scale"])
    
    current_time = pygame.time.get_ticks()
    if current_time - start_time > 3000:
        canon1.update(dx = 2,vitri = 120)
        canon1.draw()
        if fire_cannon1 and not canon1.img_active:
            canon1.type_img(shapes[cannon1_index])
            cannon1_index = (cannon1_index + 1) % len(shapes)
            fire_cannon1 = False
            fire_cannon2 = True
        canon1.draw_img()
        
        canon2.update(dx=2, vitri= 700)
        canon2.draw()
        if fire_cannon2 and not canon2.img_active:
            canon2.type_img(shapes[cannon2_index])
            cannon2_index = (cannon2_index + 1) % len(shapes)
            fire_cannon2 = False
            fire_cannon1 = True
        canon2.draw_img()
  
    # Vẽ tàu hỏa
    tauhoa.update(dx=2 if not animation_paused else 0 )
    tauhoa.draw()
    
    san_khau.update_angle(0.02 if not animation_paused else 0)  # Cập nhật góc quay của sân khấu
    draw_text("LiveShow", font, WHITE, screen.get_width() // 2 - 40, screen.get_height() // 2 - 80)
    draw_text("J97", font, WHITE, screen.get_width() // 2 - 20, screen.get_height() // 2 - 60)
    draw_menu(screen, objects) 
    mouse_text = font.render(f"Mouse: ({mouse_x}, {mouse_y})", True, WHITE)
    screen.blit(mouse_text, (10, height - 30))  # Hiển thị tọa độ chuột ở góc dưới bên trái
    frame += 1
    
    draw_Button(screen, 20, 170, 100, 30, "3D", BLUE)
    draw_Button(screen, 20, 140, 100, 30, "Animation", GRAY)
    draw_Button(screen, 20, 210, 100, 30, "He toa do", GREY)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            if 20 <= mouse_x <= 100 and 170 <= mouse_y <= 210:
                pygame.quit()
                os.system(f"python \"{os.path.join(current_dir, '3D.py')}\"")
                sys.exit()
             # Kiểm tra nếu click vào nút "Animation"
            elif 20 <= mouse_x <= 100 and 140 <= mouse_y <= 200:
                pygame.quit()
                os.system(f"python \"{os.path.join(current_dir, 'MAIN.py')}\"") 
                sys.exit()
            elif 20<= mouse_x <= 100 and 220<= mouse_y <=250:
                pygame.quit()
                os.system(f"python \"{os.path.join(current_dir, 'TOADO2D.py')}\"")
                sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_k:
                animation_paused = not animation_paused
                if animation_paused:
                    for obj in objects:
                        if "scale" in obj:
                            obj["scale"] *= 5
    pygame.display.flip()  # Cập nhật màn hình
    clock.tick(60)

pygame.quit()
