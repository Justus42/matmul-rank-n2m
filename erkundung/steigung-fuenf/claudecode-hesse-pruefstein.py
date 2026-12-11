"""Hesse test bench for quadratic packages (exact arithmetic over F_p).

Local block model of FC section 5 (fable-schnittterm-chi.md):
  * twelve lines L_w (Hesse configuration, or random lines for the control run),
  * block points P = pairwise intersections, one fixed representative vector p per point,
  * unknowns zeta_{w,P} in W = F^k for every incidence P on L_w,
  * nu_{w,P} defined by  p x a_w = nu_{w,P} * n_w   (n_w = normal vector of L_w),
  * equations
      (E1) for every block point P and j = 1, 2:  sum_{w through P} rho^j_w nu_{w,P} zeta_{w,P} = 0
      (E2) for every line w:                      sum_{P on L_w} nu_{w,P} zeta_{w,P} = 0
    (E2) says z_w = sum_P p (x) zeta_{w,P} = a_w (x) q_w,  (E1) says sum_w rho_w lambda0_w = 0
    blockwise, lambda0_w = sum_P nu_{w,P} p (x) zeta_{w,P}.
The system is (scalar system) (x) W, so a solution is Z = S^T C with S a basis of the scalar
solution space and C a k-column coefficient matrix; C = identity gives the universal solution.

For every solution the program reports
  active points per line, d_P, b_I = sum d_P, dim of the block sum inside A (x) W (directness),
  dim W_I, number of independent classes [x_w (x) q_w] modulo V_I (x_w in L_w, x_w != a_w),
  r_I (relations of the lifts lambda0, in A (x) W and blockwise),
  sigma_a, sigma_c, sigma_b for a random chart g (local model: V := V_I), eps = 2b - 4s + 3r,
  and the (V5) check 2 b_I >= 4 s - 3 r_I with s = 12, r_I = 2.
Run:  python3 claudecode-hesse-pruefstein.py
"""
import random
import sys
import time

# ------------------------------------------------------------ linear algebra mod p
def rref(rows, p):
    """Row reduced echelon form; returns (reduced rows, pivot columns)."""
    M = [list(r) for r in rows]
    piv = []
    r = 0
    ncols = len(M[0]) if M else 0
    for c in range(ncols):
        pr = None
        for i in range(r, len(M)):
            if M[i][c] % p:
                pr = i
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(rows, p):
    if not rows:
        return 0
    return len(rref(rows, p)[0])


def nullspace(rows, ncols, p):
    """Basis of {x : rows . x = 0}."""
    if not rows:
        return [[int(i == j) for j in range(ncols)] for i in range(ncols)]
    R, piv = rref(rows, p)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i][f]) % p
        basis.append(v)
    return basis


def cross(u, v, p):
    return [(u[1] * v[2] - u[2] * v[1]) % p,
            (u[2] * v[0] - u[0] * v[2]) % p,
            (u[0] * v[1] - u[1] * v[0]) % p]


def dot(u, v, p):
    return sum(x * y for x, y in zip(u, v)) % p


def normalize(v, p):
    for x in v:
        if x % p:
            inv = pow(x, p - 2, p)
            return tuple((y * inv) % p for y in v)
    raise ValueError("zero vector")


def proj_points(p):
    pts = []
    for a in range(p):
        for b in range(p):
            pts.append((1, a, b))
    for b in range(p):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    return pts


def cube_root_of_unity(p):
    for w in range(2, p):
        if pow(w, 3, p) == 1:
            return w
    raise ValueError("no primitive cube root of unity")

# ------------------------------------------------------------ configurations
def hesse_config(p):
    """Twelve lines of the four Hesse triangles, with (alpha_k, beta_k)."""
    om = cube_root_of_unity(p)
    pts = proj_points(p)
    lines_all = pts  # normal vectors, projective
    F1 = lambda x: (x[0] ** 3 + x[1] ** 3 + x[2] ** 3) % p
    F2 = lambda x: (x[0] * x[1] * x[2]) % p
    triangles = [(0, 1)] + [(1, (-3 * pow(om, j, p)) % p) for j in range(3)]
    lines, tri = [], []
    for k, (al, be) in enumerate(triangles):
        T = lambda x: (al * F1(x) + be * F2(x)) % p
        found = [n for n in lines_all
                 if all(T(x) == 0 for x in pts if dot(n, x, p) == 0)]
        assert len(found) == 3, (k, found)
        # product of the three linear forms equals T up to a scalar: check on all points
        prod = lambda x: (dot(found[0], x, p) * dot(found[1], x, p) * dot(found[2], x, p)) % p
        sc = None
        for x in pts:
            if prod(x):
                sc = T(x) * pow(prod(x), p - 2, p) % p
                break
        assert all((T(x) - sc * prod(x)) % p == 0 for x in pts)
        for n in found:
            lines.append(tuple(n))
            tri.append(k)
    return lines, tri, triangles


