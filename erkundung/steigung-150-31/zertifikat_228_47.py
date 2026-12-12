"""Außerhalb der Stufen, ungeprüft, kein Status.

Exakte Rechnung zu steigung-228-47.md, §§5–6 (Python 3.10+).
Die verschärfte RET-Zeile und das Paarraumlemma sind Voraussetzungen.
"""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from runpy import run_path


SOURCE = Path(__file__).resolve().parent / "lean/paket-354-73/zertifikat_354_73.py"
WEIGHTS = (-30, -8, 20, 20, 5, 15, 15, 75, 45, 10, 5, 10, 5, 5, 5, 0, 25, 10, 10)
TARGET = dict(x=94, m=-24, v=-5, e=-180, h=-70, nu=-5, aS=-15)
NEW = "Paarraum (1)"


def rows():
    """Rechts minus links, in der Reihenfolge des alten Zertifikats."""
    old = run_path(str(SOURCE))
    result = {name: (old["sub"](rhs, lhs), kind)
              for name, (lhs, rhs, kind) in old["ROWS"].items()}
    # §5.2, Gleichung (11). Nur das explizite +2ν aus RET-v streichen.
    ret, kind = result["RET-v (hypothesis)"]
    if kind != "le" or ret.pop("nu") != 2:
        raise ValueError("Unerwartete RET-v-Zeile")
    # §4.3, Gleichung (7) abgeschwächt mit a_* >= R.
    result[NEW] = (dict(DS=2, us=1, eps=1, nu=3, s=-2, B=-1, R=-1, aS=-2), "le")
    return result


def certificate(system):
    total = defaultdict(int)
    for (name, (row, kind)), weight in zip(system.items(), WEIGHTS, strict=True):
        if kind not in {"eq", "le"} or (kind == "le" and weight < 0):
            raise ValueError((name, kind, weight))
        for var, coeff in row.items():
            total[var] += weight * coeff
    got = {var: coeff for var, coeff in total.items() if coeff}
    if got != TARGET:
        raise ValueError(("Koeffizienten", got))
    print("Summe", dict(sorted(got.items())))

    # x = 5r - 24m, dann durch 5 teilen. Die restlichen Variablen sind >= 0.
    x = got.pop("x")
    got["r"] = 5 * x
    got["m"] -= 24 * x
    expected = dict(r=94, m=-456, v=-1, e=-36, h=-14, nu=-1, aS=-3)
    if got != {var: 5 * coeff for var, coeff in expected.items()}:
        raise ValueError(("Rangsubstitution", got))
    return Fraction(-got["m"], got["r"])


def check_point(system, point, expected_slacks):
    variables = set().union(*(row for row, _ in system.values()))
    if variables != point.keys() or min(point.values()) < 0 or point["m"] <= 0:
        raise ValueError(("LP-Punkt", point))
    for name, (row, kind) in system.items():
        slack = sum(coeff * point[var] for var, coeff in row.items())
        if slack != expected_slacks.get(name, 0) or (kind == "eq" and slack):
            raise ValueError((name, slack))
    return Fraction(point["x"] + 24 * point["m"], 5 * point["m"])


def main():
    system = rows()
    lower = certificate(system)
    # Ganzzahlig skaliert auf m = 47. Nur N0+ hat positiven Rest.
    point = dict(m=47, x=12, v=0, g=6, d=3, e=0, h=0, n=30, s=30, B=24,
                 R=0, EE=0, eps=12, sig=12, nu=0, dT=6, u=18, q=9, us=12,
                 ell=0, DS=30, aS=0, qY=0, L=30)
    upper = check_point(system, point, {"N0plus_moving": 6})
    if lower != upper or lower != Fraction(228, 47):
        raise ValueError((lower, upper))
    print(f"LP unter den angegebenen Voraussetzungen, dual={lower}, primal={upper}")
    print("Gewinn gegenüber 354/73", lower - Fraction(354, 73))

    # Alter Rand nach (11), also ν = 0. Die Reste sind affin in v.
    # Bei m = 73 genügen die Endpunkte v = 0, 8 zur Identitätsprüfung.
    for v in (Fraction(0), Fraction(8)):
        point = dict(m=73, x=18, v=v, g=6+v/2, d=6-3*v/4, e=0, h=0,
                     n=45-v/4, s=45-5*v/4, B=36-2*v, R=0, EE=0,
                     eps=18-v, sig=18-v, nu=0, dT=9+23*v/4, u=24-v/2,
                     q=12-v/4, us=18-v, ell=0, DS=42-3*v/2, aS=0,
                     qY=0, L=45+19*v/4)
        residual = -6 - v/2
        if check_point(system, point, {NEW: residual}) != Fraction(354, 73):
            raise ValueError(("Alter Rand", v))
        print(f"Alter Rand m=73, v={v}, Rest von (1)={residual}")


if __name__ == "__main__":
    main()
