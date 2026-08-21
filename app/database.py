import os
import sqlite3
from typing import Dict, List

if os.environ.get("TESTING") == "1":
    DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "test_game_data.db")
else:
    DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "game_data.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game_name TEXT NOT NULL,
            player_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS profile (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            player_name TEXT NOT NULL DEFAULT 'Joueur'
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS best_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game_name TEXT NOT NULL UNIQUE,
            player_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        "INSERT OR IGNORE INTO profile (id, player_name) VALUES (1, 'Joueur')"
    )
    conn.commit()
    conn.close()


def check_database() -> Dict[str, bool]:
    try:
        conn = get_connection()
        conn.execute("SELECT 1")
        conn.close()
        return {"connected": True, "working": True}
    except Exception:
        return {"connected": False, "working": False}


def set_profile(player_name: str):
    clean_name = (player_name or "Joueur").strip() or "Joueur"
    conn = get_connection()
    existing = conn.execute(
        "SELECT 1 FROM profile WHERE id = 1"
    ).fetchone()
    if existing:
        conn.execute(
            "UPDATE profile SET player_name = ? WHERE id = 1",
            (clean_name,),
        )
    else:
        conn.execute(
            "INSERT INTO profile (id, player_name) VALUES (1, ?)",
            (clean_name,),
        )
    conn.commit()
    conn.close()


def get_profile() -> Dict[str, str]:
    conn = get_connection()
    row = conn.execute(
        "SELECT player_name FROM profile WHERE id = 1"
    ).fetchone()
    conn.close()
    if row is None:
        return {"player_name": "Joueur"}
    return {"player_name": row["player_name"]}


def save_score(game_name: str, player_name: str, score: int):
    conn = get_connection()
    conn.execute(
        "INSERT INTO scores (game_name, player_name, score) VALUES (?, ?, ?)",
        (game_name, player_name, int(score)),
    )
    conn.commit()
    conn.close()


def get_top_scores(game_name: str, limit: int = 10) -> List[Dict[str, object]]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT game_name, player_name, score, created_at FROM scores WHERE game_name = ? ORDER BY score DESC, created_at DESC LIMIT ?",
        (game_name, int(limit)),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def save_best_score(game_name: str, player_name: str, score: int):
    conn = get_connection()
    existing = conn.execute(
        "SELECT score FROM best_scores WHERE game_name = ?",
        (game_name,),
    ).fetchone()

    if existing is None:
        conn.execute(
            "INSERT INTO best_scores (game_name, player_name, score) VALUES (?, ?, ?)",
            (game_name, player_name, int(score)),
        )
    elif int(score) > int(existing["score"]):
        conn.execute(
            "UPDATE best_scores SET player_name = ?, score = ?, updated_at = CURRENT_TIMESTAMP WHERE game_name = ?",
            (player_name, int(score), game_name),
        )
    conn.commit()
    conn.close()


def get_best_score(game_name: str) -> Dict[str, object]:
    conn = get_connection()
    row = conn.execute(
        "SELECT game_name, player_name, score FROM best_scores WHERE game_name = ?",
        (game_name,),
    ).fetchone()
    conn.close()

    if row is None:
        return {"game_name": game_name, "player_name": "-", "score": 0}
    return {"game_name": row["game_name"], "player_name": row["player_name"], "score": row["score"]}


def reset_scores():
    conn = get_connection()
    conn.execute("DELETE FROM scores")
    conn.execute("DELETE FROM best_scores")
    conn.commit()
    conn.close()


init_db()
