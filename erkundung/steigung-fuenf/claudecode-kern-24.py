"""Block core m = 24, l = 25 over F_2 (Fable, fable-rang-zwei-kosten.md 3.1/3.2) and linear tests.

Usage: python3 claudecode-kern-24.py [core_index (default 0)] [--all]
  core_index selects one of the thirty dim W_0 = 11 cores in w0_m6_f2.txt (0-based, file order).
  --all additionally runs steps 1 and 2 for all thirty cores (summary lines only).
No randomness is used.
"""

import importlib.util
import json
import sys
import time
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("k24lib", HERE / "claudecode-kern-24_lib.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

ROOT = HERE.parents[1]
W0_FILE = ROOT / "erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt"
M6, COPIES = 6, 4
M = M6 * COPIES


def complete_gl3(rho, row):
    """Invertible g in GL_3(F_2) whose row `row` is rho; other rows unit vectors (lexicographic)."""
    for e1, e2 in product(range(3), repeat=2):
        if e1 == e2:
            continue
        g = [None] * 3
        others = [r for r in range(3) if r != row]
        g[row] = list(rho)
        g[others[0]] = [int(j == e1) for j in range(3)]
        g[others[1]] = [int(j == e2) for j in range(3)]
        if L.rank([L.vec_mat([r]) for r in g]) == 3:
            return g
    raise RuntimeError


def build(core, verbose=True):
    log = []
    say = log.append
    A6 = [b[0] for b in core]
    B6 = [b[1] for b in core]
    C6 = [b[2] for b in core]
    ok6 = L.block_equations_ok(A6, B6, C6)
    w0_6 = L.rank(L.trace_space(A6, B6, L.SL2))
    f_6 = L.rank(L.trace_space(A6, B6, L.E2))
    say(f"Sechserkern: Blockgleichungen {ok6}, dim W0 = {w0_6}, dim F = {f_6}")
    # Phi in K^{6x3} with tr(Phi Z) = 0 for Z in F; Z is 3x6 row-major (i,k) -> bit i*6+k
    phis = L.nullspace(L.trace_space(A6, B6, L.E2), 3 * M6)
    assert len(phis) == 1
    Zt = L.unvec(phis[0], 3, M6)  # Zt[i][k] = Phi[k][i]
    Phi = L.mat_T(Zt)  # 6 x 3
    k0 = next(k for k in range(M6) if any(Phi[k]))
    rho = Phi[k0]
    say(f"Phi (6x3, Zeilen k) = {Phi}; k0 = {k0}, rho = {rho}")
    g12 = complete_gl3(rho, 0)  # rho g^{-1} = e1^T  <=> row 0 of g is rho
    g34 = complete_gl3(rho, 1)  # rho g^{-1} = e2^T
    gs = [g12, g12, g34, g34]
    say(f"g1 = g2 = {g12}; g3 = g4 = {g34}")
    A, B, C = [], [], []
    for i, g in enumerate(gs):
        gi = L.mat_inv(g)
        for a, b, c in zip(A6, B6, C6):
            A.append(L.mat_mul(g, a))
            bb = L.zeros(2, M)
            for z in range(2):
                for k in range(M6):
                    bb[z][M6 * i + k] = b[z][k]
            B.append(bb)
            cc = L.zeros(M, 3)
            cg = L.mat_mul(c, gi)
            for k in range(M6):
                cc[M6 * i + k] = cg[k]
            C.append(cc)
    ok24 = L.block_equations_ok(A, B, C)
    w0_24 = L.rank(L.trace_space(A, B, L.SL2))
    f_24 = L.rank(L.trace_space(A, B, L.E2))
    say(f"Vier gedrehte Kopien, m = {M}, l = 24: Blockgleichungen {ok24}, dim W0 = {w0_24}, dim F = {f_24}")
    # new pair
    Anew = [[1, 0], [0, 1], [0, 0]]
    vs = [[1, 0], [0, 1], [1, 0], [0, 1]]
    Bnew = L.zeros(2, M)
    for i in range(COPIES):
        for z in range(2):
            Bnew[z][M6 * i + k0] = vs[i][z]
    # G_i = B^{(i)} Phi_i A with Phi_i = Phi g_i^{-1}
    Gs = []
    for i, g in enumerate(gs):
        Bi = [row[M6 * i:M6 * i + M6] for row in Bnew]
        Gs.append(L.mat_mul(L.mat_mul(Bi, L.mat_mul(Phi, L.mat_inv(g))), Anew))
    say(f"G_i = B^(i) Phi_i A: {Gs}; Rang der vier G_i: {L.rank([L.vec_mat(G) for G in Gs])}")
    T = L.trace_space([Anew], [Bnew], L.E2)
    Fb = L.Basis(L.trace_space(A, B, L.E2))
    inter = len(T) + Fb.dim() - L.rank(Fb.vectors() + T)
    say(f"dim T = {L.rank(T)}, dim (T cap F) = {inter}")
    A.append(Anew)
    B.append(Bnew)
    Cs, nullity = L.solve_C(A, B, M)
    if Cs is None:
        say("SCHEITERN: Blockgleichungen fuer l = 25 nicht loesbar")
        return None, log
    say(f"C_t fuer l = 25 geloest, Loesungsraum je t hat Dimension {nullity} (0 = eindeutig)")
    ok = L.block_equations_ok(A, B, Cs)
    W0 = L.Basis(L.trace_space(A, B, L.SL2))
    Mu = L.trace_space(A, B, [L.E2[0]])
    F = L.Basis(W0.vectors() + Mu)
    indep = F.dim() - W0.dim()
    # X = S^perp = {N in K^{3x m}: tr(C_t N) = 0}; tr(C N) = sum_{k,i} C[k][i] N[i][k]
    Svecs = [L.vec_mat(L.mat_T(c)) for c in Cs]  # C^T as 3 x m, same layout as N
    X = L.nullspace(Svecs, 3 * M)
    w0_in_X = all(L.dot(w, s) == 0 for w in W0.vectors() for s in Svecs)
    say(f"Kern m = {M}, l = 25: Blockgleichungen B_u C_t A_u = delta I_2: {ok}; dim W0 = {W0.dim()}; "
        f"M_u unabhaengig modulo W0: {indep} von 25; dim F = {F.dim()}; dim S = {L.rank(Svecs)}; "
        f"dim X = {len(X)} (3m - l = {3 * M - 25}); W0 in X: {w0_in_X}; W0 = X: {w0_in_X and W0.dim() == len(X)}")
    good = ok and indep == 25 and len(X) == 47
    return (A, B, Cs, gs, k0, Phi) if good else None, log


def linear_tests(A, B, C, m, verbose=True):
    """Column test (E_x, condition (i)) and row test (F_y = ker Lambda_y, condition (ii)) over F_2."""
    out = {}
    l = len(A)
    L0 = L.kernel_columns(A, B, m)
    R0 = L.kernel_rows(C, m)
    gram_ok = all(L.dot(R0[a], L0[b]) == int(a == b) for a in range(2 * l) for b in range(2 * l))
    kerR0 = L.nullspace(R0, 6 * m)
    kerL0 = L.nullspace(L0, 6 * m)
    out["gram"] = gram_ok
    out["dim_kerR0"] = len(kerR0)
    out["dim_kerL0T"] = len(kerL0)
    # columns: E_x = {B : B C_t x = 0}; rows b_j in (S_x)^perp, S_x = span{C_t x}
    E = {}
    for x in L.proj_points(3):
        Sx = [sum(((sum(C[t][k][i] & x[i] for i in range(3)) & 1) << k) for k in range(m)) for t in range(l)]
        perp = L.nullspace(Sx, m)
        E[tuple(x)] = (L.rank(Sx), perp)
    colsp = L.Basis()
    for x, (rk, perp) in E.items():
        for b in perp:
            for z in range(2):
                Bm = [[0] * m, [0] * m]
                Bm[z] = [b >> k & 1 for k in range(m)]
                colsp.add(L.col_vec(m, list(x), Bm))
    out["E_x"] = {"".join(map(str, x)): (rk, 2 * len(p)) for x, (rk, p) in E.items()}
    out["col_span"] = colsp.dim()
    # rows: F_y = {C : y^T B_u C A_u = 0}; Q_y = span{A_u e_j y^T B_u}; W_y = span{A_u w_y y^T B_u}
    Fy, rows_span = {}, L.Basis()
    for y in L.proj_points(2):
        w = [y[1], y[0]]  # y . w = 0 over F_2
        yB = [[sum(y[z] & B[u][z][k] for z in range(2)) & 1 for k in range(m)] for u in range(l)]
        Q = []
        for u in range(l):
            for j in range(2):
                col = [A[u][i][j] for i in range(3)]
                Q.append(L.vec_mat([[col[i] & yB[u][k] for k in range(m)] for i in range(3)]))
        Wy = [L.vec_mat([[(sum(A[u][i][j] & w[j] for j in range(2)) & 1) & yB[u][k] for k in range(m)]
                         for i in range(3)]) for u in range(l)]
        # C (m x 3) pairs with N (3 x m) by sum C[k][i] N[i][k]; unknown C stored as C^T row-major
        ns = L.nullspace(Q, 3 * m)
        Fy[tuple(y)] = ns
        for v in ns:
            Cm = L.mat_T(L.unvec(v, 3, m))
            rows_span.add(L.row_vec(m, y, Cm))
        out.setdefault("rows", {})["".join(map(str, y))] = {
            "rank_Lambda_y": L.rank(Q), "dim_F_y": len(ns), "dim_W_y": L.rank(Wy)}
    out["row_span"] = rows_span.dim()
    # admissibility: a pure column subspace x (x) E_x is admissible unless annihilated by all rows
    rowB = rows_span.vectors()
    adm = L.Basis()
    for x, (rk, perp) in E.items():
        vecs = []
        for b in perp:
            for z in range(2):
                Bm = [[0] * m, [0] * m]
                Bm[z] = [b >> k & 1 for k in range(m)]
                vecs.append(L.col_vec(m, list(x), Bm))
        if any(L.dot(v, r) for v in vecs for r in rowB):
            for v in vecs:
                adm.add(v)
    out["col_adm"] = adm.dim()
    colB = colsp.vectors()
    radm = L.Basis()
    for y, ns in Fy.items():
        vecs = [L.row_vec(m, list(y), L.mat_T(L.unvec(v, 3, m))) for v in ns]
        if any(L.dot(v, c) for v in vecs for c in colB):
            for v in vecs:
                radm.add(v)
    out["row_adm"] = radm.dim()
    out["req"] = 6 * m - 2 * l
    return out, E, Fy


def main():
    t0 = time.monotonic()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ci = int(args[0]) if args else 0
    cores = L.load_w0_cores(W0_FILE)
    print(f"Datei {W0_FILE.relative_to(ROOT)}: {len(cores)} Kerne mit dim W0 = 11; gewaehlt: Index {ci}")
    res, log = build(cores[ci])
    print("\n".join(log))
    if res is None:
        print("Schritt 1 gescheitert.")
        return
    A, B, C, gs, k0, Phi = res
    out, E, Fy = linear_tests(A, B, C, M)
    print("Schritt 2:", json.dumps(out, sort_keys=True))
    # union of the three conic slices W_y over F_2 versus W_0 (over F_2 the three w y^T span sl_2)
    gens = []
    for y in L.proj_points(2):
        w = [y[1], y[0]]
        for u in range(len(A)):
            aw = [sum(A[u][i][j] & w[j] for j in range(2)) & 1 for i in range(3)]
            yb = [sum(y[z] & B[u][z][k] for z in range(2)) & 1 for k in range(M)]
            gens.append(L.vec_mat([[aw[i] & yb[k] for k in range(M)] for i in range(3)]))
    print(f"dim(W_01 + W_10 + W_11) = {L.rank(gens)}, Summe der dim W_y = "
          f"{sum(v['dim_W_y'] for v in out['rows'].values())}, dim W0 = dim X = 47")
    # the six-kernel itself
    spec4 = importlib.util.spec_from_file_location("k24f4", HERE / "claudecode-kern-24_f4.py")
    F4 = importlib.util.module_from_spec(spec4)
    spec4.loader.exec_module(F4)
    A6 = [b[0] for b in cores[ci]]
    B6 = [b[1] for b in cores[ci]]
    C6 = [b[2] for b in cores[ci]]
    o6, _, _ = linear_tests(A6, B6, C6, M6)
    o64, _, _ = F4.linear_tests4(A6, B6, C6, M6)
    print(f"Sechserkern selbst (m = l = 6, dim X = 12, Soll n = 24): F_2: Spaltenspann {o6['col_span']}, "
          f"Zeilenspann {o6['row_span']}, dim W_y {[v['dim_W_y'] for v in o6['rows'].values()]}, "
          f"dim F_y {[v['dim_F_y'] for v in o6['rows'].values()]}; F_4: Spaltenspann {o64['col_span']}, "
          f"Zeilenspann {o64['row_span']}, dim W_y {[v['dim_W_y'] for v in o64['rows'].values()]}")
    print("Kerndaten (25 Bloecke): A als Spaltenmasken (Bit i = Zeile i), B als Zeilenmasken hex "
          "(Bit k = Spalte k), C als Spaltenmasken hex (Bit k = Zeile k von C, drei Spalten)")
    for t in range(len(A)):
        am = [sum(A[t][i][j] << i for i in range(3)) for j in range(2)]
        bm = [hex(sum(B[t][z][k] << k for k in range(M))) for z in range(2)]
        cm = [hex(sum(C[t][k][i] << k for k in range(M))) for i in range(3)]
        print(f"  t={t + 1:2d} A={am} B={bm} C={cm}")
    if "--all" in sys.argv:
        print("\nAlle Kerne (Schritte 1 und 2, Kurzform):")
        for j, core in enumerate(cores):
            r, lg = build(core)
            if r is None:
                print(j, "Schritt 1 gescheitert:", lg[-1])
                continue
            o, _, _ = linear_tests(r[0], r[1], r[2], M)
            c6 = [[b[t] for b in core] for t in range(3)]
            o6, _, _ = linear_tests(c6[0], c6[1], c6[2], M6)
            print(j, "Sechserkern F_2: Zeilenspann", o6["row_span"], "Spaltenspann", o6["col_span"])
            print(j, "k0", r[4], "col_span", o["col_span"], "row_span", o["row_span"], "col_adm", o["col_adm"],
                  "row_adm", o["row_adm"], "rows", {y: (v["rank_Lambda_y"], v["dim_F_y"], v["dim_W_y"])
                                                     for y, v in o["rows"].items()},
                  "E_x", o["E_x"])
    print(f"Laufzeit: {time.monotonic() - t0:.1f} s")


if __name__ == "__main__":
    main()