def block_points(lines, p):
    """Pairwise intersections -> dict point -> sorted list of line indices."""
    P = {}
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            x = normalize(cross(lines[i], lines[j], p), p)
            P.setdefault(x, set()).update((i, j))
    return {x: sorted(v) for x, v in P.items()}

# ------------------------------------------------------------ one model instance
class Instance:
    def __init__(self, p, lines, rho1, rho2, rng, label):
        self.p, self.lines, self.label = p, lines, label
        self.rho = [rho1, rho2]
        self.s = len(lines)
        self.points = block_points(lines, p)
        self.plist = sorted(self.points)
        allpts = proj_points(p)
        # a_w: random point of L_w that is not a block point, random scaling
        self.a = []
        for w, n in enumerate(lines):
            cand = [x for x in allpts if dot(n, x, p) == 0 and x not in self.points]
            if not cand:
                raise ValueError("no free point on line %d" % w)
            x = rng.choice(cand)
            c = rng.randrange(1, p)
            self.a.append([(c * y) % p for y in x])
        # incidences (w, P) and nu
        self.inc = []
        self.nu = {}
        for P in self.plist:
            for w in self.points[P]:
                self.inc.append((w, P))
        for (w, P) in self.inc:
            cr = cross(list(P), self.a[w], p)
            n = self.lines[w]
            i = next(t for t in range(3) if n[t])
            nu = cr[i] * pow(n[i], p - 2, p) % p
            assert [(nu * y) % p for y in n] == cr
            assert nu != 0
            self.nu[(w, P)] = nu
        self.idx = {wp: t for t, wp in enumerate(self.inc)}
        self.build_scalar_system()

    def build_scalar_system(self):
        p, N = self.p, len(self.inc)
        rows = []
        for P in self.plist:
            for rho in self.rho:
                r = [0] * N
                for w in self.points[P]:
                    r[self.idx[(w, P)]] = rho[w] * self.nu[(w, P)] % p
                rows.append(r)
        for w in range(self.s):
            r = [0] * N
            for P in self.plist:
                if (w, P) in self.idx:
                    r[self.idx[(w, P)]] = self.nu[(w, P)]
            rows.append(r)
        self.eqs = rows
        self.eq_rank = rank(rows, p)
        self.S = nullspace(rows, N, p)          # scalar solution space basis
        self.s0 = len(self.S)

    # -------------------------------------------------------- analysis of one solution
    def analyse(self, C, g):
        """C: s0 x k coefficient matrix (rows = basis solutions). g: chart (linear form)."""
        p = self.p
        k = len(C[0])
        S = self.S
        zeta = {}
        for wp, t in self.idx.items():
            zeta[wp] = [sum(S[j][t] * C[j][c] for j in range(self.s0)) % p for c in range(k)]
        res = {'k': k}
        # active points per line
        act = []
        for w in range(self.s):
            act.append(sum(1 for P in self.plist if (w, P) in zeta and any(zeta[(w, P)])))
        res['min_active'] = min(act)
        res['active'] = act
        # d_P, b_I
        dP = {P: rank([zeta[(w, P)] for w in self.points[P]], p) for P in self.plist}
        res['b_sum'] = sum(dP.values())
        res['dP_flex'] = sorted(dP[P] for P in self.plist if len(self.points[P]) >= 3)
        res['dP_double'] = sorted(dP[P] for P in self.plist if len(self.points[P]) == 2)
        # V_I inside A (x) W (vectors of length 3k, index 3*? -> a*k + c)
        def tens(x, y):
            return [(xi * yj) % p for xi in x for yj in y]
        VI = []
        for (w, P), zt in zeta.items():
            if any(zt):
                VI.append(tens(P, zt))
        VI_basis = rref(VI, p)[0] if VI else []
        res['b_span'] = len(VI_basis)
        res['direct'] = res['b_span'] == res['b_sum']
        allz = [zt for zt in zeta.values() if any(zt)]
        WI_basis = rref(allz, p)[0] if allz else []
        res['w'] = len(WI_basis)
        # z_w = a_w (x) q_w
        q = []
        for w in range(self.s):
            z = [0] * (3 * k)
            for P in self.plist:
                if (w, P) in zeta:
                    tz = tens(P, zeta[(w, P)])
                    z = [(x + y) % p for x, y in zip(z, tz)]
            a = self.a[w]
            i = next(t for t in range(3) if a[t])
            qw = [z[i * k + c] * pow(a[i], p - 2, p) % p for c in range(k)]
            assert tens(a, qw) == z, "z_w is not a_w (x) q_w"
            q.append(qw)
        res['q_zero'] = sum(1 for qw in q if not any(qw))
        # theta classes [x_w (x) q_w] mod V_I, x_w = a block point on L_w
        th = []
        for w in range(self.s):
            x = next(P for P in self.plist if (w, P) in self.idx)
            th.append(tens(x, q[w]))
        res['theta_rank'] = rank(VI_basis + th, p) - len(VI_basis)
        # lifts lambda0_w and relations
        lam = []
        for w in range(self.s):
            v = [0] * (3 * k)
            for P in self.plist:
                if (w, P) in zeta:
                    tz = tens(P, [(self.nu[(w, P)] * y) % p for y in zeta[(w, P)]])
                    v = [(x + y) % p for x, y in zip(v, tz)]
            lam.append(v)
        Lmat = [[lam[w][r] for w in range(self.s)] for r in range(3 * k)]
        R_span = nullspace(Lmat, self.s, p)
        res['r_span'] = len(R_span)
        Bmat = []
        for P in self.plist:
            for c in range(k):
                row = [0] * self.s
                for w in self.points[P]:
                    row[w] = self.nu[(w, P)] * zeta[(w, P)][c] % p
                Bmat.append(row)
        R_block = nullspace(Bmat, self.s, p)
        res['r_block'] = len(R_block)
        for rho in self.rho:
            assert all(dot(row, rho, p) == 0 for row in Bmat)
        # sigma's in the local model V := V_I with chart g
        # pi_g : A (x) W -> W, (x (x) y) -> g(x) y
        def pig(v):
            return [sum(g[a] * v[a * k + c] for a in range(3)) % p for c in range(k)]
        if g is None:
            # no admissible chart over F_p: closed formulas of the local model V := V_I
            # (for any g with g(P) != 0 at all block points: pi_g V_I = W_I,
            #  V_inf cap V_I = ker pi_g|V_I lies in H_inf (x) W_I)
            s = self.s
            dVinf = res['b_span'] - res['w']
            res['dim_VinfI'] = dVinf
            res['sigma_a'] = dVinf - (s - res['r_span'])
            res['sigma_c'] = 0
            res['sigma_b'] = 2 * res['w'] - dVinf - s
            res['eps'] = 2 * res['b_span'] - 4 * s + 3 * res['r_span']
            res['X1'] = res['eps'] == 3 * res['sigma_a'] + res['sigma_c'] + res['sigma_b']
            res['V5'] = 2 * res['b_sum'] >= 4 * s - 3 * 2
            res['ok'] = (res['min_active'] >= 3 and res['theta_rank'] == s and res['direct']
                         and res['q_zero'] == 0)
            return res
        if VI_basis:
            img = [pig(v) for v in VI_basis]
            coef = nullspace([[img[j][c] for j in range(len(img))] for c in range(k)],
                             len(img), p)
            Vinf = [[sum(cf[j] * VI_basis[j][t] for j in range(len(img))) % p
                     for t in range(3 * k)] for cf in coef]
            Vinf = rref(Vinf, p)[0] if Vinf else []
        else:
            Vinf = []
        dVinf = len(Vinf)
        Hb = nullspace([g], 3, p)                 # basis of H_inf = ker g
        HW = [tens(h, wv) for h in Hb for wv in WI_basis]
        dHW = rank(HW, p)
        d_int = dVinf + dHW - rank(Vinf + HW, p) if (Vinf or HW) else 0
        s, r = self.s, 2
        res['dim_VinfI'] = dVinf
        res['sigma_a'] = dVinf - (s - res['r_span'])
        res['sigma_c'] = d_int - dVinf
        res['sigma_b'] = (2 * res['w'] - d_int) - s
        res['eps'] = 2 * res['b_span'] - 4 * s + 3 * res['r_span']
        res['X1'] = res['eps'] == 3 * res['sigma_a'] + res['sigma_c'] + res['sigma_b']
        res['V5'] = 2 * res['b_sum'] >= 4 * s - 3 * r
        res['ok'] = (res['min_active'] >= 3 and res['theta_rank'] == s and res['direct']
                     and res['q_zero'] == 0)
        return res


