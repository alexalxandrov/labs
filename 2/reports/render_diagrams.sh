#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"
source_dir="$script_dir/diagrams/исправленные"

if ! command -v dot >/dev/null 2>&1; then
    echo "Graphviz is required. Install Graphviz and run this script again." >&2
    exit 1
fi

if [[ ! -d "$source_dir" ]]; then
    echo "Corrected Graphviz sources are missing: $source_dir" >&2
    exit 1
fi

shopt -s nullglob
sources=("$source_dir"/*.dot)
if [[ ${#sources[@]} -eq 0 ]]; then
    echo "No corrected DOT files found in $source_dir" >&2
    exit 1
fi

for source in "${sources[@]}"; do
    dot -Tpng -Gdpi=180 "$source" -o "${source%.dot}.png"
done

echo "Rendered ${#sources[@]} corrected diagrams."
