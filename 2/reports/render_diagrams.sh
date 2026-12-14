#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"
if ! command -v dot >/dev/null 2>&1; then
    echo "Graphviz is required. Install Graphviz and run this script again." >&2
    exit 1
fi
for source in "$script_dir"/diagrams/*.dot; do
    dot -Tpng -Gdpi=180 "$source" -o "${source%.dot}.png"
done
for source in "$script_dir"/diagrams/исправленные/*.dot; do
    dot -Tpng -Gdpi=180 "$source" -o "${source%.dot}.png"
done
echo "PNG diagrams were refreshed from the current DOT source files."
