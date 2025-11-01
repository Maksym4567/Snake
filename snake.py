import pygame
from settings import GREEN , SNAKE_BLOCK

class Snake :
    def __init__(self):
        self.body = []
        self.length = 1

    def move(self,head_pos):
        self.body.append(head_pos)
        if len(self.body) > self.length:
            del self.body[0]

    def draw(self,surface):
        for segment in self.body:
            pygame.draw.rect(surface,GREEN,[segment[0],segment[1],SNAKE_BLOCK,SNAKE_BLOCK])

    def reset(self):
        self.body = []
        self.lenght = 1
        