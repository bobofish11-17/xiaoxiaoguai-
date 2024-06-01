# 为了在Pygame窗口中显示文本，我们首先需要在pygame.font模块中定义的SysFont()函数的帮助下获得一个字体对象。

'''Fnt= SysFont(name, size, bold=False, italic=False)

# 当前机器中安装的字体列表可以通过get_fonts()函数获得。

fonts = pygame.font.get_fonts()
for f in fonts:
   print(f)

# 让我们定义一个代表36点大小的Arial字体的字体对象。

font = pygame.font.SysFont("Arial", 36)


接下来我们用Font对象的render()方法获得一个新的Surface对象，用于在新创建的字体中渲染Hello World文本。

txtsurf = font.render("Hello, World", True, white)

第一个参数是一个单行字符串，第二个参数代表抗锯齿。如果设置为False，渲染的图像是8位的图像，如果为true，则为24位。也可以使用一个可选的背景颜色参数。

我们现在需要在屏幕窗口的中心位置对文本表面进行模糊处理。

screen.blit(txtsurf,(200 - txtsurf.get_width() // 2, 150 - txtsurf.get_height() // 2))
'''

import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
done = False
white=(255,255,255)
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)

bg = (127,127,127)
while not done:
   for event in pygame.event.get():
      screen.fill(bg)
      if event.type == pygame.QUIT:
         done = True
      font = pygame.font.SysFont("Arial", 36)
   txtsurf = font.render("Hello, World", True, white)
   screen.blit(txtsurf,(200 - txtsurf.get_width() // 2, 150 - txtsurf.get_height() // 2))
pygame.display.update()