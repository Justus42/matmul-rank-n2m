"""Step 3: frame filters for the core m = 24, l = 25 over F_2 and F_4, with Hopcroft-Kerr controls.

Usage: python3 claudecode-kern-24-schritt3.py
Builds the core with claudecode-kern-24.py, core index 0.
Fixed seed 20261208 for the F_4 samples.

Filters (n = 6m - 2l rank-one pairs needed, Delta_A = 0):
  (B)  iterated biorthogonality filter (versuche/V-C1, claudecode-zusammenlegen-ergaenzung.md 6):
       a pure row survives if the surviving pure columns it annihilates have rank >= n - 1 and it
       does not annihilate all of them; dually for columns; iterate to the fixed point.
       The operator is monotone, so every self-consistent set lies in the greatest fixed point.
  (KR) Fable 1.5 per y-point: X = X_y (+) G_y, dim G_y = f_y, W_y in X_y; hence
       f_y <= dim X - dim W_y = dim F_y and sum_y f_y = n.
"""

import importlib.util
import json
import random
import sys
import time
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


L = load("k24lib", HERE / "claudecode-kern-24_lib.py")
F4 = load("k24f4", HERE / "claudecode-kern-24_f4.py")
SEED = 20261208


# ------------------------------------------------------------------ fields

class Field2:
    name = "F_2"

    def __init__(self, n):
        self.n = n

    def basis(self):
        return L.Basis()

    def dot(self, u, v):
        return (u & v).bit_count() & 1

    def elements(self, basis):
        return [v for v in L.span_elements(basis) if v]

    def random_element(self, basis, rng):
        while True:
            v = 0
            for b in basis:
                if rng.random() < 0.5:
                    v ^= b
            if v:
                return v


class Field4:
    name = "F_4"

    def __init__(self, n):
        self.n = n

    def basis(self):
        return F4.Basis4(self.n)

    def dot(self, u, v):
        return F4.dot4(u, v, self.n)

    def elements(self, basis):
        """Projective representatives: coefficient vectors whose first nonzero entry is 1."""
        out = []
        for lead in range(len(basis)):
            part = [basis[lead]]
            for b in basis[lead + 1:]:
                part = [v ^ F4.scale(b, c, self.n) for v in part for c in range(4)]
            out += part
        return out

    def random_element(self, basis, rng):
        while True:
            v = 0
            for b in basis:
                v ^= F4.scale(b, rng.randrange(4), self.n)
            if v:
                return v


# ------------------------------------------------------------------ pure column / row subspaces

def subspaces_f2(A, B, C, m):
    """P_x (pure column subspaces, bases of 6m-vectors) and R_y (pure row subspaces) over F_2."""
    l = len(A)
    P, R, Wdim = {}, {}, {}
    for x in L.proj_points(3):
        Sx = [sum(((sum(C[t][k][i] & x[i] for i in range(3)) & 1) << k) for k in range(m)) for t in range(l)]
        vecs = []
        for b in L.nullspace(Sx, m):
            for z in range(2):
                Bm = [[0] * m, [0] * m]
                Bm[z] = [b >> k & 1 for k in range(m)]
                vecs.append(L.col_vec(m, x, Bm))
        P[tuple(x)] = vecs
    for y in L.proj_points(2):
        w = [y[1], y[0]]
        yB = [[sum(y[z] & B[u][z][k] for z in range(2)) & 1 for k in range(m)] for u in range(l)]
        Q, Wy = [], []
        for u in range(l):
            for j in range(2):
                col = [A[u][i][j] for i in range(3)]
                Q.append(L.vec_mat([[col[i] & yB[u][k] for k in range(m)] for i in range(3)]))
            aw = [sum(A[u][i][j] & w[j] for j in range(2)) & 1 for i in range(3)]
            Wy.append(L.vec_mat([[aw[i] & yB[u][k] for k in range(m)] for i in range(3)]))
        R[tuple(y)] = [L.row_vec(m, y, L.mat_T(L.unvec(v, 3, m))) for v in L.nullspace(Q, 3 * m)]
        Wdim[tuple(y)] = L.rank(Wy)
    return P, R, Wdim


