'''scale()	调整大小到新的分辨率
rotate()	旋转一个图像
rotozoom()	缩放和旋转的过滤
scale2x()	专门的图像倍增器
smoothscale()	将一个曲面平滑地扩展到一个任意的尺寸
get_smoothscale_backend()	返回正在使用的smoothscale过滤器的版本 – ‘GENERIC’, ‘MMX’, or ‘SSE’ 。
set_smoothscale_backend()	设置平滑尺度过滤器的版本为 – ‘GENERIC’, ‘MMX’, 或 ‘SSE’之一。
chop()	获取一个去除内部区域的图像的副本
laplacian()	查找曲面中的边缘
average_surfaces()	从许多表面中找出平均的表面。
Average_color()	找出一个曲面的平均颜色
threshold()	找出一个曲面中哪些像素在 “search_color “或 “search_surf “的阈值范围内，以及有多少像素在阈值范围内。
'''


# 首先使用flip()函数，
#
# flip(Surface, xbool, ybool)

# 这个函数可以水平、垂直或同时翻转曲面对象。方向是由两个bool参数决定的。
#
# 要水平翻转图像，请使用以下命令：
#
# pygame.transform.flip(img2,True, False)
#
# 要垂直翻转，请使用以下命令—
#
# pygame.transform.flip(img2,False, True)

import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Flip image")
img1 = pygame.image.load('pygame.png')
img2=img1
img3=img1
img2=pygame.transform.flip(img2,True, False)
img3=pygame.transform.flip(img3, False, True)
done = False
bg = (127,127,127)
while not done:
   for event in pygame.event.get():
      screen.fill(bg)
      rect1 = img1.get_rect()
      rect1.center = 200, 50
      screen.blit(img1, rect1)
      rect2 = img2.get_rect()
      rect2.center = 200, 150
      screen.blit(img2, rect2)
      rect3 = img3.get_rect()
      rect3.center = 200, 250
      screen.blit(img3, rect3)
      if event.type == pygame.QUIT:
         done = True
   pygame.display.update()
