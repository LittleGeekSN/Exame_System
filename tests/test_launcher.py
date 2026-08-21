from app.launcher import GameLauncher


def test_game_launcher_has_expected_games():
    launcher = GameLauncher.__new__(GameLauncher)
    assert len(launcher.__dict__.get("options", [])) == 5


def test_game_launcher_moves_selection_with_keyboard():
    launcher = GameLauncher.__new__(GameLauncher)
    launcher.selected_index = 0
    launcher.move_selection(1)
    assert launcher.selected_index == 1
    launcher.move_selection(-1)
    assert launcher.selected_index == 0
