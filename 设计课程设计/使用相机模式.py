'''pygame.camera.Camera.stop()	停止，解除初始化，并关闭相机
pygame.camera.Camera.get_controls()	获取用户控件的当前值
pygame.Camera.Camera.set_controls()	如果相机支持的话，改变相机的设置
pygame.Camera.Camera.get_size()	返回正在拍摄的图像的尺寸
pygame.Camera.Camera.query_image()	检查一个帧是否准备好了
pygame.Camera.Camera.get_image()	捕获一个图像作为Surface
pygame.Camera.Camera.get_raw()	以字符串形式返回未经修改的图像'''


import pygame
import pygame.camera

pygame.init()

gameDisplay = pygame.display.set_mode((640,480))

pygame.camera.init()
print (pygame.camera.list_cameras())
cam = pygame.camera.Camera(0)
cam.start()
while True:
   img = cam.get_image()
   gameDisplay.blit(img,(0,0))
   pygame.display.update()
   for event in pygame.event.get() :
      if event.type == pygame.QUIT :
         cam.stop()
         pygame.quit()
         exit()



pygame.camera.list_cameras()
'''这个模块包含了在游戏窗口中捕获摄像机画面并从中抓取图像的功能。系统可用的摄像机设备被
列举在list_cameras()方法返回的列表中。'''


pygame.camera.Camera(device, (width, height), format)
'''要初始化一个相机对象，请使用相机ID、分辨率和格式参数。'''


