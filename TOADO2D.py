# pylint: disable=all
import pygame
import sys
import math
import os

pygame.init()

WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hệ Tọạ Độ 2D - Vẽ Tàu Hỏa và Xe Pháo")
current_dir = os.path.dirname(os.path.abspath(__file__))

GRAY = (150, 150, 150)
DARK_GRAY = (80, 80, 80)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (180, 220, 240)
RED = (255, 60, 60)
GREY = (200, 200, 200)

# Góc quay và các thông số biến đổi
angle = 0
scale = 1.0
dx, dy = 0, 0
reflect_x = 1
reflect_y = 1
grid_reflect_x = 1
grid_reflect_y = 1
grid_reflect_origin = 1

# Trạng thái hiển thị
show_draw = False

# Font
font = pygame.font.SysFont("Arial", 16)

def draw_button(text, x, y, w, h):
    rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(screen, GRAY, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)
    label = font.render(text, True, BLACK)
    screen.blit(label, (x + 10, y + 10))
    return rect

def transform(x, y):
    x, y = x * scale, y * scale
    x, y = x * reflect_x, y * reflect_y
    x_new = x * math.cos(angle) - y * math.sin(angle) + dx
    y_new = x * math.sin(angle) + y * math.cos(angle) + dy
    x_new *= grid_reflect_y
    y_new *= grid_reflect_x
    x_new *= grid_reflect_origin
    y_new *= grid_reflect_origin
    return int(WIDTH // 2 + x_new), int(HEIGHT // 2 - y_new)

def draw_axis():
    grid_unit = 5
    for x in range(0, WIDTH, grid_unit):
        pygame.draw.line(screen, (220, 220, 220), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, grid_unit):
        pygame.draw.line(screen, (220, 220, 220), (0, y), (WIDTH, y))

    major_grid = grid_unit * 10
    for x in range(0, WIDTH, major_grid):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, major_grid):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))

    pygame.draw.line(screen, BLACK, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)
    pygame.draw.line(screen, BLACK, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), 2)

    font = pygame.font.Font(None, 20)
    for x in range(0, WIDTH, major_grid):
        coord = (x - WIDTH // 2) // grid_unit
        if coord != 0:
            label = font.render(str(coord), True, BLACK)
            screen.blit(label, (x - 10, HEIGHT // 2 + 5))
    for y in range(0, HEIGHT, major_grid):
        coord = (HEIGHT // 2 - y) // grid_unit
        if coord != 0:
            label = font.render(str(coord), True, BLACK)
            screen.blit(label, (WIDTH // 2 + 5, y - 10))

def draw_Square():
    square_size = 20
    square_points = [
        (0, 0),
        (square_size, 0),
        (square_size, square_size),
        (0, square_size)
    ]

    pixel_points = [(x * 5, y * 5) for x, y in square_points]
    transformed_points = [transform(px, py) for px, py in pixel_points]

    pygame.draw.polygon(screen, RED, transformed_points)

    # Hiển thị tọa độ sau biến đổi
    for (px, py), (screen_x, screen_y) in zip(pixel_points, transformed_points):
        x_logic = (screen_x - WIDTH // 2) // 5
        y_logic = (HEIGHT // 2 - screen_y) // 5
        label = font.render(f"({x_logic}, {y_logic})", True, BLACK)
        screen.blit(label, (screen_x + 5, screen_y - 15))

def handle_buttons(pos):
    global show_draw, dx, dy, angle, reflect_x, reflect_y, scale
    global grid_reflect_x, grid_reflect_y, grid_reflect_origin

    if btn_draw.collidepoint(pos):
        show_draw = True
    elif btn_translate.collidepoint(pos):
        dx += 30
        dy -= 30
    elif btn_rotate.collidepoint(pos):
        angle += math.radians(15)
    elif btn_zoom_in.collidepoint(pos):
        scale *= 1.2
    elif btn_zoom_out.collidepoint(pos):
        scale /= 1.2
    elif btn_refresh.collidepoint(pos):
        dx = dy = 0
        angle = 0
        scale = 1.0
        reflect_x = reflect_y = 1
        grid_reflect_x = grid_reflect_y = grid_reflect_origin = 1
        show_draw = False
    elif btn_grid_mirror_x.collidepoint(pos):
        grid_reflect_x *= -1
    elif btn_grid_mirror_y.collidepoint(pos):
        grid_reflect_y *= -1
    elif btn_grid_mirror_o.collidepoint(pos):
        grid_reflect_origin *= -1
    elif btn_main.collidepoint(pos):
        pygame.quit()
        os.system(f"python \"{os.path.join(current_dir, 'MAIN.py')}\"")
        sys.exit()

clock = pygame.time.Clock()
running = True

while running:
    screen.fill(WHITE)
    draw_axis()

    # Các nút điều khiển
    btn_draw     = draw_button("Vẽ",           20, 20, 100, 40)
    btn_translate= draw_button("Tịnh tiến",    140, 20, 100, 40)
    btn_rotate   = draw_button("Quay",         260, 20, 100, 40)
    btn_zoom_out = draw_button("Thu nhỏ",      660, 20, 100, 40)
    btn_zoom_in  = draw_button("Phóng to",      780, 20, 100, 40)
    btn_refresh  = draw_button("Làm mới",       20, 70, 100, 40)
    btn_main     = draw_button("Main",         140, 70, 100, 40)
    btn_grid_mirror_x = draw_button("Đối xứng Ox", 380, 20, 100, 40)
    btn_grid_mirror_y = draw_button("Đối xứng Oy", 540, 20, 100, 40)
    btn_grid_mirror_o = draw_button("Đối xứng O",  380, 70, 100, 40)

    if show_draw:
        draw_Square()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            handle_buttons(event.pos)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
