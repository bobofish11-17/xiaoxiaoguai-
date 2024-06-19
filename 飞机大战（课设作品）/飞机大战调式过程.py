# import random
# import pygame
# import time
#
# pygame.init()
# pygame.mixer.init()
# WIDTH = 600
# HEIGHT = 600
# FPS = 1
# screen=pygame.display.set_mode(WIDTH,HEIGHT)
# pygame.disply.set_caption("飞机大战")
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
# GREEN = (0, 255, 0)
# BLUE = (0, 0, 255)
#


'''飞机大战代码'''
# 简单的命令行登录窗口示例



# import tkinter as tk
# from tkinter import ttk
# import pygame
# import random
# import sys
#
# pygame.init()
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
#
# def login(username, password):
#     if (username == "ssd" or username == "mm") and password == "123":
#         return True
#     else:
#         return False
#
# def check_login():
#     username = username_entry.get()
#     password = password_entry.get()
#
#     if login(username, password):
#         result_label.config(text="登录成功", foreground="green")
#         start_game()
#     else:
#         result_label.config(text="登录失败", foreground="red")
#
# def start_game():
#     # 关闭Tkinter窗口
#     root.withdraw()
#
#     # 初始化 Pygame
#     pygame.init()
#
#     # 设置游戏窗口大小和标题
#     WINDOW_WIDTH = 600
#     WINDOW_HEIGHT = 600
#     window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
#     pygame.display.set_caption("飞机大战")
#
#     # 游戏循环
#     running = True
#     while running:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#
#         # 渲染背景
#         window.fill(BLACK)
#
#         # 更新屏幕
#         pygame.display.flip()
#
#     # 退出 Pygame
#     pygame.quit()
#
#     # 重新显示Tkinter窗口
#     root.deiconify()
#
# # 创建主窗口
# root = tk.Tk()
# root.title("登录窗口")
# root.configure(bg="black")
#
# # 设置主题样式
# style = ttk.Style()
# style.theme_use("clam")
#
# # 放置登录界面元素
# frame = ttk.Frame(root, padding=10)
# frame.grid(row=0, column=0, padx=50, pady=20)
#
# username_label = ttk.Label(frame, text="用户名:")
# username_label.grid(row=0, column=0, padx=5, pady=5)
# username_entry = ttk.Entry(frame, font=("Arial", 12))
# username_entry.grid(row=0, column=1, padx=5, pady=5)
#
# password_label = ttk.Label(frame, text="密码:")
# password_label.grid(row=1, column=0, padx=5, pady=5)
# password_entry = ttk.Entry(frame, show="*", font=("Arial", 12))
# password_entry.grid(row=1, column=1, padx=5, pady=5)
#
# login_button = ttk.Button(root, text="登录", command=check_login)
# login_button.grid(row=1, column=0, padx=50, pady=10)
#
# result_label = ttk.Label(root, text="", font=("Arial", 12))
# result_label.grid(row=2, column=0, padx=50, pady=10)
#

'''将前端界与后端游戏数据连接起来'''



