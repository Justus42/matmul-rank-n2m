#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 pointbound.py
python3 linebudget.py
python3 budget.py
if [[ "${1-}" == --kontrolle ]]; then
  t=$(mktemp -d)
  trap 'rm -rf "$t"' EXIT
  "${CXX:-c++}" -O3 -std=c++17 colors.cpp -o "$t/colors"
  "${CXX:-c++}" -O3 -std=c++17 universal.cpp -o "$t/universal"
  printf '%s\n' '0 0 0 1 3 3 4' | "$t/colors" "$t/budgets" 6 8 10
  awk 'NF != 32 {exit 1}' "$t/budgets"
  "$t/universal" "$t/rest" 6 8 10 < "$t/budgets"
  test ! -s "$t/rest"
fi
