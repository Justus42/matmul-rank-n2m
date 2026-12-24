"""Checks of the report opus-vh-ersparnis-eins.md (sections 2 to 6).

Per scheme: Brent identity, independent products, and
  S1   |Omega| = m + k + theta + sigma_3,  dim Syz = m + k + g
  R1a  mu_t(Y) = 0 at every place outside Omega, for every syzygy Y
  R1b  mu is injective on Syz;  |Omega| - dim Syz = theta + sigma_3 - g
  R1c  <Y, N(x)> = sum_t x_t mu_t(Y) for every path relation x and every syzygy Y
  R1d  Y = sum_t mu_t(Y) C_t  for every syzygy Y
  R1e  mu_t([e_u]_x G) = gamma_t(G) (l_1(t) x l_2(t))_u on Omega, G rho_phi(t) = gamma_t(G) l_phi(t)
  R2   b = dim Lambda >= 2k + 2l + sigma_3 - e_tot
  R3   Lambda pairs to zero with the Koszul syzygies of the colour-independent transporters
  R4   G_0 (x) K lies in G_phi, and n - n_0 <= 3 theta
  R5   h* >= b - lambda - tau  (lambda = dim Lambda_K cap M^perp, tau = rank of the pairing)
Observed (no claim): V1 tau = 0, V2 lambda = 0.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import gf  # noqa: E402
import rahmen  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json", "3x2x7-r35-hk71.json", "3x2x8-r40-hk71.json",
        "3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
BIN = BASE[4:]
WITNESS = "zeuge-verdreht.json"


def kdot(Y, N):
    v = 0
    for a, b in zip(np.asarray(Y).reshape(-1), np.asarray(N).reshape(-1)):
        if b:
            v ^= int(a)
    return v


def check(m, prods, s):
    """Return (frame, data dict, list of failed check names)."""
    fail = []
    if not rahmen.brent_ok(m, prods):
        fail.append("brent")
    if not rahmen.independent(prods):
        fail.append("indep")
    F = rahmen.Frame(m, [(A, B) for A, B, C in prods], s)
    k = 5 * m - F.r
    om = F.omega
    if len(om) != m + k + F.theta + F.s3 or len(F.Syz) != m + k + F.g:
        fail.append("S1")
    mus = [F.mu(Y) for Y in F.Syz]
    if any(mu[t] for mu in mus for t in range(F.r) if t not in om):
        fail.append("R1a")
    if len(mus) and gf.rank(np.array([[mu[t] for t in om] for mu in mus])) != len(F.Syz):
        fail.append("R1b")
    if len(om) - len(F.Syz) != F.theta + F.s3 - F.g:
        fail.append("R1b")
    paths = F.relations(group=False)
    om1 = np.array([rahmen.tens(F.L[t][0], F.R[t][0], K=False) for t in om], dtype=np.int64)
    r1c_sub = len(om1) > 0 and gf.rank(np.concatenate([F.Dphi, om1])) > F.dimDphi
    for x in paths:
        N = F.Nx(x)
        for Y, mu in zip(F.Syz, mus):
            rhs = 0
            for xi, t in zip(x, om):
                if xi:
                    rhs ^= mu[t]
            if kdot(Y, N) != rhs:
                fail.append("R1c")
                break
    for Y, mu in zip(F.Syz, mus):
        acc = np.zeros(3 * m, dtype=np.int64)
        for t in range(F.r):
            if mu[t]:
                acc ^= gf.mul(mu[t], prods[t][2].reshape(-1).astype(np.int64))
        if not np.array_equal(acc, np.asarray(Y, dtype=np.int64)):
            fail.append("R1d")
            break
    for G in F.Gbasis:
        Gm = np.asarray(G, dtype=np.int64).reshape(3, m)
        gam = {}
        for t in om:
            v = gf.matvec(Gm, F.rg[t])
            l = F.lg[t]
            i = int(np.nonzero(l)[0][0])
            gam[t] = gf.mul(int(v[i]), gf.inv(int(l[i])))
            if not np.array_equal(gf.mul(gam[t], l), v):
                fail.append("R1e")
        for u in range(3):
            mu = F.mu(rahmen.cross_apply(u, Gm).reshape(-1))
            for t in om:
                l1, l2 = F.L[t][0], F.L[t][1]
                Nt = [(int(l1[(i + 1) % 3]) * int(l2[(i + 2) % 3])) ^ (int(l1[(i + 2) % 3]) * int(l2[(i + 1) % 3]))
                      for i in range(3)]
                if mu[t] != (int(gam[t]) if Nt[u] else 0):
                    fail.append("R1e")
                    break
    Lam = F.relations(group=True)
    b = len(Lam)
    etot, l_ = F.group_data()
    bound = 2 * k + 2 * l_ + F.s3 - etot
    if b < bound:
        fail.append("R2")
    K0 = F.koszul(F.G0basis)
    if F.pairing_rank(K0, Lam) != 0:
        fail.append("R3")
    if F.n0 and gf.rank(np.concatenate([F.Gbasis, F.G0basis.astype(np.int64)])) != F.n:
        fail.append("R4")
    if not (F.n0 <= F.n <= F.n0 + 3 * F.theta):
        fail.append("R4")
    tau = F.pairing_rank(F.Kos, Lam)
    lam = b - F.img_dim(Lam)
    if F.hstar < b - lam - tau:
        fail.append("R5")
    d = dict(m=m, r=F.r, k=k, om=len(om), theta=F.theta, s1=F.s1, s2=F.s2, s3=F.s3, g=F.g, e0=F.e0,
             n=F.n, n0=F.n0, hstar=F.hstar, b=b, etot=etot, l=l_, bound=bound, tau=tau, lam=lam,
             r1c_sub=int(r1c_sub), npaths=len(paths))
    return F, d, sorted(set(fail))


def fmt(d):
    keys = ["m", "r", "k", "om", "theta", "s1", "s2", "s3", "g", "e0", "n", "n0", "hstar", "b", "etot", "l",
            "bound", "tau", "lam"]
    return " ".join("%s=%d" % (key, d[key]) for key in keys)


def family(rng, names, trials, targeted):
    stats = dict(schemes=0, e0_pos=0, R1c_substantive=0, twisted=0, twisted_k_ge_1=0, fails=0, V1=0, V2=0, tight=0, deg1_tw=0)
    for nm in names:
        m, prods = rahmen.load(nm)
        supp = None
        if targeted:
            F0 = rahmen.Frame(m, [(A, B) for A, B, C in prods], 1234)
            supp = sorted({F0.omega[i] for x in F0.relations(True) for i in range(len(x)) if x[i]})
        for _ in range(trials):
            P = list(prods)
            if targeted:
                idx = sorted(rng.sample(supp, rng.choice([1, 1, 2, 3])), reverse=True)
            else:
                idx = sorted(rng.sample(range(len(P)), rng.choice([0, 1, 2, 3])), reverse=True)
            for i in idx:
                Q = rahmen.split(P, i, rng, m)
                if Q is not None:
                    P = Q
            if not rahmen.independent(P):
                continue
            F, d, fail = check(m, P, rng.randrange(2, 65535))
            stats["schemes"] += 1
            if d["e0"] > 0:
                stats["e0_pos"] += 1
            if d["r1c_sub"] and d["npaths"]:
                stats["R1c_substantive"] += 1
            if fail:
                stats["fails"] += 1
                print("   FAIL", nm, fail, fmt(d))
            if d["n"] > d["n0"]:
                stats["twisted"] += 1
                if d["k"] >= 1:
                    stats["twisted_k_ge_1"] += 1
                if len(rahmen.deg1_transporters(F)) > 2 * d["n0"]:
                    stats["deg1_tw"] += 1
            if d["tau"] != 0:
                stats["V1"] += 1
            if d["lam"] != 0:
                stats["V2"] += 1
            if d["b"] == d["bound"]:
                stats["tight"] += 1
    return stats


def find_witness():
    """Deterministic search: one split of the r=84 scheme with a degree-one twisted transporter."""
    rng = random.Random(84)
    m, prods = rahmen.load("3x2x17-r84-gf2.json")
    for _ in range(400):
        P = rahmen.split(list(prods), rng.randrange(len(prods)), rng, m)
        if P is None or not rahmen.independent(P):
            continue
        F = rahmen.Frame(m, [(A, B) for A, B, C in P], 4711)
        if F.n > F.n0 and len(rahmen.deg1_transporters(F)) > 2 * F.n0:
            return m, P
    raise RuntimeError("no witness found")


def witness_report(m, prods):
    F, d, fail = check(m, prods, 4711)
    print("   " + fmt(d), "checks:", "ok" if not fail else fail)
    D1 = rahmen.deg1_transporters(F)
    print("   degree-one transporters: %d, of them colour-constant pairs 2*n0 = %d" % (len(D1), 2 * F.n0))
    # pick a degree-one pair outside G0 x G0 and test G(phi) at several phi
    G0 = F.G0basis
    for v in D1:
        G1, G2 = v[:3 * m], v[3 * m:]
        if gf.rank2(np.concatenate([G0, G1[None, :]])) > F.n0 or gf.rank2(np.concatenate([G0, G2[None, :]])) > F.n0:
            break
    ok_all = True
    for s in (3, 77, 4711, 40000):
        Fs = rahmen.Frame(m, [(A, B) for A, B, C in prods], s)
        G = G1.astype(np.int64) ^ gf.mul(s, G2.astype(np.int64))
        inside = gf.rank(np.concatenate([Fs.Gbasis, G[None, :]])) == Fs.n
        outside = gf.rank(np.concatenate([G0.astype(np.int64), G[None, :]])) > F.n0
        ok_all = ok_all and inside and outside
    print("   G(phi) = G1 + s G2 lies in G_phi and outside G_0 (x) K for s in {3, 77, 4711, 40000}:", ok_all)
    return ok_all and not fail


def main():
    assert len(set(gf.EXP[:gf.Q].tolist())) == gf.Q, "x is not primitive"
    print("field: GF(2^16), x primitive: True")
    print("A. base material (given bases)")
    rng = random.Random(1)
    allok = True
    for nm in BASE:
        m, prods = rahmen.load(nm)
        F, d, fail = check(m, prods, rng.randrange(2, 65535))
        allok = allok and not fail
        print("  %-28s %s %s" % (nm, fmt(d), "ok" if not fail else fail))
    print("B. random splits of the base material")
    st = family(random.Random(21), BASE[1:], 25, False)
    print("  ", st)
    allok = allok and st["fails"] == 0
    print("C. splits inside the support of Lambda (binary schemes)")
    st = family(random.Random(5), BIN, 40, True)
    print("  ", st)
    allok = allok and st["fails"] == 0
    print("D. witness with a twisted transporter:", WITNESS)
    m, P = find_witness()
    path = os.path.join(HERE, WITNESS)
    with open(path) as fh:
        stored = fh.read().strip()
    same = stored == rahmen.dump(m, P)
    print("   deterministic search reproduces the stored file:", same)
    m2, P2 = rahmen.load(WITNESS)
    ok = witness_report(m2, P2)
    allok = allok and same and ok
    print("all checks passed" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--write-witness":
        mm, PP = find_witness()
        with open(os.path.join(HERE, WITNESS), "w") as fh:
            fh.write(rahmen.dump(mm, PP) + "\n")
        sys.exit(0)
    sys.exit(main())