# import pygame
# import random
# import sys
#
# # 初始化 Pygame
# pygame.init()
#
# # 设置游戏窗口大小
# WINDOW_WIDTH = 900
# WINDOW_HEIGHT = 800
# window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
# pygame.display.set_caption("飞机大战")
#
# # 定义颜色
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
#
# # 加载图片
# player_img = pygame.image.load("D:/图片/feiji.png")
# enemy_img = pygame.image.load("D:/图片/enemy.png")
# bullet_img = pygame.image.load("D:/图片/bullet.png")
#
# # 获取图片矩形
# player_rect = player_img.get_rect()
# enemy_rect = enemy_img.get_rect()
# bullet_rect = bullet_img.get_rect()
#
# # 设置飞机的初始位置
# player_rect.centerx = WINDOW_WIDTH // 2
# player_rect.bottom = WINDOW_HEIGHT - 10
#
# # 设置子弹列表和敌人列表
# bullets = []
# enemies = []
#
# # 设置敌人生成计时器
# enemy_timer = 0
#
# # 设置分数
# score = 0
#
# # 游戏主循环
# while True:
#     # 事件处理
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             sys.exit()
#
#     # 碰撞检测
#     for enemy in enemies:
#         if player_rect.colliderect(enemy):
#             pygame.quit()
#             sys.exit()
#
#     for bullet in bullets:
#         bullet_rect.centerx = bullet[0]
#         bullet_rect.bottom = bullet[1]
#         for enemy in enemies:
#             if bullet_rect.colliderect(enemy):
#                 enemies.remove(enemy)
#                 bullets.remove(bullet)
#                 score += 10
#
#     # 生成敌人
#     enemy_timer += 1
#     if enemy_timer >= 30:
#         enemy_rect.centerx = random.randint(0, WINDOW_WIDTH)
#         enemy_rect.bottom = 0
#         enemies.append(enemy_rect.copy())
#         enemy_timer = 0
#
#     # 移动敌人
#     for enemy in enemies:
#         enemy.move_ip(0, 5)
#         if enemy.top > WINDOW_HEIGHT:
#             enemies.remove(enemy)
#
#     # 移动子弹
#     for bullet in bullets:
#         bullet[1] -= 10
#         if bullet[1] < 0:
#             bullets.remove(bullet)
#
#     # 控制飞机移动
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT] and player_rect.left > 0:
#         player_rect.x -= 5
#     if keys[pygame.K_RIGHT] and player_rect.right < WINDOW_WIDTH:
#         player_rect.x += 5
#
#     # 发射子弹
#     if keys[pygame.K_SPACE]:
#         bullets.append([player_rect.centerx, player_rect.top])
#
#     # 渲染背景
#     window.fill(WHITE)
#
#     # 渲染飞机和子弹
#     window.blit(player_img, player_rect)
#     for bullet in bullets:
#         window.blit(bullet_img, bullet)
#
#     # 渲染敌人
#     for enemy in enemies:
#         window.blit(enemy_img, enemy)
#
#     # 显示分数
#     font = pygame.font.SysFont(None, 36)
#     text = font.render(f"Score: {score}", True, BLACK)
#     window.blit(text, (10, 10))
#
#     # 更新窗口
#     pygame.display.update()
#
#     # 控制帧率
#     pygame.time.Clock().tick(30)
#
#
#
#
'''加入了登录选项，但是没有窗口'''
# def login():
#     username = input("请输入用户名: ")
#     password = input("请输入密码: ")
#
#     # 假设的用户名和密码
#     if username == 'mm' and password == '1234':
#         print("登录成功！")
#     else:
#         print("用户名或密码错误！")
#
# if __name__ == "__main__":
#     login()
#
# import pygame
# import random
# import sys
#
# # 初始化 Pygame
# pygame.init()
#
# # 设置游戏窗口大小和标题
# WINDOW_WIDTH = 600
# WINDOW_HEIGHT = 600
# window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
# pygame.display.set_caption("飞机大战")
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
# # 设置飞机和子弹的矩形
# player_rect = pygame.Rect(WINDOW_WIDTH // 2 - 25, WINDOW_HEIGHT - 50, 50, 50)
# bullet_rect = pygame.Rect(0, 0, 10, 30)
#
# # 设置子弹列表和敌人列表
# bullets = []
# enemies = []
#
# # 设置敌人生成计时器和分数
# enemy_timer = 0
# score = 0
#
# # 游戏主循环
# while True:
#     # 事件处理
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             sys.exit()
#
#     # 碰撞检测
#     for enemy in enemies:
#         if player_rect.colliderect(enemy['rect']):
#             pygame.quit()
#             sys.exit()
#
#     for bullet in bullets:
#         bullet_rect.x = bullet[0]
#         bullet_rect.y = bullet[1]
#         for enemy in enemies:
#             if bullet_rect.colliderect(enemy['rect']):
#                 enemies.remove(enemy)
#                 bullets.remove(bullet)
#                 score += 10
#
#     # 生成敌人
#     enemy_timer += 1
#     if enemy_timer >= 30:
#         enemy_color = random.choice([RED, BLUE, GREEN, YELLOW, PURPLE, CYAN, ORANGE])
#         enemy_rect = pygame.Rect(random.randint(50, WINDOW_WIDTH - 50), 0, 50, 50)
#         enemies.append({'rect': enemy_rect, 'color': enemy_color})
#         enemy_timer = 0
#
#     # 移动敌人
#     for enemy in enemies:
#         enemy['rect'].move_ip(0, 5)
#         if enemy['rect'].top > WINDOW_HEIGHT:
#             enemies.remove(enemy)
#
#     # 移动子弹
#     for bullet in bullets:
#         bullet[1] -= 10
#         if bullet[1] < 0:
#             bullets.remove(bullet)
#
#     # 控制飞机移动
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT] and player_rect.left > 0:
#         player_rect.x -= 5
#     if keys[pygame.K_RIGHT] and player_rect.right < WINDOW_WIDTH:
#         player_rect.x += 5
#
#     # 发射子弹
#     if keys[pygame.K_SPACE]:
#         bullets.append([player_rect.centerx - bullet_rect.width // 2, player_rect.top])
#
#     # 渲染背景
#     window.fill(BLACK)
#
#     # 渲染飞机和子弹
#     pygame.draw.rect(window, WHITE, player_rect)
#     for bullet in bullets:
#         pygame.draw.rect(window, WHITE, pygame.Rect(bullet[0], bullet[1], bullet_rect.width, bullet_rect.height))
#
#     # 渲染敌人
#     for enemy in enemies:
#         pygame.draw.rect(window, enemy['color'], enemy['rect'])
#
#     # 显示分数
#     font = pygame.font.SysFont(None, 36)
#     text = font.render(f"Score: {score}", True, WHITE)
#     window.blit(text, (10, 10))
#
#     # 更新窗口
#     pygame.display.update()
#
#     # 控制帧率
#     pygame.time.Clock().tick(30)
#
#
#
#
#
#

