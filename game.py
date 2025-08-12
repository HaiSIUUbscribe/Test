# pylint: disable=all
import pygame
import os
import random
import csv
import button
from pygame import mixer
pygame.init()
mixer.init()

# Kích thước màn hình
screen_wid = 800
screen_hei = int(screen_wid * 0.8)
screen = pygame.display.set_mode((screen_wid, screen_hei))
pygame.display.set_caption('KONCHA')
pygame.display.set_icon(pygame.image.load('image/Icon.png').convert_alpha())

# Cài đặt FPS
clock = pygame.time.Clock()
FPS = 60

# Màu nền
BG = (144, 201, 120)
RED = (255,0,0)
WHITE = (255,255,255)
GREEN = (0,255,0)
BLACK = (0,0,0)
YELLOW = (255, 255, 0)

#Biến variable
Gravity= 0.75
SCROLL_THRESH = 200
ROWS = 16
COLS = 150
TILE_SIZE = screen_hei // ROWS
TILE_TYPES = 38 # Số loại tile
screen_scroll = 0
bg_scroll = 0
level = 1
start_game = False
start_intro = False
MAX_LEVELS = 3
screen_congratulations = False
boss_defeated = False
show_tutorial = False


#Button menu
start_img = pygame.image.load('image/start_btn.png').convert_alpha()
exit_img = pygame.image.load('image/exit_btn.png').convert_alpha()
restart_img = pygame.image.load('image/restart_btn.png').convert_alpha()
back_img = pygame.image.load('image/back_btn.png').convert_alpha()
quit_img = pygame.image.load('image/quit_btn.png').convert_alpha()
tutorial_img = pygame.image.load('image/tutorial_btn.png').convert_alpha()
close_img = pygame.image.load('image/close_btn.png').convert_alpha()

# Background
bg1_img = pygame.image.load('map1/2.Background/Layers/1.png').convert_alpha()
bg2_img = pygame.image.load('map1/2.Background/Layers/2.png').convert_alpha()
bg3_img = pygame.image.load('map1/2.Background/Layers/3.png').convert_alpha()
bg4_img = pygame.image.load('map1/2.Background/Layers/4.png').convert_alpha()
bg5_img = pygame.image.load('map1/2.Background/Layers/5.png').convert_alpha()

bg_resume = pygame.image.load('image/BG_resume.png').convert_alpha()
bg_resume = pygame.transform.scale(bg_resume, (screen_wid, screen_hei))
bg_tutorial = pygame.image.load('image/BG_tutorial.png').convert_alpha()
bg_tutorial = pygame.transform.scale(bg_tutorial, (screen_wid, screen_hei))
#Các tile trong danh dách
img_list = []
for x in range(TILE_TYPES):
    img = pygame.image.load(f'map1/item/Tile_{x}.png')
    img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
    img_list.append(img)
#Bullet
bullet_img = pygame.image.load('image/bullet.png').convert_alpha()
bullet_img = pygame.transform.scale(bullet_img, (30, 30))
#Grenade
grenade_img = pygame.image.load('image/grenade.png').convert_alpha()
grenade_img = pygame.transform.scale(grenade_img, (8, 10))
#Vật phẩm
heal_box_img = pygame.image.load('image/item/heal_item.png').convert_alpha()
heal_box_img = pygame.transform.scale(heal_box_img, (50, 50))
ammo_box_img = pygame.image.load('image/item/ammo_item.png').convert_alpha()
ammo_box_img = pygame.transform.scale(ammo_box_img, (40, 40))
grenade_box_img = pygame.image.load('image/item/grenade_item.png').convert_alpha()
grenade_box_img = pygame.transform.scale(grenade_box_img, (25, 25))
item_boxes = {'Health' : heal_box_img, 'Ammo' : ammo_box_img, 'Grenade' : grenade_box_img }

# Biến di chuyển
move_left = False
move_right = False
shoot = False
grenade = False
grenade_thrown = False

#Tải âm thanh
pygame.mixer.music.load('audio/music97.mp3')
pygame.mixer.music.set_volume(0.8)  # Giảm âm lượng nhạc nền
pygame.mixer.music.play(-1, 0.0, 5000)  # Phát nhạc nền lặp lại
jump_fx = pygame.mixer.Sound('audio/jump.wav')
jump_fx.set_volume(0.5)  
hurt_fx = pygame.mixer.Sound('audio/hurt.wav')
hurt_fx.set_volume(0.5)
grenade_fx = pygame.mixer.Sound('audio/grenade.wav')
grenade_fx.set_volume(0.5)
shoot_fx = pygame.mixer.Sound('audio/shoot.wav')
shoot_fx.set_volume(0.5)
hurt_fx = pygame.mixer.Sound('audio/hurt.wav')
hurt_fx.set_volume(0.8)
hurt_enemy_fx = pygame.mixer.Sound('audio/hurt_enemy.wav')
hurt_enemy_fx.set_volume(0.8)
attack_fx = pygame.mixer.Sound('audio/attack.wav')
attack_fx.set_volume(0.5)

