# pylint: disable=all
import pygame
import button
import csv

pygame.init()

clock = pygame.time.Clock()
FPS = 60

# Cửa sổ game
SCREEN_WID = 600
SCREEN_HEI = 450
LOWER_MARGIN = 100
SIDE_MARGIN = 300

Screen = pygame.display.set_mode((SCREEN_WID + SIDE_MARGIN, SCREEN_HEI + LOWER_MARGIN))
pygame.display.set_caption('MAP')

# Cấu hình map
ROWS = 16
MAX_COLS = 150
TILE_SIZE = SCREEN_HEI // ROWS
TILE_TYPES = 38
level = 0
current_tile = 0
scroll_left = False
scroll_right = False
scroll = 0
scroll_speed = 1

# Scroll danh sách tile
tile_scroll = 0
tile_scroll_direction = 0
tile_scroll_speed = 5

# Load ảnh bg
bg1_img = pygame.image.load('map1/2.Background/Layers/1.png').convert_alpha()
bg2_img = pygame.image.load('map1/2.Background/Layers/2.png').convert_alpha()
bg3_img = pygame.image.load('map1/2.Background/Layers/3.png').convert_alpha()
bg4_img = pygame.image.load('map1/2.Background/Layers/4.png').convert_alpha()
bg5_img = pygame.image.load('map1/2.Background/Layers/5.png').convert_alpha()

img_list = []
for x in range(TILE_TYPES):
    img = pygame.image.load(f'map1/item/Tile_{x}.png').convert_alpha()
    img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
    img_list.append(img)

save_img = pygame.image.load('image/save_btn.png').convert_alpha()
load_img = pygame.image.load('image/load_btn.png').convert_alpha()

# Màu
GREEN = (144, 201, 120)
WHITE = (255, 255, 255)
RED = (200, 25, 25)
font = pygame.font.SysFont('Futura', 30)

# Tạo map trống
world_data = []
for row in range(ROWS):
    r = [-1] * MAX_COLS
    world_data.append(r)

# Đặt nền đất
for tile in range(0, MAX_COLS):
    world_data[ROWS - 1][tile] = 0

def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    Screen.blit(img, (x, y))

def draw_bg():
    Screen.fill(GREEN)
    bg_imgs = []
    for bg in [bg1_img, bg2_img, bg3_img, bg4_img, bg5_img]:
        ratio = SCREEN_HEI / bg.get_height()
        scaled_bg = pygame.transform.scale(bg, (int(bg.get_width() * ratio), SCREEN_HEI))
        bg_imgs.append(scaled_bg)

    for x in range(0, MAX_COLS * TILE_SIZE, bg_imgs[0].get_width()):
        Screen.blit(bg_imgs[0], (x - scroll * 0.5, 0))
        Screen.blit(bg_imgs[1], (x - scroll * 0.6, 0))
        Screen.blit(bg_imgs[2], (x - scroll * 0.7, 0))
        Screen.blit(bg_imgs[3], (x - scroll * 0.8, 0))
        Screen.blit(bg_imgs[4], (x - scroll * 0.9, 0))

def draw_grid():
    for c in range(MAX_COLS + 1):
        pygame.draw.line(Screen, WHITE, (c * TILE_SIZE - scroll, 0), (c * TILE_SIZE - scroll, SCREEN_HEI))
    for c in range(ROWS + 1):
        pygame.draw.line(Screen, WHITE, (0, c * TILE_SIZE), (SCREEN_WID, c * TILE_SIZE))

def draw_world():
    for y, row in enumerate(world_data):
        for x, tile in enumerate(row):
            if tile >= 0:
                Screen.blit(img_list[tile], (x * TILE_SIZE - scroll, y * TILE_SIZE))

# Tạo button lưu / load
save_button = button.Button(SCREEN_WID // 2, SCREEN_HEI + LOWER_MARGIN - 50, save_img, 1)
load_button = button.Button(SCREEN_WID // 2 + 200, SCREEN_HEI + LOWER_MARGIN - 50, load_img, 1)

# Tạo danh sách tile button
button_list = []
button_col = 0
button_row = 0
for i in range(len(img_list)):
    x = SCREEN_WID + (75 * button_col) + 50
    y = 75 * button_row + 50
    tile_button = button.Button(x, y, img_list[i], 1)
    button_list.append(tile_button)
    button_col += 1
    if button_col == 3:
        button_row += 1
        button_col = 0

run = True
while run:
    clock.tick(FPS)

    draw_bg()
    draw_grid()
    draw_world()
    draw_text(f'level: {level}', font, WHITE, 10, SCREEN_HEI + LOWER_MARGIN - 90)
    draw_text('Press UP or DOWN to change level', font, WHITE, 10, SCREEN_HEI + LOWER_MARGIN - 70)

    # Nút SAVE/LOAD
    if save_button.draw(Screen):
        with open(f'level{level}_data.csv', 'w', newline='') as csvfile:
            writer = csv.writer(csvfile, delimiter=',')
            for row in world_data:
                writer.writerow(row)

    if load_button.draw(Screen):
        scroll = 0
        with open(f'level{level}_data.csv', newline='') as csvfile:
            reader = csv.reader(csvfile, delimiter=',')
            for x, row in enumerate(reader):
                for y, tile in enumerate(row):
                    world_data[x][y] = int(tile)

    # Gạch bên phải
    pygame.draw.rect(Screen, GREEN, (SCREEN_WID, 0, SIDE_MARGIN, SCREEN_HEI))

    # Vẽ danh sách tile có scroll
    button_count = 0
    for i, button in enumerate(button_list):
        button.rect.y = button.original_y + tile_scroll  # cập nhật y theo scroll
        if button.draw(Screen):
            current_tile = i

    pygame.draw.rect(Screen, RED, button_list[current_tile].rect, 3)

    # Scroll bản đồ
    if scroll_left and scroll > 0:
        scroll -= 5 * scroll_speed
    if scroll_right and scroll < (MAX_COLS * TILE_SIZE) - SCREEN_WID:
        scroll += 5 * scroll_speed

    # Thêm item vào map
    pos = pygame.mouse.get_pos()
    x = (pos[0] + scroll) // TILE_SIZE
    y = pos[1] // TILE_SIZE

    if pos[0] < SCREEN_WID and pos[1] < SCREEN_HEI:
        if pygame.mouse.get_pressed()[0] == 1:
            if world_data[y][x] != current_tile:
                world_data[y][x] = current_tile
        if pygame.mouse.get_pressed()[2] == 1:
            world_data[y][x] = -1

    # Scroll danh sách tile
    tile_scroll += tile_scroll_direction * tile_scroll_speed
    max_scroll = max(0, (button_row + 1) * 75 - SCREEN_HEI + 50)
    tile_scroll = max(-max_scroll, min(0, tile_scroll))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                level += 1
            if event.key == pygame.K_DOWN and level > 0:
                level -= 1
            if event.key == pygame.K_LEFT:
                scroll_left = True
            if event.key == pygame.K_RIGHT:
                scroll_right = True
            if event.key == pygame.K_RSHIFT:
                scroll_speed = 5
            if event.key == pygame.K_w:
                tile_scroll_direction = 1
            if event.key == pygame.K_s:
                tile_scroll_direction = -1

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                scroll_left = False
            if event.key == pygame.K_RIGHT:
                scroll_right = False
            if event.key == pygame.K_RSHIFT:
                scroll_speed = 1
            if event.key == pygame.K_w or event.key == pygame.K_s:
                tile_scroll_direction = 0

    pygame.display.update()

pygame.quit()
