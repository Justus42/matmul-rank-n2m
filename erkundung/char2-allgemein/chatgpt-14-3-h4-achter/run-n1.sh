#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
export PYTHONSAFEPATH=1
mkdir -p n1-work
cp input/* n1-work/
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 src/sevenN1/seven.cpp -o n1-work/sevenN1
if [ -f work/common/actualimage.txt ]; then cp work/common/actualimage.txt n1-work/
else
 "$CXX" -O3 -std=c++17 src/deep/actualimage.cpp -o n1-work/actualimage
 (cd n1-work; ./actualimage > actualimage.txt)
fi
cd n1-work
python3 "$ROOT/seveninput.py" > seven-scalar.in
rm -f leaf-models.txt
./sevenN1 > sevenN1.out 2> sevenN1.err
cmp sevenN1.out "$ROOT/ref/sevenN1.out"
cmp sevenN1.err "$ROOT/ref/sevenN1.err"
test ! -f leaf-models.txt
echo 'N1-Pilot: Referenzvergleich identisch'
