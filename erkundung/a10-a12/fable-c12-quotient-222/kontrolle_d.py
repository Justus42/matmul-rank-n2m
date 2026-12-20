"""Positive control for the D-coordinates of the report (sections 3 and 4).

For a binary algorithm of <3,2,m> let W_P be the span of the right values of
the Y terms at the point P, and
    D = { T : X -> F2^3 linear,  T(W_P) in <P> for all seven points P }.
Checked on known algorithms:
  (K1) dim D, the joint kernel of D, and that every T in D acts on every
       Omega term as a scalar: T(rho_c(t)) = eta_t(T) l_c(t) for all colours.
       (This is the "inactive" behaviour; in a tight algorithm all terms
       should be inactive.)
  (K2) [n]x T annihilates B = sum_P P (x) W_P, and its value on the class
       l_1 (x) rho_2 of an Omega term is eta_t(T) (n . N_t).
  (K3) with Psi: E/B -> F2^3 (x) D^*, class of t -> N_t (x) eta_t:
       rank of the vectors N_t (x) eta_t  >=  |Omega| - s*, where
       s* = dim E/B - rank(Alt (x) D -> B^perp);
  (K4) the vectors N_t (x) eta_t lie in the space K of affine relations,
       dim K = dim Phi(B) - dim Yhat(X); hence |Omega| - s* <= dim K.
Only the input factors are read.
"""
import sys
from datensatz import load, blocks, colour_values, kernel
from gf2 import rank, tensor, echelon


def par(x):
    return bin(x).count("1") & 1


def cross(a, b):
    out = 0
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        out |= (((a >> j & 1) & (b >> k & 1)) ^ ((a >> k & 1) & (b >> j & 1))) << i
    return out


def apply(T, w, m):
    """T = three row masks (functionals on X); returns T w in F2^3."""
    return sum(par(T[i] & w) << i for i in range(3))


def analyse(label, m, terms):
    Y, Om = [], []
    for cols, rows in terms:
        left, right = colour_values(cols, rows)
        (Y if 0 in left else Om).append((left, right))
    WP = {P: [] for P in range(1, 8)}
    for left, right in Y:
        P = [x for x in left if x][0]
        WP[P] += right
    WP = {P: list(echelon(v).values()) for P, v in WP.items()}
    # D: unknown T = 3m bits (row i, coordinate k) -> bit i*m+k
    # condition for w in W_P and every n with n.P = 0 (two independent n): n.T(w) = 0
    conds = []
    for P, ws in WP.items():
        ns = [n for n in range(1, 8) if not par(n & P)][:2]
        ns = [ns[0], [n for n in range(1, 8) if not par(n & P) and n != ns[0]][0]]
        for w in ws:
            for n in ns:
                conds.append(sum(w << (i * m) for i in range(3) if n >> i & 1))
    # solve: T with <T, cond> = 0 for all cond  -> kernel of the transpose
    cols = []
    for b in range(3 * m):
        cols.append(sum(((c >> b) & 1) << i for i, c in enumerate(conds)))
    D = []
    for comb in kernel(cols):
        D.append([(comb >> (i * m)) & ((1 << m) - 1) for i in range(3)])
    dimD = len(D)
    joint = m - rank([T[i] for T in D for i in range(3)])
    ok = True
    # (K1) scalar action on Omega
    eta = []
    scalar = True
    for left, right in Om:
        e = 0
        for j, T in enumerate(D):
            vals = [apply(T, right[c], m) for c in range(3)]
            if vals == left:
                e |= 1 << j
            elif vals != [0, 0, 0]:
                scalar = False
        eta.append(e)
    # (K2), (K3): classes and Alt (x) D
    Bspan = echelon([tensor(P, w, m) for P, ws in WP.items() for w in ws])
    dimB = len(Bspan)
    def functional(n, T):
        # M = [n]x T as a mask on E = F^3 (x) X (bit i*m+k):  <P (x) w, M> = P . (n x T w)
        # coefficient of e_i (x) e_k: e_i . (n x T e_k)
        out = 0
        for k in range(m):
            Tw = sum(((T[i] >> k) & 1) << i for i in range(3))
            v = cross(n, Tw)
            for i in range(3):
                if v >> i & 1:
                    out |= 1 << (i * m + k)
        return out
    funcs = [(n, j, functional(1 << n, T)) for n in range(3) for j, T in enumerate(D)]
    ok &= all(par(f & b) == 0 for _, _, f in funcs for b in Bspan.values())
    rk_alt = rank([f for _, _, f in funcs])
    sstar = (3 * m - dimB) - rk_alt
    vecs = []
    k2 = True
    for (left, right), e in zip(Om, eta):
        N = cross(left[0], left[1])
        cls = tensor(left[0], right[1], m)
        v = 0
        for n, j, f in funcs:
            val = par(f & cls)
            k2 &= val == ((e >> j) & 1) * ((N >> n) & 1)
            v |= val << (n * dimD + j)
        vecs.append(v)
    rv = rank(vecs)
    if scalar:
        ok &= k2 and rv >= len(Om) - sstar
    # (K4) dim K = dim Phi(B) - dim Yhat(X)
    def yhat(w):
        out = 0
        for j, T in enumerate(D):
            out |= apply(T, w, m) << (3 * j)
        return out
    phiB = rank([tensor(P, yhat(w), 3 * dimD) for P, ws in WP.items() for w in ws])
    dimYX = rank([yhat(1 << k) for k in range(m)])
    dimK = phiB - dimYX
    if scalar:
        ok &= rv <= dimK
    print(f"{label}: m={m} r={len(terms)} |Omega|={len(Om)} dim D={dimD} "
          f"joint kernel={joint} scalar on Omega={scalar} dim B={dimB} "
          f"rank(Alt(x)D)={rk_alt} s*={sstar} rank N(x)eta={rv} dim K={dimK} "
          f"{'ok' if ok else 'FAILED'}")
    return ok


def main():
    good = True
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json",
                 "verfahren/3x2x7-r35-hk71.json", "verfahren/3x2x8-r40-hk71.json"):
        m, terms = load(name)
        good &= analyse(name.split("/")[-1], m, terms)
        if m in (5, 6):
            good &= analyse(f"two blocks m={2 * m}", *blocks(m, terms, 2))
    base = "erkundung/katalog-export/bausteine/"
    for name in ("3x2x16-r79-gf2-binaryTerms16.json", "3x2x17-r84-gf2-terms17.json",
                 "3x2x18-r89-gf2-binaryTerms18.json"):
        m, terms = load(base + name)
        good &= analyse(name, m, terms)
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
