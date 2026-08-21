#!/usr/bin/env bash
set -euo pipefail

rm -rf .venv __pycache__
find . -name '*.pyc' -delete
find . -name '__pycache__' -type d -prune -exec rm -rf '{}' +

echo "Nettoyage terminé."