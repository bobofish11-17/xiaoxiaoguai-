'''写一个带有窗口的代码'''
import pygame, sys

pygame.init()
screen = pygame.display.set_mode((600,800))
pygame.display.set_caption("。。。。")
while True:
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         pygame.quit()
         sys.exit()