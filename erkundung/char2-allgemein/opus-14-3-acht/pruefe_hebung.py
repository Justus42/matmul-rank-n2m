"""Independent check of lifted models (lines 'MODELL {json}' from hebung.py).  Standard library only.

For every model it builds the path space V in E^3 (see raum.py) and recomputes directly:
  (1) the subspace structure: M_{R,c} closed, M'_{R,0} a hyperplane at P and Q, lambda linear;
  (2) dim V = 27, beta = (6, 9, 9), colour hull (8, 10, 10), theta = 1;
  (3) u_c = dim (id (x) E)(D_c) = (8, 8, 8), D_0 cap A (x) K = 0,
      B_c cap A (x) K = <(P+Q) (x) k_c> for c = 1, 2; f(K) = 3;
  (4) Lemma S, j = 1: dim V cap (A (x) x)^3 <= 1 for all 16383 nonzero x in X;
  (5) for every left matrix A the space Y_A = {(x, y) : Pi(A (x) (x, y)) in V};
      for Omega-type A = (p, q) the alpha-values of Y_A must equal the realizable set
      of hebung.py computed from M, H, L by the formula (Z) (encoding check);
  (6) the normal rank of the realizable Omegas (must be 12);
  (7) dim R_Y (span of the Y-type rank-one tensors), dim R_Omega, and the rank of all
      rank-one tensors in R = Pi^{-1}(V) against dim R = 69;
  (8) dim (span cap tau(A (x) K)), whether tau(3 (x) K) lies in the span, and the rank of
      span + tau(A (x) K) (69 means: the missing directions all lie in tau(A (x) K)).
Option --erwarte-voll: exit 1 unless (7) gives 69 (used for the counter-checks).
Option --falsche-formel: invert the parity in (Z); (5) must then report a mismatch.
Exit code 1 if (1)-(6) fail for some model.
"""
import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from raum import (P, Q, PQ, K1, K2, build_V, colour_dims, f_of, rank_one_span, ten, col, xvec, am,
                  pure_set, lam)
from gf2 import Basis, rank, span_set  # noqa: E402


def dot3(a, b):
    return bin(a & b).count("1") & 1


def cross(p, q):
    for n in range(1, 8):
        if not dot3(n, p) and not dot3(n, q):
            return n
    raise ValueError


FALSCHE_FORMEL = False


def realizable_formula(model):
    """the realizable set of (Z), computed from M, H, L
    (with FALSCHE_FORMEL the parity is inverted: counter-check of the comparison in (5))"""
    M, H = model["M"], model["H"]
    out = set()
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            r = p ^ q
            for a in range(1, 16):
                if not (a in M[0][p - 1] and a in M[1][q - 1] and a in M[2][r - 1]):
                    continue
                sig = lam(model, 0, p, a) ^ lam(model, 1, q, a) ^ lam(model, 2, r, a)
                s0, s1 = sig & 1, sig >> 1
                par = 0
                ok = True
                if q in (P, Q):
                    par ^= s0
                elif q != PQ and s0:
                    ok = False
                if r in (P, Q):
                    par ^= s1
                elif r != PQ and s1:
                    ok = False
                if p in (P, Q) and a not in H[str(p)]:
                    par ^= 1
                if FALSCHE_FORMEL:
                    par ^= 1
                if ok and par == 0:
                    out.add((p, q, a))
    return out


