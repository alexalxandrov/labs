#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! -f "$1" ]]; then
    echo "Usage: bash 2/import_submission_package.sh /path/to/labs_variant15_completed.zip" >&2
    exit 2
fi

repo_root="$(git rev-parse --show-toplevel)"
branch="$(git -C "$repo_root" branch --show-current)"
if [[ "$branch" != "variant-15-complete" ]]; then
    echo "Switch to branch variant-15-complete before importing (current: $branch)." >&2
    exit 2
fi

archive="$(realpath "$1")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
unpacked="$tmp/unpacked"
mkdir -p "$unpacked"

unzip -tq "$archive"
unzip -q "$archive" -d "$unpacked"

for n in 1 3 4 5 6 7 8 9; do
    mapfile -d '' matches < <(
        find "$unpacked" -type f \\( -iname "Отчет_ЛР${n}_вариант15.pdf" -o -iname "Отчет_ЛР${n}.pdf" \\) -print0
    )
    if [[ ${#matches[@]} -eq 0 ]]; then
        echo "Missing PDF for Lab ${n}. Archive contents:" >&2
        find "$unpacked" -type f -printf '%P\\n' | head -100 >&2
        exit 1
    fi
    if [[ ${#matches[@]} -gt 1 ]]; then
        printf 'Found multiple PDFs for Lab %s; using: %s\\n' "$n" "${matches[0]}" >&2
    fi
    target="$repo_root/2/Lab${n}/Отчет_ЛР${n}.pdf"
    mkdir -p "$(dirname "$target")"
    cp "${matches[0]}" "$target"
    echo "Imported Lab ${n} report."
done

mkdir -p "$repo_root/2/reports/diagrams" "$repo_root/2/reports/screenshots"

copied_images=0
copied_diagrams=0
while IFS= read -r -d '' file; do
    rel="${file#"$unpacked"/}"
    lower_rel="$(printf '%s' "$rel" | tr '[:upper:]' '[:lower:]')"
    base="$(basename "$file")"
    case "$lower_rel" in
        *diagram*|*flowchart*|*block*|*scheme*|*схем*|*блок*)
            dest="$repo_root/2/reports/diagrams/$base"
            copied_diagrams=$((copied_diagrams + 1))
            ;;
        *)
            dest="$repo_root/2/reports/screenshots/$base"
            copied_images=$((copied_images + 1))
            ;;
    esac
    if [[ -e "$dest" ]] && ! cmp -s "$file" "$dest"; then
        stem="${base%.*}"
        ext="${base##*.}"
        suffix=2
        while [[ -e "${dest%/*}/${stem}_${suffix}.${ext}" ]]; do
            suffix=$((suffix + 1))
        done
        dest="${dest%/*}/${stem}_${suffix}.${ext}"
    fi
    cp "$file" "$dest"
done < <(find "$unpacked" -type f \\( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.webp' \\) -print0)

while IFS= read -r -d '' file; do
    cp "$file" "$repo_root/2/reports/diagrams/$(basename "$file")"
done < <(find "$unpacked" -type f -iname '*.dot' -print0)

while IFS= read -r -d '' file; do
    cp "$file" "$repo_root/2/reports/$(basename "$file")"
done < <(find "$unpacked" -type f -iname 'extra_test_log.txt' -print0)

printf 'Imported %s screenshot/image files and %s diagram image files.\\n' "$copied_images" "$copied_diagrams"

cd "$repo_root"
git add 2/Lab1/Отчет_ЛР1.pdf 2/Lab3/Отчет_ЛР3.pdf 2/Lab4/Отчет_ЛР4.pdf \\
        2/Lab5/Отчет_ЛР5.pdf 2/Lab6/Отчет_ЛР6.pdf 2/Lab7/Отчет_ЛР7.pdf \\
        2/Lab8/Отчет_ЛР8.pdf 2/Lab9/Отчет_ЛР9.pdf 2/reports/

if git diff --cached --quiet; then
    echo "No report changes to commit."
else
    git commit -m "Add final variant 15 reports and supporting assets"
    git push origin "$branch"
fi

echo
echo "Final tracked submission files:"
git status --short
