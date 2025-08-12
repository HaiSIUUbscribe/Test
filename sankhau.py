# pylint: disable=all
import pygame
import math
import sys
'''
pygame.init()
WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
'''
WHITE = (255, 255, 255)
GRAY = (180, 180, 180)
DARK_GRAY = (60, 60, 60)
BLACK = (0, 0, 0)
RED = (200, 50, 50)
BLUE = (50, 100, 220)
YELLOW = (255, 215, 0)
LIGHT_GRAY = (220, 220, 220)

#clock = pygame.time.Clock()

class SanKhau:
    def __init__(self, surface, x=0, y=0, scale=1.0):
        self.screen = surface
        self.x = x
        self.y = y
        self.scale = scale
        self.angle = 0

    def transform(self, x, y):
        return int(self.x + x * self.scale), int(self.y + y * self.scale)

    def draw_stage(self):
        pygame.draw.rect(self.screen, DARK_GRAY, (*self.transform(150, 400), int(500 * self.scale), int(60 * self.scale)))
        pygame.draw.rect(self.screen, BLACK, (*self.transform(150, 400), int(500 * self.scale), int(60 * self.scale)), 5)

        points = [
            self.transform(150, 460),
            self.transform(650, 460),
            self.transform(670, 490),
            self.transform(130, 490)
        ]
        pygame.draw.polygon(self.screen, GRAY, points)

        pygame.draw.rect(self.screen, BLACK, (*self.transform(140, 200), int(10 * self.scale), int(260 * self.scale)))
        pygame.draw.rect(self.screen, BLACK, (*self.transform(650, 200), int(10 * self.scale), int(260 * self.scale)))

        arc_rect = pygame.Rect(*self.transform(200, 100), int(400 * self.scale), int(100 * self.scale))
        pygame.draw.arc(self.screen, LIGHT_GRAY, arc_rect, math.pi, 0, 4)
    def draw_micro(self):
        # Thân micro
        pygame.draw.rect(self.screen, BLACK, (*self.transform(420, 390), int(10 * self.scale), int(40 * self.scale)))
        # Đầu micro
        pygame.draw.circle(self.screen, GRAY, self.transform(425, 380), int(10 * self.scale))
        # Chân đế micro
        pygame.draw.rect(self.screen, YELLOW, (*self.transform(415, 400), int(20 * self.scale), int(5 * self.scale)))
        
    def draw_rotating_spotlights(self):
        for i in range(5):
            cx, cy = self.transform(250 + i * 80, 140)
            pygame.draw.circle(self.screen, YELLOW, (cx, cy), int(10 * self.scale))
            pygame.draw.line(self.screen, DARK_GRAY, (cx, cy), self.transform(250 + i * 80, 160), 2)

            center_x, center_y = self.transform(250 + i * 80, 250)
            radius = 150 * self.scale

            left_x = center_x + radius * math.cos(self.angle + math.pi / 2)
            left_y = center_y + radius * math.sin(self.angle + math.pi / 2)
            right_x = center_x + radius * math.cos(self.angle - math.pi / 2)
            right_y = center_y + radius * math.sin(self.angle - math.pi / 2)

            pygame.draw.polygon(
                self.screen,
                (255, 255, 150),
                [(center_x, center_y), (left_x, left_y), (right_x, right_y)]
            )

        pygame.draw.rect(self.screen, BLUE, (*self.transform(270, 220), int(260 * self.scale), int(120 * self.scale)))
        pygame.draw.rect(self.screen, WHITE, (*self.transform(270, 220), int(260 * self.scale), int(120 * self.scale)), 3)

    def draw_stairs(self):
        for i in range(5):
            pygame.draw.rect(self.screen, GRAY, (*self.transform(150 - i * 15, 400 + i * 12), int(60 * self.scale), int(10 * self.scale)))
        for i in range(5):
            pygame.draw.rect(self.screen, GRAY, (*self.transform(590 + i * 15, 400 + i * 12), int(60 * self.scale), int(10 * self.scale)))

    def draw_floor_lights(self):
        for i in range(5):
            pygame.draw.circle(self.screen, RED, self.transform(180 + i * 100, 470), int(6 * self.scale))

    def update_angle(self, delta=0.02):
        self.angle += delta

    def draw(self):
        #self.draw_background()
        self.draw_stage()
        self.draw_stairs()
        self.draw_floor_lights()
        self.draw_rotating_spotlights()
'''
# Sử dụng class
san_khau = SanKhau(screen, x=0, y=0, scale=0.5)

running = True
while running:
    san_khau.draw()
    san_khau.update_angle(0.02)

    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    clock.tick(60)

pygame.quit()
sys.exit()
'''