# Tạo nút
start_button = button.Button(screen_wid // 2 - 80, screen_hei // 2 + 10 , start_img, 0.8)
tutotial_button = button.Button(screen_wid // 2 - 100, screen_hei // 2 + 80, tutorial_img, 1)
exit_button = button.Button(screen_wid // 2 - 80, screen_hei // 2 + 200, exit_img, 0.8)
restart_button = button.Button(screen_wid // 2 - 100, screen_hei // 2, restart_img, 1)
exit2_button = button.Button(screen_wid // 2 - 50, screen_hei // 2 + 150, exit_img, 1)
back_button = button.Button(screen_wid // 2 - 210, screen_hei // 2 + 50, back_img, 1)
quit_button = button.Button(screen_wid // 2 + 24, screen_hei // 2 + 60, quit_img, 0.95)
close_button = button.Button(screen_wid // 2 - 100, screen_hei // 2 - 320, close_img, 1)

font = pygame.font.SysFont('Futura', 20)
font2 = pygame.font.SysFont('Impact', 40) 
font3 = pygame.font.SysFont('Futura', 18) 

def draw_bg():
    screen.fill(BG)
    #pygame.draw.line(screen, RED, (0,300),(screen_wid,300))
    bg_imgs = []
    for bg in [bg1_img, bg2_img, bg3_img, bg4_img, bg5_img]:
        ratio = screen_hei / bg.get_height()
        scaled_bg = pygame.transform.scale(bg, (int(bg.get_width() * ratio), screen_hei))
        bg_imgs.append(scaled_bg)

    for x in range(0, COLS * TILE_SIZE, bg_imgs[0].get_width()):
        screen.blit(bg_imgs[0], (x - bg_scroll * 0.5, 0))
        screen.blit(bg_imgs[1], (x - bg_scroll * 0.6, 0))
        screen.blit(bg_imgs[2], (x - bg_scroll * 0.7, 0))
        screen.blit(bg_imgs[3], (x - bg_scroll * 0.8, 0))
        screen.blit(bg_imgs[4], (x - bg_scroll * 0.9, 0))  
    
def draw_text(text, font, text_col, x,y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x,y))

def reset_level():
    enemy_group.empty()  
    bullet_group.empty()  
    grenade_group.empty()  
    explosion_group.empty()  
    item_box_group.empty()  
    decoration_group.empty()  
    trap_group.empty()  
    exit_group.empty() 
    # Tạo lại world_data
    data = []
    for row in range(ROWS):
        r = [-1] * COLS
        data.append(r)
    return data
        
def draw_congratulations():
    # Vẽ nền cho cửa sổ chúc mừng
    pygame.draw.rect(screen, (0, 0, 0), (screen_wid // 4, screen_hei // 4, screen_wid // 2, screen_hei // 2))
    pygame.draw.rect(screen, (255, 255, 255), (screen_wid // 4, screen_hei // 4, screen_wid // 2, screen_hei // 2), 5)
    
    # Hiển thị văn bản chúc mừng
    draw_text("Congratulations!", font, (255, 255, 255), screen_wid // 2 - 60, screen_hei // 2 - 50)
    draw_text("You defeated the boss!", font, (255, 255, 255), screen_wid // 2 - 80, screen_hei // 2)
    
    # Hiển thị nút "Back"
    if back_button.draw(screen):
        return True
    if quit_button.draw(screen):
        pygame.quit()
        exit()
    return False

def draw_tutorial():
    screen.blit(bg_tutorial, (0, 0))
    draw_text("A: RIGHT", font2, WHITE, screen_wid // 2 - 250, screen_hei // 2 - 100)
    draw_text("D: LEFT", font2, WHITE, screen_wid // 2 - 250, screen_hei // 2)
    draw_text("W: JUMP", font2, WHITE, screen_wid // 2 - 250, screen_hei // 2 + 100)
    draw_text("SPACE: SHOOT", font2, WHITE, screen_wid // 2 + 120, screen_hei // 2 - 100)
    draw_text("B: GRENADES", font2, WHITE, screen_wid // 2 + 120, screen_hei // 2)
    draw_text("J: ATTACK", font2, WHITE, screen_wid // 2 + 120, screen_hei // 2 + 100)
    if close_button.draw(screen):
        return True
    return False
# Lớp Soldier
class Soldier(pygame.sprite.Sprite):
    def __init__(self, char_type, x, y, scale, speed, ammo, grenades):
        super().__init__()
        self.alive = True
        self.char_type = char_type
        self.speed = speed
        self.ammo = ammo
        self.start_ammo = ammo
        self.shoot_cooldown = 0
        self.attack_cooldown = 0
        self.grenades = grenades
        self.start_grenades = grenades
        self.health = 100
        self.max_health = self.health
        self.direction = 1
        self.vel_y = 0
        self.jump = False
        self.in_air = True
        self.flip = False
        self.hurt_timer = 0
        self.blink_timer = 0
        self.animation_list = []
        self.frame_index = 0
        self.action = 0
        self.update_time = pygame.time.get_ticks()
        #Tạo biến ai
        self.move_counter = 0
        self.vision = pygame.Rect(0,0,150,20)
        self.idling = False
        self.idling_counter = 0

        #Tải các hành động cho player:
        animation_type = ['idle','walk','jump','dead','hurt','shoot','attack']
        for animation in animation_type:
            tmp_list = []
            # Đếm số ảnh có trong folder
            character= f'image/{animation}_{char_type}'
            num_frames = len(os.listdir(character))
            for i in range(num_frames):
                img = pygame.image.load(f'{character}/frame_{i}.png').convert_alpha()
                img = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
                tmp_list.append(img)
            self.animation_list.append(tmp_list)
                
        # Gán hình ảnh đầu tiên
        self.img = self.animation_list[self.action][self.frame_index]
        self.rect = self.img.get_rect()
        self.rect.center = (x, y)
        self.width = self.img.get_width()
        self.height = self.img.get_height()
        
    def update(self):
        self.update_animation()
        self.check_alive()
        # Set cooldown
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        #set attack cooldown
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        # Set hurt cooldown
        if self.hurt_timer > 0:
            self.hurt_timer -= 1
        if self.blink_timer > 0:
            self.blink_timer -= 1
            
    def move(self, left, right):
        screen_scroll = 0
        dx = 0
        dy = 0
        if left:
            dx = -self.speed
            self.flip = True
            self.direction = -1
        if right:
            dx = self.speed
            self.flip = False
            self.direction = 1

        # Xử lý nhảy
        if self.jump == True and self.in_air == False:
            self.vel_y = -15
            self.jump = False
            self.in_air = True

        # Áp dụng trọng lực
        self.vel_y += Gravity
        if self.vel_y > 10:
            self.vel_y = 10  # Giới hạn tốc độ rơi
        dy += self.vel_y

        # Kiểm tra va chạm
        for tile in world.obstacle_list:
            # Kiểm tra va chạm với tile
            if tile[1].colliderect(self.rect.x + dx, self.rect.y, self.width, self.height):
                dx = 0  # Không di chuyển ngang nếu va chạm
                if self.char_type == 'enemy':
                    self.direction *= -1
                    self.move_counter = 0  # Reset move counter khi va chạm với tile
            # Kiểm tra va chạm với tile phía dưới
            if tile[1].colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
                # Nếu va chạm phía dưới
                if self.vel_y < 0:
                    self.vel_y = 0  # Không rơi xuống
                    dy = tile[1].bottom - self.rect.top  # Đặt vị trí trên cùng của nhân vật bằng với đáy của tile
                # Nếu va chạm phía trên
                elif self.vel_y >=0:
                    self.vel_y = 0  # Không di chuyển lên trên
                    self.in_air = False  # Đặt trạng thái không ở trên không
                    dy = tile[1].top - self.rect.bottom  # Đặt vị trí dưới cùng của nhân vật bằng với đỉnh của tile
                
        # Kiểm tra va chạm với bẫy
        if pygame.sprite.spritecollide(self, trap_group, False):
            self.health = 0
            hurt_fx.play()
        # Kiểm tra khi rơi xuống vực
        if self.rect.bottom > screen_hei:
            self.health = 0
            hurt_fx.play()
        # Kiểm tra va chạm với cửa ra
        level_complete = False
        if pygame.sprite.spritecollide(self, exit_group, False):
            level_complete = True    
        #Kiểm tra ra khỏi màn hình
        if self.char_type == 'player':
            if self.rect.left + dx < 0 or self.rect.right + dx > screen_wid:
                dx = 0
        # Cập nhật vị trí
        if 0 <= self.rect.left + dx <= screen_wid - self.rect.width:
            self.rect.x += dx
            self.rect.y += dy
        # update scroll dựa trên vị trí nhân vật
        if self.char_type == 'player':
            if (self.rect.right > screen_wid - SCROLL_THRESH and bg_scroll < (world.level_length * TILE_SIZE)- screen_wid) or (self.rect.left < SCROLL_THRESH and bg_scroll > abs(dx)):
                self.rect.x -= dx
                screen_scroll = -dx
        return screen_scroll, level_complete 

    def shoot(self):
        if self.shoot_cooldown == 0 and self.ammo > 0:
            self.shoot_cooldown = 30
            Bullet = bullet(self.rect.centerx + (-0.1 * self.rect.size[0] * self.direction), self.rect.centery, self.direction,self)
            bullet_group.add(Bullet)
            #Giảm số đạn
            self.ammo -=1
            shoot_fx.play()
            
    def attack(self):
        if self.attack_cooldown == 0 and self.action != 6:
            self.update_action(6)  # Chuyển sang hành động "attack"
            attack_fx.play()
            self.attack_cooldown = 30
            attack_range = pygame.Rect(self.rect.centerx - (2 * TILE_SIZE), self.rect.y, 3 * TILE_SIZE, self.rect.height)
            #pygame.draw.rect(screen, RED, attack_range, 3)  # Vẽ vùng tấn công (chỉ để kiểm tra)
            for enemy in enemy_group:
                if attack_range.colliderect(enemy.rect) and enemy.alive:
                    enemy.health -= 30  # Gây sát thương cho kẻ thù
                    enemy.update_action(4)  # Chuyển sang trạng thái "hurt"
                    hurt_enemy_fx.play()
    
    def ai(self):
        if self.alive and player.alive:
            if self.idling == False and random.randint(1,200) == 1:
                self.update_action(0)
                self.idling = True
                self.idling_counter = 50
            # Kiểm tra ai phát hiện player
            if self.vision.colliderect(player.rect):
                self.update_action(5)  # Chuyển sang hành động 'shoot'
                self.shoot()
            else:
                if self.idling == False:
                    # Di chuyển theo hướng hiện tại
                    if self.direction == 1:
                        ai_move_right = True
                    else:
                        ai_move_right = False
                    ai_move_left = not ai_move_right
                    self.move(ai_move_left, ai_move_right)
                    self.update_action(1)
                    # Cập nhật bộ đếm di chuyển và vùng nhìn thấy
                    self.move_counter += 1
                    self.vision.center = (self.rect.centerx + 75 * self.direction, self.rect.centery)
                     # Đổi hướng nếu di chuyển đủ xa
                    if self.move_counter > TILE_SIZE:
                        self.direction *= -1
                        self.move_counter *= -1
                else:
                     # Giảm bộ đếm "idling"
                    self.idling_counter -= 1
                    if self.idling_counter <= 0:
                        self.idling = False
        # scroll
        self.rect.x += screen_scroll            

    def update_animation(self):
        if self.action == 6:
            animation_cooldown = 80
        else:
            animation_cooldown = 100
        # Cập nhật frame
        self.img = self.animation_list[self.action][self.frame_index]
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1

        # Reset frame_index khi đạt đến cuối animation
        if self.frame_index >= len(self.animation_list[self.action]):
            if self.action == 3:
                self.frame_index = len(self.animation_list[self.action]) - 1
            elif self.action == 6:
                self.update_action(0)  # Quay lại hành động idle sau khi tấn công
            else:
                self.frame_index = 0
    
    def update_action(self, new_action):
        #Kiểm tra action
        if self.action != new_action:
            self.action = new_action
            #cập nhật action
            self.frame_index = 0
            self.update_time = pygame.time.get_ticks()
            
    def check_alive(self):
            if self.health <= 0:
                self.health = 0
                self.speed = 0
                self.alive = False
                self.update_action(3)
    
    def draw(self):
        if self.blink_timer == 0 or (pygame.time.get_ticks() // 100) % 2 == 0:
            screen.blit(pygame.transform.flip(self.img, self.flip, False), self.rect)
        #pygame.draw.rect(screen, RED, self.rect, 1) 
  
# Lớp Boss      
class Boss(Soldier):
    def __init__(self, char_type, x, y, scale, speed, ammo, grenades):
        super().__init__(char_type, x, y, scale, speed, ammo, grenades)
        self.health = 500  # Máu cao hơn
        self.max_health = self.health
        self.attack_cooldown = 0
        self.special_attack_cooldown = 0  # Thời gian hồi chiêu cho tấn công đặc biệt

    def special_attack(self):
        if self.special_attack_cooldown == 0:
            self.special_attack_cooldown = 100  # Đặt thời gian hồi chiêu
            self.update_action(6)
            attack_fx.play()
            # Tạo một vùng tấn công lớn hơn
            attack_range = pygame.Rect(self.rect.centerx - (3 * TILE_SIZE), self.rect.y, 4 * TILE_SIZE, self.rect.height)
            #pygame.draw.rect(screen, RED, attack_range, 1)  # Vẽ vùng tấn công (chỉ để kiểm tra)
            if player.rect.colliderect(attack_range):
                player.health -= 30  # Gây sát thương lớn cho người chơi
                hurt_fx.play()

    def ai(self):
        if self.alive and player.alive:
            if self.idling == False and random.randint(1, 200) == 1:
                self.update_action(0)
                self.idling = True
                self.idling_counter = 50
            # Kiểm tra nếu boss phát hiện player
            if self.vision.colliderect(player.rect):
                 # Kiểm tra khoảng cách giữa boss và player
                distance_to_player = abs(self.rect.centerx - player.rect.centerx)
                if distance_to_player < 30: 
                    if self.special_attack_cooldown == 0: 
                        self.special_attack()
                        player.update_action(4) 
                else: 
                    self.update_action(5)  
                    self.shoot()
            else:
                if self.idling == False:
                    # Di chuyển theo hướng hiện tại
                    if self.direction == 1:
                        ai_move_right = True
                    else:
                        ai_move_right = False
                    ai_move_left = not ai_move_right
                    self.move(ai_move_left, ai_move_right)
                    self.update_action(1)
                    # Cập nhật bộ đếm di chuyển và vùng nhìn thấy
                    self.move_counter += 1
                    self.vision.center = (self.rect.centerx + 75 * self.direction, self.rect.centery)
                    # Đổi hướng nếu di chuyển đủ xa
                    if self.move_counter > TILE_SIZE:
                        self.direction *= -1
                        self.move_counter *= -1
                else:
                    # Giảm bộ đếm "idling"
                    self.idling_counter -= 1
                    if self.idling_counter <= 0:
                        self.idling = False
        # Giảm thời gian hồi chiêu
        if self.special_attack_cooldown > 0:
            self.special_attack_cooldown -= 1
        # scroll
        self.rect.x += screen_scroll 
        
    def draw_health_bar(self):
        pygame.draw.rect(screen, RED, (self.rect.x, self.rect.y - 10, self.rect.width, 5))
        pygame.draw.rect(screen, GREEN, (self.rect.x, self.rect.y - 10, int(self.rect.width * (self.health / self.max_health)), 5))  
        draw_text('Long_<3_PL',font3,YELLOW , self.rect.x, self.rect.y - 30)
        
    def update(self):
        super().update()
        if self.special_attack_cooldown > 0:
            self.special_attack_cooldown -= 1
        if self.health <= 0:
            self.alive = False
        else:
            self.alive = True
            
class World():
    def __init__(self):
        self.obstacle_list = []
        
    def process_data(self,data):
        self.level_length = len(data[0])
        for y, row in enumerate(data):
            for x, tile in enumerate(row):
                if tile >=0:
                    img = img_list[tile]
                    img_rect = img.get_rect()
                    img_rect.x = x * TILE_SIZE
                    img_rect.y = y * TILE_SIZE
                    tile_data = (img, img_rect)
                    if tile >= 0 and tile <= 12:
                        self.obstacle_list.append(tile_data)
                    elif tile >=13 and tile <= 26:
                        decoration = Decoration(img, x * TILE_SIZE, y * TILE_SIZE)# đồ trang trí
                        decoration_group.add(decoration)
                    elif tile >= 33 and tile <= 36:
                        trap = Trap(img, x * TILE_SIZE, y * TILE_SIZE) # bẫy
                        trap_group.add(trap)
                    elif tile == 31:
                        player = Soldier('player', x * TILE_SIZE, y * TILE_SIZE, 0.75, 5, 20,5)
                        health_bar = HealthBar(10,10, player.health, player.health)
                    elif tile == 27:
                        enemy = Soldier('enemy', x * TILE_SIZE, y * TILE_SIZE, 0.75, 2, 30, 0)
                        enemy_group.add(enemy)
                    elif tile == 37:
                        boss = Boss('boss', x * TILE_SIZE, y * TILE_SIZE, 1, 5, 100, 0)
                        enemy_group.add(boss)
                    elif tile == 28:
                        item_box = ItemBox('Ammo',x * TILE_SIZE, y* TILE_SIZE)
                        item_box_group.add(item_box)
                    elif tile == 29:
                        item_box = ItemBox('Grenade',x * TILE_SIZE, y* TILE_SIZE)
                        item_box_group.add(item_box)
                    elif tile == 30:
                        item_box = ItemBox('Health',x * TILE_SIZE, y* TILE_SIZE)
                        item_box_group.add(item_box)
                    elif tile == 32:
                        exit = Exit(img,x * TILE_SIZE, y* TILE_SIZE) # exit
                        exit_group.add(exit)
        return player, health_bar
    
    def draw(self):
        for tile in self.obstacle_list:
            tile[1][0] += screen_scroll  # Cập nhật vị trí tile theo scroll
            screen.blit(tile[0], tile[1])
        # Vẽ các item box
        #item_box_group.draw(screen)
                    
class Decoration(pygame.sprite.Sprite):
    def __init__(self, img, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = img
        self.rect = self.image.get_rect()
        self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))
    def update(self):
        self.rect.x += screen_scroll
        
class Trap(pygame.sprite.Sprite):
	def __init__(self, img, x, y):
		pygame.sprite.Sprite.__init__(self)
		self.image = img
		self.rect = self.image.get_rect()
		self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))

	def update(self):
		self.rect.x += screen_scroll
    
class Exit(pygame.sprite.Sprite):
    def __init__(self, img, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = img
        self.rect = self.image.get_rect()
        self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))
    def update(self):
        self.rect.x += screen_scroll        

class ItemBox(pygame.sprite.Sprite):
    def __init__(self, item_type,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.item_type = item_type
        self.image = item_boxes[self.item_type]
        self.rect = self.image.get_rect()
        self.rect.midtop =(x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))
        
    def update(self):
        #scroll
        self.rect.x += screen_scroll
        #Kiểm tra nhặt item
        if pygame.sprite.collide_rect(self,player):
            #Kiểm tra box item
            if self.item_type == 'Health':
                player.health += 25
                if player.health > player.max_health:
                    player.health = player.max_health
            elif self.item_type == 'Ammo':
                player.ammo += 15
            elif self.item_type == 'Grenade':
                player.grenades += 3
            self.kill() #Xoá item
 
class HealthBar():
    def __init__(self,x,y, health, max_health):
        self.x=x
        self.y=y
        self.health = health
        self.max_health = max_health
        
    def draw(self, health):
        #Cập nhật health
        self.health = health
        ratio = self.health / self.max_health
        pygame.draw.rect(screen, BLACK, (self.x - 2, self.y - 2, 154, 24))
        pygame.draw.rect(screen, RED, (self.x, self.y, 150, 20))
        pygame.draw.rect(screen, GREEN,(self.x, self.y, 150 * ratio, 20))
        
class bullet(pygame.sprite.Sprite):
    def __init__(self,x,y,direction,shooter):
        pygame.sprite.Sprite.__init__(self)
        self.speed = 10
        self.direction = direction
        self.image = bullet_img
        self.shooter = shooter
        self.rect = self.image.get_rect()
        if self.direction == -1:
            self.image = pygame.transform.flip(bullet_img, True, False)  # Lật ngang
        else: 
            self.image = bullet_img  # Không lật nếu bắn sang phải

        # Điều chỉnh vị trí viên đạn
        offset_x = 20  # Khoảng cách ngang từ nhân vật
        offset_y = 8  # Điều chỉnh độ cao viên đạn xuất phát
        
        if self.direction == 1:  # Bắn sang phải
            self.rect.midleft = (x + offset_x, y + offset_y)
        else:  # Bắn sang trái
            self.rect.midright = (x - offset_x, y + offset_y)

    def update(self):
        #Đạn di chuyển
        self.rect.x += (self.speed * self.direction) + screen_scroll
        #Xoá đạn khi ra khỏi màn hình
        if self.rect.right < 0 or self.rect.left > screen_wid:
            self.kill()
         # Kiểm tra va chạm với các tile   
        for tile in world.obstacle_list:
            if tile[1].colliderect(self.rect):
                self.kill()
                
        # Kiểm tra va chạm với player (nếu đạn không phải của player)
        if self.shooter != player and pygame.sprite.collide_rect(self, player):
            if player.alive:
                player.health -= 5
                player.update_action(4)
                hurt_fx.play()
                player.hurt_timer = 10
                player.blink_timer = 20
                self.kill()
                return
            
        # Kiểm tra va chạm với các enemy (nếu đạn là của player)
        if self.shooter == player:
            for enemy in enemy_group:
                if pygame.sprite.collide_rect(self, enemy):
                    if enemy.alive:
                        enemy.health -= 25
                        enemy.update_action(4)
                        hurt_enemy_fx.play()
                        enemy.hurt_timer = 10
                        self.kill()
                        return    

class Grenade(pygame.sprite.Sprite):
    def __init__(self,x,y,direction):
        pygame.sprite.Sprite.__init__(self)
        self.timer = 100
        self.vel_y = -11
        self.speed = 7
        self.direction = direction
        self.image = grenade_img
        self.rect = self.image.get_rect()
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        
        offset_x = 30 
        offset_y = 26  
        
        if self.direction == 1: 
            self.rect.midleft = (x + offset_x, y + offset_y)
        else: 
            self.rect.midright = (x - offset_x, y + offset_y)
            
    def update(self):
        self.vel_y += Gravity
        dx = self.direction * self.speed
        dy = self.vel_y
        
        for tile in world.obstacle_list:
            #Kiểm tra va chạm với tile
            if tile[1].colliderect(self.rect.x + dx, self.rect.y, self.rect.width, self.rect.height):
                self.direction *= -1
                dx = self.direction * self.speed
            # Kiểm tra va chạm với tile phía dưới
            if tile[1].colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
                # Nếu va chạm phía dưới
                self.speed = 0  
                if self.vel_y < 0:
                    self.vel_y = 0 
                    dy = tile[1].bottom - self.rect.top  
                # Nếu va chạm phía trên
                elif self.vel_y >=0:
                    self.vel_y = 0  
                    dy = tile[1].top - self.rect.bottom  

        #Kiểm tra lựu va chạm với tường    
        if self.rect.left + dx < 0 or self.rect.right + dx > screen_wid:
            self.direction *= -1
            dx = self.direction * self.speed
        self.rect.x += dx + screen_scroll
        self.rect.y += dy
        
        #Thời gian nổ
        self.timer -= 1
        if self.timer <=0:
            self.kill()
            grenade_fx.play()
            explosion = Explosion(self.rect.x, self.rect.y, 0.5)
            explosion_group.add(explosion)
        #Gây sát thương cho bất cứ ai
            if abs(self.rect.centerx - player.rect.centerx) < TILE_SIZE * 2 and abs(self.rect.centery - player.rect.centery) < TILE_SIZE * 2:
                hurt_fx.play()
                player.blink_timer = 20
                player.health -=50
            for enemy in enemy_group:
                if abs(self.rect.centerx - enemy.rect.centerx) < TILE_SIZE * 2 and abs(self.rect.centery - enemy.rect.centery) < TILE_SIZE * 2:
                    hurt_enemy_fx.play()
                    enemy.blink_timer = 20
                    enemy.health -=50
            
class Explosion(pygame.sprite.Sprite):
    def __init__(self,x,y, scale):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        for num in range(1,6):
            img = pygame.image.load(f'image/Explosion/exp{num}.png').convert_alpha()
            img = pygame.transform.scale(img, (int(img.get_width()* scale), int(img.get_height()* scale)))
            self.images.append(img)
        self.frame_index = 0
        self.image = self.images[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.counter = 0
        
    def update(self):
        #scroll
        self.rect.x += screen_scroll
        EXPLOSION_SPEED = 4
        self.counter += 1
        if self.counter >= EXPLOSION_SPEED:
            self.counter = 0
            self.frame_index +=1
            if self.frame_index >= len(self.images):
                self.kill()
            else: 
                self.image = self.images[self.frame_index]              

# Class screenfade
class ScreenFade():
    def __init__(self, direction, colour, speed):
        self.direction = direction
        self.colour = colour
        self.speed = speed
        self.fade_counter = 0
        self.death_time = 0
    def fade(self, player_dead):
        fade_complete = False
        self.fade_counter += self.speed
        
        if player_dead:
            self.death_time += 1
            
        if self.direction == 1:
            pygame.draw.rect(screen, self.colour, (0 - self.fade_counter, 0 , screen_wid // 2, screen_hei)) 
            pygame.draw.rect(screen, self.colour, (screen_wid // 2 + self.fade_counter, 0, screen_wid, screen_hei))
        if self.direction == 2:
            if self.death_time > 60:
                screen.blit(bg_resume, (0, 0))  
                overlay = pygame.Surface((screen_wid, screen_hei), pygame.SRCALPHA)
                overlay.fill(self.colour)  # Màu với độ trong suốt
                screen.blit(overlay, (0, 0))
                draw_text('GAME OVER', pygame.font.SysFont('impact', 60), WHITE, screen_wid // 2 - 100, screen_hei // 2 - 220)
            #pygame.draw.rect(screen, self.colour, (0, 0, screen_wid, 0 + self.fade_counter))
        if self.fade_counter >= screen_wid:
            fade_complete = True
        return fade_complete
    
intro_fade = ScreenFade(1, BLACK, 4)
dead_fade = ScreenFade(2, (0, 0, 0, 128), 10) 
#Tạo group bullet
bullet_group = pygame.sprite.Group()
grenade_group = pygame.sprite.Group()
explosion_group = pygame.sprite.Group()
enemy_group = pygame.sprite.Group()     
item_box_group = pygame.sprite.Group()
decoration_group = pygame.sprite.Group()
trap_group = pygame.sprite.Group()
exit_group = pygame.sprite.Group()

#Tạo list block trống
world_data = []
for row in range(ROWS):
    r = [-1] * COLS
    world_data.append(r)
#Load dữ liệu từ file csv
with open(f'level{level}_data.csv',newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for x,row in enumerate(reader):
        for y,tile in enumerate(row):
            world_data[x][y] = int(tile)

world = World()
player, health_bar = world.process_data(world_data)

# Vòng lặp chính
run = True
while run:
    clock.tick(FPS)
    if start_game == False and show_tutorial == False:
        #main menu
        start_bg = pygame.image.load('image/BG_start.png').convert_alpha()
        start_bg = pygame.transform.scale(start_bg, (screen_wid, screen_hei))
        screen.blit(start_bg, (0, 0))
        if start_button.draw(screen):
            start_game = True
            start_intro = True
        if tutotial_button.draw(screen):
            show_tutorial = True
            start_game = False
        if exit_button.draw(screen):
            run = False
    elif show_tutorial:
        if draw_tutorial():
            show_tutorial = False
    elif screen_congratulations:
        if draw_congratulations():
            screen_congratulations = False
            boss_defeated = False
            level = 1
            bg_scroll = 0
            start_intro = True
            # Reset lại dữ liệu màn chơi
            world_data = reset_level()
            with open(f'level{level}_data.csv', newline='') as csvfile:
                reader = csv.reader(csvfile, delimiter=',')
                for x, row in enumerate(reader):
                    for y, tile in enumerate(row):
                        world_data[x][y] = int(tile)

            world = World()
            player, health_bar = world.process_data(world_data)
    else:
        # Vẽ nền và nhân vật
        draw_bg()
        # Vẽ bản đồ
        world.draw()
        #Thanh máu
        health_bar.draw(player.health)
        #Số đạn
        draw_text(f'AMMO: {player.ammo}', font, WHITE, 10, 35)
        screen.blit(bullet_img, (30 + (x*10), 25))
        #Số lựu đạn
        draw_text(f'GRENADES: {player.grenades}', font, WHITE, 10, 50)
        for x in range(player.grenades):
            screen.blit(grenade_img, (110 + (x*15), 52))
            
        player.update()
        player.draw()
        
        # Kiểm tra trạng thái boss
        if level == MAX_LEVELS:
            boss_alive = any(isinstance(enemy, Boss) and enemy.alive for enemy in enemy_group)
            if not boss_alive and not boss_defeated:
                
                screen_congratulations = True
                boss_defeated = True
            
        for enemy in enemy_group:
            enemy.ai()
            enemy.update()
            enemy.draw()
            if isinstance(enemy, Boss):
                enemy.draw_health_bar()
        #Cập nhật và vẽ nhóm
        bullet_group.update()
        bullet_group.draw(screen)
        grenade_group.update()
        grenade_group.draw(screen)
        explosion_group.update()
        explosion_group.draw(screen)
        item_box_group.update()
        item_box_group.draw(screen)
        decoration_group.update()
        decoration_group.draw(screen)
        trap_group.update()
        trap_group.draw(screen)
        exit_group.update()
        exit_group.draw(screen)
        
        # Xử lý intro
        if start_intro == True:
            if intro_fade.fade(player_dead=False):
                start_intro = False
                intro_fade.fade_counter = 0
        # cập nhật hành động nv
        if player.alive:
            if shoot:
                player.shoot()
            # Ném lựu
            elif grenade and grenade_thrown == False and player.grenades >0:
                grenade = Grenade(player.rect.centerx + (0.05 * player.rect.size[0] * player.direction), player.rect.top, player.direction)
                grenade_group.add(grenade)
                #Giảm lựu sau khi ném
                player.grenades -= 1
                grenade_thrown = True
            elif player.in_air:
                player.update_action(2)
            elif move_left or move_right:
                player.update_action(1)
            else:
                player.update_action(0)
            # Di chuyển nhân vật
            screen_scroll, level_complete = player.move(move_left, move_right)
            bg_scroll -= screen_scroll  # Cập nhật vị trí nền
            # Kiểm tra player vượt qua màn
            if level_complete == True:
                start_intro = True
                level += 1
                bg_scroll = 0
                world_data = reset_level()
                if level <= MAX_LEVELS:
                    with open(f'level{level}_data.csv',newline='') as csvfile:
                        reader = csv.reader(csvfile, delimiter=',')
                        for x,row in enumerate(reader):
                            for y,tile in enumerate(row):
                                world_data[x][y] = int(tile)
                    world = World()
                    player, health_bar = world.process_data(world_data)
        else:
            screen_scroll = 0
            if dead_fade.fade(player_dead=True):
                if restart_button.draw(screen):
                    dead_fade.fade_counter = 0
                    dead_fade.death_time = 0
                    bg_scroll = 0
                    world_data = reset_level()
                    with open(f'level{level}_data.csv',newline='') as csvfile:
                        reader = csv.reader(csvfile, delimiter=',')
                        for x,row in enumerate(reader):
                            for y,tile in enumerate(row):
                                world_data[x][y] = int(tile)
                    world = World()
                    player, health_bar = world.process_data(world_data)
                if exit2_button.draw(screen):
                    run = False
                    
    # Xử lý sự kiện
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                move_left = True
            if event.key == pygame.K_d:
                move_right = True
            if event.key == pygame.K_SPACE:
                shoot = True
            if event.key == pygame.K_b:
                grenade = True
            if event.key == pygame.K_w and player.alive:
                player.jump = True
                jump_fx.play()
            if event.key == pygame.K_j and player.alive:
                player.attack()
            if event.key == pygame.K_ESCAPE:
                run = False

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                move_left = False
            if event.key == pygame.K_d:
                move_right = False
            if event.key == pygame.K_SPACE:
                shoot = False
            if event.key == pygame.K_b:
                grenade = False
                grenade_thrown = False

    pygame.display.update()

pygame.quit()

