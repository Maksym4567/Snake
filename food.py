import pygame
import random
from settings import WIDTH,HEIGHT,SNAKE_BLOCK ,YELLOW

class Food:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.relocate()

    def relocate(self):
        self.x = round(random.randrange(0,WIDTH - SNAKE_BLOCK) / 10.0) * 10.0
        self.y = round(random.randrange(0,HEIGHT - SNAKE_BLOCK) / 10.0) * 10.0

    def draw(self,surface):
        pygame.draw.rect(surface,YELLOW,[self.x,self.y,SNAKE_BLOCK,SNAKE_BLOCK])
        