def random_chart(inst, rng):
    """Random linear form g with g(P) != 0 at all block points and g(a_w) != 0.
    Returns None if no such g exists over F_p (then the sigma's are taken from the
    closed formulas of the local model, see analyse)."""
    p = inst.p
    good = [list(g) for g in proj_points(p)
            if all(dot(g, list(P), p) for P in inst.plist) and all(dot(g, a, p) for a in inst.a)]
    if not good:
        return None
    return rng.choice(good)


def random_C(s0, k, p, rng):
    return [[rng.randrange(p) for _ in range(k)] for _ in range(s0)]

# ------------------------------------------------------------ instance builders
def hesse_instance(p, seed, kappa_mode):
    rng = random.Random(seed)
    lines, tri, triangles = hesse_config(p)
    if kappa_mode == 'random':
        kap = [rng.randrange(1, p) for _ in lines]
    else:
        kap = [1] * len(lines)
    rho1 = [kap[w] * triangles[tri[w]][0] % p for w in range(len(lines))]
    rho2 = [kap[w] * triangles[tri[w]][1] % p for w in range(len(lines))]
    inst = Instance(p, lines, rho1, rho2, rng, 'Hesse/%s' % kappa_mode)
    return inst, rng


def random_lines(p, rng, n=12):
    pts = proj_points(p)
    return [tuple(x) for x in rng.sample(pts, n)]


