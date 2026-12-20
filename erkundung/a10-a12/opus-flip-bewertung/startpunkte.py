# Außerhalb der Stufen, ungeprüft, kein Status.
"""Start points for the scored/random comparison (text format of flipgraph.c).
Uses katalog-export/baue.py (block placement) and flipgraph-m10/brent.py (check).
Usage: python3 startpunkte.py OUTDIR"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(E, "katalog-export")); sys.path.insert(0, os.path.join(E, "flipgraph-m10"))
import baue, brent
from startpunkte import to_text

SPECS = [  # name, blocks, ring, p
    ("m4-gf2-hk4", ["hk4"], "GF(2)", 2),
    ("m5-gf2-hk5", ["hk5"], "GF(2)", 2),
    ("m6-gf2-hk3hk3", ["hk3", "hk3"], "GF(2)", 2),
    ("m10-gf2-5p5", ["hk5", "hk5"], "GF(2)", 2),
    ("m16-gf2-4x4", ["hk4"] * 4, "GF(2)", 2),
    ("m16-gf2-bin79", ["binaryTerms16"], "GF(2)", 2),
    ("m13-gf3-4p4p5", ["hk4", "hk4", "hk5"], "GF(3)", 3),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True); ok_all = True
for nm, bl, ring, p in SPECS:
    d = baue.assemble(bl, ring)
    path = os.path.join(out, nm + ".txt")
    open(path, "w").write(to_text(d, p))
    ok, msg = brent.check_file(path); ok_all &= ok
    print("%-18s r=%d %s" % (nm, d["rang"], "OK" if ok else "FEHLER " + msg))
sys.exit(0 if ok_all else 1)
