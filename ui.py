
import pygame
from settings import BLACK

font_style = None
score_font = None

def init_fonts():
    global font_style, score_font
    font_style = pygame.font.SysFont("bahnschrift", 25)
    score_font = pygame.font.SysFont("comicsansms", 35)

def draw_score(surface, score):
    value = score_font.render("Score: " + str(score), True, BLACK)
    surface.blit(value, [0, 0])

def draw_message(surface, msg, color, width, height):
    mesg = font_style.render(msg, True, color)
    surface.blit(mesg, [width / 6, height / 3])
