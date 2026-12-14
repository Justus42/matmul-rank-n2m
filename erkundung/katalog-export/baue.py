# Außerhalb der Stufen, ungeprüft, kein Status.
"""Assemble decompositions of <3,2,m> for m = 13..30 from the building blocks
in bausteine/, following the recursions of the Lean proofs, and check each
result with pruefe.py.

Recipes (columns of B are split into consecutive blocks; a block of width
m_i contributes its summands with v and w placed in its own columns, as in
rank_add_columns):

  hopcroft_kerr (PappusHopcroftKerr.lean): widths 3, 4, 5 are hk3, hk4, hk5;
      m >= 6 is 3 + (m - 3).
  upper_bound_floor13 (PappusFloor13.lean), used by upper_bound_floor16 when
      the field has an element other than 0 and 1: m < 13 Hopcroft-Kerr;
      13, 14, 15 one block; m >= 16 is 13 + (m - 13).
  upper_bound_floor16 without such an element, i.e. GF(2)-branch
      (PappusFloor16.lean): m < 16 Hopcroft-Kerr; 16 binaryTerms16;
      17 terms17; 18 binaryTerms18; m >= 19 is 16 + (m - 16).
  upper_bound_floor25 (PappusAsymptotic.lean): m < 13 Hopcroft-Kerr;
      13..16 one block; 17..24 is 13 + Hopcroft-Kerr(m - 13); 25 one block;
      26 is 13 + 13; 27 is 13 + 14; m >= 28 is 25 + (m - 25).

The blocks for 13..16 and 25 depend on the field as in rank13_of_third,
rank14_of_third, ranks_of_third and rank25_upper_of_third.

Usage: python3 baue.py [--ausgabe DIR]
       Without --ausgabe the assembled JSON files go to a fresh temporary
       directory (they are not meant to be committed).
Standard library only.
"""

import json
import os
import sys
import tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pruefe  # noqa: E402

HINWEIS = "Außerhalb der Stufen, ungeprüft, kein Status."

FILES = {
    "hk3": "3x2x3-r15-z-hk3", "hk4": "3x2x4-r20-z-hk4", "hk5": "3x2x5-r25-z-hk5",
    "q13": "3x2x13-r64-z2-q13", "q14": "3x2x14-r69-z2-q14",
    "q15": "3x2x15-r74-z2-q15", "q16": "3x2x16-r79-z2-q16",
    "terms13": "3x2x13-r64-f2t-terms13", "terms14": "3x2x14-r69-f2t-terms14",
    "terms15": "3x2x15-r74-f2t-terms15", "terms16": "3x2x16-r79-f2t-terms16",
    "binaryTerms16": "3x2x16-r79-gf2-binaryTerms16", "terms17": "3x2x17-r84-gf2-terms17",
    "binaryTerms18": "3x2x18-r89-gf2-binaryTerms18",
    "q25": "3x2x25-r123-z6-q25", "poly25": "3x2x25-r123-f2t-poly25",
    "gf3_25": "3x2x25-r123-gf3-gf3_25",
}

_cache = {}


def block(name):
    if name not in _cache:
        with open(os.path.join(HERE, "bausteine", FILES[name] + ".json"), encoding="utf-8") as f:
            _cache[name] = json.load(f)
    return _cache[name]

# --- recipes ---------------------------------------------------------------------


def hk(m):
    if m in (3, 4, 5):
        return ["hk%d" % m]
    assert m >= 6
    return ["hk3"] + hk(m - 3)


def floor13(m, B):
    if m < 13:
        return hk(m)
    if m in (13, 14, 15):
        return [B[m]]
    return [B[13]] + floor13(m - 13, B)


def floor16_gf2(m):
    if m < 16:
        return hk(m)
    if m == 16:
        return ["binaryTerms16"]
    if m == 17:
        return ["terms17"]
    if m == 18:
        return ["binaryTerms18"]
    return ["binaryTerms16"] + floor16_gf2(m - 16)


def floor25(m, B):
    if m < 13:
        return hk(m)
    if m < 25:
        if m in (13, 14, 15, 16):
            return [B[m]]
        return [B[13]] + hk(m - 13)
    if m == 25:
        return [B[25]]
    if m == 26:
        return [B[13], B[13]]
    if m == 27:
        return [B[13], B[14]]
    return [B[25]] + floor25(m - 25, B)


