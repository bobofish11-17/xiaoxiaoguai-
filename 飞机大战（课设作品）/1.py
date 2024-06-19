# import pygame
# import random
# import sys
#
# # 初始化pygame
# pygame.init()
#
# # 游戏窗口设置
# WIDTH, HEIGHT = 800, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("简单射击游戏")
#
# # 定义颜色
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
# BLUE = (0, 0, 255)
# GREEN = (0, 255, 0)
# YELLOW = (255, 255, 0)
# PURPLE = (255, 0, 255)
# CYAN = (0, 255, 255)
# ORANGE = (255, 165, 0)
#
# # 定义游戏参数
# player_size = 50
# player_speed = 5
# enemy_size = 50
# enemy_speed = 3
# bullet_size = 5
# bullet_speed = 7
# enemy_spawn_interval = 60  # 敌人生成间隔（帧数）
# score = 0
#
# # 设置字体
# font = pygame.font.Font(None, 36)
#
# # 玩家类
# class Player(pygame.sprite.Sprite):
#     def __init__(self):
#         super().__init__()
#         self.image = pygame.Surface((player_size, player_size))  # 创建玩家矩形图像
#         self.image.fill(RED)  # 填充红色
#         self.rect = self.image.get_rect()  # 获取矩形区域
#         self.rect.centerx = WIDTH // 2  # 设置初始水平位置
#         self.rect.bottom = HEIGHT - 10  # 设置初始垂直位置
#
#     def update(self):
#         keys = pygame.key.get_pressed()  # 获取按键状态
#         if keys[pygame.K_LEFT] and self.rect.left > 0:
#             self.rect.x -= player_speed  # 左移动
#         if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
#             self.rect.x += player_speed  # 右移动
#
#         if keys[pygame.K_SPACE]:  # 如果按下空格键
#             bullets.add(Bullet(self.rect.centerx, self.rect.top))  # 创建并添加子弹对象
#
# # 子弹类
# class Bullet(pygame.sprite.Sprite):
#     def __init__(self, x, y):
#         super().__init__()
#         self.image = pygame.Surface((bullet_size, bullet_size))  # 创建子弹矩形图像
#         self.image.fill(BLUE)  # 填充红色
#         self.rect = self.image.get_rect()  # 获取矩形区域
#         self.rect.centerx = x  # 设置初始水平位置
#         self.rect.bottom = y  # 设置初始垂直位置
#
#     def update(self):
#         self.rect.y -= bullet_speed  # 子弹向上移动
#         if self.rect.bottom < 0:
#             self.kill()  # 如果子弹超出屏幕上边界，销毁子弹对象
#
# # 敌人类
# class Enemy(pygame.sprite.Sprite):
#     def __init__(self):
#         super().__init__()
#         self.image = pygame.Surface((enemy_size, enemy_size))  # 创建敌人矩形图像
#         self.image.fill(BLACK)  # 填充黑色
#         self.rect = self.image.get_rect()  # 获取矩形区域
#         self.rect.x = random.randint(0, WIDTH - enemy_size)  # 随机设置初始水平位置
#         self.rect.y = random.randint(-HEIGHT, -enemy_size)  # 随机设置初始垂直位置在屏幕之上
#         self.speedy = random.randint(1, enemy_speed)  # 随机设置竖直速度
#
#     def update(self):
#         self.rect.y += self.speedy  # 敌人向下移动
#         if self.rect.top > HEIGHT:  # 如果敌人超出屏幕下边界
#             self.rect.x = random.randint(0, WIDTH - enemy_size)  # 随机重新设置水平位置
#             self.rect.y = random.randint(-HEIGHT, -enemy_size)  # 随机重新设置垂直位置在屏幕之上
#             self.speedy = random.randint(1, enemy_speed)  # 随机重新设置竖直速度
#
# # 创建精灵组
# all_sprites = pygame.sprite.Group()  # 所有精灵组
# bullets = pygame.sprite.Group()  # 子弹精灵组
# enemies = pygame.sprite.Group()  # 敌人精灵组
#
# # 创建玩家对象并添加到精灵组
# player = Player()  # 创建玩家对象
# all_sprites.add(player)  # 添加玩家对象到所有精灵组
#
# # 游戏主循环
# running = True
# clock = pygame.time.Clock()  # 游戏时钟
# enemy_spawn_counter = 0  # 敌人生成计数器
#
# while running:
#     clock.tick(30)  # 控制帧率为60帧每秒
#
#     for event in pygame.event.get():  # 处理事件
#         if event.type == pygame.QUIT:
#             running = False
#
#     all_sprites.update()  # 更新所有精灵状态
#
#     enemy_spawn_counter += 1  # 增加敌人生成计数器
#     if enemy_spawn_counter >= enemy_spawn_interval:  # 如果敌人生成计数器超过生成间隔
#         enemy_spawn_counter = 0  # 重置计数器
#         new_enemy = Enemy()  # 创建新的敌人对象
#         all_sprites.add(new_enemy)  # 添加新敌人到所有精灵组
#         enemies.add(new_enemy)  # 添加新敌人到敌人精灵组
#
#     hits = pygame.sprite.groupcollide(enemies, bullets, True, True)  # 检测敌人和子弹碰撞
#     for hit in hits:
#         score += 1  # 分数增加
#         new_enemy = Enemy()  # 创建新的敌人对象
#         all_sprites.add(new_enemy)  # 添加新敌人到所有精灵组
#         enemies.add(new_enemy)  # 添加新敌人到敌人精灵组
#
#     hits = pygame.sprite.spritecollide(player, enemies, True)  # 检测玩家和敌人碰撞
#     if hits:
#         running = False  # 游戏结束
#
#     screen.fill(GREEN)  # 填充白色背景
#     all_sprites.draw(screen)  # 绘制所有精灵到屏幕上
#
#     score_text = font.render("Score: " + str(score), True, RED )  # 渲染分数文本
#     screen.blit(score_text, (10, 10))  # 绘制分数文本到屏幕左上角
#
#     pygame.display.flip()  # 更新屏幕显示
#
# pygame.quit()  # 退出pygame
# sys.exit()  # 退出程序















