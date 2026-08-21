import random

import pygame

from app.database import get_profile, save_best_score, save_score
from app.games.snake.config import settings

# Dimensions
WIDTH = 800
# Ensure that WIDTH and HEIGHT are multiples of CELL_SIZE
CELL_SIZE = 27
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = 540 // CELL_SIZE
HEIGHT = GRID_HEIGHT * CELL_SIZE  # 540

# Color palette matching launcher theme
BACKGROUND = (15, 22, 32)
GRID_COLOR = (22, 32, 44)
PANEL = (27, 38, 47)
WHITE = (240, 246, 244)
MUTED = (157, 177, 177)
TEAL = (68, 214, 190)
CORAL = (255, 123, 91)
RED = (255, 105, 105)
GREEN = (76, 194, 124)


class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()

        # Load modern fonts
        self.font = pygame.font.SysFont(
            ["Avenir Next", "Arial", "sans-serif"], 24, bold=True
        )
        self.small_font = pygame.font.SysFont(
            ["Avenir Next", "Arial", "sans-serif"], 18
        )
        self.big_font = pygame.font.SysFont(
            ["Avenir Next", "Arial", "sans-serif"], 48, bold=True
        )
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
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (WIDTH, y), 1)

    def draw_snake(self, snake, direction):
        for i, segment in enumerate(snake):
            rect = pygame.Rect(
                segment[0] * CELL_SIZE,
                segment[1] * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )

            if i == 0:
                # Snake Head (Neon green/teal shade)
                pygame.draw.rect(self.screen, (50, 220, 100), rect, border_radius=8)

                # Draw cute eyes depending on movement direction
                eye_color = WHITE
                pupil_color = BACKGROUND
                eye_radius = 4
                pupil_radius = 2

                hx, hy = segment[0] * CELL_SIZE, segment[1] * CELL_SIZE

                if direction == (1, 0):  # Right
                    eye_left = (hx + CELL_SIZE - 8, hy + 7)
                    eye_right = (hx + CELL_SIZE - 8, hy + CELL_SIZE - 7)
                elif direction == (-1, 0):  # Left
                    eye_left = (hx + 8, hy + 7)
                    eye_right = (hx + 8, hy + CELL_SIZE - 7)
                elif direction == (0, 1):  # Down
                    eye_left = (hx + 7, hy + CELL_SIZE - 8)
                    eye_right = (hx + CELL_SIZE - 7, hy + CELL_SIZE - 8)
                else:  # Up (0, -1)
                    eye_left = (hx + 7, hy + 8)
                    eye_right = (hx + CELL_SIZE - 7, hy + 8)

                pygame.draw.circle(self.screen, eye_color, eye_left, eye_radius)
                pygame.draw.circle(self.screen, eye_color, eye_right, eye_radius)
                pygame.draw.circle(self.screen, pupil_color, eye_left, pupil_radius)
                pygame.draw.circle(self.screen, pupil_color, eye_right, pupil_radius)
            else:
                # Body gradient segments
                green_val = max(100, 180 - i * 3)
                color = (40, green_val, 85)
                pygame.draw.rect(self.screen, color, rect, border_radius=6)

    def draw_food(self, food):
        center = (
            food[0] * CELL_SIZE + CELL_SIZE // 2,
            food[1] * CELL_SIZE + CELL_SIZE // 2,
        )
        # Red apple body
        pygame.draw.circle(self.screen, CORAL, center, CELL_SIZE // 2 - 2)
        # Green leaf/stem
        stem_start = (center[0], center[1] - CELL_SIZE // 2 + 3)
        stem_end = (center[0] + 4, center[1] - CELL_SIZE // 2 - 2)
        pygame.draw.line(self.screen, GREEN, stem_start, stem_end, 2)

    def draw_score(self, score):
        badge_rect = pygame.Rect(15, 15, 130, 36)
        pygame.draw.rect(self.screen, PANEL, badge_rect, border_radius=8)
        pygame.draw.rect(self.screen, TEAL, badge_rect, 1, border_radius=8)

        txt = self.font.render(f"SCORE : {score}", True, WHITE)
        self.screen.blit(
            txt,
            (
                badge_rect.x + (badge_rect.width - txt.get_width()) // 2,
                badge_rect.y + (badge_rect.height - txt.get_height()) // 2,
            ),
        )

    def pause_screen(self, score):
        # Draw a semi-transparent screen overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 22, 32, 200))
        self.screen.blit(overlay, (0, 0))

        # Central panel
        panel_width, panel_height = 450, 280
        panel_rect = pygame.Rect(
            (WIDTH - panel_width) // 2,
            (HEIGHT - panel_height) // 2,
            panel_width,
            panel_height,
        )
        pygame.draw.rect(self.screen, PANEL, panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, TEAL, panel_rect, 2, border_radius=12)

        # Draw text labels
        title = self.big_font.render("JEU EN PAUSE", True, TEAL)
        score_txt = self.font.render(f"Score actuel : {score}", True, WHITE)

        info1 = self.small_font.render("C : Continuer", True, WHITE)
        info2 = self.small_font.render("R : Recommencer", True, WHITE)
        info3 = self.small_font.render("BACKSPACE / M : Menu principal", True, CORAL)

        self.screen.blit(
            title, (WIDTH // 2 - title.get_width() // 2, panel_rect.y + 30)
        )
        self.screen.blit(
            score_txt, (WIDTH // 2 - score_txt.get_width() // 2, panel_rect.y + 90)
        )

        self.screen.blit(
            info1, (WIDTH // 2 - info1.get_width() // 2, panel_rect.y + 145)
        )
        self.screen.blit(
            info2, (WIDTH // 2 - info2.get_width() // 2, panel_rect.y + 185)
        )
        self.screen.blit(
            info3, (WIDTH // 2 - info3.get_width() // 2, panel_rect.y + 225)
        )

        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "menu"
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_c, pygame.K_ESCAPE):
                        return "resume"
                    if event.key == pygame.K_r:
                        return "restart"
                    if event.key in (pygame.K_m, pygame.K_BACKSPACE, pygame.K_DELETE):
                        return "menu"
            self.clock.tick(30)

    def game_over_screen(self, score):
        player_name = get_profile()["player_name"]
        save_score("snake", player_name, score)
        save_best_score("snake", player_name, score)

        # Draw a semi-transparent screen overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 22, 32, 200))
        self.screen.blit(overlay, (0, 0))

        # Central panel
        panel_width, panel_height = 450, 280
        panel_rect = pygame.Rect(
            (WIDTH - panel_width) // 2,
            (HEIGHT - panel_height) // 2,
            panel_width,
            panel_height,
        )
        pygame.draw.rect(self.screen, PANEL, panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, RED, panel_rect, 2, border_radius=12)

        # Render labels
        title = self.big_font.render("GAME OVER", True, RED)
        score_txt = self.font.render(f"Score : {score}", True, WHITE)

        info1 = self.small_font.render("R : Rejouer", True, WHITE)
        info2 = self.small_font.render(
            "BACKSPACE / M / ESC : Menu principal", True, TEAL
        )

        self.screen.blit(
            title, (WIDTH // 2 - title.get_width() // 2, panel_rect.y + 35)
        )
        self.screen.blit(
            score_txt, (WIDTH // 2 - score_txt.get_width() // 2, panel_rect.y + 100)
        )

        self.screen.blit(
            info1, (WIDTH // 2 - info1.get_width() // 2, panel_rect.y + 165)
        )
        self.screen.blit(
            info2, (WIDTH // 2 - info2.get_width() // 2, panel_rect.y + 210)
        )

        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "menu"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        return "restart"
                    if event.key in (
                        pygame.K_m,
                        pygame.K_BACKSPACE,
                        pygame.K_DELETE,
                        pygame.K_ESCAPE,
                    ):
                        return "menu"
            self.clock.tick(30)

    def run(self):
        while True:
            try:
                result = self._play_round()
                if result == "menu" or result == "quit":
                    return
                elif result == "restart":
                    continue

                # Otherwise result is the final score integer
                choice = self.game_over_screen(result)
                if choice == "menu":
                    return
                elif choice == "restart":
                    continue
            except KeyboardInterrupt:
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
                    if score > 0:
                        player_name = get_profile()["player_name"]
                        save_score("snake", player_name, score)
                        save_best_score("snake", player_name, score)
                    return "quit"
                if event.type == pygame.KEYDOWN:
                    if event.key in (
                        pygame.K_ESCAPE,
                        pygame.K_BACKSPACE,
                        pygame.K_DELETE,
                    ):
                        choice = self.pause_screen(score)
                        if choice == "resume":
                            pass
                        elif choice == "restart":
                            return "restart"
                        elif choice == "menu":
                            if score > 0:
                                player_name = get_profile()["player_name"]
                                save_score("snake", player_name, score)
                                save_best_score("snake", player_name, score)
                            return "menu"

                    elif event.key == pygame.K_UP and direction != (0, 1):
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
            elif (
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
                if settings["increase_speed_progressively"]:
                    speed = min(25, speed + 1)
                food = self.random_food(snake)
            else:
                snake.pop()

            self.screen.fill(BACKGROUND)
            self.draw_grid()
            self.draw_food(food)
            self.draw_snake(snake, direction)
            self.draw_score(score)

            pygame.display.flip()
            self.clock.tick(speed)


def main():
    try:
        SnakeGame().run()
    except KeyboardInterrupt:
        pass
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
