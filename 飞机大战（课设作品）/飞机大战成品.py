import tkinter as tk
from tkinter import messagebox
import pygame
import random
import os

def check_login():
    username = entry_username.get()
    password = entry_password.get()

    # 假设的用户名和密码
    if username == "mm" and password == "123456":
        messagebox.showinfo("登录成功", "欢迎进入系统！")
        root.destroy()  # 关闭登录窗口
        open_main_window()  # 打开主窗口或其他操作
    else:
        messagebox.showerror("登录失败", "用户名或密码错误，请重新输入。")
        entry_username.delete(0, tk.END)
        entry_password.delete(0, tk.END)

def open_main_window(current_data=None):
    # 在这里可以编写打开主窗口或其他功能的代码
    pygame.init()

    # 设置游戏窗口尺寸
    screen_width = 600
    screen_height = 900
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption('飞机大战')

    # 加载图像和音效
    background_img = pygame.image.load("D:/tupian/beijing/beijing.png")
    player_img = pygame.image.load("D:/tupian/planer/me1.png")
    enemy_img = pygame.image.load("D:/tupian/enemy/enemy2.png")
    bullet_img = pygame.image.load("D:/tupian/bullet/bullet1.png")
    explosion_sound = pygame.mixer.Sound("C:/Users/lenovo-mr/Desktop/飞机大战-main/music/bullet.wav")

    # 设置游戏参数
    player_size = 50
    player_x = (screen_width - player_size) // 2
    player_y = screen_height - 2 * player_size
    player_speed = 5

    enemy_size = 50
    enemy_speed = 3
    enemy_spawn_delay = 60  # 控制敌人生成频率
    enemies = []

    bullet_size = 10
    bullet_speed = 7
    bullets = []

    score = 0
    font = pygame.font.SysFont(None, 36)

    # 游戏背景音乐
    pygame.mixer.music.load("C:/Users/lenovo-mr/Desktop/飞机大战-main/music/game_music.ogg")
    pygame.mixer.music.play(-1)  # 循环播放背景音乐

    # 游戏主循环
    running = True
    clock = pygame.time.Clock()

    def draw_text(text, font, color, surface, x, y):
        textobj = font.render(text, True, color)
        textrect = textobj.get_rect()
        textrect.center = (x, y)
        surface.blit(textobj, textrect)

    def spawn_enemy():
        enemy_x = random.randint(0, screen_width - enemy_size)
        enemy_y = random.randint(-screen_height, 0)
        enemies.append([enemy_x, enemy_y])

    def play_explosion_sound():
        explosion_sound.play()

    def game_over():
        screen.fill((0, 0, 0))
        draw_text("Game Over", font, (255, 255, 255), screen, screen_width // 2, screen_height // 2)
        draw_text(f"Score: {score}", font, (255, 255, 255), screen, screen_width // 2, screen_height // 2 + 40)


        pygame.display.flip()
        pygame.time.wait(2000)
        pygame.quit()
        quit()

    while running:
        screen.blit(background_img, (0, 0))  # 绘制背景




        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

                print("Game data saved successfully.")

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < screen_width - player_size:
            player_x += player_speed
        if keys[pygame.K_SPACE]:
            bullets.append([player_x + player_size // 2 - bullet_size // 2, player_y - bullet_size])

        # 绘制玩家飞机
        screen.blit(player_img, (player_x, player_y))

        # 移动子弹并绘制
        for bullet in bullets:
            bullet[1] -= bullet_speed
            screen.blit(bullet_img, (bullet[0], bullet[1]))

        # 移动敌人并绘制
        if random.randint(0, enemy_spawn_delay) == 0:
            spawn_enemy()

        for enemy in enemies:
            enemy[1] += enemy_speed
            screen.blit(enemy_img, (enemy[0], enemy[1]))

            # 检测敌人与玩家飞机的碰撞
            if (player_x < enemy[0] + enemy_size and
                    player_x + player_size > enemy[0] and
                    player_y < enemy[1] + enemy_size and
                    player_y + player_size > enemy[1]):
                game_over()

            # 检测子弹与敌人的碰撞
            for bullet in bullets:
                if (bullet[0] < enemy[0] + enemy_size and
                        bullet[0] + bullet_size > enemy[0] and
                        bullet[1] < enemy[1] + enemy_size and
                        bullet[1] + bullet_size > enemy[1]):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 1
                    play_explosion_sound()  # 播放击败敌人的音效
        # 绘制分数
        draw_text(f"Score: {score}", font, (255, 255, 255), screen, 50, 50)

        font = pygame.font.Font(
            r"C:\Users\lenovo-mr\Documents\WeChat Files\wxid_vspb5vcbk69x22\FileStorage\File\2024-06\仿宋_GB2312.ttf")

        draw_text('潘蕊', font, (255, 255, 255), screen, 300, 850)


        pygame.display.update()
        clock.tick(60)


        # 定义分数文件的路径
        scores_file = r"D:\python文件\fenshu\fenshu.txt"
        scores_path = os.path.join(scores_file)

        # 写入游戏分数到文件
        def write_score(score):
            with open(scores_path, 'w') as file:
                file.write(str(score))
        # 读取游戏分数
        def read_score():
            if os.path.exists(scores_path):
                with open(scores_path, 'r') as file:
                    score = file.read()
                    return score
            else:
                return 0  # 如果文件不存在，返回默认分数为0
        # 示例：在游戏结束时调用写入分数的函数
        def game_over(score):
            write_score(score)
            print(f"Score {score} saved to {scores_path}")

        # 示例：在游戏开始时调用读取分数的函数
        def start_game():
            previous_score = read_score()
            print(f"Previous score loaded: {previous_score}")

        # 测试示例
        if __name__ == "__main__":

            game_over(score)

            # 模拟游戏开始时加载分数
            start_game()

    pygame.quit()
    quit()

# 创建主窗口
root = tk.Tk()
root.title("登录窗口")

# 设置窗口背景色和边框
root.configure(bg='#f0f0f0')
root.resizable(False, False)  # 禁止调整窗口大小

# 创建用户名和密码的标签、输入框
label_username = tk.Label(root, text="用户名", bg='#f0f0f0', fg='#333', font=('Helvetica', 12))
label_username.grid(row=0, column=0, padx=10, pady=(20, 5), sticky=tk.W)

entry_username = tk.Entry(root, bg='white', relief=tk.FLAT, font=('Helvetica', 12))
entry_username.grid(row=0, column=1, padx=10, pady=(20, 5), sticky=tk.EW)

label_password = tk.Label(root, text="密码", bg='#f0f0f0', fg='#333', font=('Helvetica', 12))
label_password.grid(row=1, column=0, padx=10, pady=(5, 20), sticky=tk.W)

entry_password = tk.Entry(root, show="*", bg='white', relief=tk.FLAT, font=('Helvetica', 12))
entry_password.grid(row=1, column=1, padx=10, pady=(5, 20), sticky=tk.EW)

# 创建登录按钮
btn_login = tk.Button(root, text="登录", bg='#4CAF50', fg='white', relief=tk.RAISED, font=('Helvetica', 12, 'bold'), command=check_login)
btn_login.grid(row=2, column=0, columnspan=2, padx=10, pady=(20, 10), sticky=tk.NSEW)

# 运行主循环
root.mainloop()
