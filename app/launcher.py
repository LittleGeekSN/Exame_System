from typing import ClassVar

import pygame

from app.database import (
    check_database,
    get_best_score,
    get_profile,
    reset_scores,
    set_profile,
)
from app.games.snake.game import SnakeGame
from app.games.sudoku.game import SudokuGame
from app.games.tetris.game import TetrisGame

WIDTH = 900
HEIGHT = 650
BACKGROUND = (15, 22, 32)
BACKGROUND_TOP = (27, 42, 51)
PANEL = (27, 38, 47)
PANEL_LIGHT = (35, 51, 59)
WHITE = (240, 246, 244)
MUTED = (157, 177, 177)
TEAL = (68, 214, 190)
CORAL = (255, 123, 91)
GOLD = (255, 203, 93)
RED = (255, 105, 105)


class GameLauncher:
    options: ClassVar[list[tuple[str, str]]] = [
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
        pygame.display.set_caption("Arcade // Game Select")
        self.font = pygame.font.SysFont("Avenir Next", 27)
        self.title_font = pygame.font.SysFont("Avenir Next", 52, bold=True)
        self.small_font = pygame.font.SysFont("Avenir Next", 17)
        self.score_font = pygame.font.SysFont("Avenir Next", 24, bold=True)
        self.selected_index = 0

    def move_selection(self, direction):
        self.selected_index = (self.selected_index + direction) % len(self.options)

    def restore_display(self):
        """Restore the launcher window after a game resizes it."""
        pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Arcade // Game Select")
        self.draw_menu()
        pygame.display.flip()

    def draw_menu(self):
        self.draw_background()

        title = self.title_font.render("ARCADE", True, WHITE)
        self.screen.blit(title, (40, 28))
        subtitle = self.small_font.render("SELECT YOUR NEXT CHALLENGE", True, TEAL)
        self.screen.blit(subtitle, (43, 88))
        pygame.draw.line(self.screen, TEAL, (40, 116), (860, 116), 2)

        status = check_database()
        status_text = "DB: OK" if status["working"] else "DB: ERREUR"
        status_color = TEAL if status["working"] else RED
        self.draw_badge(status_text, 40, 130, status_color)

        profile = get_profile()
        player_label = self.small_font.render(
            f"PLAYER  /  {profile['player_name'].upper()}", True, WHITE
        )
        self.screen.blit(player_label, (WIDTH - player_label.get_width() - 40, 141))

        best_snake = get_best_score("snake")
        best_sudoku = get_best_score("sudoku")
        best_tetris = get_best_score("tetris")

        scores = [
            ("SNAKE", best_snake["score"], CORAL),
            ("SUDOKU", best_sudoku["score"], GOLD),
            ("TETRIS", best_tetris["score"], TEAL),
        ]
        for index, (game_name, score, color) in enumerate(scores):
            self.draw_score_card(290 + index * 190, 127, game_name, score, color)

        for index, (label, _) in enumerate(self.options):
            row = pygame.Rect(40, 220 + index * 60, 820, 50)
            selected = index == self.selected_index
            row_color = PANEL_LIGHT if selected else PANEL
            border_color = TEAL if selected else (47, 65, 70)
            pygame.draw.rect(self.screen, row_color, row, border_radius=8)
            pygame.draw.rect(self.screen, border_color, row, 1, border_radius=8)
            if selected:
                pygame.draw.rect(
                    self.screen, TEAL, (40, row.y, 5, row.height), border_radius=3
                )
            color = BACKGROUND if selected else WHITE
            text = self.font.render(label, True, color)
            self.screen.blit(text, (64, row.y + (row.height - text.get_height()) // 2))
            hint = self.small_font.render(
                "ENTER", True, BACKGROUND if selected else MUTED
            )
            self.screen.blit(hint, (775, row.y + 17))

        footer = self.small_font.render(
            "ARROW KEYS  MOVE     ENTER  PLAY     Q  EXIT", True, MUTED
        )
        self.screen.blit(footer, (40, 610))

    def draw_background(self):
        for y in range(HEIGHT):
            blend = y / HEIGHT
            color = tuple(
                int(BACKGROUND_TOP[channel] * (1 - blend) + BACKGROUND[channel] * blend)
                for channel in range(3)
            )
            pygame.draw.line(self.screen, color, (0, y), (WIDTH, y))
        for x in range(-HEIGHT, WIDTH, 42):
            pygame.draw.line(self.screen, (22, 35, 42), (x, HEIGHT), (x + HEIGHT, 0), 1)

    def draw_badge(self, text, x, y, color):
        label = self.small_font.render(text, True, color)
        badge = pygame.Rect(x, y, label.get_width() + 24, 28)
        pygame.draw.rect(self.screen, PANEL, badge, border_radius=14)
        pygame.draw.rect(self.screen, color, badge, 1, border_radius=14)
        self.screen.blit(label, (x + 12, y + 5))

    def draw_score_card(self, x, y, game_name, score, color):
        card = pygame.Rect(x, y, 140, 61)
        pygame.draw.rect(self.screen, PANEL, card, border_radius=8)
        pygame.draw.rect(self.screen, color, (x, y, 4, card.height), border_radius=3)
        name_label = self.small_font.render(game_name, True, MUTED)
        score_label = self.score_font.render(str(score), True, WHITE)
        self.screen.blit(name_label, (x + 15, y + 9))
        self.screen.blit(score_label, (x + 15, y + 28))

    def update_profile(self):
        profile = get_profile()
        current_name = profile["player_name"]
        self.draw_background()
        title = self.title_font.render("PROFILE", True, WHITE)
        self.screen.blit(title, (40, 38))
        pygame.draw.line(self.screen, TEAL, (40, 116), (860, 116), 2)

        hint = self.small_font.render(
            f"CURRENT NAME  /  {current_name.upper()}", True, MUTED
        )
        self.screen.blit(hint, (40, 145))

        help_text = self.font.render("Enter a new player name", True, WHITE)
        self.screen.blit(help_text, (40, 190))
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
                    elif event.key == pygame.K_r:
                        if self.confirm_reset_scores():
                            reset_scores()
                        return
                    elif event.key == pygame.K_ESCAPE:
                        return
                    elif event.key == pygame.K_BACKSPACE:
                        input_name = input_name[:-1]
                    elif (
                        event.unicode
                        and event.unicode.isprintable()
                        and len(input_name) < 16
                    ):
                        input_name += event.unicode

            self.draw_background()
            self.screen.blit(title, (40, 38))
            pygame.draw.line(self.screen, TEAL, (40, 116), (860, 116), 2)
            self.screen.blit(hint, (40, 145))
            input_box = pygame.Rect(40, 235, 620, 58)
            pygame.draw.rect(self.screen, PANEL, input_box, border_radius=8)
            pygame.draw.rect(self.screen, TEAL, input_box, 2, border_radius=8)
            input_surface = self.font.render(input_name, True, TEAL)
            self.screen.blit(input_surface, (58, 249))
            helper = self.small_font.render(
                "ENTER  SAVE     R  RESET SCORES     ESC  CANCEL", True, MUTED
            )
            self.screen.blit(helper, (40, 320))
            pygame.display.flip()

    def confirm_reset_scores(self):
        while True:
            self.draw_background()
            title = self.title_font.render("RESET SCORES?", True, CORAL)
            self.screen.blit(title, (40, 55))
            message = self.font.render(
                "This will erase every saved score.", True, WHITE
            )
            self.screen.blit(message, (40, 145))
            helper = self.small_font.render(
                "Y  CONFIRM        N / ESC  CANCEL", True, MUTED
            )
            self.screen.blit(helper, (40, 220))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_y:
                        return True
                    if event.key in (pygame.K_n, pygame.K_ESCAPE):
                        return False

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
                        _, game_name = self.options[self.selected_index]
                        if game_name == "snake":
                            SnakeGame().run()
                            self.restore_display()
                        elif game_name == "sudoku":
                            SudokuGame().run()
                            self.restore_display()
                        elif game_name == "tetris":
                            TetrisGame().run()
                            self.restore_display()
                        elif game_name == "profile":
                            self.update_profile()
                        elif game_name == "quit":
                            pygame.quit()
                            return
                    elif event.key == pygame.K_1:
                        SnakeGame().run()
                        self.restore_display()
                    elif event.key == pygame.K_2:
                        SudokuGame().run()
                        self.restore_display()
                    elif event.key == pygame.K_3:
                        TetrisGame().run()
                        self.restore_display()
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
