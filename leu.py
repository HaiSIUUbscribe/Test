# pylint: disable=all
import pygame

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

SKY = (30, 30, 60)
FABRIC = (255, 140, 0)
SHADOW = (200, 100, 0)
DARK_LINE = (100, 50, 0)
DOOR = (80, 40, 0)

def put_pixel(surface, x, y, color, pixel_size=3):
    if 0 <= x < surface.get_width() and 0 <= y < surface.get_height():
        pygame.draw.rect(surface, color, (x, y, pixel_size, pixel_size))

def draw_line(surface, x1, y1, x2, y2, color, pixel_size=3):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy
    
    while True:
        for i in range(pixel_size):
            for j in range(pixel_size):
                put_pixel(surface, x1 + i, y1 + j, color, 1)
        
        if x1 == x2 and y1 == y2:
            break
            
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy

def fill_triangle(surface, p1, p2, p3, color, pixel_size=3):
    points = sorted([p1, p2, p3], key=lambda p: p[1])
    x1, y1 = points[0]
    x2, y2 = points[1]
    x3, y3 = points[2]

    def interpolate(y, y0, x0, y1, x1):
        if y1 == y0:
            return x0
        return int(x0 + (x1 - x0) * (y - y0) / (y1 - y0))

    for y in range(y1, y2 + 1, pixel_size):
        xa = interpolate(y, y1, x1, y3, x3)
        xb = interpolate(y, y1, x1, y2, x2)
        if xa > xb:
            xa, xb = xb, xa
        for x in range(xa, xb + 1, pixel_size):
            for i in range(pixel_size):
                for j in range(pixel_size):
                    put_pixel(surface, x + i, y + j, color, 1)

    for y in range(y2, y3 + 1, pixel_size):
        xa = interpolate(y, y1, x1, y3, x3)
        xb = interpolate(y, y2, x2, y3, x3)
        if xa > xb:
            xa, xb = xb, xa
        for x in range(xa, xb + 1, pixel_size):
            for i in range(pixel_size):
                for j in range(pixel_size):
                    put_pixel(surface, x + i, y + j, color, 1)

def draw_tent(surface, x, y, scale=1.0, pixel_size=3):
    top = (round(x + 100 * scale), round(y))
    left = (round(x), round(y + 120 * scale))
    right = (round(x + 200 * scale), round(y + 120 * scale))
    middle = (round(x + 100 * scale), round(y + 120 * scale))

    fill_triangle(surface, top, left, middle, FABRIC, pixel_size)
    fill_triangle(surface, top, middle, right, SHADOW, pixel_size)

    door_top = (round(x + 100 * scale), round(y + 30 * scale))
    door_left = (round(x + 85 * scale), round(y + 120 * scale))
    door_right = (round(x + 115 * scale), round(y + 120 * scale))
    fill_triangle(surface, door_top, door_left, door_right, DOOR, pixel_size)

    draw_line(surface, *top, *left, DARK_LINE, pixel_size)
    draw_line(surface, *top, *right, DARK_LINE, pixel_size)
    draw_line(surface, *left, *right, DARK_LINE, pixel_size)
    draw_line(surface, *top, *middle, DARK_LINE, pixel_size)

'''
running = True
while running:
    screen.fill(SKY)

    # Draw tents with pixel art style
    draw_tent(screen, 200, 120, 1.0)  # Big tent
    draw_tent(screen, 80, 160, 0.7)   # Medium tent
    draw_tent(screen, 350, 180, 0.5)  # Small tent

    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
'''