import random
import time

import pygame

from app.database import get_profile, save_best_score, save_score

WIDTH = 420
HEIGHT = 840
CELL_SIZE = 42
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE
BLACK = (13, 18, 25)
WHITE = (240, 246, 244)
GRAY = (47, 62, 72)
CYAN = (45, 209, 210)
YELLOW = (244, 202, 73)
MAGENTA = (211, 94, 190)
GREEN = (76, 194, 124)
RED = (235, 91, 91)
BLUE = (83, 130, 226)
ORANGE = (239, 139, 71)

SHAPES = [
    [[1, 1, 1, 1]],
    [[1, 1], [1, 1]],
    [[1, 0, 0], [1, 1, 1]],
    [[0, 0, 1], [1, 1, 1]],
    [[1, 1, 0], [0, 1, 1]],
    [[0, 1, 1], [1, 1, 0]],
    [[1, 1, 1], [0, 1, 0]],
]
COLORS = [CYAN, YELLOW, MAGENTA, GREEN, RED, BLUE, ORANGE]


class TetrisGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Avenir Next", 25, bold=True)
        self.info_font = pygame.font.SysFont("Avenir Next", 17)
        self.board = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.current_x = self.spawn_x(self.current_piece)
        self.current_y = 0
        self.score = 0
        self.lines = 0
        self.level = 1
        self.game_over = False
        self.started_at = time.monotonic()

    def new_piece(self):
        shape = [row[:] for row in random.choice(SHAPES)]
        color = random.choice(COLORS)
        return {"shape": shape, "color": color}

    def spawn_x(self, piece):
        return (GRID_WIDTH - len(piece["shape"][0])) // 2

    def collides(self, piece, x, y):
        for row, values in enumerate(piece["shape"]):
            for col, value in enumerate(values):
                if not value:
                    continue
                board_x, board_y = x + col, y + row
                if board_x < 0 or board_x >= GRID_WIDTH or board_y >= GRID_HEIGHT:
                    return True
                if board_y >= 0 and self.board[board_y][board_x]:
                    return True
        return False

    def rotate(self, piece):
        return {
            "shape": [list(row) for row in zip(*piece["shape"][::-1])],
            "color": piece["color"],
        }

    def lock_piece(self):
        for row, values in enumerate(self.current_piece["shape"]):
            for col, value in enumerate(values):
                if value and self.current_y + row >= 0:
                    self.board[self.current_y + row][self.current_x + col] = (
                        self.current_piece["color"]
                    )
        self.clear_lines()
        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        self.current_x = self.spawn_x(self.current_piece)
        self.current_y = 0
        if self.collides(self.current_piece, self.current_x, self.current_y):
            self.game_over = True

    def clear_lines(self):
        completed = [row for row in self.board if all(row)]
        if completed:
            self.board = [row for row in self.board if not all(row)]
            self.board = [[0] * GRID_WIDTH for _ in completed] + self.board
            self.lines += len(completed)
            self.level = self.lines // 10 + 1
            self.score += [0, 100, 300, 500, 800][len(completed)] * self.level

    def move(self, delta_x, delta_y):
        if not self.collides(
            self.current_piece, self.current_x + delta_x, self.current_y + delta_y
        ):
            self.current_x += delta_x
            self.current_y += delta_y
            return True
        if delta_y > 0:
            self.lock_piece()
        return False

    def draw_board(self):
        self.screen.fill(BLACK)
        for x in range(GRID_WIDTH + 1):
            pygame.draw.line(
                self.screen, GRAY, (x * CELL_SIZE, 0), (x * CELL_SIZE, HEIGHT), 1
            )
        for y in range(GRID_HEIGHT + 1):
            pygame.draw.line(
                self.screen, GRAY, (0, y * CELL_SIZE), (WIDTH, y * CELL_SIZE), 1
            )
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                if self.board[y][x]:
                    self.draw_cell(x, y, self.board[y][x])

        for y, row in enumerate(self.current_piece["shape"]):
            for x, value in enumerate(row):
                if value:
                    self.draw_cell(
                        self.current_x + x,
                        self.current_y + y,
                        self.current_piece["color"],
                    )

        score = self.info_font.render(
            f"SCORE {self.score}   LINES {self.lines}   LEVEL {self.level}", True, WHITE
        )
        self.screen.blit(score, (10, 8))
        controls = self.info_font.render(
            "ARROWS MOVE   UP ROTATE   SPACE DROP   ESC MENU", True, WHITE
        )
        self.screen.blit(controls, (10, HEIGHT - 25))
        if self.game_over:
            message = self.font.render("GAME OVER - ENTER", True, RED)
            self.screen.blit(message, ((WIDTH - message.get_width()) // 2, HEIGHT // 2))

    def draw_cell(self, x, y, color):
        if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
            rect = pygame.Rect(
                x * CELL_SIZE + 1, y * CELL_SIZE + 1, CELL_SIZE - 2, CELL_SIZE - 2
            )
            pygame.draw.rect(self.screen, color, rect, border_radius=4)
            pygame.draw.rect(self.screen, WHITE, rect, 1, border_radius=4)

    def run(self):
        running = True
        fall_timer = 0
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif not self.game_over and event.key == pygame.K_LEFT:
                        self.move(-1, 0)
                    elif not self.game_over and event.key == pygame.K_RIGHT:
                        self.move(1, 0)
                    elif not self.game_over and event.key == pygame.K_DOWN:
                        self.move(0, 1)
                        self.score += 1
                    elif not self.game_over and event.key == pygame.K_UP:
                        rotated = self.rotate(self.current_piece)
                        if not self.collides(rotated, self.current_x, self.current_y):
                            self.current_piece = rotated
                    elif not self.game_over and event.key == pygame.K_SPACE:
                        while self.move(0, 1):
                            self.score += 2
                    elif self.game_over and event.key == pygame.K_RETURN:
                        running = False

            if not self.game_over:
                fall_timer += self.clock.get_time()
                if fall_timer >= max(100, 700 - (self.level - 1) * 60):
                    self.move(0, 1)
                    fall_timer = 0

            self.draw_board()
            pygame.display.flip()
            self.clock.tick(30)

        if self.score:
            player = get_profile()["player_name"]
            save_score("tetris", player, self.score)
            save_best_score("tetris", player, self.score)


def main():
    TetrisGame().run()


if __name__ == "__main__":
    main()