# import pygame  # 导入pygame库
# import random
#
# # 初始化pygame
# pygame.init()
#
# # 设置游戏窗口的尺寸
# screen_width = 600  # 窗口宽度
# screen_height = 800  # 窗口高度
# screen = pygame.display.set_mode((screen_width, screen_height))  # 创建游戏窗口
# pygame.display.set_caption("飞机大战游戏")  # 设置窗口标题为 "飞机大战游戏"
#
# # 定义颜色常量
# WHITE = (255, 255, 255)  # 定义白色
# BLACK = (0, 0, 0)  # 定义黑色
# RED = (255, 0, 0)  # 定义红色
#
# # 设置游戏时钟
# clock = pygame.time.Clock()  # 创建游戏时钟对象
#
# # 定义玩家飞机类
# class Player(pygame.sprite.Sprite):  # 定义玩家飞机类，继承自pygame.sprite.Sprite类
#     def __init__(self):
#         super().__init__()  # 调用父类的初始化方法
#         self.image = pygame.Surface((50, 50))  # 创建玩家飞机的图像表面，大小为50x50像素
#         self.image.fill(RED)  # 用红色填充玩家飞机图像表面
#         self.rect = self.image.get_rect()  # 获取玩家飞机图像的矩形区域
#         self.rect.centerx = screen_width // 2  # 设置玩家飞机的初始x坐标为窗口中心
#         self.rect.bottom = screen_height - 10  # 设置玩家飞机的初始y坐标为窗口底部减去10像素
#         self.speed_x = 0  # 初始化玩家飞机的水平速度为0
#
#     def update(self):
#         self.speed_x = 0  # 每帧更新时，先将速度设为0
#         keys = pygame.key.get_pressed()  # 获取当前按下的键
#         if keys[pygame.K_LEFT]:  # 如果按下左箭头键
#             self.speed_x = -5  # 设置玩家飞机向左移动的速度为5像素
#         if keys[pygame.K_RIGHT]:  # 如果按下右箭头键
#             self.speed_x = 5  # 设置玩家飞机向右移动的速度为5像素
#         self.rect.x += self.speed_x  # 更新玩家飞机的x坐标位置
#         # 控制玩家飞机不出界
#         if self.rect.left < 0:  # 如果玩家飞机的左边界超出窗口左侧
#             self.rect.left = 0  # 将玩家飞机的左边界设为0
#         if self.rect.right > screen_width:  # 如果玩家飞机的右边界超出窗口右侧
#             self.rect.right = screen_width  # 将玩家飞机的右边界设为窗口宽度
#
# # 定义敌人飞机类
# class Enemy(pygame.sprite.Sprite):  # 定义敌人飞机类，继承自pygame.sprite.Sprite类
#     def __init__(self):
#         super().__init__()  # 调用父类的初始化方法
#         self.image = pygame.Surface((30, 30))  # 创建敌人飞机的图像表面，大小为30x30像素
#         self.image.fill(WHITE)  # 用白色填充敌人飞机图像表面
#         self.rect = self.image.get_rect()  # 获取敌人飞机图像的矩形区域
#         self.rect.x = random.randrange(screen_width - self.rect.width)  # 设置敌人飞机的初始x坐标为窗口内随机位置
#         self.rect.y = random.randrange(-100, -40)  # 设置敌人飞机的初始y坐标为窗口上方随机位置
#         self.speed_y = random.randrange(1, 5)  # 设置敌人飞机的初始下落速度为1到5像素
#
#     def update(self):
#         self.rect.y += self.speed_y  # 更新敌人飞机的y坐标位置，实现下落效果
#         if self.rect.top > screen_height + 10:  # 如果敌人飞机超出窗口底部10像素
#             self.rect.x = random.randrange(screen_width - self.rect.width)  # 随机重新设置敌人飞机的x坐标
#             self.rect.y = random.randrange(-100, -40)  # 随机重新设置敌人飞机的y坐标
#             self.speed_y = random.randrange(1, 5)  # 随机重新设置敌人飞机的下落速度
#
# # 定义子弹类
# class Bullet(pygame.sprite.Sprite):  # 定义子弹类，继承自pygame.sprite.Sprite类
#     def __init__(self, x, y):
#         super().__init__()  # 调用父类的初始化方法
#         self.image = pygame.Surface((5, 15))  # 创建子弹的图像表面，大小为5x15像素
#         self.image.fill(WHITE)  # 用白色填充子弹图像表面
#         self.rect = self.image.get_rect()  # 获取子弹图像的矩形区域
#         self.rect.centerx = x  # 设置子弹的初始x坐标为参数x
#         self.rect.bottom = y  # 设置子弹的初始y坐标为参数y
#         self.speed_y = -10  # 设置子弹的垂直速度为-10像素
#
#     def update(self):
#         self.rect.y += self.speed_y  # 更新子弹的y坐标位置，实现向上移动效果
#         if self.rect.bottom < 0:  # 如果子弹超出窗口顶部
#             self.kill()  # 移除子弹对象
#
# # 创建精灵组
# all_sprites = pygame.sprite.Group()  # 创建所有精灵的组
# enemies = pygame.sprite.Group()  # 创建敌人飞机精灵的组
# bullets = pygame.sprite.Group()  # 创建子弹精灵的组
#
# # 创建玩家飞机对象并添加到精灵组
# player = Player()
# all_sprites.add(player)
#
# # 创建敌人飞机对象并添加到精灵组
# for i in range(10):  # 创建10个敌人飞机
#     enemy = Enemy()
#     all_sprites.add(enemy)
#     enemies.add(enemy)
#
# # 游戏主循环
# running = True
# while running:
#     # 事件处理
#     for event in pygame.event.get():  # 遍历所有事件
#         if event.type == pygame.QUIT:  # 如果事件类型是退出
#             running = False  # 标志为False，退出主循环
#         elif event.type == pygame.KEYDOWN:  # 如果事件类型是按键按下
#             if event.key == pygame.K_SPACE:  # 如果按下的是空格键
#                 bullet = Bullet(player.rect.centerx, player.rect.top)  # 创建子弹对象
#                 all_sprites.add(bullet)  # 将子弹对象添加到精灵组
#                 bullets.add(bullet)  # 将子弹对象添加到子弹精灵组
#
#     # 更新
#     all_sprites.update()  # 更新所有精灵的状态
#
#     # 碰撞检测
#     hits = pygame.sprite.groupcollide(enemies, bullets, True, True)  # 检测敌人飞机与子弹的碰撞
#     for hit in hits:  # 遍历所有碰撞到的敌人飞机
#         enemy = Enemy()  # 创建新的敌人飞机对象
#         all_sprites.add(enemy)  # 将新的敌人飞机对象添加到精灵组
#         enemies.add(enemy)  # 将新的敌人飞机对象添加到敌人飞机精灵组
#
#     hits = pygame.sprite.spritecollide

