# pylint: disable=all
import pygame
import math

pygame.init()
screen = pygame.display.set_mode((400, 400))
clock = pygame.time.Clock()

# Màu sắc
WHITE = (255, 255, 255)
HOA = (255, 48, 48)
NHUY = (255, 127, 0)

def draw_petal(surface, center, angle_deg, scale):
    #Vẽ 1 cánh hoa với phép quay + scale + tịnh tiến
    cx, cy = center
    angle = math.radians(angle_deg)

    # Hình elip(theo trục x, y)
    points = []
    for t in range(0, 361, 10):
        rad = math.radians(t)
        x = 40 * math.cos(rad)
        y = 15 * math.sin(rad)

        # Scale
        x *= scale
        y *= scale

        # Quay
        x_rot = x * math.cos(angle) - y * math.sin(angle)
        y_rot = x * math.sin(angle) + y * math.cos(angle)

        # Tịnh tiến
        final_x = cx + x_rot
        final_y = cy + y_rot
        points.append((final_x, final_y))

    pygame.draw.polygon(surface, HOA, points)

def draw_hoa(surface, center, scale, num_petals=12):
    for i in range(num_petals):
        angle = i * (360 / num_petals)
        draw_petal(surface, center, angle, scale)

    # Vẽ nhụy
    pygame.draw.circle(surface, NHUY, center, int(20 * scale))

# Animation: tiến & scale
start_pos = (120, 270)
end_pos = (200, 100)
duration = 250
frame = 0
'''
running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)

    # Tiến trình t (0 -> 1)
    t = min(frame / duration, 1)
    scale = 0.5 + 0.5 * t
    x = start_pos[0] + (end_pos[0] - start_pos[0]) * t
    y = start_pos[1] + (end_pos[1] - start_pos[1]) * t

    draw_hoa(screen, (int(x), int(y)), scale)

    pygame.display.flip()
    frame += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
'''