DYADIC = {13: "q13", 14: "q14", 15: "q15", 16: "q16", 25: "q25"}
POLY = {13: "terms13", 14: "terms14", 15: "terms15", 16: "terms16", 25: "poly25"}
THREE = {13: "q13", 14: "q14", 15: "q15", 16: "q16", 25: "gf3_25"}

VARIANTS = [
    # (key, description, bound, target ring, recipe)
    ("f16-gf2", "5m - floor(m/16), Körper ohne drittes Element (GF(2)-Zweig)",
     lambda m: 5 * m - m // 16, "GF(2)", floor16_gf2),
    ("f16-z2", "5m - floor(m/16) über upper_bound_floor13, Charakteristik ≠ 2",
     lambda m: 5 * m - m // 16, "Z[1/2]", lambda m: floor13(m, DYADIC)),
    ("f16-f2t", "5m - floor(m/16) über upper_bound_floor13, Charakteristik 2, t ∉ {0,1}",
     lambda m: 5 * m - m // 16, "F2(t)", lambda m: floor13(m, POLY)),
    ("f25-z6", "5m - floor(2m/25), Charakteristik ≠ 2, 3",
     lambda m: 5 * m - (2 * m) // 25, "Z[1/6]", lambda m: floor25(m, DYADIC)),
    ("f25-gf3", "5m - floor(2m/25), Charakteristik 3",
     lambda m: 5 * m - (2 * m) // 25, "GF(3)", lambda m: floor25(m, THREE)),
    ("f25-f2t", "5m - floor(2m/25), Charakteristik 2, t ∉ {0,1}",
     lambda m: 5 * m - (2 * m) // 25, "F2(t)", lambda m: floor25(m, POLY)),
]

# --- ring conversion (images under the ring maps used by the Lean proofs) ----


def convert(s, src, dst):
    if src == dst:
        return s
    if src in ("Z", "Z[1/2]", "Z[1/6]") and dst in ("Z[1/2]", "Z[1/6]"):
        return s  # Z subset Z[1/2] subset Z[1/6]
    if src in ("Z", "Z[1/2]") and dst in ("GF(2)", "GF(3)", "F2(t)"):
        p = 3 if dst == "GF(3)" else 2
        x = Fraction(s)
        if x.denominator % p == 0:
            raise ValueError("%s not defined in %s" % (s, dst))
        return str(x.numerator * pow(x.denominator, -1, p) % p)
    if src == "GF(2)" and dst == "F2(t)":
        return s
    raise ValueError("no conversion %s -> %s" % (src, dst))


def assemble(names, ring):
    widths = [block(n)["format"][2] for n in names]
    m = sum(widths)
    terms = []
    off = 0
    for name, w in zip(names, widths):
        b = block(name)
        src = b["ring"]
        for t in b["summanden"]:
            u = [[convert(x, src, ring) for x in r] for r in t["u"]]
            v = [["0"] * off + [convert(x, src, ring) for x in r] + ["0"] * (m - off - w)
                 for r in t["v"]]
            ww = [["0"] * off + [convert(x, src, ring) for x in r] + ["0"] * (m - off - w)
                  for r in t["w"]]
            terms.append({"u": u, "v": v, "w": ww})
        off += w
    return {"hinweis": HINWEIS, "format": [3, 2, m], "rang": len(terms), "ring": ring,
            "bausteine": names, "summanden": terms}


def main():
    out = None
    if "--ausgabe" in sys.argv:
        out = sys.argv[sys.argv.index("--ausgabe") + 1]
        os.makedirs(out, exist_ok=True)
    else:
        out = tempfile.mkdtemp(prefix="katalog-export-")
    all_ok = True
    for key, desc, bound, ring, recipe in VARIANTS:
        print("== %s: %s, Ring %s" % (key, desc, ring))
        for m in range(13, 31):
            names = recipe(m)
            data = assemble(names, ring)
            ok, msg = pruefe.check_json_data(data)
            within = data["rang"] <= bound(m)
            all_ok &= ok and within
            with open(os.path.join(out, "3x2x%d-r%d-%s.json" % (m, data["rang"], key)),
                      "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
            print("  m=%2d  Schranke %3d  Summanden %3d  %-5s  Bausteine %-34s Prüfung: %s"
                  % (m, bound(m), data["rang"], "<=" if within else "ÜBER",
                     "+".join(names), "OK" if ok else "FEHLER (" + msg + ")"))
    print("Ausgabe: %s" % out)
    print("Gesamt: %s" % ("alle OK" if all_ok else "FEHLER"))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
