#!/bin/sh
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
"${CXX:-g++}" -std=c++17 -O3 pruefer.cpp -o "$build/pruefer"
"$build/pruefer" > "$build/ausgabe.txt"
diff -u ausgabe.txt "$build/ausgabe.txt"
cat "$build/ausgabe.txt"
