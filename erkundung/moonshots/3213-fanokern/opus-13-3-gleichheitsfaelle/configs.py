# Außerhalb der Stufen, ungeprüft, kein Status.
"""Colour-0 point configurations up to symmetry and the Omega counts m_P = 2 d_P + k_P."""
import itertools

PTS = list(range(1, 8))


def gl32():
    out = []
    for cols in itertools.product(PTS, repeat=3):
        a, b, c = cols
        if a ^ b ^ c == 0 or len({a, b, c, a ^ b, a ^ c, b ^ c}) < 6:
            continue
        def f(P, a=a, b=b, c=c):
            return (a if P & 1 else 0) ^ (b if P & 2 else 0) ^ (c if P & 4 else 0)
        out.append(f)
    assert len(out) == 168
    return out


def configs(pp):
    G = gl32()
    if pp[0] != pp[1]:
        H = [g for g in G if {g(pp[0]), g(pp[1])} == set(pp)]
    else:
        H = [g for g in G if g(pp[0]) == pp[0]]
    seen = []
    for S in itertools.combinations_with_replacement(PTS, 5):
        can = min(tuple(sorted(g(x) for x in S)) for g in H)
        if can == S:
            seen.append(S)
    return seen


def l0_list(S, pp):
    allpts = list(S) + list(pp)
    out = []
    for P in PTS:
        d = allpts.count(P)
        k = list(pp).count(P)
        out += [P] * (2 * d + k)
    assert len(out) == 16
    return out


LINES = [frozenset(P for P in PTS if bin(f & P).count("1") % 2 == 0) for f in range(1, 8)]


def admissible(S, pp):
    """Derived filters (report section 2): m_P <= 8, line sums <= 16,
    d >= 2 at a package point (P1 != P2), d >= 3 at P1 = P2."""
    al = list(S) + list(pp)
    m = {P: 2 * al.count(P) + list(pp).count(P) for P in PTS}
    if max(m.values()) > 8:
        return False
    if any(sum(m[P] for P in L) > 16 for L in LINES):
        return False
    if pp[0] != pp[1]:
        return al.count(pp[0]) >= 2 and al.count(pp[1]) >= 2
    return al.count(pp[0]) >= 3


def admissible_weak(S, pp):
    """Only the counting filters m_P <= 8 and line sums <= 16 (report section 3)."""
    al = list(S) + list(pp)
    m = {P: 2 * al.count(P) + list(pp).count(P) for P in PTS}
    if max(m.values()) > 8:
        return False
    return all(sum(m[P] for P in L) <= 16 for L in LINES)


if __name__ == "__main__":
    for pp in ((1, 2), (1, 1)):
        cs = configs(pp)
        print(pp, len(cs), len([S for S in cs if admissible(S, pp)]),
              len([S for S in cs if admissible_weak(S, pp)]))
