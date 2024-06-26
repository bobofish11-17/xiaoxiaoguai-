
# random提供生成随机函数，类似于洗牌功能
# sys 访问特定的参数和函数能力，例如获取命令行数，退出程序，获取操作平台
# Tinkter，制作用户界面的库，
# import tkinter as tk（缩写）
from tkinter import ttk
# ttk是一个子模块 目的是提供一个更加现代化的主题，例如：进度条，按钮，标签
# root=tk.TK()
# root.title("登录窗口")
'''设置窗口标题'''
# def login(a,b):
#     a,b 为功能，login验证登录信息
'''验证登录信息是否正确，此方案保密性与严格性较高'''
# config  是用于配置组件的各种属性

# configure 动态的地修改各种属性
# root.configure(bg="black") 用法格式
# random调用随机函数
# player_size = 50
# 定义了玩家（玩家飞机）的大小为50个像素。
# player_x = (screen_width - player_size) // 2
# 计算玩家飞机的初始水平位置。screen_width 是屏幕的宽度，这里假设屏幕宽度存
# 储在一个变量中，计算出的玩家飞机位置使其位于屏幕水平居中。
# player_y = screen_height - 2 * player_size
# 计算玩家飞机的初始垂直位置。screen_height 是屏幕的高度，计算使得玩
# 家飞机位于屏幕底部靠近顶部的位置。
# player_speed = 5
# 玩家飞机的移动速度，每次更新游戏时，玩家飞机可以移动的像素数。
# enemy_size = 50
# 定义敌人（敌机）的大小为50个像素。
# enemy_speed = 3
#定义敌人的移动速度，敌机每次更新游戏时可以移动的像素数。
#
#.enemy_spawn_delay = 60  # 控制敌人生成频率
# 控制敌人生成频率的延迟时间。这个值可能代表游戏逻辑中生成新敌机的时间间隔或条件。
#
# enemies = []
# 一个空列表，用来存储游戏中出现的敌人（敌机）。
#bullet_size = 10
#.定义子弹的大小为10个像素。
# .bullet_speed = 7
# 定义子弹的速度，每次更新游戏时子弹可以移动的像素数。
# bullets = []一个空列表，用来存储游戏中发射的子弹。
# score = 0初始化玩家的得分为0。
# font = pygame.font.SysFont(None, 36)使用pygame库创建一个字体对象。这里设置字体为默认字体（None），字号为36像素。
#
# 这些代码片段主要用于初始化游戏中的各种参数和变量，包括玩家的位置、大小
# 、速度，敌人的大小和速度，子弹的大小和速度，以及一些与游戏状态相关的变量，如得分和字体。
#
#pygame.time.Clock() 创建了一个时钟对象，通常赋值给变量 clock。
# 这个时钟对象可以用来限制游戏循环的帧率，以避免游戏在不同性能的设备上运行速度不一致。
# 使用时钟对象，你可以调用其方法比如 tick() 来控制游戏的刷新速度，比如 clock.tick(60)
# 表示每秒最多刷新60次，对应60帧每秒的帧率。
# 总结来说，clock 对象在pygame中是一个重要的工具，用来调整游戏的速度和响应性，确保游戏的运行顺畅。
#
#def draw_text(text, font, color, surface, x, y):：这是一个函数定义，名为 draw_text，
# 接受六个参数：text（要显示的文本）
# font（字体对象），color（颜色），surface（要绘制到的表面），x（文本中心点的x坐标），y（文本中心点的y坐标）。
# textobj = font.render(text, True, color)：使用传入的字体对象 font 将文本 text 渲染
# 为一个图像（Surface），并指定文本颜色 color。True 表示文本使用抗锯齿功能渲染，使得文本边缘更平滑。
# textrect = textobj.get_rect()：获取渲染后文本图像的矩形区域对象 textrect，该对象用
# 于定位和排列文本。
#
# textrect.center = (x, y)：设置文本矩形区域的中心点坐标为 (x, y)，这样文本将会
# 以该中心点坐标进行绘制。
#
# surface.blit(textobj, textrect)：在指定的表面 surface 上绘制渲染好的文本图像 textobj，
# 位置由 textrect 确定
#
#
#def spawn_enemy():：这是另一个函数定义，名为 spawn_enemy，用于生成敌人对象。

