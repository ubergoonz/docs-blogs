#!/usr/bin/env bash
set -euo pipefail
# Upgrade Zensical and rebuild the lockfile and environment.
# Automatically locates the project root (the directory containing
# pyproject.toml) by walking up from the current directory, falling back to
# the script's repo.
# Usage: ./_local-scripts/upgrade-zensical.sh [version]
# Examples:
#   ./_local-scripts/upgrade-zensical.sh          # upgrade to the latest release
#   ./_local-scripts/upgrade-zensical.sh 0.1.4    # upgrade to a specific version

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TARGET_VERSION="${1:-}"

# Find the project root: nearest directory containing pyproject.toml,
# searching upward from the current directory.
find_project_root() {
	local dir="$1"
	while [ "$dir" != "/" ]; do
		if [ -f "$dir/pyproject.toml" ]; then
			echo "$dir"
			return 0
		fi
		dir="$(dirname "$dir")"
	done
	return 1
}

PROJECT_ROOT="$(find_project_root "$PWD" || find_project_root "$REPO_ROOT" || true)"
if [ -z "$PROJECT_ROOT" ]; then
	echo "Could not find pyproject.toml in any parent directory of:" >&2
	echo "  - $PWD" >&2
	echo "  - $REPO_ROOT" >&2
	exit 1
fi
cd "$PROJECT_ROOT"
echo "Project root: $PROJECT_ROOT"

if ! command -v uv >/dev/null 2>&1; then
	echo "uv not found. Install uv (https://docs.astral.sh/uv/) and retry." >&2
	exit 1
fi

OLD_VERSION="$(uv run --no-sync zensical --version 2>/dev/null || echo "not installed")"
echo "Current version: $OLD_VERSION"

# When a target version is given, raise the floor in pyproject.toml so the
# lockfile cannot silently resolve below it.
if [ -n "$TARGET_VERSION" ]; then
	if ! grep -Eq '"zensical[^"]*"' pyproject.toml; then
		echo "No zensical dependency found in pyproject.toml." >&2
		exit 1
	fi
	sed -i '' -E "s/\"zensical[^\"]*\"/\"zensical>=${TARGET_VERSION}\"/" pyproject.toml
	echo "Updated constraint: zensical>=${TARGET_VERSION}"
else
	echo "Upgrading to the latest release..."
fi

uv lock --upgrade-package zensical
uv sync --locked

NEW_VERSION="$(uv run --no-sync zensical --version)"
echo "Installed version: $NEW_VERSION"

echo "Verifying the site builds..."
uv run --no-sync zensical build --clean

if [ "$OLD_VERSION" = "$NEW_VERSION" ]; then
	echo "Already on ${NEW_VERSION}; nothing changed."
else
	echo "Upgrade complete: ${OLD_VERSION} -> ${NEW_VERSION}"
	echo "Remember to commit pyproject.toml (if changed) and uv.lock."
fi
