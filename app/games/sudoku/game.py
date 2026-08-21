import time

import pygame

from app.database import get_profile, save_best_score, save_score

WIDTH = 720
HEIGHT = 800
GRID_SIZE = 9
CELL_SIZE = WIDTH // GRID_SIZE

WHITE = (245, 248, 246)
BLACK = (17, 24, 28)
GRAY = (155, 170, 171)
BLUE = (39, 112, 180)
LIGHT_BLUE = (213, 232, 245)
RED = (210, 65, 65)
GREEN = (38, 145, 103)

PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def create_board():
    return [row[:] for row in PUZZLE]


def is_valid_move(board, row, col, value):
    if any(
        board[row][other_col] == value
        for other_col in range(GRID_SIZE)
        if other_col != col
    ):
        return False
    if any(
        board[other_row][col] == value
        for other_row in range(GRID_SIZE)
        if other_row != row
    ):
        return False
    box_row = row // 3 * 3
    box_col = col // 3 * 3
    return all(
        board[other_row][other_col] != value
        for other_row in range(box_row, box_row + 3)
        for other_col in range(box_col, box_col + 3)
        if (other_row, other_col) != (row, col)
    )


def solve_board(board):
    empty = next(
        (
            (row, col)
            for row in range(GRID_SIZE)
            for col in range(GRID_SIZE)
            if board[row][col] == 0
        ),
        None,
    )
    if empty is None:
        return True

    row, col = empty
    for value in range(1, 10):
        if is_valid_move(board, row, col, value):
            board[row][col] = value
            if solve_board(board):
                return True
            board[row][col] = 0
    return False


def is_solved(board, solution):
    return board == solution


class SudokuGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Sudoku")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Avenir Next", 34, bold=True)
        self.info_font = pygame.font.SysFont("Avenir Next", 18)
        self.board = create_board()
        self.fixed_cells = {
            (row, col)
            for row in range(GRID_SIZE)
            for col in range(GRID_SIZE)
            if self.board[row][col]
        }
        self.solution = create_board()
        solve_board(self.solution)
        self.selected = (0, 0)
        self.started_at = time.monotonic()
        self.finished = False
        self.score = 0

    def draw_board(self):
        self.screen.fill(WHITE)
        selected_row, selected_col = self.selected
        selected_rect = pygame.Rect(
            selected_col * CELL_SIZE, selected_row * CELL_SIZE, CELL_SIZE, CELL_SIZE
        )
        pygame.draw.rect(self.screen, LIGHT_BLUE, selected_rect)

        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                value = self.board[row][col]
                if value:
                    color = BLACK if (row, col) in self.fixed_cells else BLUE
                    if value != self.solution[row][col]:
                        color = RED
                    text = self.font.render(str(value), True, color)
                    self.screen.blit(
                        text,
                        (
                            col * CELL_SIZE + (CELL_SIZE - text.get_width()) // 2,
                            row * CELL_SIZE + 9,
                        ),
                    )

        for row in range(GRID_SIZE + 1):
            color = BLACK if row % 3 == 0 else GRAY
            width = 3 if row % 3 == 0 else 1
            pygame.draw.line(
                self.screen,
                color,
                (0, row * CELL_SIZE),
                (WIDTH, row * CELL_SIZE),
                width,
            )
        for col in range(GRID_SIZE + 1):
            color = BLACK if col % 3 == 0 else GRAY
            width = 3 if col % 3 == 0 else 1
            pygame.draw.line(
                self.screen,
                color,
                (col * CELL_SIZE, 0),
                (col * CELL_SIZE, WIDTH),
                width,
            )

        if self.finished:
            message = f"Bravo ! Score : {self.score}"
            color = GREEN
        else:
            message = "Fleches : naviguer   1-9 : remplir   0 : effacer   ESC : menu"
            color = BLACK
        label = self.info_font.render(message, True, color)
        self.screen.blit(label, ((WIDTH - label.get_width()) // 2, WIDTH + 26))

    def handle_key(self, key):
        row, col = self.selected
        if key == pygame.K_UP:
            self.selected = ((row - 1) % GRID_SIZE, col)
        elif key == pygame.K_DOWN:
            self.selected = ((row + 1) % GRID_SIZE, col)
        elif key == pygame.K_LEFT:
            self.selected = (row, (col - 1) % GRID_SIZE)
        elif key == pygame.K_RIGHT:
            self.selected = (row, (col + 1) % GRID_SIZE)
        elif not self.finished and (row, col) not in self.fixed_cells:
            if pygame.K_1 <= key <= pygame.K_9:
                self.board[row][col] = key - pygame.K_0
            elif key in (pygame.K_0, pygame.K_BACKSPACE, pygame.K_DELETE):
                self.board[row][col] = 0

            if is_solved(self.board, self.solution):
                self.finished = True
                elapsed = int(time.monotonic() - self.started_at)
                self.score = max(100, 1000 - elapsed * 5)
                player = get_profile()["player_name"]
                save_score("sudoku", player, self.score)
                save_best_score("sudoku", player, self.score)

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    else:
                        self.handle_key(event.key)

            self.draw_board()
            pygame.display.flip()
            self.clock.tick(30)


def main():
    SudokuGame().run()
    pygame.quit()


if __name__ == "__main__":
    main()
