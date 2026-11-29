#!/usr/bin/env bash
set -euo pipefail
# Run cspell against all Markdown files in the repository.
# Automatically locates the repo root (the directory containing cspell.json)
# by walking up from the current directory, falling back to the script's repo.
# Usage: ./_local-scripts/run-cspell.sh [-- <extra cspell args>]
# Examples:
#   ./_local-scripts/run-cspell.sh                      # lint all Markdown files
#   ./_local-scripts/run-cspell.sh -- --watch           # re-lint on file changes
#   ./_local-scripts/run-cspell.sh -- docs/index.md     # lint specific file(s)

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Find the config root: nearest directory containing cspell.json,
# searching upward from the current directory.
find_config_root() {
	local dir="$1"
	while [ "$dir" != "/" ]; do
		if [ -f "$dir/cspell.json" ]; then
			echo "$dir"
			return 0
		fi
		dir="$(dirname "$dir")"
	done
	return 1
}

CONFIG_ROOT="$(find_config_root "$PWD" || find_config_root "$REPO_ROOT" || true)"
if [ -z "$CONFIG_ROOT" ]; then
	echo "Could not find cspell.json in any parent directory of:" >&2
	echo "  - $PWD" >&2
	echo "  - $REPO_ROOT" >&2
	exit 1
fi
# Resolve relative path args against the caller's directory before cd,
# so file paths keep working no matter where the script is invoked from.
resolved_args=()
for arg in "$@"; do
	if [ -e "$arg" ] && [ "${arg#/}" = "$arg" ]; then
		resolved_args+=("$PWD/$arg")
	else
		resolved_args+=("$arg")
	fi
done
set -- ${resolved_args[@]+"${resolved_args[@]}"}

cd "$CONFIG_ROOT"
echo "Config root: $CONFIG_ROOT"

# Choose how to invoke cspell: prefer the project's local install,
# fall back to npx (downloads on first use).
if [ -x "node_modules/.bin/cspell" ]; then
	CMD=(node_modules/.bin/cspell)
elif command -v npx >/dev/null 2>&1; then
	CMD=(npx cspell)
else
	echo "cspell not found. Run 'npm install' first, or install Node.js and retry." >&2
	exit 1
fi

# Default to linting all Markdown files when no file args are given.
if [ "$#" -eq 0 ]; then
	set -- "**/*.md"
fi

exec "${CMD[@]}" lint --no-progress "$@"