def subspaces_f4(A, B, C, m):
    out, P, R = F4.linear_tests4(A, B, C, m)
    Wdim = {y: v["dim_W_y"] for y, v in out["rows"].items()}
    return P, R, Wdim, out


# ------------------------------------------------------------------ filter (B)

def iterate_filter(field, cols, rows, n, log, label, max_rounds=50):
    """cols, rows: lists of (label, vector). Returns surviving index sets."""
    t0 = time.monotonic()
    nc, nr = len(cols), len(rows)
    # nz[r] = bitmask over columns with nonzero pairing
    nz = []
    for _, d in rows:
        mask = 0
        for j, (_, c) in enumerate(cols):
            if field.dot(d, c):
                mask |= 1 << j
        nz.append(mask)
    nzc = [0] * nc
    for i, mask in enumerate(nz):
        mm = mask
        while mm:
            low = mm & -mm
            j = low.bit_length() - 1
            nzc[j] |= 1 << i
            mm ^= low
    log(f"  [{label}] Paarungsmatrix {nr} Zeilen x {nc} Spalten in {time.monotonic() - t0:.1f} s")
    surv_c = (1 << nc) - 1
    surv_r = (1 << nr) - 1

    def ok(mask_ann, mask_nonann, vecs):
        if mask_nonann == 0:
            return False
        b = field.basis()
        mm = mask_ann
        while mm:
            low = mm & -mm
            b.add(vecs[low.bit_length() - 1][1])
            if b.dim() >= n - 1:
                return True
            mm ^= low
        return False

    for rnd in range(1, max_rounds + 1):
        new_r = 0
        for i in range(nr):
            if surv_r >> i & 1 and ok(surv_c & ~nz[i], surv_c & nz[i], cols):
                new_r |= 1 << i
        new_c = 0
        for j in range(nc):
            if surv_c >> j & 1 and ok(surv_r & ~nzc[j], surv_r & nzc[j], rows):
                new_c |= 1 << j
        bc, br = field.basis(), field.basis()
        for j in range(nc):
            if new_c >> j & 1:
                bc.add(cols[j][1])
        for i in range(nr):
            if new_r >> i & 1:
                br.add(rows[i][1])
        log(f"  [{label}] Filterrunde {rnd}: Zeilen {bin(surv_r).count('1')} -> {bin(new_r).count('1')}, "
            f"Spalten {bin(surv_c).count('1')} -> {bin(new_c).count('1')}; Spann Spalten {bc.dim()}, "
            f"Spann Zeilen {br.dim()} (Soll {n}), Zeit {time.monotonic() - t0:.1f} s")
        if new_r == surv_r and new_c == surv_c:
            break
        surv_r, surv_c = new_r, new_c
    return surv_c, surv_r, bc.dim(), br.dim()


# ------------------------------------------------------------------ (KR)

def kr_count(Wdim, dimX, n, log, label):
    caps = {y: dimX - w for y, w in Wdim.items()}
    tot = sum(caps.values())
    log(f"  [{label}] (KR)-Zaehlung: f_y <= dim X - dim W_y = {caps}; Summe {tot}, Soll sum f_y = {n}: "
        f"{'erfuellbar' if tot >= n else 'WIDERSPRUCH'}")
    return tot >= n


def kappa(m, y, v, field4=False):
    """y-contraction of a 6m-vector to a 3 x m matrix (row-major bits, F_2 only)."""
    out = 0
    for i, k in product(range(3), range(m)):
        s = 0
        for b in range(2):
            if y[b]:
                s ^= v >> L.idx(m, i, b, k) & 1
        if s:
            out |= 1 << (i * m + k)
    return out


