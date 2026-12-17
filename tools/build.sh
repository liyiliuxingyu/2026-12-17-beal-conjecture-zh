#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
xelatex -interaction=nonstopmode -halt-on-error main.tex > build/build1.log 2>&1
xelatex -interaction=nonstopmode -halt-on-error main.tex > build/build2.log 2>&1
cp main.pdf build/main.pdf
echo "built main.pdf"
