"""Counter-checks: deliberately broken inputs or claims must be detected by the tests of pruefung.py."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import gf  # noqa: E402
import rahmen  # noqa: E402
import pruefung  # noqa: E402


def report(name, detected):
    print("  %-62s %s" % (name, "detected" if detected else "NOT DETECTED"))
    return detected


def main():
    ok = True
    m, P = rahmen.load(pruefung.WITNESS)
    # 1. one flipped bit in a C factor breaks the Brent identity
    Q = [(A.copy(), B.copy(), C.copy()) for A, B, C in P]
    Q[7][2][1, 3] ^= 1
    _, _, fail = pruefung.check(m, Q, 4711)
    ok &= report("1 flipped bit in the witness -> Brent check fails", "brent" in fail)
    # 2. a doubled product keeps the Brent identity but not independence
    m79, P79 = rahmen.load("3x2x16-r79-gf2.json")
    Q = P79 + [P79[0], P79[0]]
    ok &= report("2 doubled product (Brent still true) -> independence fails",
                 rahmen.brent_ok(m79, Q) and not rahmen.independent(Q))
    F = rahmen.Frame(m79, [(A, B) for A, B, C in P79], 999)
    # 3. mu with psi = e1 instead of e2 (missing factor det(psi, phi) = s) violates R1c
    x = F.relations(group=False)[0]
    N = F.Nx(x)
    bad = False
    for Y in F.Syz:
        mu = F.mu(Y, psi_col=0)
        rhs = 0
        for xi, t in zip(x, F.omega):
            if xi:
                rhs ^= mu[t]
        bad |= pruefung.kdot(Y, N) != rhs
    ok &= report("3 mu normalised with psi = e1 -> pairing identity R1c fails", bad)
    # 4. R1c needs sum_t x_t l_1(t) rho_1(t)^T in D_phi: ⟨Y, N(x)⟩ - sum x_t mu_t(Y) equals
    #    s^-1 ⟨Y, sum_t x_t l_1 rho_1^T⟩.  Take a split scheme with an Omega place t whose colour-one
    #    tensor is not in D_phi and x = e_t: the identity must fail for some syzygy.
    rng = random.Random(3)
    bad = False
    while True:
        Q = rahmen.split(list(P79), rng.randrange(len(P79)), rng, m79)
        if Q is None or not rahmen.independent(Q):
            continue
        Fq = rahmen.Frame(m79, [(A, B) for A, B, C in Q], 999)
        out = [i for i, t in enumerate(Fq.omega)
               if gf.rank(np.concatenate([Fq.Dphi, rahmen.tens(Fq.L[t][0], Fq.R[t][0], K=False)[None, :]
                                         .astype(np.int64)])) > Fq.dimDphi]
        if out:
            break
    x = np.zeros(len(Fq.omega), dtype=np.uint8)
    x[out[0]] = 1
    N = Fq.Nx(x)
    t = Fq.omega[out[0]]
    for Y in Fq.Syz:
        bad |= pruefung.kdot(Y, N) != Fq.mu(Y)[t]
    ok &= report("4 x = e_t with l_1 rho_1 not in D_phi -> pairing identity R1c fails", bad)
    # 5. two C factors exchanged: Y = sum mu_t C_t fails
    Y = F.Syz[0]
    mu = F.mu(Y)
    t1 = next(t for t in F.omega if mu[t])
    t2 = next(t for t in range(F.r) if not np.array_equal(P79[t][2], P79[t1][2]))
    Cs = [C for A, B, C in P79]
    Cs[t1], Cs[t2] = Cs[t2], Cs[t1]
    acc = np.zeros(3 * m79, dtype=np.int64)
    for t in range(F.r):
        if mu[t]:
            acc ^= gf.mul(mu[t], Cs[t].reshape(-1).astype(np.int64))
    ok &= report("5 two C factors exchanged -> reconstruction R1d fails",
                 not np.array_equal(acc, np.asarray(Y, dtype=np.int64)))
    # 6. R2 sharpened by one fails at the r = 79 scheme (the bound is attained)
    _, d, _ = pruefung.check(m79, P79, 999)
    ok &= report("6 bound R2 raised by one -> fails at r = 79 (b = bound)", d["b"] < d["bound"] + 1)
    # 7. in the witness, G2 + s G1 (roles exchanged) is not a transporter
    Fw = rahmen.Frame(m, [(A, B) for A, B, C in P], 77)
    D1 = rahmen.deg1_transporters(Fw)
    G0 = Fw.G0basis
    det = False
    for v in D1:
        G1, G2 = v[:3 * m].astype(np.int64), v[3 * m:].astype(np.int64)
        if gf.rank2(np.concatenate([G0, v[None, :3 * m]])) == Fw.n0 and \
           gf.rank2(np.concatenate([G0, v[None, 3 * m:]])) == Fw.n0:
            continue
        G = G2 ^ gf.mul(77, G1)
        det = gf.rank(np.concatenate([Fw.Gbasis, G[None, :]])) > Fw.n
        break
    ok &= report("7 witness: G2 + s G1 instead of G1 + s G2 -> not in G_phi", det)
    # 8. a twisted transporter of the witness has a nonconstant weight: it is not colour-independent
    G = None
    for v in D1:
        if gf.rank2(np.concatenate([G0, v[None, :3 * m]])) > Fw.n0:
            G = v[:3 * m]
            break
    rows0 = []
    for t in range(Fw.r):
        for c in range(3):
            rows0 += rahmen.cross_rows(Fw.L[t][c], Fw.R[t][c], m, K=False)
    viol = G is not None and bool(((np.array(rows0, dtype=np.int64) @ G.astype(np.int64)) % 2).any())
    ok &= report("8 witness: degree-one part G1 violates the colour-independent rows", viol)
    print("all counter-checks detected" if ok else "SOME COUNTER-CHECK NOT DETECTED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
