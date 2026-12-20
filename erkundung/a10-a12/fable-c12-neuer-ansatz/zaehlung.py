"""Counting step of the report (section 4), and the recheck of (W3).

Setting: r = 5m - 1, l0 = 0, so V_Y is the product of pure parts B_c with
dim B = 2m - 1 - u, and |Omega| = m + 1 + 2u.  Omega_0 = the n0 Omega terms of
signature zero; their right values span X' of dimension m - l.
  * g0 = sum dim G0_{P,c} is at most each of
        dim B,   2(m - l) - 1  (Lemma S),   3(m - l) - n0  (classes);
    the rank of phi_0 is at most g0 - (m - l), hence b0 >= n0 - rank;
  * every nonzero relation has weight >= 9 (Satz 2);
  * a binary code of length n, dimension b, minimum weight >= 9 needs
    2^(b-1) * n >= 9 * (2^b - 1)   (every used coordinate is 1 in exactly half
    of the 2^b codewords, an unused one in none).
The script lists, for every n0 and l, whether these conditions are compatible.
"""
import sys

from datensatz import load, colour_values, tensor, rank


def compatible(n0, m, u, l):
    g0 = min(2 * m - 1 - u, 2 * (m - l) - 1, 3 * (m - l) - n0)
    rk = g0 - (m - l)
    if rk < 0:
        return None, False
    b = max(0, n0 - rk)
    return b, (b == 0 or (1 << (b - 1)) * n0 >= 9 * ((1 << b) - 1))


def table(label, m, u):
    omega = m + 1 + 2 * u
    print(f"{label}: m={m} u={u} |Omega|={omega} dim B={2 * m - 1 - u}")
    best = None
    for n0 in range(omega - u, 8 if u else omega - 1, -1):
        cells = []
        for l in range(0, 5):
            b, ok = compatible(n0, m, u, l)
            cells.append(f"l={l}: " + ("-" if b is None else f"b0>={b} "
                         + ("possible" if ok else "excluded")))
            if ok and best is None:
                best = (n0, l)
        print(f"   |Omega_0|={n0:2d} |supp U|>={omega - n0:2d}  " + "; ".join(cells))
    return best


def recheck_w3():
    """Classes of the Omega terms span E/V0 (rank computed in the quotient)."""
    good = True
    names = [f"verfahren/3x2x{m}-r{5 * m}-hk71.json" for m in (5, 6, 7, 8)]
    names += ["erkundung/katalog-export/bausteine/" + n for n in (
        "3x2x16-r79-gf2-binaryTerms16.json", "3x2x17-r84-gf2-terms17.json",
        "3x2x18-r89-gf2-binaryTerms18.json")]
    for name in names:
        m, terms = load(name)
        vals, classes = [], []
        for cols, rows in terms:
            left, right = colour_values(cols, rows)
            vals += [tensor(left[c], right[c], m) for c in range(3)]
            if 0 not in left:
                classes.append(tensor(left[0], right[1], m))
        d0 = rank(vals)
        ok = rank(vals + classes) - d0 == 3 * m - d0 <= len(classes)
        good &= ok
        print(f"   W3 {name.split('/')[-1]}: codim V0={3 * m - d0} "
              f"|Omega|={len(classes)} {'ok' if ok else 'FAILED'}")
    return good


def main():
    good = True
    good &= table("tight case for comparison", 12, 0) is None
    good &= table("C12, l0=0, u=2", 12, 2) == (11, 1)
    good &= table("E11, l0=0, u=2 (comparison)", 11, 2) == (10, 1)
    print("recheck of (W3) of the earlier report with a quotient rank:")
    good &= recheck_w3()
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
