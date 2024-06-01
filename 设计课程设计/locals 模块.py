import pygame,sys
from pygame.locals import *
pygame.init()
canvas=pygame.display.set_mode((400,300))
pygame.display.set_caption("Hello")
canvas.fill((0,0,0))
while True:
   for event in pygame.event.get():
      if(event.type == QUIT):
         pygame.quit()
            # sys.exit(1)
'''按键或鼠标事件（如KEYDOWN或MOUSEBUTTONDOWN）分别定义
为pygame.key.KEYDOWN或pygame.mouse.MOUSEBUTTON，通
过从locals模块导入，这些常量可以不用限定模块名称。'''