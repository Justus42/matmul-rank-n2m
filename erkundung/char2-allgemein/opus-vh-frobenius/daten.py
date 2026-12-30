"""Inputs: the two toy configurations found by the search in suche.py (fixed here), and
loaders for binary schemes in the repo (JSON with products u = A (3x2), v = B (2xm), w = C)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

# Toy T3: m = 3, five places, (V-h) numerology with h* = 1 (3n = m), rho_H = 1.
T3 = (3, [(4, 1, 4, 7), (5, 4, 3, 4), (1, 3, 5, 2), (1, 4, 7, 4), (7, 6, 5, 2)])
# Toy T5: m = 5, ten places, (V-h) numerology with h* = 0 (3n = m + 1), k_H = m, rho_H = 1.
T5 = (5, [(6, 3, 29, 19), (2, 5, 28, 30), (4, 5, 31, 13), (3, 1, 16, 25), (1, 4, 23, 25),
          (1, 3, 23, 19), (6, 4, 29, 25), (4, 6, 26, 19), (2, 5, 27, 30), (4, 3, 5, 10)])

SCHEMES = {
    "R4 (Zeuge OV, m=17, r=85)": "erkundung/moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json",
    "79er (m=16, r=79)": "erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json",
    "HK (m=7, r=35)": "verfahren/3x2x7-r35-hk71.json",
}


def load_scheme(rel):
    with open(os.path.join(ROOT, rel)) as fh:
        js = json.load(fh)
    m = js["m"]
    mask = lambda row: sum((int(x) & 1) << j for j, x in enumerate(row))
    places = []
    for pr in js["products"]:
        A, B = pr["u"], pr["v"]
        p = sum((int(A[i][0]) & 1) << i for i in range(3))
        q = sum((int(A[i][1]) & 1) << i for i in range(3))
        # colour (1,0): (A e1, B^T J e1) = (p, row 1 of B); colour (0,1): (q, row 0 of B)
        places.append((p, q, mask(B[1]), mask(B[0])))
    return m, places, len(js["products"])
