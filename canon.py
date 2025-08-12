# pylint: disable=all
import pygame
import math
import random
from hoa import *
from kuromi import *
from kitty import *
'''
pygame.init()
screen = pygame.display.set_mode((700, 400))
clock = pygame.time.Clock()
'''
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (150, 150, 150)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)

def draw_circle(surface, cx, cy, r, color):
    x = 0
    y = r
    p = 1 - r
    def draw_symmetry(xc, yc, x, y):
        for dx, dy in [(x, y), (-x, y), (x, -y), (-x, -y),
                       (y, x), (-y, x), (y, -x), (-y, -x)]:
            surface.set_at((xc + dx, yc + dy), color)
    draw_symmetry(cx, cy, x, y)
    while x < y:
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
        draw_symmetry(cx, cy, x, y)

def draw_filled_circle(surface, cx, cy, r, color):
    for x in range(-r, r + 1):
        for y in range(-r, r + 1):
            if x * x + y * y <= r * r:
                surface.set_at((cx + x, cy + y), color)

def draw_rect(surface, x, y, w, h, color):
    for i in range(x, x + w):
        for j in range(y, y + h):
            surface.set_at((i, j), color)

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

class FireParticle:
    def __init__(self, x, y, angle, speed):
        self.x = x
        self.y = y
        self.radius = 3
        self.angle = math.radians(angle)
        self.speed = speed
        self.life = 40

    def update(self):
        self.x += math.cos(self.angle) * self.speed
        self.y -= math.sin(self.angle) * self.speed
        self.life -= 1
        self.radius = max(1, self.radius - 0.05)

    def draw(self, surface):
        if self.life > 0:
            color = random.choice([RED, ORANGE, YELLOW])
            pygame.draw.circle(surface, color, (int(self.x), int(self.y)), int(self.radius))

    def is_alive(self):
        return self.life > 0

