import pygame
import random
import time
pygame.init()

Screen = pygame.display.set_mode((1000,500))
pygame.display.set_caption("RECYCLING BIN GAME")
pygame.display.update()

R1 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/ai-generated-nature-plant-green-bouquet-sunlit-ai-generated-photo (1).jpg")
R1 = pygame.transform.scale(R1,(1000,500))
class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/5575096.png")
        self.image = pygame.transform.scale(self.image,(30,60))
        self.rect = self.image.get_rect()
bin = Bin()

        


    
def img_add(self.rect,self):
    Screen.blit(R1,(0,0))
    Screen.blit(bin.self.rect####################################################################))""""



















while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
    img_add()
    pygame.display.update()