def control_instance(p, seed, rho_mode):
    rng = random.Random(10000 + seed)
    while True:
        lines = random_lines(p, rng)
        try:
            if rho_mode == 'random':
                rho1 = [rng.randrange(1, p) for _ in lines]
                rho2 = [rng.randrange(1, p) for _ in lines]
            else:  # Hesse-type relation pattern: four groups of three equal directions
                dirs = []
                while len(dirs) < 4:
                    d = (rng.randrange(p), rng.randrange(p))
                    if d != (0, 0) and all((d[0] * e[1] - d[1] * e[0]) % p for e in dirs):
                        dirs.append(d)
                kap = [rng.randrange(1, p) for _ in lines]
                rho1 = [kap[w] * dirs[w // 3][0] % p for w in range(12)]
                rho2 = [kap[w] * dirs[w // 3][1] % p for w in range(12)]
            inst = Instance(p, lines, rho1, rho2, rng, 'control/%s' % rho_mode)
            return inst, rng
        except ValueError:
            continue

# ------------------------------------------------------------ driver
def describe(inst):
    mult = {}
    for P, ws in inst.points.items():
        mult[len(ws)] = mult.get(len(ws), 0) + 1
    print('  points by number of lines:', dict(sorted(mult.items())),
          '| incidences:', len(inst.inc), '| equations:', len(inst.eqs),
          'rank', inst.eq_rank, '| scalar solution dim s0 =', inst.s0)


def summarise(rows):
    keys = ['min_active', 'b_sum', 'b_span', 'w', 'theta_rank', 'r_span', 'r_block',
            'sigma_a', 'sigma_c', 'sigma_b', 'eps']
    out = {}
    for kk in keys:
        vals = [r[kk] for r in rows]
        out[kk] = (min(vals), max(vals))
    out['direct'] = sum(r['direct'] for r in rows)
    out['X1'] = sum(r['X1'] for r in rows)
    out['V5'] = sum(r['V5'] for r in rows)
    out['ok'] = sum(r['ok'] for r in rows)
    out['act3'] = sum(r['min_active'] >= 3 for r in rows)
    out['th12'] = sum(r['theta_rank'] == 12 for r in rows)
    return out


def fmt(rng_pair):
    a, b = rng_pair
    return str(a) if a == b else '%d..%d' % (a, b)


def run_case(inst, rng, ks, trials):
    describe(inst)
    g = random_chart(inst, rng)
    if g is None:
        print('  chart g: none over F_%d avoids all block points and all a_w;'
              ' sigma columns from closed formulas (sigma_c = 0)' % inst.p)
    else:
        print('  chart g =', g)
    print('  a_w =', [tuple(a) for a in inst.a])
    print('  rho1 =', inst.rho[0])
    print('  rho2 =', inst.rho[1])
    hdr = ('    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps'
           '  direct X1 V5 act>=3 th=12 ok')
    print(hdr)
    for k in ks:
        rows = []
        for _ in range(trials):
            C = random_C(inst.s0, k, inst.p, rng)
            rows.append(inst.analyse(C, g))
        sm = summarise(rows)
        print('   %3d %5d   %6s %6s %6s %5s %5s %6s %5s %5s %4s %4s %5s   %3d %3d %3d %3d %3d %3d'
              % (k, trials, fmt(sm['min_active']), fmt(sm['b_sum']), fmt(sm['b_span']),
                 fmt(sm['w']), fmt(sm['theta_rank']), fmt(sm['r_span']), fmt(sm['r_block']),
                 fmt(sm['sigma_a']), fmt(sm['sigma_c']), fmt(sm['sigma_b']), fmt(sm['eps']),
                 sm['direct'], sm['X1'], sm['V5'], sm['act3'], sm['th12'], sm['ok']))
    # universal solution
    if inst.s0:
        C = [[int(i == j) for j in range(inst.s0)] for i in range(inst.s0)]
        r = inst.analyse(C, g)
        print('   universal (k = s0 = %d): min_act %d, active %s, b_sum %d, b_span %d, w %d, '
              'theta %d, r_span %d, r_block %d, sigma_a %d, sigma_c %d, sigma_b %d, eps %d, '
              'q=0 on %d lines, dP(flex) %s, dP(double) %s, X1 %s, V5 %s, ok %s'
              % (inst.s0, r['min_active'], r['active'], r['b_sum'], r['b_span'], r['w'],
                 r['theta_rank'], r['r_span'], r['r_block'], r['sigma_a'], r['sigma_c'],
                 r['sigma_b'], r['eps'], r['q_zero'], r['dP_flex'], r['dP_double'],
                 r['X1'], r['V5'], r['ok']))
    else:
        print('   universal: scalar solution space is zero')


def main():
    t0 = time.time()
    trials = 20
    for p in (7, 13):
        print('=' * 100)
        print('FIELD F_%d, cube root of unity %d' % (p, cube_root_of_unity(p)))
        lines, tri, triangles = hesse_config(p)
        print('Hesse triangles (alpha,beta):', triangles)
        print('Hesse lines (normal vectors, triangle):', list(zip(lines, tri)))
        for mode in ('random', 'one'):
            seeds = (1, 2, 3) if mode == 'random' else (1, 2)
            for seed in seeds:
                inst, rng = hesse_instance(p, seed, mode)
                print('-' * 100)
                print('HESSE  p=%d  kappa=%s  seed=%d' % (p, mode, seed))
                ks = list(range(2, max(inst.s0, 7)))
                run_case(inst, rng, ks, trials)
        for mode in ('random', 'hessepattern'):
            for seed in (1, 2, 3):
                inst, rng = control_instance(p, seed, mode)
                print('-' * 100)
                print('CONTROL  p=%d  rho=%s  seed=%d  lines=%s' % (p, mode, seed, inst.lines))
                ks = list(range(2, max(inst.s0, 7)))
                run_case(inst, rng, ks, trials)
    # chart check: over F_43 an admissible chart exists, so the sigma's are computed directly
    print('=' * 100)
    print('CHART CHECK over F_43 (direct sigma computation with an admissible chart g)')
    for seed in (1, 2):
        inst, rng = hesse_instance(43, seed, 'random')
        print('-' * 100)
        print('HESSE  p=43  kappa=random  seed=%d' % seed)
        run_case(inst, rng, [6, 11, 12, 16], 5)
    print('=' * 100)
    print('total time %.1f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
