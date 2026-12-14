# Außerhalb der Stufen, ungeprüft, kein Status.
"""Write start points for flipgraph.c.

The start points are the decompositions of <3,2,m> that baue.py assembles
from the building blocks in ../katalog-export/bausteine/ (same recipes, same
ring maps). Each one is checked with pruefe.check_json_data before it is
written.

Text format (read by flipgraph.c, written by it for results):
    line 1:  m p r
    then r lines, one per summand:  U V W
    U = 6 digits   (u[i][j] at position i*2+j, i < 3, j < 2)
    V = 2m digits  (v[j][l] at position j*m+l)
    W = 3m digits  (w[i][l] at position i*m+l)
Digits are elements of GF(p), p = 2 or 3.

Usage: python3 startpunkte.py OUTDIR
Standard library only.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KATALOG = os.path.join(HERE, "..", "katalog-export")
sys.path.insert(0, KATALOG)
import baue  # noqa: E402
import pruefe  # noqa: E402

# (name, ring, blocks); block lists follow the recipes of baue.py
STARTS = [
    # GF(3), bound 5m - floor(2m/25)
    ("m25-gf3-gf3_25", "GF(3)", ["gf3_25"]),
    ("m26-gf3-q13+q13", "GF(3)", ["q13", "q13"]),
    ("m27-gf3-q13+q14", "GF(3)", ["q13", "q14"]),
    ("m28-gf3-gf3_25+hk3", "GF(3)", ["gf3_25", "hk3"]),
    ("m28-gf3-q13+q15", "GF(3)", ["q13", "q15"]),
    ("m30-gf3-gf3_25+hk5", "GF(3)", ["gf3_25", "hk5"]),
    ("m30-gf3-q15+q15", "GF(3)", ["q15", "q15"]),
    ("m30-gf3-q13+q13+hk4", "GF(3)", ["q13", "q13", "hk4"]),
    # GF(2), bound 5m - floor(m/16)
    ("m25-gf2-b16+hk3x3", "GF(2)", baue.floor16_gf2(25)),
    ("m26-gf2-b16+hk3+hk3+hk4", "GF(2)", baue.floor16_gf2(26)),
    ("m27-gf2-b16+hk3+hk3+hk5", "GF(2)", baue.floor16_gf2(27)),
    ("m28-gf2-b16+hk3x4", "GF(2)", baue.floor16_gf2(28)),
    ("m30-gf2-b16+hk3x3+hk5", "GF(2)", baue.floor16_gf2(30)),
    # small formats for control runs
    ("m13-gf3-q13", "GF(3)", ["q13"]),
    ("m3-gf3-hk3", "GF(3)", ["hk3"]),
]

P = {"GF(2)": 2, "GF(3)": 3}


def to_text(data, p):
    m = data["format"][2]
    lines = ["%d %d %d" % (m, p, data["rang"])]
    for t in data["summanden"]:
        u = "".join(str(int(x) % p) for r in t["u"] for x in r)
        v = "".join(str(int(x) % p) for r in t["v"] for x in r)
        w = "".join(str(int(x) % p) for r in t["w"] for x in r)
        lines.append("%s %s %s" % (u, v, w))
    return "\n".join(lines) + "\n"


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "start")
    os.makedirs(out, exist_ok=True)
    ok_all = True
    for name, ring, blocks in STARTS:
        data = baue.assemble(blocks, ring)
        ok, msg = pruefe.check_json_data(data)
        ok_all &= ok
        with open(os.path.join(out, name + ".txt"), "w") as f:
            f.write(to_text(data, P[ring]))
        print("%-28s %-34s r=%3d  %s" % (name, "+".join(blocks), data["rang"],
                                         "OK" if ok else "FEHLER " + msg))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
