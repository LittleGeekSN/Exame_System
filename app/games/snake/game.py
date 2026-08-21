import random
import sys

import pygame

from app.database import get_profile, save_best_score, save_score
from app.games.snake.config import settings

WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (220, 30, 30)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)


class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 32)
        self.big_font = pygame.font.SysFont(None, 56)
        self.running = True

    def random_food(self, snake):
        while True:
            pos = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if pos not in snake:
                return pos

    def draw_grid(self):
        for x in range(0, WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (WIDTH, y))

    def draw_snake(self, snake):
        for i, segment in enumerate(snake):
            rect = pygame.Rect(
                segment[0] * CELL_SIZE,
                segment[1] * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, BLACK, rect, 1)

    def draw_food(self, food):
        center = (
            food[0] * CELL_SIZE + CELL_SIZE // 2,
            food[1] * CELL_SIZE + CELL_SIZE // 2,
        )
        pygame.draw.circle(self.screen, RED, center, CELL_SIZE // 2 - 2)

    def draw_score(self, score):
        txt = self.font.render(f"Score : {score}", True, WHITE)
        self.screen.blit(txt, (10, 10))

    def game_over_screen(self, score):
        player_name = get_profile()["player_name"]
        save_score("snake", player_name, score)
        save_best_score("snake", player_name, score)

        while True:
            self.screen.fill(BLACK)
            title = self.big_font.render("GAME OVER", True, RED)
            score_txt = self.font.render(f"Score : {score}", True, WHITE)
            info = self.font.render("R : Rejouer    M : Menu    ESC : Quitter", True, WHITE)

            self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))
            self.screen.blit(score_txt, (WIDTH // 2 - score_txt.get_width() // 2, 190))
            self.screen.blit(info, (WIDTH // 2 - info.get_width() // 2, 240))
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
                        return "restart"
                    if event.key == pygame.K_m:
                        return "menu"

    def run(self):
        while True:
            try:
                score = self._play_round()
                choice = self.game_over_screen(score)
                if choice == "menu":
                    return
            except KeyboardInterrupt:
                pygame.quit()
                print("Snake fermé proprement.")
                return

    def _play_round(self):
        snake = [(10, 10)]
        direction = (1, 0)
        next_direction = direction
        food = self.random_food(snake)
        score = 0
        speed = settings["base_speed"]

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise KeyboardInterrupt
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        raise KeyboardInterrupt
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

            if settings["allow_wall_wrap"]:
                head_x = (head_x + GRID_WIDTH) % GRID_WIDTH
                head_y = (head_y + GRID_HEIGHT) % GRID_HEIGHT
                new_head = (head_x, head_y)
            elif head_x < 0 or head_x >= GRID_WIDTH or head_y < 0 or head_y >= GRID_HEIGHT:
                return score

            if new_head in snake:
                return score

            snake.insert(0, new_head)
            if new_head == food:
                score += 1
                if settings["increase_speed_progressively"]:
                    speed = min(25, speed + 1)
                food = self.random_food(snake)
            else:
                snake.pop()

            self.screen.fill(BLACK)
            self.draw_grid()
            self.draw_food(food)
            self.draw_snake(snake)
            self.draw_score(score)
            pygame.display.flip()
            self.clock.tick(speed)


def main():
    try:
        SnakeGame().run()
    except KeyboardInterrupt:
        pygame.quit()
        print("Snake fermé proprement.")


if __name__ == "__main__":
    main()
