# Außerhalb der Stufen, ungeprüft, kein Status.
"""Start points for flipgraph.c: <3,2,10> with 50 and <3,2,12> with 60 summands
over GF(2) and GF(3), assembled from the Hopcroft-Kerr blocks hk3/hk4/hk5
(katalog-export/bausteine) in several partitions. Each start point is checked
with the independent Brent checker brent.py (own code, no import of pruefe.py).
Usage: python3 startpunkte.py OUTDIR
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "katalog-export"))
import baue  # only used for assemble() (block placement / ring map)
import brent

PARTS = {
    10: {"5+5": ["hk5", "hk5"], "3+3+4": ["hk3", "hk3", "hk4"], "4+3+3": ["hk4", "hk3", "hk3"], "4+6": ["hk4", "hk3", "hk3"]},
    12: {"3x4": ["hk3"] * 4, "4x3": ["hk4"] * 3, "5+4+3": ["hk5", "hk4", "hk3"], "4+5+3": ["hk4", "hk5", "hk3"]},
}
# drop true duplicates (same block order -> same point)
def parts(m):
    seen, out = set(), {}
    for k, v in PARTS[m].items():
        if tuple(v) not in seen:
            seen.add(tuple(v)); out[k] = v
    return out

def to_text(d, p):
    m = d["format"][2]
    L = ["%d %d %d" % (m, p, d["rang"])]
    for t in d["summanden"]:
        f = lambda M: "".join(str(int(x) % p) for r in M for x in r)
        L.append("%s %s %s" % (f(t["u"]), f(t["v"]), f(t["w"])))
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); ok_all = True
    for m in (10, 12):
        for ring, p in (("GF(2)", 2), ("GF(3)", 3)):
            for nm, bl in parts(m).items():
                d = baue.assemble(bl, ring)
                name = "m%d-gf%d-%s" % (m, p, nm.replace("+", "p"))
                path = os.path.join(out, name + ".txt")
                open(path, "w").write(to_text(d, p))
                ok, msg = brent.check_file(path)
                ok_all &= ok
                print("%-22s r=%d %s" % (name, d["rang"], "OK" if ok else "FEHLER " + msg))
    sys.exit(0 if ok_all else 1)
