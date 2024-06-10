import pygame
class Block(pygame.sprite.Sprite):

   def __init__(self, color, width, height):
      super().__init__()

      self.image = pygame.Surface([width, height])
      self.image.fill(color)
      self.rect = self.image.get_rect()

    '''通过子类化 sprite.Sprite 类来开发一个 Sprite 类。这个Block类的每个对象都是一个充满黑色的矩形块。'''


# for i in range(50):
#    block = Block(BLACK, 20, 15)
#
#    # Set a random location for the block
#    block.rect.x = random.randrange(screen_width)
#    block.rect.y = random.randrange(screen_height)
#
#    # Add the block to the list of objects
#    block_list.add(block)
#    all_sprites_list.add(block)
'''创建50个物块对象，并把他们放在同一个列表'''



# player = Block(RED, 20, 15)
# all_sprites_list.add(player)

'''创建一个红色的区块，称为播放器，并把他们添加到列表'''

while not done:
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         done = True
         screen.fill(WHITE)


   pos = pygame.mouse.get_pos()
   player.rect.x = pos[0]
   player.rect.y = pos[1]


   blocks_hit_list = pygame.sprite.spritecollide(player, block_list, True)


   for block in blocks_hit_list:
      score += 1
      print(score)

   all_sprites_list.draw(screen)

   pygame.display.flip()


   clock.tick(60)

pygame.quit()








