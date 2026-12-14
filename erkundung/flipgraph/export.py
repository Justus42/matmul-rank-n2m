# Außerhalb der Stufen, ungeprüft, kein Status.
"""Convert a scheme in the text format of flipgraph.c into a JSON file in the
format of ../katalog-export/bausteine/ and check it with pruefe.py and with
pruefe2.py.

Usage: python3 export.py SCHEME.txt OUT.json [source description]
Standard library only.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "katalog-export"))
sys.path.insert(0, HERE)
import pruefe  # noqa: E402
import pruefe2  # noqa: E402

HINWEIS = "Außerhalb der Stufen, ungeprüft, kein Status."


def read_text(path):
    with open(path) as f:
        m, p, r = (int(x) for x in f.readline().split())
        terms = []
        for _ in range(r):
            U, V, W = f.readline().split()
            terms.append({
                "u": [list(U[2 * i:2 * i + 2]) for i in range(3)],
                "v": [list(V[m * j:m * j + m]) for j in range(2)],
                "w": [list(W[m * i:m * i + m]) for i in range(3)],
            })
    return m, p, terms


def main():
    src, out = sys.argv[1], sys.argv[2]
    herkunft = sys.argv[3] if len(sys.argv) > 3 else src
    m, p, terms = read_text(src)
    ring = "GF(%d)" % p
    data = {
        "hinweis": HINWEIS,
        "format": [3, 2, m],
        "rang": len(terms),
        "ring": ring,
        "gueltig_fuer": "jeder Körper der Charakteristik %d" % p,
        "konvention": ("A (3x2) * B (2x%d) = Summe über die Summanden von <u,A> * <v,B> * w, "
                       "mit <u,A> = Summe_ij u[i][j] A[i][j]; u ist 3x2, v ist 2x%d, w ist 3x%d "
                       "(Lage des Ergebnisses), alle Matrizen zeilenweise" % (m, m, m)),
        "quelle": {"verfahren": "erkundung/flipgraph/flipgraph.c", "lauf": herkunft},
        "summanden": terms,
    }
    with open(out, "w", encoding="utf-8") as f:
        f.write('{"hinweis": %s,\n' % json.dumps(HINWEIS, ensure_ascii=False))
        keys = [k for k in data if k not in ("hinweis", "summanden")]
        for k in keys:
            f.write(' %s: %s,\n' % (json.dumps(k), json.dumps(data[k], ensure_ascii=False)))
        f.write(' "summanden": [\n')
        f.write(",\n".join("  " + json.dumps(t, separators=(",", ":")) for t in terms))
        f.write("\n ]}\n")
    with open(out, encoding="utf-8") as f:
        data2 = json.load(f)
    ok1, msg1 = pruefe.check_json_data(data2)
    ok2, msg2 = pruefe2.check(data2)
    print("pruefe.py : " + msg1)
    print("pruefe2.py: " + msg2)
    return 0 if ok1 and ok2 else 1


if __name__ == "__main__":
    sys.exit(main())