class Cannon:
    def __init__(self, surface, x=0, y=0, scale=1.0):
        self.screen = surface
        self.x = x
        self.y = y
        self.scale = scale
        self.angle = 0
        self.direction = 1
        self.stopped = False
        self.cannon_angle = 0
        self.rotation_speed = 1
        self.particles = []
        self.has_fired = False
        self.img_active = False
        self.img_start_pos = (0, 0)
        self.img_end_pos = (0, 0)
        self.img_frame = 0
        self.img_duration = 250
        self.shape_type = 'hoa'

    def sx(self, v):
        return int(v * self.scale)

    def draw(self):
        cx = self.x + self.sx(220)
        cy = self.y + self.sx(205)
        if self.stopped:
            self.draw_rotated_body()
        else:
            self.draw_normal_body()
        self.draw_rotating_wheel(cx, cy, self.sx(30), self.angle)
        for p in self.particles:
            p.draw(self.screen)

    def draw_normal_body(self):
        draw_filled_circle(self.screen, self.x + self.sx(145), self.y + self.sx(175), self.sx(10), BLACK)
        r = self.sx(25)
        w = self.sx(160)
        h = self.sx(50)
        draw_rect(self.screen, self.x + self.sx(175), self.y + self.sx(150), w - r, h, GREY)
        draw_filled_circle(self.screen, self.x + self.sx(175), self.y + self.sx(150) + h // 2, r, GREY)
        draw_rect(self.screen, self.x + self.sx(310), self.y + self.sx(145), self.sx(15), self.sx(60), BLACK)
        draw_rect(self.screen, self.x + self.sx(200), self.y + self.sx(135), self.sx(30), self.sx(15), GREY)
        draw_line(self.screen, self.x + self.sx(215), self.y + self.sx(135), self.x + self.sx(195), self.y + self.sx(115), RED)

    def draw_rotated_body(self):
        body_surf = pygame.Surface((self.sx(200), self.sx(100)), pygame.SRCALPHA)
        draw_filled_circle(body_surf, self.sx(25), self.sx(50), self.sx(25), GREY)
        draw_rect(body_surf, self.sx(25), self.sx(25), self.sx(135), self.sx(50), GREY)
        draw_rect(body_surf, self.sx(160), self.sx(20), self.sx(15), self.sx(60), BLACK)
        draw_rect(body_surf, self.sx(70), self.sx(10), self.sx(30), self.sx(15), GREY)
        draw_line(body_surf, self.sx(85), self.sx(10), self.sx(65), self.sx(-10), RED)
        draw_filled_circle(body_surf, self.sx(-20), self.sx(25), self.sx(10), BLACK)
        rotated = pygame.transform.rotate(body_surf, self.cannon_angle)
        rect = rotated.get_rect(center=(self.x + self.sx(175), self.y + self.sx(150)))
        self.screen.blit(rotated, rect.topleft)

    def draw_rotating_wheel(self, cx, cy, r, angle):
        draw_circle(self.screen, cx, cy, r, BLACK)
        num_spokes = 8
        for i in range(num_spokes):
            a = angle + i * (360 / num_spokes)
            end_x = cx + int(r * math.cos(math.radians(a)))
            end_y = cy + int(r * math.sin(math.radians(a)))
            draw_line(self.screen, cx, cy, end_x, end_y, BLACK)

    def update(self, dx=1, vitri=None):
        self.angle += 1.5
        if vitri is None:
            if self.direction == 1:
                if self.x < self.sx(300):
                    self.x += dx
                else:
                    self.direction = -1
            else:
                if self.x > self.sx(0):
                    self.x -= dx
                else:
                    self.direction = 1
        else:
            if self.x < vitri:
                self.x += dx
            elif self.x > vitri:
                self.x -= dx
            else:
                self.stopped = True
        if self.stopped:
            if self.cannon_angle < 80:
                self.cannon_angle += self.rotation_speed
            elif not self.has_fired:
                self.fire_particles()
                self.has_fired = True

        for p in self.particles:
            p.update()
        self.particles = [p for p in self.particles if p.is_alive()]

    def fire_particles(self):
        angle_rad = math.radians(80)
        start_x = self.x + self.sx(175) + int(math.cos(angle_rad) * self.sx(80))
        start_y = self.y + self.sx(150) - int(math.sin(angle_rad) * self.sx(80))
        for i in range(30):
            angle = i * (360 / 30)
            speed = random.uniform(1.5, 3.5)
            self.particles.append(FireParticle(start_x, start_y, angle, speed))
        self.img_start_pos = (start_x, start_y)
        self.img_end_pos = (start_x + 200, start_y - 200)
        self.img_frame = 0
        self.img_active = True

    def type_img(self, shape_type):
        angle_rad = math.radians(80)
        start_x = self.x + self.sx(175) + int(math.cos(angle_rad) * self.sx(80))
        start_y = self.y + self.sx(150) - int(math.sin(angle_rad) * self.sx(80))
        self.img_start_pos = (start_x, start_y)
        self.img_end_pos = (start_x + 60, start_y - 150)
        self.img_frame = 0
        self.img_active = True
        self.shape_type = shape_type
        
        # Kích hoạt tia lửa mỗi lần vẽ hình mới
        for i in range(30):
            angle = i * (360 / 30)
            speed = random.uniform(1.5, 3.5)
            self.particles.append(FireParticle(start_x, start_y, angle, speed))

    def draw_img(self):
        if self.img_active:
            t = min(self.img_frame / self.img_duration, 1)
            scale = 0.1 + 0.3 * t
            x = self.img_start_pos[0] + (self.img_end_pos[0] - self.img_start_pos[0]) * t
            y = self.img_start_pos[1] + (self.img_end_pos[1] - self.img_start_pos[1]) * t
            if self.shape_type == 'hoa':
                draw_hoa(self.screen, (int(x), int(y)), scale)
            elif self.shape_type == 'kitty':
                draw_hello_kitty(self.screen, int(x), int(y), scale)
            elif self.shape_type == 'kuromi':
                draw_kuromi(self.screen, int(x), int(y), scale)
            self.img_frame += 1
            if self.img_frame >= self.img_duration:
                self.img_active = False
'''
cannon = Cannon(screen, x=50, y=150, scale=0.7)
canonX = Cannon(screen, x=50, y=150, scale=0.7)

shapes = ["hoa", "kitty", "kuromi"]
cannon1_index = 0
cannon2_index = 1
fire_cannon1 = True
fire_cannon2 = True
vitri = 250

# Vòng lặp chính
running = True
while running:
    screen.fill(WHITE)

    # Cannon 1
    cannon.update(dx=2, vitri=vitri)
    cannon.draw()
    if fire_cannon1 and not cannon.img_active:
        cannon.type_img(shapes[cannon1_index])
        cannon1_index = (cannon1_index + 1) % len(shapes)
        fire_cannon1 = False
        fire_cannon2 = True
    cannon.draw_img()

    # Cannon 2
    canonX.update(dx=2, vitri=150)
    canonX.draw()
    if fire_cannon2 and not canonX.img_active:
        canonX.type_img(shapes[cannon2_index])
        cannon2_index = (cannon2_index + 1) % len(shapes)
        fire_cannon2 = False
        fire_cannon1 = True
    canonX.draw_img()

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    clock.tick(60)

pygame.quit()
'''