def kr_check_frame_f2(m, A, B, C, frame, log, label):
    """(KR) at a known frame over F_2: frame = list of (x, y, Bs, Cs)."""
    l = len(A)
    Svecs = [L.vec_mat(L.mat_T(c)) for c in C]
    X = L.Basis(L.nullspace(Svecs, 3 * m))
    allok = True
    for y in L.proj_points(2):
        w = [y[1], y[0]]
        G, Xy = [], []
        for x, ys, Bs, Cs in frame:
            v = L.col_vec(m, x, Bs)
            (G if list(ys) == y else Xy).append(kappa(m, y, v))
        yB = [[sum(y[z] & B[u][z][k] for z in range(2)) & 1 for k in range(m)] for u in range(l)]
        Wy = []
        for u in range(l):
            aw = [sum(A[u][i][j] & w[j] for j in range(2)) & 1 for i in range(3)]
            Wy.append(L.vec_mat([[aw[i] & yB[u][k] for k in range(m)] for i in range(3)]))
        fy = len(G)
        dG, dXy = L.rank(G), L.rank(Xy)
        dsum = L.rank(G + Xy)
        inX = all(X.contains(v) for v in G + Xy)
        wy_in = L.Basis(Xy)
        wsub = all(wy_in.contains(v) for v in Wy)
        good = dG == fy and dsum == dG + dXy == X.dim() and wsub and inX
        allok &= good
        log(f"  [{label}] (KR) am bekannten Rahmen, y = {y}: f_y = {fy}, dim G_y = {dG}, dim X_y = {dXy}, "
            f"dim(X_y + G_y) = {dsum} (dim X = {X.dim()}), W_y in X_y: {wsub} (dim W_y = {L.rank(Wy)}) -> {good}")
    return allok


# ------------------------------------------------------------------ Hopcroft-Kerr controls

def load_hk(m):
    if m == 4:
        pk = load("pk", ROOT / "erkundung/abflachung-bloecke/allgemein/positivkontrollen.py")
        return pk.build_hk4_Z()
    path = sorted((ROOT / "verfahren").glob(f"3x2x{m}-*-hk71.json"))[0]
    data = json.loads(path.read_text())
    return [tuple([[int(x) for x in r] for r in t[k]] for k in ("u", "v", "w")) for t in data["products"]]


def split_hk_f2(m, terms):
    """Reduce mod 2; return core (A, B, C), frame [(x, y, B, C)], Delta_A."""
    A, B, C, frame = [], [], [], []
    tot = 0
    for u, v, w in terms:
        u = [[a % 2 for a in r] for r in u]
        v = [[a % 2 for a in r] for r in v]
        w = [[a % 2 for a in r] for r in w]
        rk = L.rank([L.vec_mat([r]) for r in u])
        tot += rk
        if rk == 2:
            A.append(u)
            B.append(v)
            C.append(L.mat_T(w))
        elif rk == 1:
            i0 = next(i for i in range(3) if any(u[i]))
            y = list(u[i0])
            x = [int(any(u[i])) for i in range(3)]
            frame.append((x, y, v, L.mat_T(w)))
    full = [(u, v, w) for u, v, w in ((a, b, L.mat_T(c)) for a, b, c in zip(A, B, C))]
    full += [([[x[i] & y[a] for a in range(2)] for i in range(3)], Bs, L.mat_T(Cs)) for x, y, Bs, Cs in frame]
    return A, B, C, frame, tot - 6 * m, L.brent_ok(m, full)


