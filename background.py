# pylint: disable=all
import pygame
import random
import math

pygame.init()
width, height = 1000, 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()

# Màu sắc
BLACK = (0, 0, 0)
DARK_BLUE = (10, 10, 30)
DARK_GREEN = (5, 50, 20)
MOON_YELLOW = (255, 255, 180)
TREE_GREEN = (0, 100, 0)
BROWN = (100, 50, 20)
YELLOW = (255, 180, 0)
ORANGE = (255, 100, 0)
WHITE = (255, 255, 255)
XN = (104, 174, 176)  # Màu xanh nhạt
SOI = (250, 250, 250)  # Màu sỏi đá


class Background:
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        self.frame = 0
        self.stars = [(random.randint(0, width), random.randint(0, height // 2)) for _ in range(100)]
        self.particles = []

    def draw_sky(self):
        for i in range(200):
            color = (DARK_BLUE[0] + i // 5, DARK_BLUE[1] + i // 4, DARK_BLUE[2] + i // 2)
            pygame.draw.rect(self.screen, color, (0, i * 3, self.width, 3))

    def draw_moon(self):
        radius = random.randint(30,32)
        pygame.draw.circle(self.screen, MOON_YELLOW, (850, 80), radius)

    def draw_stars(self):
        for star in self.stars:
            pygame.draw.circle(self.screen, WHITE, star, 1)

    def draw_tree(self, x, y, scale=1):
        pygame.draw.rect(self.screen, XN, (x - 5 * scale, y, 10 * scale, 20 * scale))
        pygame.draw.polygon(self.screen, XN, [(x, y - 30 * scale), (x - 30 * scale, y), (x + 30 * scale, y)])
        pygame.draw.polygon(self.screen, XN, [(x, y - 50 * scale), (x - 30 * scale, y - 20 * scale), (x + 30 * scale, y - 20 * scale)])
        pygame.draw.polygon(self.screen, XN, [(x, y - 70 * scale), (x - 30 * scale, y - 40 * scale), (x + 30 * scale, y - 40 * scale)])

    def draw_trees(self):
        for i in range(8):
            self.draw_tree(150 * i + 50, 300, scale=0.5)
        for i in range(6):
            self.draw_tree(150 * i + 130, 280, scale=0.8)

    def update_particles(self):
        for _ in range(3):
            self.particles.append([400, 420, random.uniform(-1, 1), random.uniform(-3, -1), random.randint(10, 20)])
        for p in self.particles:
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 0.5
        self.particles = [p for p in self.particles if p[4] > 0]

    def draw_particles(self, offset_x=0, offset_y=0, scale=1):
        for p in self.particles:
            adj_x = offset_x + p[0] * scale
            adj_y = offset_y + p[1] * scale
            adj_radius = p[4] * scale
            pygame.draw.circle(self.screen, (255, random.randint(100, 200), 0), (int(adj_x), int(adj_y)), int(adj_radius))
        pygame.draw.rect(screen, BROWN, (offset_x + 390 * scale, offset_y + 430 * scale, 10 * scale, 30 * scale))  # Thân cây
        pygame.draw.rect(screen, BROWN, (offset_x + 360 * scale, offset_y + 430 * scale, 30 * scale, 10 * scale))
        pygame.draw.rect(screen, BROWN, (offset_x + 400 * scale, offset_y + 430 * scale, 30 * scale, 10 * scale)) 
        
    def draw_shooting_star(self):
        if self.frame % 300 < 50:
            x = 700 - (self.frame % 300) * 5
            y = 50 + (self.frame % 300)
            pygame.draw.line(self.screen, WHITE, (x, y), (x + 10, y - 5), 2)

    def draw_lake(self):
        center = (480, 540)
        size = (240, 70)
        pygame.draw.ellipse(self.screen, (0, 238, 238), pygame.Rect(center[0] - size[0] // 2, center[1] - size[1] // 2, size[0], size[1]))

        for i in range(60):
            angle = (2 * math.pi / 60) * i
            rx, ry = size[0] // 2 + 8, size[1] // 2 + 8
            x = center[0] + math.cos(angle) * rx
            y = center[1] + math.sin(angle) * ry
            radius = random.randint(3, 5)
            pygame.draw.circle(self.screen, SOI, (int(x), int(y)), radius)

        for i in range(3):
            alpha = 180 - i * 60
            surf = pygame.Surface((100, 10), pygame.SRCALPHA)
            pygame.draw.ellipse(surf, (255, 255, 200, alpha), (0, 0, 100, 10))
            self.screen.blit(surf, (center[0] - 50, center[1] - 10 + i * 12))

    def draw(self):
        self.screen.fill(DARK_GREEN)
        self.draw_sky()
        self.draw_moon()
        self.draw_stars()
        self.draw_trees()
        self.update_particles()
        self.draw_particles(-50, 200, scale=0.8)
        self.draw_particles(350, 200, scale=0.8)
        self.draw_shooting_star()
        self.draw_lake()
        self.frame += 1

'''
bg = Background(screen, width, height)

running = True
while running:
    bg.draw()
    pygame.display.flip()
    clock.tick(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
'''