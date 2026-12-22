#!/bin/sh
# Re-run of the programs read in opus-gegenlesung-typ-3000-4001.md.
# Usage: sh run.sh            (about one minute: reruns and the independent rebuild)
#        sh run.sh --rahmen   (additionally Opus' rahmen.py with budget 18, about three minutes)
set -eu
here=$(cd "$(dirname "$0")" && pwd)
src="$here/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp "$src/chatgpt-typ-3000/capuniv.cpp" "$src/chatgpt-typ-3000/mark14.py" \
   "$src/chatgpt-typ-4001/frames.cpp" "$src/chatgpt-typ-4001/pruefe15.py" "$tmp/"
cd "$tmp"
"${CXX:-c++}" -std=c++17 -O3 capuniv.cpp -o capuniv
"${CXX:-c++}" -std=c++17 -O3 frames.cpp -o frames
{ ./capuniv; python3 mark14.py; } > typ-3000.out
diff typ-3000.out "$src/chatgpt-typ-3000/ausgabe.txt" && echo "typ-3000: identical to ausgabe.txt"
python3 pruefe15.py > typ-4001.out
diff typ-4001.out "$src/chatgpt-typ-4001/typ-4001-referenz.txt" && echo "typ-4001: identical to typ-4001-referenz.txt"
# mark14.py without its only n = 3 dependent filter (threshold 9 = 3n)
sed 's/if unrestricted+(m+1-N)<9:cnt\[.normal.\]+=1;continue/pass/' mark14.py > mark14-ohne-normal.py
python3 mark14.py > a.out; python3 mark14-ohne-normal.py > b.out
diff a.out b.out && echo "mark14.py without the 3n filter: identical output"
python3 "$here/nachbau14.py" > nachbau14.neu
diff nachbau14.neu "$here/nachbau14.out" && echo "independent rebuild: identical to nachbau14.out"
if [ "${1:-}" = "--rahmen" ]; then
  python3 "$src/../a10-a12/opus-moonshot-a13-f2/rahmen.py" 18 > rahmen18.neu
  diff rahmen18.neu "$here/rahmen18.out" && echo "rahmen.py 18: identical to rahmen18.out"
fi
