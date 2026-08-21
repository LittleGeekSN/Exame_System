from app.database import (
    check_database,
    get_best_score,
    get_profile,
    get_top_scores,
    reset_scores,
    save_best_score,
    save_score,
    set_profile,
)


def test_save_score_and_get_top_scores():
    save_score("snake", "alice", 120)
    save_score("snake", "bob", 50)

    scores = get_top_scores("snake", limit=5)

    assert len(scores) >= 2
    assert scores[0]["player_name"] in {"alice", "bob"}
    assert scores[0]["score"] >= scores[1]["score"]


def test_database_health_and_profile_update():
    status = check_database()
    assert status["connected"] is True
    assert status["working"] is True

    set_profile("player-test")
    profile = get_profile()
    assert profile["player_name"] == "player-test"


def test_best_score_is_saved_per_game():
    save_best_score("snake", "alice", 130)
    save_best_score("snake", "bob", 200)
    save_best_score("sudoku", "charlie", 10)

    best_snake = get_best_score("snake")
    best_sudoku = get_best_score("sudoku")

    assert best_snake["score"] == 200
    assert best_snake["player_name"] == "bob"
    assert best_sudoku["score"] == 10
    assert best_sudoku["player_name"] == "charlie"


def test_reset_scores_clears_history_and_best_scores():
    save_score("snake", "alice", 120)
    save_best_score("snake", "alice", 120)

    reset_scores()

    assert get_top_scores("snake") == []
    assert get_best_score("snake")["score"] == 0
