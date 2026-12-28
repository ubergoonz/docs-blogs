#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required. Install uv and run 'uv sync --locked' in the repository." >&2
  exit 1
fi

cd "$REPO_ROOT"
exec uv run --locked --no-sync python "$SCRIPT_DIR/update_navigation.py" "$@"