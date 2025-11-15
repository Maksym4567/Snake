import pygame
from settings import *
from snake import Snake
from food import Food
from ui import draw_score, draw_message, load_high_score, save_high_score


def game_loop(screen,clock,snake_speed):
    game_over = False
    game_close = False

    high_score = load_high_score()

    snake = Snake()
    food = Food()

    x1 = WIDTH / 2
    y1 = HEIGHT /2
    x1_change =0
    y1_change = 0


    while not game_over:
        while game_close:
            screen.fill(BLUE)
            save_high_score(high_score)
            draw_message(screen,"You Lost! Press C-Play Again or Q-Quit",RED,WIDTH,HEIGHT)
            draw_score(screen,snake.length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_over = False
                    elif event.key == pygame.K_c:
                        game_loop(screen,clock,snake_speed)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -SNAKE_BLOCK
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = SNAKE_BLOCK
                    x1_change = 0

        if x1 >= WIDTH or x1 < 0 or y1  >= HEIGHT or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        head = [x1,y1]
        snake.move(head)

        for segment in snake.body[:-1]:
            if segment == head:
                game_close = True

        screen.fill(BLUE)
        food.draw(screen)
        snake.draw(screen)
        draw_score(screen, snake.length - 1, high_score)
        pygame.display.update()

        if x1 == food.x and y1 == food.y:
            food.relocate()
            snake.length += 1

        if snake.length - 1 > high_score:
            high_score = snake.length - 1

        clock.tick(snake_speed)

    pygame.quit()
