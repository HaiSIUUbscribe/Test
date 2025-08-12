import pygame

class Button():
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.original_y = y
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw(self, surface):
        action = False
        # Lấy vị trí chuột
        pos = pygame.mouse.get_pos()

        # Kiểm tra nếu chuột nằm trong vùng nút
        if self.rect.collidepoint(pos):
            # Nếu nhấn chuột trái
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                action = True
        # Reset nếu chuột không nhấn
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        # Vẽ nút lên màn hình
        surface.blit(self.image, (self.rect.x, self.rect.y))

        return action