# enemy_x = random.randint(0, screen_width - enemy_size)：生成一
# 个随机的敌人横坐标 enemy_x，确保敌人在屏幕内部显示，避免超出屏幕边界。
#
# enemy_y = random.randint(-screen_height, 0)：生成一个随机的敌人纵坐标 enemy_y，
# 使得敌人可以从屏幕上方进入视野。
#
# enemies.append([enemy_x, enemy_y])：将生成的敌人坐标 [enemy_x, enemy_y]
# 添加到 enemies 列表中，用于后续敌人的绘制和处理。

# def play_explosion_sound():：这是一个播放爆炸声音的函数定义，名为 play_explosion_sound。
#
# explosion_sound.play()：调用 explosion_sound 对象的 play() 方法来播放爆炸音效。
# 这里假设 explosion_sound 是一个已经加载和准备好的音效对象。


# def game_over():：这是一个处理游戏结束的函数定义，名为 game_over。
#
# screen.fill((0, 0, 0))：将屏幕填充为黑色，以清除之前的内容，准备显示游戏结束的信息。
#
# draw_text("Game Over", font, (255, 255, 255), screen, screen_width // 2,
#           screen_height // 2)：
# 调用 draw_text 函数在屏幕上绘制 "Game Over" 的文本，显示在屏幕正中央。
#
# draw_text(f"Score: {score}", font, (255, 255, 255), screen, screen_width // 2,
#           screen_height // 2 + 40)：显示玩家的分数信息，紧接在 "Game Over" 文本下方。
#
# pygame.display.flip()：更新整个显示窗口，以显示新的内容（即 "Game Over" 和分数信息）。
#
# pygame.time.wait(2000)：等待2秒钟，让玩家看到游戏结束的信息。
#
# pygame.quit() 和 quit()：关闭 pygame 应用程序和 Python 解释器，退出游戏。
#
# 这段代码中，整体结构是一个游戏的主循环 while running:，不断地检测玩家的输入和事件，
# 更新游戏状态并绘制画面。以上函数定义了一些常见的游戏功能，如绘制文本、生成敌人、
# 播放音效以及处理游戏结束事件
'''for event in pygame.event.get():：遍历所有的pygame事件。
if event.type == pygame.QUIT:：如果事件的类型是 pygame.QUIT，表示用户点
击了关闭窗口按钮。
running = False：将 running 设置为False，退出游戏主循环。
print("Game data saved successfully.")：在退出游戏时打印
消息，表示游戏数据已成功保存。'''


'''keys = pygame.key.get_pressed()：获取当前按下的所有键。
if keys[pygame.K_LEFT] and player_x > 0:：如果按下左箭头键且玩家飞机的 x 坐标大于0，则向左移动玩家飞机。
if keys[pygame.K_RIGHT] and player_x < screen_width - player_size:：如果按下右箭头键且玩家飞机的
 x 坐标小于屏幕宽度减去玩家飞机的宽度，则向右移动玩家飞机。
if keys[pygame.K_SPACE]:：如果按下空格键，则发射一颗子弹。
bullets.append([player_x + player_size // 2 - bullet_size // 2, player_y - bullet_size])：
将新生成的子弹的位置添加到 bullets 列表中。'''

# screen.blit(player_img, (player_x, player_y))：在屏幕上的位置 (player_x, player_y)
# 处绘制玩家飞机的图像 player_img

# button1.grid(row=0, column=0, padx=10, pady=5)
'''row=0, column=0：指定了按钮在主窗口的网格布局中的位置，行和列的索引都从0开始。
padx=10, pady=5：设置了按钮周围的水平和垂直间距为10像素和5像素。
注意事项：
使用 grid() 方法之前，需要确保将组件对象（如按钮、标签等）创建并正确配置。
如果多个组件使用相同的行和列索引，它们将会重叠在同一位置。可以通过调整行和列索引来控制它们的布局。
可以通过 sticky 参数来设置组件在网格单元格中的对齐方式（北、东、南、西方向）。例如，sticky="w" 将使
组件左对齐，sticky="ns" 则使组件在垂直方向上扩展。
使用 grid() 方法是Tkinter中常用的布局管理方式之一，适用于需要灵活地控制组件位置和布局的场景。'''
