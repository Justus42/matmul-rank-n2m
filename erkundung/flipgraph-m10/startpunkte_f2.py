# Außerhalb der Stufen, ungeprüft, kein Status.
"""Start points over GF(2) for <3,2,m>, m = 13, 14, 15, plus own Brent checker.

Each start point is a direct sum of Hopcroft-Kerr blocks <3,2,3>:15, <3,2,4>:20,
<3,2,5>:25 (Z coefficients mapped to GF(2), from ../katalog-export/bausteine/).
Text format of ../flipgraph/flipgraph.c is written.  The checker below
(brent_check) is own code: it expands sum_t u v w and compares with the tensor.

Usage: python3 startpunkte_f2.py OUTDIR
"""
import json, os, sys, itertools

HERE = os.path.dirname(os.path.abspath(__file__))
BAU = os.path.join(HERE, "..", "katalog-export", "bausteine")
FILE = {3: "3x2x3-r15-z-hk3", 4: "3x2x4-r20-z-hk4", 5: "3x2x5-r25-z-hk5"}

def load(w):
    with open(os.path.join(BAU, FILE[w] + ".json")) as f:
        d = json.load(f)
    assert d["ring"] == "Z" and d["format"] == [3, 2, w]
    out = []
    for t in d["summanden"]:
        f2 = lambda M: [[int(x) % 2 for x in r] for r in M]
        out.append((f2(t["u"]), f2(t["v"]), f2(t["w"])))
    return out

def assemble(widths):
    m = sum(widths); terms = []; off = 0
    for w in widths:
        for U, V, W in load(w):
            V2 = [[0]*off + r + [0]*(m-off-w) for r in V]
            W2 = [[0]*off + r + [0]*(m-off-w) for r in W]
            terms.append((U, V2, W2))
        off += w
    return m, terms

def brent_check(m, terms):
    """True iff sum_t u[i][j] v[j'][l] w[i'][l'] = [i=i'][j=j'][l=l'] mod 2 for all indices."""
    acc = {}
    for U, V, W in terms:
        for i in range(3):
            for j in range(2):
                if not U[i][j]: continue
                for j2 in range(2):
                    for l in range(m):
                        if not V[j2][l]: continue
                        for i2 in range(3):
                            for l2 in range(m):
                                if W[i2][l2]:
                                    k = (i, j, j2, l, i2, l2)
                                    acc[k] = acc.get(k, 0) ^ 1
    want = {(i, j, j, l, i, l) for i in range(3) for j in range(2) for l in range(m)}
    have = {k for k, v in acc.items() if v}
    return have == want, len(have ^ want)

def to_text(m, terms):
    L = ["%d 2 %d" % (m, len(terms))]
    for U, V, W in terms:
        s = lambda M: "".join(str(x) for r in M for x in r)
        L.append("%s %s %s" % (s(U), s(V), s(W)))
    return "\n".join(L) + "\n"

def from_text(path):
    with open(path) as f:
        m, p, r = map(int, f.readline().split())
        terms = []
        for _ in range(r):
            U, V, W = f.readline().split()
            terms.append(([[int(U[2*i+j]) for j in range(2)] for i in range(3)],
                          [[int(V[m*j+l]) for l in range(m)] for j in range(2)],
                          [[int(W[m*i+l]) for l in range(m)] for i in range(3)]))
    return m, terms

STARTS = {
 13: [(3,3,3,4), (5,5,3), (4,4,5), (3,5,5) ],
 14: [(3,3,3,5), (5,5,4), (4,3,3,4)],
 15: [(5,5,5), (3,3,3,3,3), (4,4,4,3)],
}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for m, lst in STARTS.items():
        for ws in lst:
            mm, terms = assemble(ws); assert mm == m
            ok, bad = brent_check(m, terms)
            name = "m%d-gf2-%s" % (m, "+".join("hk%d" % w for w in ws))
            open(os.path.join(out, name + ".txt"), "w").write(to_text(m, terms))
            print("%-28s r=%d brent=%s (falsche Eintraege %d)" % (name, len(terms), "OK" if ok else "FEHLER", bad))
