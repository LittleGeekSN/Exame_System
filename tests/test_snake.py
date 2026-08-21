import pytest
from app import snake
from app.games.snake.config import settings


def test_random_food_not_on_snake():
    snake_body = [(0, 0), (1, 0), (2, 0)]
    food = snake.random_food(snake_body)
    assert food not in snake_body
    assert 0 <= food[0] < snake.GRID_WIDTH
    assert 0 <= food[1] < snake.GRID_HEIGHT


def test_random_food_change():
    snake_body = [(x, 0) for x in range(0, snake.GRID_WIDTH)]
    food = snake.random_food(snake_body)
    assert food not in snake_body
    assert 0 <= food[0] < snake.GRID_WIDTH
    assert 0 <= food[1] < snake.GRID_HEIGHT


def test_snake_config_speed_and_wall_rules():
    assert settings["base_speed"] > 0
    assert isinstance(settings["increase_speed_progressively"], bool)
    assert isinstance(settings["allow_wall_wrap"], bool)
