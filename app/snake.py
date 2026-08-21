import pygame
import random
import sys

# Dimensions
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20

GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

# Couleurs
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (220, 30, 30)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)

screen = None
clock = None
font = None
big_font = None


def init_pygame():
    global screen, clock, font, big_font

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake")

    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 32)
    big_font = pygame.font.SysFont(None, 56)


def random_food(snake):
    while True:
        pos = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1),
        )
        if pos not in snake:
            return pos


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))


def draw_snake(snake):
    for i, segment in enumerate(snake):
        rect = pygame.Rect(
            segment[0] * CELL_SIZE,
            segment[1] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE,
        )

        color = GREEN if i == 0 else DARK_GREEN
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, BLACK, rect, 1)


def draw_food(food):
    center = (
        food[0] * CELL_SIZE + CELL_SIZE // 2,
        food[1] * CELL_SIZE + CELL_SIZE // 2,
    )
    pygame.draw.circle(screen, RED, center, CELL_SIZE // 2 - 2)


def draw_score(score):
    txt = font.render(f"Score : {score}", True, WHITE)
    screen.blit(txt, (10, 10))


def game_over_screen(score):
    while True:
        screen.fill(BLACK)

        title = big_font.render("GAME OVER", True, RED)
        score_txt = font.render(f"Score : {score}", True, WHITE)
        info = font.render(
            "R : Rejouer    ESC : Quitter",
            True,
            WHITE,
        )

        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))
        screen.blit(score_txt, (WIDTH // 2 - score_txt.get_width() // 2, 190))
        screen.blit(info, (WIDTH // 2 - info.get_width() // 2, 240))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_r:
                    return


def game():
    snake = [(10, 10)]
    direction = (1, 0)
    next_direction = direction

    food = random_food(snake)

    score = 0
    speed = 10

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_UP and direction != (0, 1):
                    next_direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    next_direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1, 0):
                    next_direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    next_direction = (1, 0)

        direction = next_direction

        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]
        new_head = (head_x, head_y)

        if (
            head_x < 0
            or head_x >= GRID_WIDTH
            or head_y < 0
            or head_y >= GRID_HEIGHT
        ):
            return score

        if new_head in snake:
            return score

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            speed = min(25, speed + 0.5)
            food = random_food(snake)
        else:
            snake.pop()

        screen.fill(BLACK)

        draw_grid()
        draw_food(food)
        draw_snake(snake)
        draw_score(score)

        pygame.display.flip()

        clock.tick(speed)


def main():
    init_pygame()
    while True:
        score = game()
        game_over_screen(score)


if __name__ == "__main__":
    main()
