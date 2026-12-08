"""Exact reduction data of the conic-frame problem over F_4 for kernel m=24 (core index 0),
for the six-core (core index 0) and for HK5.  Pure linear algebra over F_4, no search.

Call:  python3 claudecode-kern-24-f4_reduktion.py [k24|six|hk5|all]

Prints for each case:
  dims of X, P_x, W_y, R_y; span of all P and all R;
  table e_x = dim E'_x and w_xy = dim {b in E'_x : x (x) b in W_y}; pairing ranks rank(R_y x P_x);
  dim of intersections of the Z_y and their pure span;
  forced pieces K_y = cap_{y' != y} Z_y' and their pure part;
  Galois check: Frobenius maps P_x to P_{x^2} and R_y to R_{y^2};
for k24 additionally the group decomposition (four six-column groups) and
for the six-core the solution space of B_u N A_u = 0 (non-uniqueness of C_t).
"""

import itertools
import sys
import time
from pathlib import Path

import importlib.util
import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FR = load("rahmen", HERE / "claudecode-kern-24-f4_rahmen.py")
G = FR.G


def s(v):
    return "".join(map(str, v))


def capall(Ms, n):
    T = Ms[0]
    for M in Ms[1:]:
        T = G.intersect(T, M, n)
    return T


def pure_part(F, T):
    parts = [G.intersect(T, P, F.n) for P in F.P.values() if P.shape[0]]
    return G.span_sum(F.n, *parts).shape[0]


def frob(M):
    return G.FROB[M]


def case(which):
    if which == "hk5":
        A, B, C, m, _ = FR.hk(5)
    elif which == "six":
        A, B, C, m = FR.sechserkern(0)
    else:
        A, B, C, m = FR.kern24()
    F = FR.Frame(A, B, C, m, which)
    n, d = F.n, F.d
    print(f"=== {which}: m={m}, blocks={F.l}, dim X={d}, n=dim V={n}")
    summ = F.summary()
    print("dim P_x", summ["dim P_x"])
    print("dim W_y", summ["dim W_y"])
    print("dim R_y", summ["dim R_y"], "sum", sum(summ["dim R_y"].values()))
    print("span P", summ["span P"], "span R", summ["span R"])
    # e_x, w_xy
    print("e_x and w_xy:")
    for x in F.xpts:
        Ex = F.E[tuple(x)]
        M = np.array([F.xcoord(G.MUL[x[:, None], e[None, :]].reshape(-1)) for e in Ex], dtype=np.uint8)
        w = [G.intersect(M, F.W[tuple(y)], d).shape[0] for y in F.ypts]
        print(" x", s(x), "e_x", Ex.shape[0], "w_xy", dict(zip([s(y) for y in F.ypts], w)))
    # pairing ranks
    zero, tot = 0, 0
    for x in F.P:
        for y in F.R:
            r = G.rank(G.matmul(F.R[y], F.P[x].T)) if F.P[x].shape[0] else 0
            zero += r == 0
            tot += r
    print("labels (y,x):", len(F.P) * len(F.R), "with pairing rank 0:", zero, "sum of pairing ranks:", tot)
    # intersections of Z_y
    ys = list(F.Z.keys())
    for r in range(1, 6):
        for Y in itertools.combinations(ys, r):
            T = capall([F.Z[y] for y in Y], n)
            Rs = G.span_sum(n, *[F.R[y] for y in Y]).shape[0]
            print(" Z cap", [s(y) for y in Y], "dim", T.shape[0], "pure span", pure_part(F, T) if T.shape[0] else 0,
                  "| dim sum R", Rs)
    K = {y: capall([F.Z[y2] for y2 in ys if y2 != y], n) for y in ys}
    print("K_y:", {s(y): int(K[y].shape[0]) for y in ys}, "pure part:", {s(y): pure_part(F, K[y]) if K[y].shape[0] else 0 for y in ys})
    # Galois: P_{x^2} = Frob(P_x), R_{y^2} = Frob(R_y)
    okP = all(G.rank(np.vstack([F.P[tuple(frob(np.array(x)))], frob(P)])) == P.shape[0] for x, P in F.P.items() if P.shape[0])
    okR = all(G.rank(np.vstack([F.R[tuple(G.normalize(frob(np.array(y))))], frob(R)])) == R.shape[0] for y, R in F.R.items())
    print("Galois: Frob(P_x) = P_{x^2}:", okP, " Frob(R_y) = R_{y^2}:", okR)
    if which == "k24":
        groups(F, K)
        restricted()
    if which == "six":
        nonunique_C(F)
    return F


