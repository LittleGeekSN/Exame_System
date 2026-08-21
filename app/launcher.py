import sys

import pygame

from app.database import check_database, get_best_score, get_profile, set_profile
from app.games.snake.game import SnakeGame
from app.games.sudoku.game import SudokuGame
from app.games.tetris.game import TetrisGame

WIDTH = 700
HEIGHT = 500
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (40, 40, 40)
BLUE = (60, 120, 255)


class GameLauncher:
    options = [
        ("1 - Snake", "snake"),
        ("2 - Sudoku", "sudoku"),
        ("3 - Tetris", "tetris"),
        ("P - Profil", "profile"),
        ("Q - Quitter", "quit"),
    ]

    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        instance.options = list(cls.options)
        return instance

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Arcade Menu")
        self.font = pygame.font.SysFont(None, 42)
        self.title_font = pygame.font.SysFont(None, 58)
        self.selected_index = 0

    def move_selection(self, direction):
        self.selected_index = (self.selected_index + direction) % len(self.options)

    def draw_menu(self):
        self.screen.fill(BLACK)
        title = self.title_font.render("Arcade Games", True, WHITE)
        self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 40))

        status = check_database()
        status_text = "DB: OK" if status["working"] else "DB: ERREUR"
        status_color = (0, 255, 100) if status["working"] else (255, 80, 80)
        db_label = self.font.render(status_text, True, status_color)
        self.screen.blit(db_label, (40, 20))

        profile = get_profile()
        player_label = self.font.render(f"Joueur: {profile['player_name']}", True, WHITE)
        self.screen.blit(player_label, (WIDTH - player_label.get_width() - 40, 20))

        best_snake = get_best_score("snake")
        best_sudoku = get_best_score("sudoku")
        best_tetris = get_best_score("tetris")

        best_label = self.font.render(
            f"Best: Snake {best_snake['score']} | Sudoku {best_sudoku['score']} | Tetris {best_tetris['score']}",
            True,
            WHITE,
        )
        self.screen.blit(best_label, (WIDTH // 2 - best_label.get_width() // 2, 95))

        for index, (label, _) in enumerate(self.options):
            color = BLUE if index == self.selected_index else WHITE
            text = self.font.render(label, True, color)
            self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 140 + index * 70))

    def update_profile(self):
        profile = get_profile()
        current_name = profile["player_name"]
        self.screen.fill(BLACK)
        title = self.title_font.render("Profil", True, WHITE)
        self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 60))

        hint = self.font.render(f"Nom actuel: {current_name}", True, WHITE)
        self.screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 150))

        help_text = self.font.render("Tape ton pseudo puis ENTREE", True, WHITE)
        self.screen.blit(help_text, (WIDTH // 2 - help_text.get_width() // 2, 210))
        pygame.display.flip()

        input_name = current_name
        active = True
        while active:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        set_profile(input_name)
                        return
                    elif event.key == pygame.K_ESCAPE:
                        return
                    elif event.key == pygame.K_BACKSPACE:
                        input_name = input_name[:-1]
                    elif event.unicode and event.unicode.isprintable() and len(input_name) < 16:
                        input_name += event.unicode

            self.screen.fill(BLACK)
            title = self.title_font.render("Profil", True, WHITE)
            self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 60))
            self.screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 150))
            input_surface = self.font.render(input_name, True, BLUE)
            self.screen.blit(input_surface, (WIDTH // 2 - input_surface.get_width() // 2, 260))
            helper = self.font.render("ENTER: valider   ESC: annuler", True, WHITE)
            self.screen.blit(helper, (WIDTH // 2 - helper.get_width() // 2, 320))
            pygame.display.flip()

    def run(self):
        while True:
            self.draw_menu()
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.move_selection(-1)
                    elif event.key == pygame.K_DOWN:
                        self.move_selection(1)
                    elif event.key == pygame.K_RETURN:
                        label, game_name = self.options[self.selected_index]
                        if game_name == "snake":
                            SnakeGame().run()
                        elif game_name == "sudoku":
                            SudokuGame().run()
                        elif game_name == "tetris":
                            TetrisGame().run()
                        elif game_name == "profile":
                            self.update_profile()
                        elif game_name == "quit":
                            pygame.quit()
                            return
                    elif event.key == pygame.K_1:
                        SnakeGame().run()
                    elif event.key == pygame.K_2:
                        SudokuGame().run()
                    elif event.key == pygame.K_3:
                        TetrisGame().run()
                    elif event.key == pygame.K_p:
                        self.update_profile()
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        return


if __name__ == "__main__":
    try:
        GameLauncher().run()
    except KeyboardInterrupt:
        pygame.quit()
        print("Application fermée proprement.")
