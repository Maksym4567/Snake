import pygame
from settings import WIDTH,HEIGHT
from game import game_loop
from ui import init_fonts

def set_difficulty():
    while True:
        choice = input("Choose difficulty (1 - Easy, 2 - Medium, 3 - Hard):")
        if choice == "1":
            return 10
        elif choice == "2":
            return 15
        elif choice == "3":
            return 20
        else:
            print("Invalid choice!")

def main():
    pygame.init()
    init_fonts()

    screen = pygame.display.set_mode((WIDTH,HEIGHT))
    pygame.display.set_caption("Snake Game")

    clock = pygame.time.Clock()
    speed = set_difficulty()
    game_loop(screen,clock,speed)

if __name__ == "__main__":
    main()