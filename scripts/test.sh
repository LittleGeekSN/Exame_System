#!/usr/bin/env bash
set -euo pipefail

if [ -d .venv ]; then
  source .venv/bin/activate
else
  echo "Erreur : environnement virtuel .venv manquant. Exécutez scripts/install.sh d'abord."
  exit 1
fi

pytest --maxfail=1 --disable-warnings -q

echo "Tous les tests sont passés."