def check(model, erwarte_voll):
    ok = True
    rep = []
    M, H = model["M"], model["H"]
    # (1)
    for c in range(3):
        for R in range(1, 8):
            s = set(M[c][R - 1]) | {0}
            if any((x ^ y) not in s for x in s for y in s):
                ok = False
                rep.append("M not closed")
            for x in M[c][R - 1]:
                for y in M[c][R - 1]:
                    if x < y and (lam(model, c, R, x) ^ lam(model, c, R, y)) != lam(model, c, R, x ^ y):
                        ok = False
                        rep.append("lambda not linear c=%d R=%d" % (c, R))
    for R in (P, Q):
        h = set(H[str(R)]) | {0}
        m = set(M[0][R - 1]) | {0}
        if not (h <= m and len(h) * 2 == len(m) and all((x ^ y) in h for x in h for y in h)):
            ok = False
            rep.append("hyperplane fails at %d" % R)
    # (2)
    V, B, beta, dgen, r0, z0 = build_V(model)
    D = colour_dims(V)
    if len(V) != 27 or beta != [6, 9, 9] or D != [8, 10, 10]:
        ok = False
        rep.append("dims V=%d beta=%s D=%s" % (len(V), beta, D))
    # (3) u_c: image of D_c under id (x) E: drop the two K bits of every X-block
    us = []
    for c in range(3):
        Dc = [(v >> (42 * c)) & ((1 << 42) - 1) for v in V.piv.values()]
        img = []
        for e in Dc:
            w = 0
            for i in range(3):
                w |= ((e >> (14 * i + 2)) & 0xfff) << (12 * i)
            img.append(w)
        us.append(rank(img))
        kerdim = rank(Dc) - rank(img)
        # D_0 cap A (x) K = 0; D_c cap A (x) K = <(P+Q) (x) k_c, P (x) k_c> for c = 1, 2
        if kerdim != (0, 2, 2)[c]:
            ok = False
            rep.append("D_%d cap A(x)K has dim %d" % (c, kerdim))
    if us != [8, 8, 8]:
        ok = False
        rep.append("u = %s" % us)
    fK = f_of(V, [K1, K2])
    if fK != 3:
        ok = False
        rep.append("f(K) = %d" % fK)
    # (4)
    viol = sum(1 for x in range(1, 1 << 14) if f_of(V, [x]) > 1)
    if viol:
        ok = False
        rep.append("Lemma S j=1 violated at %d vectors" % viol)
    # (5)
    r, Ys, S = rank_one_span(V)
    direct = set()
    for pq, ker in Ys.items():
        p, q = pq & 7, pq >> 3
        if p and q and p != q:
            for xy in span_set(ker) - {0}:
                x = xy & 0x3fff
                # alpha = M-coordinate of x at point p: x = kappa + p (x) alpha
                for a in range(1, 16):
                    if (x & ~3) == am(p, a):
                        direct.add((p, q, a))
                        break
                else:
                    ok = False
                    rep.append("Omega right value not of the form p (x) alpha")
    formula = realizable_formula(model)
    if direct != formula:
        ok = False
        rep.append("realizable set: direct %d, formula %d" % (len(direct), len(formula)))
    # (6)
    normals = []
    for p, q, a in formula:
        n = cross(p, q)
        t = 0
        for k in range(3):
            if n >> k & 1:
                t ^= a << (4 * k)
        normals.append(t)
    nr = rank(normals)
    if nr != 12:
        ok = False
        rep.append("normal rank %d" % nr)
    # (7)
    RY, RO = Basis(), Basis()
    omdims = 0
    for pq, ker in Ys.items():
        p, q = pq & 7, pq >> 3
        isY = (p == 0 or q == 0 or p == q)
        if not isY:
            omdims += len(ker)
        left = [(p >> i) & 1 for i in range(3)] + [(q >> i) & 1 for i in range(3)]
        for xy in ker:
            t = 0
            for l in range(6):
                if left[l]:
                    t |= xy << (28 * l)
            (RY if isY else RO).add(t)
    both = len(Basis(list(RY.piv.values()) + list(RO.piv.values())))
    # (8) where the missing directions lie: tau(A (x) K) and tau(3 (x) K), with
    #     tau(a (x) x) = (a, 0) (x) (0, x) + (0, a) (x) (x, 0)
    def tau(a, x):
        t = 0
        for i in range(3):
            if a >> i & 1:
                t |= (x << 14) << (28 * i)
                t |= x << (28 * (i + 3))
        return t
    tauK = [tau(a, x) for a in (1, 2, 4) for x in (K1, K2)]
    tau3K = [tau(PQ, x) for x in (K1, K2)]
    spanvecs = list(S.piv.values())
    schnitt = len(S) + 6 - len(Basis(spanvecs + tauK))
    drei_in = all(S.contains(t) for t in tau3K)
    mit_tauK = len(Basis(spanvecs + tauK))
    if erwarte_voll and both != 69:
        ok = False
    return ok, dict(dimV=len(V), beta=beta, D=D, u=us, fK=fK, f1_verletzt=viol,
                    realisierbar=len(formula), normalenrang=nr, sum_dim_Y_Omega=omdims,
                    dim_R_Y=len(RY), dim_R_Omega=len(RO), rang_eins_spann=both, dim_R=len(V) + 42,
                    schnitt_tauK=schnitt, tau3K_im_spann=int(drei_in), spann_plus_tauK=mit_tauK), rep


def main(argv):
    global FALSCHE_FORMEL
    FALSCHE_FORMEL = "--falsche-formel" in argv
    erw = "--erwarte-voll" in argv
    files = [a for a in argv if not a.startswith("--")]
    allok, n = True, 0
    for fn in files:
        for line in open(fn):
            if not line.startswith("MODELL "):
                continue
            model = json.loads(line[len("MODELL "):])
            ok, info, rep = check(model, erw)
            n += 1
            allok &= ok
            print("modell", n, " ".join("%s=%s" % kv for kv in info.items()), "ok" if ok else "FEHLER", rep)
    print("geprueft:", n, "modelle")
    if not allok or n == 0:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
