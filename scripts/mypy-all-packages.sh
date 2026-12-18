#! /usr/bin/sh
set -eu

find ./packages ./tools -name pyproject.toml -exec dirname {} \; |
  while IFS= read -r directory; do
    if find "$directory" \
      \( -name ".venv" -o -name ".mypy_cache" -o -name "__pycache__" -o -name "scripts" \) -prune -o \
      -type f \( -name "*.py" -o -name "*.pyi" \) -print -quit | grep -q .; then
      uv run --directory "$directory" mypy "$@" . || exit
    fi
  done
