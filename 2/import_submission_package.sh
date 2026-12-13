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

unzip -tq "$archive"
unzip -q "$archive" 'reports/*' -d "$tmp"
reports="$tmp/reports"
for n in 1 3 4 5 6 7 8 9; do
    pdf="$reports/Отчет_ЛР${n}_вариант15.pdf"
    target="$repo_root/2/Lab${n}/Отчет_ЛР${n}.pdf"
    if [[ ! -s "$pdf" ]]; then
        echo "Missing report: $pdf" >&2
        exit 1
    fi
    mkdir -p "$(dirname "$target")"
    cp "$pdf" "$target"
done

mkdir -p "$repo_root/2/reports"
for dir in diagrams screenshots; do
    if [[ -d "$reports/$dir" ]]; then
        mkdir -p "$repo_root/2/reports/$dir"
        cp -a "$reports/$dir/." "$repo_root/2/reports/$dir/"
    fi
done
if [[ -f "$reports/extra_test_log.txt" ]]; then
    cp "$reports/extra_test_log.txt" "$repo_root/2/reports/extra_test_log.txt"
fi

cd "$repo_root"
git add 2/Lab1/Отчет_ЛР1.pdf 2/Lab3/Отчет_ЛР3.pdf 2/Lab4/Отчет_ЛР4.pdf \
        2/Lab5/Отчет_ЛР5.pdf 2/Lab6/Отчет_ЛР6.pdf 2/Lab7/Отчет_ЛР7.pdf \
        2/Lab8/Отчет_ЛР8.pdf 2/Lab9/Отчет_ЛР9.pdf 2/reports/
if git diff --cached --quiet; then
    echo "No report changes to commit."
else
    git commit -m "Add final variant 15 reports and supporting assets"
    git push origin "$branch"
fi
