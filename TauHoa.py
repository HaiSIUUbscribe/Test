#pylint: disable = all
import pygame
import math
import random
import sys

WIDTH, HEIGHT = 1000, 600
WHITE = (255, 255, 255)
GRAY = (150, 150, 150)
DARK_GRAY = (80, 80, 80)
BLACK = (0, 0, 0)
BLUE = (180, 220, 240)
RED = (255, 60, 60)
XANH_NGOC = (30, 144, 255)
NEON = (255, 69, 0)
TIM = (72, 61, 139)
VANG = (255, 223, 0)
BANH = (248, 248, 255)
CUA_SO = (224, 255, 255)
VANG_NHAT = (255, 239, 184)
CAM = (255, 106, 106)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

def draw_line(surface, x1, y1, x2, y2, color):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy

    while True:
        surface.set_at((x1, y1), color)
        if x1 == x2 and y1 == y2:
            break
        e2 = err * 2
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy

def draw_rect(surface, x, y, w, h, color):
    for i in range(x, x + w):
        for j in range(y, y + h):
            surface.set_at((i, j), color)

def draw_circle(surface, cx, cy, r, color):
    x = 0
    y = r
    p = 1 - r

    def draw_symmetric_points(xc, yc, x, y):
        surface.set_at((xc + x, yc + y), color)
        surface.set_at((xc - x, yc + y), color)
        surface.set_at((xc + x, yc - y), color)
        surface.set_at((xc - x, yc - y), color)
        surface.set_at((xc + y, yc + x), color)
        surface.set_at((xc - y, yc + x), color)
        surface.set_at((xc + y, yc - x), color)
        surface.set_at((xc - y, yc - x), color)

    draw_symmetric_points(cx, cy, x, y)

    while x < y:
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
        draw_symmetric_points(cx, cy, x, y)

def draw_round_rect(surface, x, y, w, h, radius, color):
    draw_rect(surface, x + radius, y, w - 2 * radius, h, color)
    draw_rect(surface, x, y + radius, radius, h - 2 * radius, color)
    draw_rect(surface, x + w - radius, y + radius, radius, h - 2 * radius, color)
    for dx in range(-radius, radius):
        for dy in range(-radius, radius):
            if dx**2 + dy**2 <= radius**2:
                surface.set_at((x + radius + dx, y + radius + dy), color)
                surface.set_at((x + w - radius + dx, y + radius + dy), color)
                surface.set_at((x + radius + dx, y + h - radius + dy), color)
                surface.set_at((x + w - radius + dx, y + h - radius + dy), color)

def Banhxe(surface, cx, cy, r, color, num_spokes, rotation_angle):
    draw_circle(surface, cx, cy, r, BLACK)
     # Vẽ các nan hoa với góc quay
    for i in range(num_spokes):
        angle = rotation_angle + i * (360 / num_spokes)  # Cộng thêm góc quay
        end_x = cx + int(r * math.cos(math.radians(angle)))
        end_y = cy + int(r * math.sin(math.radians(angle)))
        draw_line(surface, cx, cy, end_x, end_y, color)

class TauHoa:
    def __init__(self, surface, x, y, scale=1.0, so_toa=3):
        self.surface = surface
        self.x = x
        self.y = y
        self.scale = scale
        self.so_toa = so_toa
        self.angle = 0
        self.smoke_particles = []

    def draw(self):
        self.draw_locomotive(self.x, self.y)
        for i in range(self.so_toa):
            toa_x = self.x + int(100 * self.scale) + int(25 * self.scale) + i * int(145 * self.scale)
            self.draw_connector(toa_x - int(25 * self.scale), self.y + int(80 * self.scale))
            self.draw_carriage(toa_x, self.y)
        self.draw_smoke()

    def draw_locomotive(self, x, y):
        s = self.scale
        draw_rect(self.surface, x, y, int(100 * s), int(90 * s), XANH_NGOC)
        draw_rect(self.surface, x - int(90 * s), y + int(30 * s), int(90 * s), int(60 * s), XANH_NGOC)
        draw_rect(self.surface, x - int(5 * s), y - int(20 * s), int(110 * s), int(20 * s), NEON)
        draw_round_rect(self.surface, x + int(40 * s), y + int(15 * s), int(50 * s), int(30 * s), int(5 * s), CUA_SO)
        draw_round_rect(self.surface, x + int(45 * s), y + int(20 * s), int(40 * s), int(20 * s), int(5 * s), VANG_NHAT)
        draw_rect(self.surface, x - int(60 * s), y - int(10 * s), int(25 * s), int(40 * s), VANG)
        draw_rect(self.surface, x - int(70 * s), y - int(30 * s), int(50 * s), int(20 * s), CAM)
        Banhxe(self.surface, x + int(70 * s), y + int(85 * s), int(25 * s), WHITE, 16, self.angle)
        Banhxe(self.surface, x - int(50 * s), y + int(90 * s), int(20 * s), WHITE, 16, self.angle)

    def draw_carriage(self, x, y):
        s = self.scale
        draw_rect(self.surface, x, y, int(120 * s), int(90 * s), XANH_NGOC)
        draw_rect(self.surface, x - int(5 * s), y - int(20 * s), int(130 * s), int(20 * s), NEON)
        draw_round_rect(self.surface, x + int(20 * s), y + int(15 * s), int(80 * s), int(40 * s), int(8 * s), CUA_SO)
        draw_round_rect(self.surface, x + int(25 * s), y + int(20 * s), int(70 * s), int(30 * s), int(8 * s), VANG_NHAT)
        Banhxe(self.surface, x + int(30 * s), y + int(90 * s), int(20 * s), WHITE, 16, self.angle)
        Banhxe(self.surface, x + int(90 * s), y + int(90 * s), int(20 * s), WHITE, 16, self.angle)

    def draw_connector(self, x, y):
        draw_rect(self.surface, x, y, int(25 * self.scale), int(10 * self.scale), TIM)
    def draw_smoke(self):
        for particle in self.smoke_particles:
            pygame.draw.circle(self.surface, (200, 200, 200), (int(particle[0]), int(particle[1])), int(particle[4]))
            
    def update(self, dx=1):
        train_length = int(100 * self.scale) + int(25 * self.scale) + self.so_toa * int(145 * self.scale)
        self.x -= dx
        if self.x + train_length < 0:
            self.x = WIDTH
        self.angle -= 1.5  # Cập nhật góc quay của bánh xe

        # Cập nhật khói bốc ra từ ống khói
        if random.random() < 0.8: 
            smoke_x = self.x + int(-50 * self.scale)
            smoke_y = self.y - int(40 * self.scale)
            self.smoke_particles.append([smoke_x, smoke_y, random.uniform(-1, 1), random.uniform(-2, -1), int(10 * self.scale)])

        # Cập nhật vị trí và kích thước của các hạt khói
        for particle in self.smoke_particles[:]:
            particle[0] += particle[2]  # Di chuyển theo trục x
            particle[1] += particle[3]  # Di chuyển theo trục y
            particle[4] -= 0.1  # Giảm kích thước
            if particle[4] <= 0: 
                self.smoke_particles.remove(particle)
    
'''
clock = pygame.time.Clock()
running = True
train = TauHoa(screen, WIDTH, 100, scale=1.0, so_toa=3)

while running:
    screen.fill(WHITE)
    train.update(dx=1)  # Cập nhật vị trí tàu
    train.draw()
    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
'''