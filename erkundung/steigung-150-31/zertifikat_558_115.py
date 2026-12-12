#!/usr/bin/env python3
"""Exakte Rechnung zu astra-steigung-558-115.md (ungeprüfte Herleitung).

Die geometrischen Eingänge sind Voraussetzungen. Geprüft werden die
linearen Kombinationen, die reduzierten LP-Punkte und die Differenzen.
Nur Python-Standardbibliothek, keine Gleitkommarechnung.
"""

from fractions import Fraction


def require_equal(name, actual, expected):
    if actual != expected:
        raise ValueError(f"{name}: {actual} != {expected}")


def residuals(m, r, g, d, e, h, v, s, B, a, T, z, b, f, mu, ia, ic):
    """h = h_*, a = a_*, z = q_Y, b = dim U_S. Alle Zeilen in Restform."""
    x, y = 5*r - 24*m, g + 2*d
    d1 = v + y + 2*e + h - x
    d2 = 3*m - 8*x + 10*g + 15*d + 15*e + 5*h - 5*s

    # (5), (6), (9), (10) in dieser Reihenfolge
    G, F = y - b - z, y - f
    M, L = b + f - T - mu, mu - B
    I = ia + ic - B - a + f + z
    P = 2*mu + b - ia - ic - 2*(s - z)
    A = 6*y - 2*s - B - a - 2*T
    C = 2*y - z - B - T
    require_equal("(11)", P + I + 2*M + 3*G + 3*F, A)
    require_equal("(7)", L + M + G + F, C)

    # Quadratische Schranken (13) und (15), getrennt nach Charakteristik
    two = 5*B + 5*v + 2*z + 3*T + a - 4*s
    other = 6*B + 6*v + z + 3*T - 5*s
    require_equal("(14)", 3*A + 2*C + two - 7*d1 - 2*d2,
                  115*r - 558*m - 5*g - 2*v - 44*e - 17*h - 2*a - 5*T)
    require_equal("(16)", 2*(5*A + C + other) - 19*d1 - 6*d2,
                  335*r - 1626*m - 15*g - 7*v - 128*e - 49*h - 10*a - 16*T)
    return d1, d2, A, C, two, other


def main():
    # Alle Formen sind homogen und linear. Eine Basis genügt.
    for i in range(17):
        residuals(*(int(i == j) for j in range(17)))
    print("17 Einheitsvektoren, Identitäten (7), (11), (14), (16) OK")

    # Nur die reduzierten Systeme in §6. Die letzten fünf Variablen
    # kommen in den geprüften Resten nicht vor.
    for name, point, branch in [
        ("char = 2", (115, 558, 0, 15, 0, 0, 0, 66, 48, 0, 0, 12), 4),
        ("char != 2", (335, 1626, 0, 45, 0, 0, 0, 192, 156, 0, 0, 24), 5),
    ]:
        m, r = point[:2]
        if min(point) < 0 or m <= 0:
            raise ValueError(point)
        values = residuals(*point, 0, 0, 0, 0, 0)
        checked = values[:4] + (values[branch],)
        require_equal(name, checked, (0, 0, 0, 0, 0))
        print(f"{name}, reduzierter LP-Punkt r/m={Fraction(r, m)}, Reste={checked}")

    # Alte LP-Punkte, jeweils a_* = T = 0. Negative Reste verletzen (11).
    for source, m, g, d, s, B, expected in [
        ("#1002", 47, 6, 3, 30, 24, -12),
        ("#1000", 355, 24, 33, 216, 180, -72),
    ]:
        slack = 6*(g + 2*d) - 2*s - B
        require_equal(source, slack, expected)
        print(f"{source}, m={m}, Rest von (11)={slack}")

    for new, old, expected in [
        (Fraction(558, 115), Fraction(354, 73), Fraction(24, 8395)),
        (Fraction(558, 115), Fraction(228, 47), Fraction(6, 5405)),
        (Fraction(1626, 335), Fraction(1722, 355), Fraction(72, 23785)),
    ]:
        require_equal("Differenz", new - old, expected)
        print(f"{new} - {old} = {new - old}")


if __name__ == "__main__":
    main()
