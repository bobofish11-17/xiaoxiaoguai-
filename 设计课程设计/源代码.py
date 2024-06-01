# import time
# import pygame
# import random
#
# WIDTH = 360
# HEIGHT = 480
# FPS = 1
# # define colors
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
# GREEN = (0, 255, 0)
# BLUE = (0, 0, 255)

# pygame.init()
# pygame.mixer.init()
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("My Game")
# clock = pygame.time.Clock()
#
# myfont = pygame.font.Font(None,60)
# textImage = myfont.render("pygame", True, RED)
# # Game loop
# running = True
# count = 0
# start = time.time()
#
# while running:
#     # keep loop running at the right speed
#     clock.tick(FPS)
#     # Process input (events)
#     for event in pygame.event.get():
#         # check for closing window
#         if event.type == pygame.QUIT:
#             running = False
#
#     # Update
#     count+=1
#     now = time.time()
#     fps = count/(now-start)
#     fpsImage = myfont.render(str(fps), True, RED)
#     # Draw / render
#     screen.fill(BLUE)
#     screen.blit(fpsImage, (10, 100))
#     # *after* drawing everything, flip the display
#     pygame.display.flip()
#
# pygame.quit()

'''
pygame时钟 帧数（也叫FPS）以上代码可控制整个游戏的循环速度'''




# import pygame
# import random
#
# WIDTH = 800
# HEIGHT = 600
# FPS = 30
#
# # define colors
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
# GREEN = (0, 255, 0)
# BLUE = (0, 0, 255)
# # PICK = (0 , 0, 229)
#
# class Player(pygame.sprite.Sprite):
#     # sprite for the Player
#     def __init__(self):
#         # this line is required to properly create the sprite
#         pygame.sprite.Sprite.__init__(self)
#         # create a plain rectangle for the sprite image
#         self.image = pygame.Surface((50, 50))
#         self.image.fill(WHITE)
#         # find the rectangle that encloses the image
#         self.rect = self.image.get_rect()
#         # center the sprite on the screen
#         self.rect.center = (WIDTH / 2, HEIGHT / 2)
#
#     def update(self):
#         self.rect.x += 5
#         if self.rect.left > WIDTH:
#             self.rect.right = 0
# '''如果没有后两行，则蓝色的方框从中间开始往右移动，如果物块从
# 屏幕的左边缘离开屏幕，会将右边缘设置为0'''
#
#
# pygame.init()
# pygame.mixer.init()
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Sprite Example")
# clock = pygame.time.Clock()
#
# all_sprites = pygame.sprite.Group()
# player = Player()
# all_sprites.add(player)
#
# running = True
# while running:
#     clock.tick(FPS)
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#
#
#     all_sprites.update()
#
#     screen.fill(BLACK)
#     all_sprites.draw(screen)
#     pygame.display.flip()
#
# pygame.quit()
#

'''
小物块从左到右，每循环都会增加五个像素点'''



import pygame
import random
import os

WIDTH = 800
HEIGHT = 600
FPS = 30

# define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)


game_folder = os.path.dirname(__file__)
img_folder = os.path.join(game_folder, "png")

class Player(pygame.sprite.Sprite):
    # sprite for the Player
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(os.path.join(img_folder, "D:/tupain")).convert()
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH / 2, HEIGHT / 2)
        self.y_speed = 5

    def update(self):
        self.rect.x += 5
        self.rect.y += self.y_speed
        if self.rect.bottom > HEIGHT - 200:
            self.y_speed = -5
        if self.rect.top < 200:
            self.y_speed = 5
        if self.rect.left > WIDTH:
            self.rect.right = 0

# initialize pygame and create window
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()

all_sprites = pygame.sprite.Group()
player = Player()
all_sprites.add(player)
# Game loop
running = True
while running:
    # keep loop running at the right speed
    clock.tick(FPS)
    # Process input (events)
    for event in pygame.event.get():
        # check for closing window
        if event.type == pygame.QUIT:
            running = False

    # Update
    all_sprites.update()

    # Draw / render
    screen.fill(BLUE)
    all_sprites.draw(screen)
    # *after* drawing everything, flip the display
    pygame.display.flip()

pygame.quit()
