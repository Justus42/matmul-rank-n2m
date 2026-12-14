# Außerhalb der Stufen, ungeprüft, kein Status.
"""Second, independent check of a decomposition of <3,2,m> over GF(p) in the
JSON format of ../katalog-export/bausteine/ (shares no code with pruefe.py).

Method: the bilinear map (A, B) -> sum_t <u_t, A> <v_t, B> w_t is evaluated
on every pair of matrix units A = E_ij (3x2), B = E_kl (2xm) and compared
with the product E_ij E_kl = [j = k] E_il, entry by entry, modulo p.
By bilinearity this is equivalent to the full identity A B = sum_t ... .

Usage: python3 pruefe2.py FILE.json [...]
Standard library only.
"""

import json
import sys


def check(data):
    n, k, m = data["format"]
    assert (n, k) == (3, 2), "only <3,2,m>"
    p = {"GF(2)": 2, "GF(3)": 3}[data["ring"]]
    terms = []
    for t in data["summanden"]:
        U = [[int(x) for x in row] for row in t["u"]]
        V = [[int(x) for x in row] for row in t["v"]]
        W = [[int(x) for x in row] for row in t["w"]]
        if len(U) != 3 or len(V) != 2 or len(W) != 3 or any(len(r) != 2 for r in U) \
                or any(len(r) != m for r in V) or any(len(r) != m for r in W):
            return False, "Matrixformate falsch"
        if any(not 0 <= x < p for M in (U, V, W) for r in M for x in r):
            return False, "Eintrag außerhalb von GF(%d)" % p
        terms.append((U, V, W))
    wrong = 0
    checked = 0
    for i in range(3):
        for j in range(2):
            for kk in range(2):
                for l in range(m):
                    # value of the algorithm at A = E_ij, B = E_kk,l
                    C = [[0] * m for _ in range(3)]
                    for U, V, W in terms:
                        c = U[i][j] * V[kk][l] % p
                        if c:
                            for a in range(3):
                                Wa = W[a]
                                Ca = C[a]
                                for b in range(m):
                                    if Wa[b]:
                                        Ca[b] = (Ca[b] + c * Wa[b]) % p
                    for a in range(3):
                        for b in range(m):
                            want = 1 if (j == kk and a == i and b == l) else 0
                            checked += 1
                            if C[a][b] != want:
                                wrong += 1
    ok = wrong == 0 and len(terms) == data["rang"]
    return ok, ("<3,2,%d> GF(%d) Summanden %d (Rang-Feld %d), Einheitspaare %d, "
                "geprüfte Einträge %d, falsch %d -> %s"
                % (m, p, len(terms), data["rang"], 6 * 2 * m, checked, wrong,
                   "OK" if ok else "FEHLER"))


def main():
    all_ok = True
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as f:
            ok, msg = check(json.load(f))
        all_ok &= ok
        print("%s: %s" % (path, msg))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