'''以上均为炮弹下掉'''


# import pygame
# import random
# import sys
#
# # 初始化pygame
# pygame.init()
#
# # 游戏窗口设置
# WIDTH, HEIGHT = 1000, 600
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
# # 加载游戏资源
# player_img = pygame.image.load("D:/图片/feiji.png")
# enemy_img = pygame.image.load("D:/图片/enemy.png")
#
# # 设置字体
# font = pygame.font.Font(None, 36)
#
# # 玩家类
# class Player(pygame.sprite.Sprite):
#     def __init__(self):
#         super().__init__()
#         self.image = player_img
#         self.rect = self.image.get_rect()
#         self.rect.centerx = WIDTH // 2
#         self.rect.bottom = HEIGHT - 10
#
#     def update(self):
#         # 控制玩家左右移动
#         keys = pygame.key.get_pressed()
#         if keys[pygame.K_LEFT] and self.rect.left > 0:
#             self.rect.x -= player_speed
#         if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
#             self.rect.x += player_speed
#
#         # 控制玩家射击
#         if keys[pygame.K_SPACE]:
#             bullets.add(Bullet(self.rect.centerx, self.rect.top))
#
# # 子弹类
# class Bullet(pygame.sprite.Sprite):
#     def __init__(self, x, y):
#         super().__init__()
#         self.image = pygame.Surface((bullet_size, bullet_size))
#         self.image.fill(RED)
#         self.rect = self.image.get_rect()
#         self.rect.centerx = x
#         self.rect.bottom = y
#
#     def update(self):
#         self.rect.y -= bullet_speed
#         if self.rect.bottom < 0:
#             self.kill()
#
# # 敌人类
# class Enemy(pygame.sprite.Sprite):
#     def __init__(self):
#         super().__init__()
#         self.image = enemy_img
#         self.rect = self.image.get_rect()
#         self.rect.x = random.randint(0, WIDTH - enemy_size)
#         self.rect.y = random.randint(-HEIGHT, -enemy_size)
#         self.speedy = random.randint(1, enemy_speed)
#
#     def update(self):
#         self.rect.y += self.speedy
#         if self.rect.top > HEIGHT:
#             self.rect.x = random.randint(0, WIDTH - enemy_size)
#             self.rect.y = random.randint(-HEIGHT, -enemy_size)
#             self.speedy = random.randint(1, enemy_speed)
#
# # 创建精灵组
# all_sprites = pygame.sprite.Group()
# bullets = pygame.sprite.Group()
# enemies = pygame.sprite.Group()
#
# # 创建玩家对象并添加到精灵组
# player = Player()
# all_sprites.add(player)
#
# # 游戏主循环
# running = True
# clock = pygame.time.Clock()
# enemy_spawn_counter = 0
#
# while running:
#     # 控制帧率
#     clock.tick(60)
#
#     # 处理事件
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#
#     # 更新游戏状态
#     all_sprites.update()
#
#     # 生成敌人
#     enemy_spawn_counter += 1
#     if enemy_spawn_counter >= enemy_spawn_interval:
#         enemy_spawn_counter = 0
#         new_enemy = Enemy()
#         all_sprites.add(new_enemy)
#         enemies.add(new_enemy)
#
#     # 检测子弹与敌人的碰撞
#     hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
#     for hit in hits:
#         score += 1
#         new_enemy = Enemy()
#         all_sprites.add(new_enemy)
#         enemies.add(new_enemy)
#
#     # 检测玩家与敌人的碰撞
#     hits = pygame.sprite.spritecollide(player, enemies, True)
#     if hits:
#         running = False
#
#     # 渲染屏幕
#     screen.fill(BLUE)
#     all_sprites.draw(screen)
#
#     # 显示分数
#     score_text = font.render("Score: " + str(score), True, BLACK)
#     screen.blit(score_text, (10, 10))
#
#     # 更新屏幕
#     pygame.display.flip()
#
# pygame.quit()
# sys.exit()
