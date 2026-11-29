#!/bin/sh
# S7-04: fetch the public schemes used in erkundung/s7-04-gegenprobe.md into a
# directory OUTSIDE the repository (first argument). Nothing fetched here is
# committed to the repository (licence rule, PROTOKOLL.md section 11.3).
set -eu
DEST=${1:?usage: holen.sh <empty directory outside the repo>}
mkdir -p "$DEST" && cd "$DEST"

# 1. dronperminov/FastMatrixMultiplication (MIT), fixed commit
PERM_COMMIT=f70078cd9d1674cbc9c27e71011d4d6dff771d40
if [ ! -d perm ]; then
  git clone -q --filter=blob:none --no-checkout https://github.com/dronperminov/FastMatrixMultiplication.git perm
fi
cd perm
git checkout -q "$PERM_COMMIT" -- LICENSE
git ls-tree -r --name-only "$PERM_COMMIT" schemes \
  | grep -E '\.json$' \
  | grep -E '/(2x3x[0-9]+|3x2x[0-9]+|2x[0-9]+x3|3x[0-9]+x2|[0-9]+x2x3|[0-9]+x3x2)_' > ../perm_liste.txt
xargs git checkout -q "$PERM_COMMIT" -- < ../perm_liste.txt
cd ..

# 2. FMM catalogue Lille (no licence stated): tensor representations
mkdir -p lille
for f in 2x2x3 $(seq -f '2x3x%g' 3 32); do
  [ -s "lille/${f}_tensor.mpl" ] && continue
  curl -sf -o "lille/${f}_tensor.mpl.bz2" "https://fmm.univ-lille.fr/${f}_tensor.mpl.bz2" \
    && bzip2 -df "lille/${f}_tensor.mpl.bz2" || echo "nicht erreichbar: $f" >&2
done

# 3. solven-eu/matmulcatalog (Lacelle; no licence file): fixed commit
LAC_COMMIT=b6f31a8763b71b0e71ee1d26eea4ef77204abd30
if [ ! -d lac ]; then
  git clone -q --filter=blob:none --no-checkout https://github.com/solven-eu/matmulcatalog.git lac
fi
cd lac
git ls-tree -r --name-only "$LAC_COMMIT" src/main/resources/schemes \
  | grep -E '\.json$' \
  | grep -E '/(2x3x[0-9]+|3x2x[0-9]+|2x[0-9]+x3|3x[0-9]+x2|[0-9]+x2x3|[0-9]+x3x2)-r' > ../lac_liste.txt
xargs git checkout -q "$LAC_COMMIT" -- < ../lac_liste.txt
cd ..
