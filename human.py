# pylint: disable=all
import pygame
import sys
import math

pygame.init()
screen = pygame.display.set_mode((400, 400))
clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
SKIN = (238, 232, 170)
BODY = (50, 205, 50)
LEG = (139, 69, 19)
HAND = (255, 165, 0)
BODY_SING = (255, 0, 0)
LEG_SING = (0, 0, 255)
PINK = (255, 105, 180)
CYAN = (0,255,255)

def draw_circle(surface, x0, y0, r, color):
    for y in range(-r, r):
        for x in range(-r, r):
            if x*x + y*y <= r*r:
                surface.set_at((x0 + x, y0 + y), color)

def draw_rect(surface, x, y, w, h, color):
    for i in range(w):
        for j in range(h):
            surface.set_at((x + i, y + j), color)

def draw_line(surface, x1, y1, x2, y2, color):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    if steps == 0: return
    for i in range(steps + 1):
        t = i / steps
        x = int(x1 + dx * t)
        y = int(y1 + dy * t)
        surface.set_at((x, y), color)

def draw_arm_rotating(surface, x, y, length, angle_deg, color, width=6):
    angle_rad = math.radians(angle_deg)
    for offset in range(-width // 2, width // 2 + 1):
        # Dịch chuyển vuông góc
        dx = int(offset * math.cos(angle_rad + math.pi / 4))
        dy = int(offset * math.sin(angle_rad + math.pi / 4))

        start_x = x + dx
        start_y = y + dy
        end_x = int(start_x + length * math.cos(angle_rad))
        end_y = int(start_y + length * math.sin(angle_rad))
        draw_line(surface, start_x, start_y, end_x, end_y, color)

def draw_person(surface, x, y, scale=1.0, arm_angle=30):
    head_radius = int(20 * scale)
    body_width, body_height = int(20 * scale), int(40 * scale)
    arm_length = int(40 * scale)
    arm_width = int(6 * scale)
    leg_width, leg_height = int(5 * scale), int(30 * scale)

    # Đầu
    draw_circle(surface, x, y, head_radius, SKIN)

    # Thân
    body_top = y + head_radius
    draw_rect(surface, x - body_width // 2, body_top, body_width, body_height, BODY)

    # Tay trái và phải
    shoulder_y = body_top + 5
    draw_arm_rotating(surface, x - body_width, shoulder_y, arm_length, +arm_angle, HAND, width=arm_width)
    draw_arm_rotating(surface, x + body_width, shoulder_y, arm_length, -arm_angle, HAND, width=arm_width)

    # Chân
    draw_rect(surface, x - leg_width, body_top + body_height, leg_width, leg_height, LEG)  # Chân trái
    draw_rect(surface, x + 1, body_top + body_height, leg_width, leg_height, LEG)  # Chân phải
    
def draw_single(screen, x, y, scale = 1):
        head_radius = int(20 * scale)
        body_width, body_height = int(20 * scale), int(40 * scale)
        arm_width, arm_height = int(30 * scale), int(10 * scale)
        leg_width, leg_height = int(5 * scale), int(30 * scale)

        # Đầu
        draw_circle(screen, x, y, head_radius, SKIN)

        # Thân
        draw_rect(screen, x - body_width // 2, y + head_radius, body_width, body_height, BODY_SING)

        # Tay
        draw_rect(screen, x - body_width - arm_width // 2, y + 10 , arm_width, arm_height, HAND)  # Tay trái
        draw_rect(screen, x + body_width - arm_width // 2, y + 10, arm_width, arm_height, HAND)  # Tay phải

        # Chân
        draw_rect(screen, x - leg_width - 2, y + head_radius + body_height, leg_width, leg_height, LEG_SING)  # Chân trái
        draw_rect(screen, x + 1, y + head_radius + body_height, leg_width, leg_height, LEG_SING)  # Chân phải
        
def draw_kid(screen, x, y, scale = 1):
        head_radius = int(20 * scale)
        body_width, body_height = int(20 * scale), int(35 * scale)
        arm_width, arm_height = int(10 * scale), int(30 * scale)
        leg_width, leg_height = int(5 * scale), int(30 * scale)

        # Đầu
        draw_circle(screen, x, y, head_radius, SKIN)

        # Thân
        draw_rect(screen, x - body_width // 2, y + head_radius, body_width, body_height, PINK)

        # Tay
        draw_rect(screen, x - body_width - arm_width // 2, y + 10 , arm_width, arm_height, HAND)  # Tay trái
        draw_rect(screen, x + body_width - arm_width // 2, y + 10, arm_width, arm_height, HAND)  # Tay phải

        # Chân
        draw_rect(screen, x - leg_width - 2, y + head_radius + body_height, leg_width, leg_height, CYAN)  # Chân trái
        draw_rect(screen, x + 1, y + head_radius + body_height, leg_width, leg_height, CYAN)  # Chân phải
'''
# Vòng lặp chính
running = True
while running:
    screen.fill(WHITE)

    # Tính góc tay vẫy
    time_ms = pygame.time.get_ticks()
    swing_angle = 90 * math.sin(time_ms * 0.005)

    draw_person(screen, 200, 100, scale=1.0, arm_angle=swing_angle)

    pygame.display.flip()
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
sys.exit()
'''