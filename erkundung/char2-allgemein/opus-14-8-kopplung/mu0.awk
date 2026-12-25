# Counter-check (a): keep only the copies with mu = 0 and drop the mu column
# (N -> N-1).  What remains is the undoubled witness closure, so the d2
# witnesses must come back.
function flush() { if (hdr != "") { print hdr; print cap; print base; print m; for (j = 1; j <= m; j++) print r[j] } hdr = "" }
$1 == "INST" { flush(); $8 = $8 - 1; hdr = $0; N = $8; m = 0; next }
$1 == "STAT" { flush(); print; next }
$1 == "CAP" { cap = $0; next }
$1 == "BASE" { base = $0; next }
NF == 1 { next }
{ if (int($1 / 2 ^ N) % 2 == 0) r[++m] = $0 }
END { flush() }