def groups(F, K):
    n, Xb = F.n, F.Xb
    m = F.m

    def mask(g):
        mk = np.zeros(3 * m, bool)
        for i in range(3):
            mk[i * m + 6 * g:i * m + 6 * g + 6] = True
        return mk
    Vi = []
    for g in range(4):
        ns = G.nullspace(Xb[:, ~mask(g)].T.copy())
        print("group", g, "dim X cap group", ns.shape[0])
        Vi.append(np.vstack([np.hstack([ns, np.zeros_like(ns)]), np.hstack([np.zeros_like(ns), ns])]))
    Vloc = G.span_sum(n, *Vi)
    print("dim V_loc = sum V_i", Vloc.shape[0])
    for y, Ky in K.items():
        print(" y", s(y), "K_y", Ky.shape[0], "K_y cap V_i", [G.intersect(Ky, V, n).shape[0] for V in Vi],
              "| Z_y cap V_i", [G.intersect(F.Z[y], V, n).shape[0] for V in Vi])
    for x, P in F.P.items():
        print(" x", s(x), "P_x", P.shape[0], "P_x cap V_i", [G.intersect(P, V, n).shape[0] for V in Vi],
              "P_x cap V_loc", G.intersect(P, Vloc, n).shape[0])
    # extra block: support of C_25 (rows k) and of the kernel blocks per group
    last = F.C[-1]
    print("rows k with C_last[k] != 0:", [k for k in range(m) if last[k].any()])


def restricted():
    """Restriction of the kernel to one six-column group: the blocks of that group with
    B and C cut to the group (the lemma in section 2.4 of the report)."""
    K24 = FR.load("k24main_r", HERE / "claudecode-kern-24.py")
    res, log = K24.build(FR.L.load_w0_cores(K24.W0_FILE)[0], verbose=False)
    print([line for line in log if "Loesungsraum" in line])
    A, B, C = res[0], res[1], res[2]
    for g in range(4):
        ts = range(6 * g, 6 * g + 6)
        Ar = [A[t] for t in ts]
        Br = [[row[6 * g:6 * g + 6] for row in B[t]] for t in ts]
        Cr = [C[t][6 * g:6 * g + 6] for t in ts]
        others = [t for t in range(len(A)) if t not in ts and any(any(r) for r in C[t][6 * g:6 * g + 6])]
        Fr = FR.Frame(Ar, Br, Cr, 6, "group %d" % g)
        print("restricted kernel of group", g, ": block equations", FR.L.block_equations_ok(Ar, Br, Cr),
              "dim X", Fr.d, "q_y", [int(R.shape[0]) for R in Fr.R.values()],
              "| blocks of other groups with C rows in this group:", others)


def nonunique_C(F):
    m = F.m
    rows = []
    for a, b in zip(F.A, F.B):
        for z in range(2):
            for zp in range(2):
                r = np.zeros(3 * m, np.uint8)
                for k in range(m):
                    for i in range(3):
                        r[k * 3 + i] = b[z][k] & a[i][zp]
                rows.append(r)
    N = G.nullspace(np.array(rows))
    S = np.array([c.reshape(-1) for c in F.C], np.uint8)
    print("six-core: solutions N of B_u N A_u = 0 for all u:", N.shape[0],
          "; N in span(C_t):", [bool(G.contains(S, v)) for v in N])
    for v in N:
        print(v.reshape(m, 3).tolist())


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    t = time.time()
    for w in (["hk5", "six", "k24"] if which == "all" else [which]):
        case(w)
    print("runtime %.1fs" % (time.time() - t))
