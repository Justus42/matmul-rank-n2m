# Außerhalb der Stufen, ungeprüft, kein Status.
"""Load the decompositions of <3,2,m> examined in this directory.

GF(2):  bausteine binaryTerms16, terms17, binaryTerms18 (as exported).
GF(3):  bausteine gf3_25 (as exported) and the Z[1/2] bausteine q13, q14,
        q15, q16 reduced modulo 3 (1/2 = 2 in GF(3)).

The reductions modulo 3 are written to mod3/ in the JSON format of
erkundung/katalog-export/ and checked with check_json_data from
erkundung/katalog-export/pruefe.py (exact Brent equations over GF(3)).

Usage: python3 verfahren.py   (writes mod3/*.json and prints the check)
"""

import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXPORT = os.path.normpath(os.path.join(HERE, "..", "katalog-export"))
BAUSTEINE = os.path.join(EXPORT, "bausteine")
MOD3 = os.path.join(HERE, "mod3")
sys.path.insert(0, EXPORT)
import pruefe  # noqa: E402

HINWEIS = "Außerhalb der Stufen, ungeprüft, kein Status."

GF2_FILES = [
    ("binaryTerms16", "3x2x16-r79-gf2-binaryTerms16.json"),
    ("terms17", "3x2x17-r84-gf2-terms17.json"),
    ("binaryTerms18", "3x2x18-r89-gf2-binaryTerms18.json"),
]
GF3_DIRECT = [("gf3_25", "3x2x25-r123-gf3-gf3_25.json")]
Z2_FILES = [
    ("q13", "3x2x13-r64-z2-q13.json"),
    ("q14", "3x2x14-r69-z2-q14.json"),
    ("q15", "3x2x15-r74-z2-q15.json"),
    ("q16", "3x2x16-r79-z2-q16.json"),
]


def mod_p(s, p):
    x = Fraction(s)
    assert x.denominator % p != 0
    return x.numerator * pow(x.denominator, -1, p) % p


def reduce_mod3(data, name):
    """Copy of a Z[1/2] decomposition with all entries reduced mod 3."""
    red = lambda M: [[str(mod_p(x, 3)) for x in row] for row in M]
    out = {
        "hinweis": HINWEIS,
        "format": data["format"],
        "rang": data["rang"],
        "ring": "GF(3)",
        "gueltig_fuer": "jeder Körper der Charakteristik 3",
        "konvention": data["konvention"],
        "quelle": {"baustein": name,
                   "datei": "erkundung/katalog-export/bausteine/%s" % name,
                   "umrechnung": "jeder Eintrag a/b aus Z[1/2] -> a * b^(-1) mod 3 (1/2 = 2)"},
        "summanden": [{"u": red(t["u"]), "v": red(t["v"]), "w": red(t["w"])}
                      for t in data["summanden"]],
    }
    return out


def write_json(path, data):
    # one summand per line, like the export
    head = {k: v for k, v in data.items() if k != "summanden"}
    lines = ["{" + json.dumps("hinweis") + ": " + json.dumps(head.pop("hinweis"), ensure_ascii=False) + ","]
    for k, v in head.items():
        lines.append(" " + json.dumps(k) + ": " + json.dumps(v, ensure_ascii=False) + ",")
    lines.append(' "summanden": [')
    ts = [json.dumps(t, separators=(",", ":")) for t in data["summanden"]]
    lines.append(",\n".join("  " + t for t in ts))
    lines.append(" ]}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def to_terms(data, p):
    """List of (alpha 3x2, beta 2xm, w 3xm) with entries ints mod p."""
    out = []
    for t in data["summanden"]:
        out.append(tuple([[mod_p(x, p) for x in row] for row in t[key]]
                         for key in ("u", "v", "w")))
    return out


def all_verfahren(verbose=False):
    """Returns list of dicts: name, field p, m, r, terms, source, check."""
    res = []
    for name, fn in GF2_FILES:
        d = load(os.path.join(BAUSTEINE, fn))
        ok, msg = pruefe.check_json_data(d)
        res.append(dict(name=name, p=2, m=d["format"][2], r=d["rang"],
                        terms=to_terms(d, 2), quelle="bausteine/" + fn,
                        check=(ok, msg)))
    for name, fn in GF3_DIRECT:
        d = load(os.path.join(BAUSTEINE, fn))
        ok, msg = pruefe.check_json_data(d)
        res.append(dict(name=name, p=3, m=d["format"][2], r=d["rang"],
                        terms=to_terms(d, 3), quelle="bausteine/" + fn,
                        check=(ok, msg)))
    for name, fn in Z2_FILES:
        path = os.path.join(MOD3, fn.replace("-z2-", "-gf3mod3-"))
        if os.path.exists(path):
            d = load(path)
        else:
            d = reduce_mod3(load(os.path.join(BAUSTEINE, fn)), fn)
        ok, msg = pruefe.check_json_data(d)
        res.append(dict(name=name + " mod 3", p=3, m=d["format"][2], r=d["rang"],
                        terms=to_terms(d, 3), quelle="mod3/" + os.path.basename(path),
                        check=(ok, msg)))
    return res


def main():
    os.makedirs(MOD3, exist_ok=True)
    print(HINWEIS)
    print("Reduktion der Z[1/2]-Bausteine modulo 3 und Prüfung mit pruefe.check_json_data")
    for name, fn in Z2_FILES:
        d = reduce_mod3(load(os.path.join(BAUSTEINE, fn)), fn)
        out = os.path.join(MOD3, fn.replace("-z2-", "-gf3mod3-"))
        write_json(out, d)
        d2 = load(out)
        ok, msg = pruefe.check_json_data(d2)
        # summands that vanish modulo 3
        zero = lambda M: all(x == "0" for row in M for x in row)
        nz = sum(1 for t in d2["summanden"] if zero(t["u"]) or zero(t["v"]) or zero(t["w"]))
        print("%-34s %s  Summanden mit einem Faktor 0 mod 3: %d" % (os.path.basename(out), msg, nz))
    for name, fn in GF2_FILES + GF3_DIRECT:
        ok, msg = pruefe.check_json_data(load(os.path.join(BAUSTEINE, fn)))
        print("%-34s %s" % (fn, msg))


if __name__ == "__main__":
    main()
