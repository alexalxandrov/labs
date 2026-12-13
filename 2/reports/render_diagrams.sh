#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"
diagram_dir="$script_dir/diagrams/исправленные"
if ! command -v dot >/dev/null 2>&1; then
    echo "Graphviz is required. Install Graphviz and run this script again." >&2
    exit 1
fi
for source in "$diagram_dir"/*.dot; do
    dot -Tsvg "$source" -o "${source%.dot}.svg"
    dot -Tpng "$source" -o "${source%.dot}.png"
done
echo "Corrected diagrams were created in: $diagram_dir"