import pygame
import random
import sys

# 初始化 Pygame
pygame.init()

# 设置游戏窗口大小和标题
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("飞机大战")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
PURPLE = (255, 0, 255)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

player_rect = pygame.Rect(WINDOW_WIDTH // 2 - 25, WINDOW_HEIGHT - 50, 50, 50)
bullet_rect = pygame.Rect(0, 0, 10, 30)

bullets = []
enemies = []

enemy_timer = 0
score = 0

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    for enemy in enemies:
        if player_rect.colliderect(enemy['rect']):
            pygame.quit()
            sys.exit()

    for bullet in bullets:
        bullet_rect.x = bullet[0]
        bullet_rect.y = bullet[1]
        for enemy in enemies:
            if bullet_rect.colliderect(enemy['rect']):
                enemies.remove(enemy)
                bullets.remove(bullet)
                score += 10

    enemy_timer += 1
    if enemy_timer >= 30:
        enemy_color = random.choice([RED, BLUE, GREEN, YELLOW, PURPLE, CYAN, ORANGE])
        enemy_rect = pygame.Rect(random.randint(50, WINDOW_WIDTH - 50), 0, 50, 50)
        enemies.append({'rect': enemy_rect, 'color': enemy_color})
        enemy_timer = 0

    for enemy in enemies:
        enemy['rect'].move_ip(0, 5)
        if enemy['rect'].top > WINDOW_HEIGHT:
            enemies.remove(enemy)

    for bullet in bullets:
        bullet[1] -= 10
        if bullet[1] < 0:
            bullets.remove(bullet)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_rect.left > 0:
        player_rect.x -= 5
    if keys[pygame.K_RIGHT] and player_rect.right < WINDOW_WIDTH:
        player_rect.x += 5

    if keys[pygame.K_SPACE]:
        bullets.append([player_rect.centerx - bullet_rect.width // 2, player_rect.top])

    window.fill(BLACK)

    pygame.draw.rect(window, WHITE, player_rect)
    for bullet in bullets:
        pygame.draw.rect(window, WHITE, pygame.Rect(bullet[0], bullet[1], bullet_rect.width, bullet_rect.height))

    for enemy in enemies:
        pygame.draw.rect(window, enemy['color'], enemy['rect'])

    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, WHITE)
    window.blit(text, (10, 10))

    pygame.display.update()
    pygame.time.Clock().tick(30)









