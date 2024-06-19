

import tkinter as tk
from tkinter import ttk
import pygame
import random
import sys

# 登录验证函数
def login(username, password):
    if (username == "ssd" or username == "mm") and password == "123":
        return True
    else:
        return False

# 处理登录按钮点击事件
def check_login():
    username = username_entry.get()
    password = password_entry.get()

    if login(username, password):
        result_label.config(text="登录成功", foreground="green")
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
                pygame.draw.rect(window, WHITE,
                                 pygame.Rect(bullet[0], bullet[1], bullet_rect.width, bullet_rect.height))

            for enemy in enemies:
                pygame.draw.rect(window, enemy['color'], enemy['rect'])

            font = pygame.font.SysFont(None, 36)
            text = font.render(f"Score: {score}", True, WHITE)
            window.blit(text, (10, 10))


            pygame.display.update()
            pygame.time.Clock().tick(30)

        open_main_window()  # 例如打开主界面的函数
    else:
        result_label.config(text="登录失败", foreground="red")

# 打开主界面的函数示例
def open_main_window():
    # 这里可以写打开主界面的逻辑，例如创建一个新的顶级窗口
    main_window = tk.Toplevel(root)
    main_window.title("主界面")
    # 添加其他组件或者功能模块的内容


# 创建主窗口
root = tk.Tk()
root.title("登录窗口")

# 设置窗口背景颜色
root.configure(bg="black")

# 设置样式主题
style = ttk.Style()
style.theme_use("clam")

# 创建登录界面组件
frame = ttk.Frame(root, padding=10)
frame.grid(row=0, column=0, padx=50, pady=20)

username_label = ttk.Label(frame, text="用户名:")
username_label.grid(row=0, column=0, padx=5, pady=5)
username_entry = ttk.Entry(frame, font=("Arial", 12))
username_entry.grid(row=0, column=1, padx=5, pady=5)

password_label = ttk.Label(frame, text="密码:")
password_label.grid(row=1, column=0, padx=5, pady=5)
password_entry = ttk.Entry(frame, show="*", font=("Arial", 12))
password_entry.grid(row=1, column=1, padx=5, pady=5)

login_button = ttk.Button(root, text="登录", command=check_login)
login_button.grid(row=1, column=0, padx=50, pady=10)

result_label = ttk.Label(root, text="", font=("Arial", 12))
result_label.grid(row=2, column=0, padx=50, pady=10)

root.mainloop()




