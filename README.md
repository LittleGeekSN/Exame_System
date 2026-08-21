# Arcade multi-jeux

Ce projet est un menu d’arcade qui permet de lancer plusieurs mini-jeux en Python avec Pygame.

## Jeux disponibles

- Snake
- Sudoku
- Tetris

## Structure du projet

- `app/launcher.py` : menu principal avec navigation clavier
- `app/games/snake/game.py` : jeu Snake
- `app/games/sudoku/game.py` : jeu Sudoku
- `app/games/tetris/game.py` : jeu Tetris
- `tests/` : tests automatisés
- `scripts/` : scripts d’installation, de test et de nettoyage
- `.github/workflows/ci.yml` : pipeline CI GitHub Actions
- `requirements.txt` : dépendances Python
- `.gitignore` : fichiers et dossiers ignorés

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer le menu principal

```bash
source .venv/bin/activate
python -m app.launcher
```

## Lancer un jeu directement

```bash
source .venv/bin/activate
python -m app.games.snake.game
python -m app.games.sudoku.game
python -m app.games.tetris.game
```

## Exécuter les tests

```bash
source .venv/bin/activate
python -m pytest --maxfail=1 --disable-warnings -q
```

## Nettoyage

```bash
bash scripts/clean.sh
```

## Contrôles du menu

- `↑` / `↓` : déplacer la sélection
- `Entrée` : lancer le jeu sélectionné
- `1`, `2`, `3` : accès rapide aux jeux
- `Q` : quitter

## Pipeline CI

Le workflow GitHub Actions exécute automatiquement :

- installation de Python
- installation des dépendances
- exécution des tests avec `pytest`

## Dépendances

- `pygame`
- `pytest`
