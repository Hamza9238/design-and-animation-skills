#!/usr/bin/env bash
# Universal macOS / Linux installer wrapper for Premium Frontend Design & Motion Intelligence.
# Usage: ./install.sh --editor cursor --target /path/to/your-project --with-mcp
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if command -v python3 >/dev/null 2>&1; then
  exec python3 "$SCRIPT_DIR/tools/install-editor.py" "$@"
elif command -v python >/dev/null 2>&1; then
  exec python "$SCRIPT_DIR/tools/install-editor.py" "$@"
elif command -v node >/dev/null 2>&1; then
  exec node "$SCRIPT_DIR/bin/install.mjs" "$@"
else
  echo "Error: Python 3 or Node.js is required to run the installer." >&2
  exit 1
fi
