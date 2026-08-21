import pygame

WIDTH = 540
HEIGHT = 540
GRID_SIZE = 9
CELL_SIZE = WIDTH // GRID_SIZE

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (60, 120, 255)
LIGHT_BLUE = (220, 235, 255)


def create_board():
    return [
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


class SudokuGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Sudoku")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.board = create_board()

    def draw_board(self):
        self.screen.fill(WHITE)
        for row in range(GRID_SIZE + 1):
            line_color = BLACK if row % 3 == 0 else GRAY
            pygame.draw.line(
                self.screen,
                line_color,
                (0, row * CELL_SIZE),
                (WIDTH, row * CELL_SIZE),
                2 if row % 3 == 0 else 1,
            )
        for col in range(GRID_SIZE + 1):
            line_color = BLACK if col % 3 == 0 else GRAY
            pygame.draw.line(
                self.screen,
                line_color,
                (col * CELL_SIZE, 0),
                (col * CELL_SIZE, HEIGHT),
                2 if col % 3 == 0 else 1,
            )

        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                value = self.board[row][col]
                if value != 0:
                    text = self.font.render(str(value), True, BLACK)
                    self.screen.blit(
                        text,
                        (
                            col * CELL_SIZE + CELL_SIZE // 2 - text.get_width() // 2,
                            row * CELL_SIZE + CELL_SIZE // 2 - text.get_height() // 2,
                        ),
                    )

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.draw_board()
            pygame.display.flip()
            self.clock.tick(30)

        pygame.quit()


def main():
    SudokuGame().run()


if __name__ == "__main__":
    main()
