#pylint: disable=all
import pygame

pygame.init()

'''
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
'''

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PINK = (255, 105, 180)
YELLOW = (255, 255, 0)
RED = (255, 48, 48)
GRAY = (128, 128, 128)

def draw_hello_kitty(screen, x, y, scale):

    # Vẽ đầu
    pygame.draw.ellipse(screen, WHITE, (x - 100 * scale, y - 80 * scale, 200 * scale, 160 * scale))
    pygame.draw.ellipse(screen, GRAY, (x - 100 * scale, y - 80 * scale, 200 * scale, 160 * scale), width=2)

    # Vẽ mắt 
    pygame.draw.ellipse(screen, GRAY, (x - 50 * scale, y - 30 * scale, 20 * scale, 30 * scale))
    pygame.draw.ellipse(screen, GRAY, (x + 20 * scale, y - 30 * scale, 20 * scale, 30 * scale))
    
    #Vẽ miệng
    pygame.draw.circle(screen, RED, (x + 2 * scale, y + 40 * scale), 10 * scale)

    # Vẽ mũi
    pygame.draw.ellipse(screen, YELLOW, (x - 10 * scale, y, 20 * scale, 15 * scale))

    # Vẽ râu 
    for i in range(-1, 2):
        pygame.draw.line(screen, GRAY, (x - 70 * scale, y + i * 10 * scale), (x - 120 * scale, y + i * 20 * scale), width=2)
        pygame.draw.line(screen, GRAY, (x + 70 * scale, y + i * 10 * scale), (x + 120 * scale, y + i * 20 * scale), width=2)

    # Vẽ nơ 
    pygame.draw.circle(screen, PINK, (x - 90 * scale, y - 70 * scale), 20 * scale)
    pygame.draw.circle(screen, PINK, (x - 60 * scale, y - 90 * scale), 20 * scale)
    pygame.draw.ellipse(screen, PINK, (x - 85 * scale, y - 80 * scale, 30 * scale, 20 * scale))

'''
running = True
while running:
    screen.fill(WHITE)  # Làm sạch màn hình
    draw_hello_kitty(300, 200, 1)  # Vẽ mặt Hello Kitty
    pygame.display.flip()  # Cập nhật màn hình

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
'''