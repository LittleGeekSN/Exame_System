# Arcade multi-jeux

Ce projet est un menu d’arcade en Python (Pygame) qui regroupe plusieurs mini-jeux : `Snake`, `Sudoku` et `Tetris`.

## Contenu principal

- `app/launcher.py` : menu principal et navigation
- `app/games/...` : dossiers de chaque jeu (`snake`, `sudoku`, `tetris`)
- `app/database.py` : accès SQLite, profils, scores et meilleurs scores
- `scripts/` : utilitaires (installation, tests, vérification BD)
- `tests/` : tests automatisés pytest
- `.github/workflows/ci.yml` : pipeline CI (inclut un test smoke DB)

## Installation (locale)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Lancer l'application

```bash
source .venv/bin/activate
python -m app.launcher
```

### Lancer un jeu directement

```bash
source .venv/bin/activate
python -m app.games.snake.game
python -m app.games.sudoku.game
python -m app.games.tetris.game
```

## Base de données (SQLite)

- Le projet utilise SQLite pour la persistance légère (fichier `game_data.db`).
- `app/database.py` expose :
	- `save_score(game, player, score)` — stocke un score chronologique
	- `get_top_scores(game, limit)` — récupère les meilleurs scores
	- `save_best_score(game, player, score)` / `get_best_score(game)` — meilleur score par jeu
	- `get_profile()` / `set_profile(name)` — profil joueur courant

- Un script de vérification `scripts/check_db_connection.py` initialise la BD si besoin et valide la connectivité — utilisé par le workflow CI.

> Remarque : `game_data.db` est généré localement. Il est recommandé de l'ajouter à `.gitignore` (et il est déjà dans le fichier `.gitignore` du projet).

## Tests

```bash
source .venv/bin/activate
SDL_VIDEODRIVER=dummy python3 -m pytest --maxfail=1 --disable-warnings -q
```

- Les tests s'exécutent en mode headless (`SDL_VIDEODRIVER=dummy`) pour éviter les dépendances d'affichage lors de CI.

## CI (GitHub Actions)

- Le workflow `.github/workflows/ci.yml` effectue :
	1. installation de Python et des dépendances
	2. exécution de `scripts/check_db_connection.py` (smoke-test DB)
	3. exécution de la suite `pytest`

Si le test smoke DB échoue, la CI s'arrête avant d'exécuter les tests.

## Contrôles (menu)

- `↑` / `↓` : déplacer la sélection
- `Entrée` : lancer le jeu sélectionné
- `1`, `2`, `3` : accès rapide aux jeux
- `P` : ouvrir l'éditeur de profil (changer le pseudo joueur)
- `Q` / `ESC` : quitter

## Scores et fin de partie

- À la fin d'une partie, le score est enregistré automatiquement dans la BD et le meilleur score par jeu est mis à jour.
- Le menu affiche les meilleurs scores actuels pour `Snake`, `Sudoku` et `Tetris`.

## Git / Push — conseils rapides

- Si tu veux pousser ce dépôt vers ton compte GitHub :

```bash
# créer le dépôt sur GitHub (via l'interface web), puis :
git remote set-url origin https://github.com/<TON_UTILISATEUR>/<TON_REPO>.git
git push -u origin main
```

- Si tu n'as pas les droits sur le remote actuel (`LittleGeekSN/Exame_System.git`), GitHub renverra une erreur 403 — crée un repo sur ton compte ou demande l'accès au propriétaire.

## Fichiers utiles

- `scripts/check_db_connection.py` — smoke-test BD (appelé par CI)
- `scripts/install.sh`, `scripts/test.sh`, `scripts/clean.sh` — utilitaires d'aide

## Nettoyage

```bash
bash scripts/clean.sh
```

## Dépendances

- `pygame-ce` (fourni sous le module d'import `pygame`)
- `pytest`

---
Si tu veux que j'ajoute une section "Meilleurs scores" dans l'interface ou une page de configuration dans le launcher, je peux l'implémenter ensuite.
