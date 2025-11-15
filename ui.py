
import pygame
from settings import BLACK

font_style = None
score_font = None

def init_fonts():
    global font_style, score_font
    font_style = pygame.font.SysFont("bahnschrift", 25)
    score_font = pygame.font.SysFont("comicsansms", 35)

def draw_score(surface, score, high_score):
    value = score_font.render(f"Score: {score}   High Score: {high_score}", True, BLACK)
    surface.blit(value, [0, 0])


def draw_message(surface, msg, color, width, height):
    mesg = font_style.render(msg, True, color)
    surface.blit(mesg, [width / 6, height / 3])

def load_high_score():
    try:
        with open("score.txt", "r") as f:
            return int(f.read())
    except:
        return 0

def save_high_score(score):
    with open("score.txt", "w") as f:
        f.write(str(score))