def control_f2(m, log):
    terms = load_hk(m)
    A, B, C, frame, delta, brent = split_hk_f2(m, terms)
    l, n = len(A), 6 * m - 2 * len(A)
    log(f"HK m = {m} ueber F_2: {len(terms)} Terme, l = {l}, Delta_A = {delta}, Brent mod 2: {brent[0]}, "
        f"Blockgleichungen: {L.block_equations_ok(A, B, C)}, n = {n}")
    P, R, Wdim = subspaces_f2(A, B, C, m)
    f = Field2(6 * m)
    kr_count(Wdim, 3 * m - l, n, log, f"HK{m} F_2")
    kr_check_frame_f2(m, A, B, C, frame, log, f"HK{m} F_2")
    cols = [(x, c) for x, bas in P.items() for c in f.elements(bas)]
    rows = [(y, d) for y, bas in R.items() for d in f.elements(bas)]
    log(f"  [HK{m} F_2] alle reinen Spalten: {len(cols)}, alle reinen Zeilen: {len(rows)} (vollstaendige Aufzaehlung)")
    sc, sr, dc, dr = iterate_filter(f, cols, rows, n, log, f"HK{m} F_2")
    colidx = {c: j for j, (_, c) in enumerate(cols)}
    rowidx = {d: i for i, (_, d) in enumerate(rows)}
    known_c = [L.col_vec(m, x, Bs) for x, y, Bs, Cs in frame]
    known_r = [L.row_vec(m, y, Cs) for x, y, Bs, Cs in frame]
    surv = all(sc >> colidx[c] & 1 for c in known_c) and all(sr >> rowidx[d] & 1 for d in known_r)
    bi = all(f.dot(known_r[a], known_c[b]) == int(a == b) for a in range(n) for b in range(n))
    log(f"  [HK{m} F_2] bekannte {n} Paare biorthogonal: {bi}; alle ueberleben den Filter: {surv}")
    return A, B, C, frame


def sample_set(field, P, R, rng, cfac, rfac):
    cols, rows = [], []
    for x, bas in P.items():
        k = len(bas)
        if k == 0:
            continue
        for _ in range(cfac * k):
            cols.append((x, field.random_element(bas, rng)))
    for y, bas in R.items():
        k = len(bas)
        if k == 0:
            continue
        for _ in range(rfac * k):
            rows.append((y, field.random_element(bas, rng)))
    return cols, rows


def f4_run(label, A, B, C, m, log, rng, cfac=6, rfac=8):
    l, n = len(A), 6 * m - 2 * len(A)
    P, R, Wdim, out = subspaces_f4(A, B, C, m)
    log(f"  [{label}] lineare Tests ueber F_4: Spaltenspann {out['col_span']}, Zeilenspann {out['row_span']}, "
        f"Soll {n}; dim F_y: " + ", ".join(f"y={y}: {v['dim_F_y']} (dim W_y {v['dim_W_y']}, rk Lambda_y "
                                           f"{v['rank_Lambda_y']})" for y, v in out["rows"].items()))
    log(f"  [{label}] dim P_x = dim E_x (21 Punkte): {sorted(c[1] for c in out['E_x'].values())}")
    kr_count(Wdim, 3 * m - l, n, log, label)
    f = Field4(6 * m)
    cols, rows = sample_set(f, P, R, rng, cfac, rfac)
    log(f"  [{label}] Stichprobe: {len(cols)} reine Spalten ({cfac} x dim P_x je x), {len(rows)} reine Zeilen "
        f"({rfac} x dim R_y je y)")
    return iterate_filter(f, cols, rows, n, log, label)


def control_f4_exact(m, A, B, C, frame, log):
    """HK control over F_4 with all projective pure rows and columns (no sampling)."""
    l, n = len(A), 6 * m - 2 * len(A)
    P, R, Wdim, out = subspaces_f4(A, B, C, m)
    f = Field4(6 * m)
    cols = [(x, c) for x, bas in P.items() for c in f.elements(bas)]
    rows = [(y, d) for y, bas in R.items() for d in f.elements(bas)]
    label = f"HK{m} F_4 exakt"
    log(f"  [{label}] alle reinen Spalten bis auf Skalare: {len(cols)}, alle reinen Zeilen: {len(rows)}")
    sc, sr, dc, dr = iterate_filter(f, cols, rows, n, log, label)
    known_c = [F4.col_vec4(m, x, Bs) for x, y, Bs, Cs in frame]
    known_r = [F4.row_vec4(m, y, Cs) for x, y, Bs, Cs in frame]
    colidx = {c: j for j, (_, c) in enumerate(cols)}
    rowidx = {d: i for i, (_, d) in enumerate(rows)}
    surv = all(sc >> colidx[c] & 1 for c in known_c) and all(sr >> rowidx[d] & 1 for d in known_r)
    log(f"  [{label}] bekannte {n} Paare (aus F_2) ueberleben: {surv}")
    return dc, dr


