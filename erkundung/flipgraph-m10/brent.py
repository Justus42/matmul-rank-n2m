# Außerhalb der Stufen, ungeprüft, kein Status.
"""Independent Brent-equation checker for a flipgraph text file (own code,
shares nothing with flipgraph.c or katalog-export/pruefe.py).
Convention: C[i][l] = sum_t <u_t,A> <v_t,B> w_t[i][l], A 3x2, B 2xm,
u: 6 digits (i*2+j), v: 2m digits (j*m+l), w: 3m digits (i*m+l).
Checks sum_t u[i][j] v[j'][l] w[i'][l'] == [i=i'][j=j'][l=l'] mod p.
Usage: python3 brent.py FILE [FILE...]   (exit 1 on any failure)"""
import sys
from collections import defaultdict

def check_file(path):
    L = open(path).read().split("\n")
    m, p, r = map(int, L[0].split())
    rows = [l.split() for l in L[1:] if l.strip()]
    if len(rows) != r: return False, "Zeilenzahl %d != %d" % (len(rows), r)
    T = defaultdict(int)
    for u, v, w in rows:
        if len(u) != 6 or len(v) != 2*m or len(w) != 3*m: return False, "Länge"
        U = [(k, int(c)) for k, c in enumerate(u) if c != "0"]
        V = [(k, int(c)) for k, c in enumerate(v) if c != "0"]
        W = [(k, int(c)) for k, c in enumerate(w) if c != "0"]
        for a, x in U:
            for b, y in V:
                for c, z in W:
                    T[(a, b, c)] = (T[(a, b, c)] + x*y*z) % p
    bad = 0
    for a in range(6):
        i, j = divmod(a, 2)
        for b in range(2*m):
            jj, l = divmod(b, m)
            for c in range(3*m):
                ii, ll = divmod(c, m)
                want = 1 if (i == ii and j == jj and l == ll) else 0
                if T.get((a, b, c), 0) % p != want: bad += 1
    return bad == 0, "%d verletzte Gleichungen" % bad

if __name__ == "__main__":
    ok = True
    for f in sys.argv[1:]:
        o, msg = check_file(f); ok &= o
        print(f, "OK" if o else "FEHLER " + msg)
    sys.exit(0 if ok else 1)
