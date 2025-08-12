#pylint: disable=all
import pygame

pygame.init()

'''
surface = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Kuromi")
clock = pygame.time.Clock()
'''
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PINK = (255, 105, 180)
GRAY = (128, 128, 128)
YELLOW = (255, 255, 0)
RED = (255, 48, 48)
MOI = (130,130,130) 
MAT = (79, 79, 79)

def draw_kuromi(surface,x, y, scale):
    # Vẽ đầu 
    pygame.draw.ellipse(surface, WHITE, (x - 100 * scale, y - 80 * scale, 200 * scale, 160 * scale))
    pygame.draw.ellipse(surface, BLACK, (x - 100 * scale, y - 80 * scale, 200 * scale, 160 * scale), width=2)

    # Vẽ mắt 
    pygame.draw.ellipse(surface, MAT, (x - 50 * scale, y - 30 * scale, 20 * scale, 30 * scale))
    pygame.draw.ellipse(surface, MAT, (x + 30 * scale, y - 30 * scale, 20 * scale, 30 * scale))

    # Vẽ mũi 
    pygame.draw.polygon(surface, PINK, [(x, y), (x - 10 * scale, y + 10 * scale), (x + 10 * scale, y + 10 * scale)])
    pygame.draw.circle(surface, RED, (x, y + 40 * scale), 10 * scale)
    pygame.draw.circle(surface, MOI, (x, y + 40 * scale), 10 * scale, width=2)

    # Vẽ tai 
    pygame.draw.polygon(surface, GRAY, [(x - 100 * scale, y - 80 * scale), (x - 150 * scale, y - 150 * scale), (x - 50 * scale, y - 80 * scale)])
    pygame.draw.polygon(surface, GRAY, [(x + 100 * scale, y - 80 * scale), (x + 150 * scale, y - 150 * scale), (x + 50 * scale, y - 80 * scale)])

    # Vẽ nơ 
    pygame.draw.circle(surface, PINK, (x - 90 * scale, y - 70 * scale), 20 * scale)
    pygame.draw.circle(surface, PINK, (x - 60 * scale, y - 90 * scale), 20 * scale)
    pygame.draw.ellipse(surface, PINK, (x - 85 * scale, y - 80 * scale, 30 * scale, 20 * scale))
    
    pygame.draw.circle(surface, PINK, (x + 90 * scale, y - 70 * scale), 20 * scale)
    pygame.draw.circle(surface, PINK, (x + 60 * scale, y - 90 * scale), 20 * scale)
    pygame.draw.ellipse(surface, PINK, (x + 55 * scale, y - 80 * scale, 30 * scale, 20 * scale))
'''
# Vòng lặp chính
running = True
while running:
    surface.fill(WHITE)  # Làm sạch màn hình
    draw_kuromi(300, 200, 1)  # Vẽ mặt Kuromi
    pygame.display.flip()  # Cập nhật màn hình

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
'''