def main():
    t0 = time.monotonic()
    log = print
    rng = random.Random(SEED)
    print("=== Positivkontrollen ueber F_2 (vollstaendige Aufzaehlung) ===")
    hk = {}
    for m in (4, 5):
        hk[m] = control_f2(m, log)
    print(f"Zwischenzeit {time.monotonic() - t0:.1f} s")

    print("\n=== Kern m = 24, l = 25 ueber F_2 ===")
    K24 = load("k24main", HERE / "claudecode-kern-24.py")
    res, _ = K24.build(L.load_w0_cores(K24.W0_FILE)[0])
    A, B, C, m = res[0], res[1], res[2], K24.M
    l, n = len(A), 6 * m - 2 * len(A)
    P, R, Wdim = subspaces_f2(A, B, C, m)
    kr_count(Wdim, 3 * m - l, n, log, "Kern24 F_2")
    rb = L.Basis([v for bas in R.values() for v in bas])
    log(f"  [Kern24 F_2] Spann aller reinen Zeilen: {rb.dim()}; jede reine Spalte wird hoechstens von einem "
        f"Zeilenraum dieser Dimension annulliert, also Rang <= {rb.dim()} < n - 1 = {n - 1}: "
        f"Filter (B) verwirft in Runde 1 alle {sum(2 ** len(b) - 1 for b in P.values())} reinen Spalten.")
    # independent recount of the pure rows: solve row . L0 = 0 directly for each y
    L0 = L.kernel_columns(A, B, m)
    tot = L.Basis()
    for y in L.proj_points(2):
        eqs = []
        for c in L0:
            r = 0
            for k, i in product(range(m), range(3)):
                Cm = [[0] * 3 for _ in range(m)]
                Cm[k][i] = 1
                if L.dot(L.row_vec(m, y, Cm), c):
                    r |= 1 << (k * 3 + i)
            eqs.append(r)
        ns = L.nullspace(eqs, 3 * m)
        for v in ns:
            Cm = [[v >> (k * 3 + i) & 1 for i in range(3)] for k in range(m)]
            tot.add(L.row_vec(m, y, Cm))
        log(f"  [Kern24 F_2] Gegenrechnung direkt aus L0: y = {y}: {len(ns)} unabhaengige reine Zeilen")
    log(f"  [Kern24 F_2] Gegenrechnung: Spann {tot.dim()} (Soll {n})")
    print(f"Zwischenzeit {time.monotonic() - t0:.1f} s")

    print("\n=== Kern m = 24, l = 25 ueber F_4 (Stichproben-Zertifikat fuer Filter (B)) ===")
    sc, sr, dc, dr = f4_run("Kern24 F_4", A, B, C, m, log, rng)
    print(f"  Ergebnis: selbstkonsistente Menge mit Spann Spalten {dc}, Zeilen {dr} (Soll {n})")
    print(f"Zwischenzeit {time.monotonic() - t0:.1f} s")

    print("\n=== Positivkontrolle HK m = 5 ueber F_4, vollstaendige Aufzaehlung ===")
    Ah, Bh, Ch, frh = hk[5]
    dc, dr = control_f4_exact(5, Ah, Bh, Ch, frh, log)
    print(f"  Ergebnis: Fixpunkt mit Spann Spalten {dc}, Zeilen {dr} (Soll {6 * 5 - 2 * len(Ah)})")
    print(f"Zwischenzeit {time.monotonic() - t0:.1f} s")

    print("\n=== HK m = 5 ueber F_4 mit dem Stichprobenverfahren (nur Vergleich, einseitig) ===")
    for rfac in (8, 24):
        sc, sr, dc, dr = f4_run(f"HK5 F_4 Stichprobe {rfac}", Ah, Bh, Ch, 5, log, rng, 6, rfac)
        print(f"  Ergebnis ({rfac} x dim R_y): selbstkonsistente Menge mit Spann Spalten {dc}, Zeilen {dr} "
              f"(Soll {6 * 5 - 2 * len(Ah)})")
    print(f"Laufzeit: {time.monotonic() - t0:.1f} s")


if __name__ == "__main__":
    main()
