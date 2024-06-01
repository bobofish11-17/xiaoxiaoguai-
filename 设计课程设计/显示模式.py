import pygame

size=(200,200)
flags=300
depth=600
display=100
vsync=300
pygame.display.set_mode(size, flags, depth, display, vsync)
print (pygame.display.list_modes())
[(1366, 768), (1360, 768), (1280, 768), (1280, 720), (1024, 768), (800, 600), (640, 480)]
pygame.display.mode_ok( )
pygame.display.update( )

# 显示面是由pygame.display模块中定义的set_mode()函数创建的。

pygame.display.set_mode(size, flags, depth, display, vsync)