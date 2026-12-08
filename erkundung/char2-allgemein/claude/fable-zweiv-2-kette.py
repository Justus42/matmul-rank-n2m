# Chain model "Tri" for step S in characteristic 2, and frame changes of the
# first left row.
#
# Call:  python3 -I -B fable-zweiv-2-kette.py [block]
#   block in {brent, profil, zwei, element, zeile, vero, all}; default: all
#
# The script loads fable-zweiv-generisch.py from its own directory (ring,
# models, raw Brent test, profile, two-shear intersections) and adds:
#   * model_tri(kk, a, b): kk blocks along the X0/Y0 direction (X = A^2,
#     Y = B^2) with one Y block per layer element and separate inputs for the
#     lifts of a_i a_j h (i, j in {1, 2});
#   * explicit elements of T_0(z) and of T_0(z) cap T_0(z') (block element);
#   * frame_profile: the spaces H, W, E, E_0, T, T_0 after a change of the
#     left row basis by a matrix g in GL_3(GF(2^k)) (block zeile), together
#     with three controls: ev (rank of G_0^3 -> inputs), HY (inputs of H whose
#     function vanishes on Omega), K1 (dimension of a_1 T_0 + a_2 T_0 modulo
#     E_0 + W).
# Only the Python standard library is used. All ranks are exact.
import importlib.util
import os
import sys
import time
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('fz', os.path.join(HERE, 'fable-zweiv-generisch.py'))
fz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fz)
elim, apply, coords, residue, rank, xors = fz.elim, fz.apply, fz.coords, fz.residue, fz.rank, fz.xors


def model_tri(kk, a, b, k):
    """Layers X0^(kk-j) Y0^j nu (j = 0..kk), nu a monomial of bidegree (a, b)
    in the squares. L inputs: (q, p) = (A_i, B_i) m on Omega and
    alpha_i alpha_0 (ch_q, ch_p) on the Y block of the layer element m.
    S inputs for the pairs (i1, i2) and the bases X0^(kk-1-j) Y0^j nu: the
    coefficient pairs (c0, c1), (c2, c3) of C_0 C_i1 C_i2 base on Omega and
    alpha_i1 alpha_i2 (ch_q, ch_p) on the Y block of X0 base resp. Y0 base."""
    M = fz.Model('Tri(%d;%d,%d)' % (kk, a, b), k)
    R = M.ring
    M.desc = []
    nus = list(product(fz.mon3(a), fz.mon3(b)))
    M.nus = nus

    def omega(j, nu, tot, inds=()):
        ma, mb = nu
        e = [2 * i for i in (*ma, *mb)]
        e[0] += 2 * (tot - j)
        e[3] += 2 * j
        return M.om(e, inds)
    tags = {}

    def tag(j, nu):
        return tags.setdefault((j, nu), 1 + len(tags))

    def y(j, nu, al, ch):
        e = [0] * 12
        for i in al:
            e[i] += 1
        e[8 + ch] += 1
        return R.bit((tag(j, nu), *e))
    for j in range(kk + 1):
        for nu in nus:
            for i in range(3):
                M.q.append(omega(j, nu, kk, [i]) ^ y(j, nu, [i, 0], 0))
                M.p.append(omega(j, nu, kk, [3 + i]) ^ y(j, nu, [i, 0], 1))
                M.desc.append('L%d[%s;%d]' % (j, nu, i))
    for j in range(kk):
        for nu in nus:
            for (i1, i2) in ((1, 1), (1, 2), (2, 2)):
                co = [0] * 4
                for flags in product(range(2), repeat=3):
                    co[sum(flags)] ^= omega(j, nu, kk - 1, [i + 3 * f for i, f in zip((0, i1, i2), flags)])
                for which in range(2):
                    M.q.append(co[2 * which] ^ y(j + which, nu, [i1, i2], 0))
                    M.p.append(co[2 * which + 1] ^ y(j + which, nu, [i1, i2], 1))
                    M.desc.append('S%d[%s;%d%d;w%d]' % (j, nu, i1, i2, which))

    def alpha(i):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            return [tuple(e)]
        return f

    def raw(i, l):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            e[7 + l] += 1
            return [tuple(e)]
        return f
    M.alpha, M.raw = alpha, raw
    return M


def model_vero(k):
    """Row-symmetric layer space spanned by X_x^2, X_x Y_x, Y_x^2 (X_x = sum x_i^2 X_i):
    basis X_i^2, X_i Y_i, X_i Y_j + X_j Y_i (i < j), Y_i^2. L inputs for every basis
    element; S inputs for the cubics C_a C_b C_c times X_l resp. Y_l that are not
    already images of L inputs. Y part: one block per symbol h0, e0, e1, e2, h1."""
    M = fz.Model('Vero', k)
    R = M.ring
    M.desc = []
    SYM = dict(h0=1, e0=2, e1=3, e2=4, h1=5)

    def om(exps):
        return M.om(exps)

    def y(sym, al, ch):
        e = [0] * 12
        for i in range(3):
            e[i] = al[i]
        e[8 + ch] += 1
        return R.bit((SYM[sym], *e))

    def unit(i, c=1):
        return tuple(c if j == i else 0 for j in range(3))

    def add(u, v):
        return tuple(a + b for a, b in zip(u, v))
    layer = []          # (name, Omega monomials as (expA, expB), theta as [(symbol, alpha exponents)])
    for i in range(3):
        layer.append(('XX%d' % i, [(unit(i, 4), unit(i, 0))], [('h0', unit(i, 4))]))
        layer.append(('XY%d' % i, [(unit(i, 2), unit(i, 2))], [('e%d' % i, unit(i, 2))]))
        layer.append(('YY%d' % i, [(unit(i, 0), unit(i, 4))], [('h1', unit(i, 4))]))
    for i in range(3):
        for j in range(i + 1, 3):
            layer.append(('XYs%d%d' % (i, j), [(unit(i, 2), unit(j, 2)), (unit(j, 2), unit(i, 2))],
                          [('e%d' % j, unit(i, 2)), ('e%d' % i, unit(j, 2))]))
    for name, mons, theta in layer:
        for i in range(3):
            M.q.append(xors(om([*add(ea, unit(i)), *eb]) for ea, eb in mons)
                       ^ xors(y(sym, add(al, unit(i)), 0) for sym, al in theta))
            M.p.append(xors(om([*ea, *add(eb, unit(i))]) for ea, eb in mons)
                       ^ xors(y(sym, add(al, unit(i)), 1) for sym, al in theta))
            M.desc.append('L[%s;%d]' % (name, i))
    cubics = [(a, b, c) for a in range(3) for b in range(a, 3) for c in range(b, 3)]
    for typ in 'XY':
        for l in range(3):
            for cub in cubics:
                if cub.count(l) >= 2:
                    continue
                co = [0] * 4
                for flags in product(range(2), repeat=3):
                    ea, eb = [0, 0, 0], [0, 0, 0]
                    for i, f in zip(cub, flags):
                        (eb if f else ea)[i] += 1
                    (ea if typ == 'X' else eb)[l] += 2
                    co[sum(flags)] ^= om([*ea, *eb])
                al = (cub.count(0), cub.count(1), cub.count(2))
                ysym = [('h0', add(al, unit(l, 2))), ('e%d' % l, al)] if typ == 'X' \
                    else [('e%d' % l, al), ('h1', add(al, unit(l, 2)))]
                for which in range(2):
                    M.q.append(co[2 * which] ^ y(ysym[which][0], ysym[which][1], 0))
                    M.p.append(co[2 * which + 1] ^ y(ysym[which][0], ysym[which][1], 1))
                    M.desc.append('S[%s%d;%d%d%d;w%d]' % (typ, l, *cub, which))

    def alpha(i):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            return [tuple(e)]
        return f

    def raw(i, l):
        def f(mon):
            if mon[0] == 0:
                return []
            e = list(mon)
            e[1 + i] += 1
            e[7 + l] += 1
            return [tuple(e)]
        return f
    M.alpha, M.raw = alpha, raw
    return M


# ---------------------------------------------------------------- field helpers

def gfmul(x, y, k):
    r = 0
    red = fz.MODPOLY[k]
    for e in range(k):
        if (y >> e) & 1:
            r ^= x
        x <<= 1
        if x >> k:
            x ^= 1 << k
            for t in red:
                x ^= 1 << t
    return r


def gfdet3(g, k):
    def mu(*xs):
        r = 1
        for x in xs:
            r = gfmul(r, x, k)
        return r
    d = 0
    for (i, j, l) in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
        d ^= mu(g[0][i], g[1][j], g[2][l])
    return d


def vec(pairs, k):
    """Input vector with coefficient c (field element) at input index j."""
    return xors(c << (j * k) for j, c in pairs)


# ---------------------------------------------------------------- frame change

def frame_profile(M, z, g=None):
    """Spaces at the shear value z after the change of the left row basis
    row_i' = sum_j g[i][j] row_j (g = None: the frame of the model)."""
    R = M.ring
    k = R.k
    m = len(M.q)

    def A0(c, slot):
        return R.mulmon(c, fz.om_mul(slot), ('o', slot))

    def al0(c, i):
        return R.mulmon(c, M.alpha(i), ('a', i))
    if g is None:
        A, al = A0, al0
    else:
        def A(c, slot):
            i, l = slot % 3, slot // 3
            return xors(R.mulc(A0(c, j + 3 * l), g[i][j]) for j in range(3) if g[i][j])

        def al(c, i):
            return xors(R.mulc(al0(c, j), g[i][j]) for j in range(3) if g[i][j])

    def L(c, i):
        return A(c, i) ^ R.mulc(A(c, i + 3), z) ^ al(c, i)

    def ext(c):
        out = [c]
        for _ in range(k - 1):
            out.append(R.mulz(out[-1]))
        return out
    Qraw = [x for c in M.q for x in ext(c)]
    P = [x for c in M.p for x in ext(c)]
    Q = [x ^ R.mulc(y, z) for x, y in zip(Qraw, P)]
    qA = [[L(c, i) for c in Q] for i in range(3)]
    assert not elim(qA[0])[1]
    toq = coords(qA[0])
    width = [0]

    def stack(parts):
        w = width[0]
        return xors(c << (j * w) for j, c in enumerate(parts))

    def setwidth():
        width[0] = len(R.mon) * k + 1

    def lift(h, i):
        return toq(apply(qA[i], h))

    def inner(basis):
        hq = [[apply(qA[i], h) for h in basis] for i in range(3)]
        pr = residue(hq[0])
        c1 = [pr(x) for x in hq[1]]
        c2 = [pr(x) for x in hq[2]]
        setwidth()
        cols = [stack([x, y]) for x, y in zip(c1, c2)]
        return [apply(basis, h) for h in elim(cols)[1]]

    def kernel_on(basis, images):
        return [apply(basis, h) for h in elim(images)[1]]

    def dim(S):
        assert len(S) % k == 0
        return len(S) // k
    H = inner([1 << j for j in range(m * k)])
    W = inner(H)
    J3 = inner(W)
    psi = [R.part(A(pj, 0) ^ A(qj, 3), 0) for pj, qj in zip(P, Qraw)]
    E = kernel_on(H, [apply(psi, h) for h in H])
    PW = residue(W)
    T = kernel_on(E, [PW(h) for h in E])
    lifts = [E, [lift(h, 1) for h in E], [lift(h, 2) for h in E]]
    qE = [apply(Q, h) for h in E]
    pE = [apply(P, h) for h in E]
    err = []
    for i in (1, 2):
        row = []
        for j in range(len(E)):
            pi = apply(P, lifts[i][j])
            row.append((R.part(L(pi, 0) ^ A(qE[j], i + 3), 0), R.part(L(pi, 0) ^ L(pE[j], i), 1)))
        err.append(row)
    setwidth()
    E0 = kernel_on(E, [stack([err[0][j][0], err[1][j][0], err[0][j][1], err[1][j][1]]) for j in range(len(E))])
    T0 = kernel_on(E0, [PW(h) for h in E0])
    res = dict(m=m, n=dim(H), s=dim(W), n3=dim(J3), N=dim(E), N0=dim(E0), t=dim(T), t0=dim(T0))
    res['v'] = res['n'] - res['s']
    res['B'] = res['n'] - res['N']
    # controls
    ev = rank(list(E0) + [lift(h, 1) for h in E0] + [lift(h, 2) for h in E0])
    res['ev'] = ev // k
    res['HY'] = dim(kernel_on(H, [R.part(apply(Q, h), 0) for h in H]))
    PEW = residue(list(E0) + list(W))
    res['K1'] = rank([PEW(lift(h, i)) for i in (1, 2) for h in T0]) // k
    res['spaces'] = dict(H=H, W=W, E=E, E0=E0, T=T, T0=T0)
    return res


FKEYS = ['m', 'n', 's', 'n3', 'v', 'B', 'N', 'N0', 't', 't0', 'ev', 'HY', 'K1']


def frame_report(M, label, res):
    print(M.name, 'k=%d' % M.ring.k, label, ' '.join('%s=%s' % (key, res[key]) for key in FKEYS),
          '2t-N=%d' % (2 * res['t'] - res['N']), 's-3t0=%d' % (res['s'] - 3 * res['t0']),
          'ev-3N0=%d' % (res['ev'] - 3 * res['N0']), flush=True)


# ---------------------------------------------------------------- blocks

TRI = [(1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (2, 1, 0), (2, 0, 1), (3, 1, 0)]


def block_brent():
    for kk, a, b in TRI + [(5, 0, 0), (2, 1, 1)]:
        M = model_tri(kk, a, b, 1)
        br, bad = fz.brent(M)
        print(M.name, 'm=%d' % len(M.q), 'raw Brent: brank=%d badbasis=%d' % (br, bad), flush=True)


def block_profil():
    for kk, a, b in TRI:
        fz.run(lambda k: model_tri(kk, a, b, k), fz.SH if kk + a + b < 4 else fz.SH_LIGHT, do_brent=False)


def block_zwei():
    for kk, a, b in ((1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (2, 1, 0)):
        build = lambda k: model_tri(kk, a, b, k)
        fz.two_shear(build, 3, 2, 4)
        fz.two_shear(build, 4, 2, 4)


def block_element():
    # tau_j(z) = L[m_j; 0] + z^2 L[m_(j+1); 0] lies in T_0(z) for every z != 0 in GF(16);
    # L[m_j;0] + (z^2 + z'^2) L[m_(j+1);0] + z^2 z'^2 L[m_(j+2);0] lies in T_0(z) and T_0(z').
    k = 4
    for kk in (2, 3):
        M = model_tri(kk, 0, 0, k)
        spaces = {}
        ok1 = ok2 = 0
        cnt1 = cnt2 = 0
        for z in range(1, 16):
            res = fz.profile(M, z)
            spaces[z] = res['spaces']['T0']
            assert len(spaces[z]) == kk * k
            z2 = gfmul(z, z, k)
            for j in range(kk):
                tau = vec([(3 * j, 1), (3 * (j + 1), z2)], k)
                cnt1 += 1
                ok1 += rank(spaces[z] + [tau]) == len(spaces[z])
        for z in range(1, 16):
            for zz in range(z + 1, 16):
                a2, b2 = gfmul(z, z, k), gfmul(zz, zz, k)
                for j in range(kk - 1):
                    x = vec([(3 * j, 1), (3 * (j + 1), a2 ^ b2), (3 * (j + 2), gfmul(a2, b2, k))], k)
                    cnt2 += 1
                    ok2 += (rank(spaces[z] + [x]) == len(spaces[z])
                            and rank(spaces[zz] + [x]) == len(spaces[zz]))
        print(M.name, 'k=4: tau_j(z) in T0(z): %d of %d;' % (ok1, cnt1),
              'explicit element in T0(z) cap T0(z\'): %d of %d' % (ok2, cnt2), flush=True)


G8 = [[1, 2, 4], [3, 5, 1], [6, 1, 7]]
G8B = [[2, 3, 5], [1, 1, 6], [4, 7, 2]]
G16 = [[1, 2, 9], [7, 12, 1], [3, 1, 14]]
GROW = [[1, 1, 0], [0, 1, 0], [0, 0, 1]]       # row 0' = row 0 + row 1, coefficients in GF(2)


def block_zeile():
    assert gfdet3(G8, 3) and gfdet3(G8B, 3) and gfdet3(G16, 4)
    cases = [('Tri', lambda k: model_tri(2, 0, 0, k)), ('Tri', lambda k: model_tri(3, 0, 0, k)),
             ('Tri', lambda k: model_tri(2, 1, 0, k)),
             ('ctl', lambda k: fz.model_alts(1, 1, k)), ('ctl', lambda k: fz.model_alts(2, 1, k)),
             ('ctl', lambda k: fz.model_fulls(2, k, True)), ('ctl', lambda k: fz.model_polyd(7, k))]
    for kind, build in cases:
        for k, z, g, label in ((3, 2, None, 'frame=model z=u(GF8)'), (1, 1, GROW, 'frame=row0+row1 z=1'),
                               (3, 2, GROW, 'frame=row0+row1 z=u(GF8)'), (3, 2, G8, 'frame=G8 z=u(GF8)'),
                               (3, 4, G8B, 'frame=G8B z=u^2(GF8)'), (4, 2, G16, 'frame=G16 z=x(GF16)')):
            t0 = time.time()
            M = build(k)
            if k == 4 and len(M.q) > 120:
                continue
            res = frame_profile(M, z, g)
            frame_report(M, label, res)
            print('   time %.1fs' % (time.time() - t0), flush=True)
        two_shear_frame(build, 3, 2, 4, None, 'frame=model')
        two_shear_frame(build, 3, 2, 4, G8, 'frame=G8')


def two_shear_frame(build, k, z1, z2, g, label):
    M = build(k)
    r1, r2 = frame_profile(M, z1, g), frame_profile(M, z2, g)
    out = []
    for nm in ('H', 'E0', 'W', 'T', 'T0'):
        a, b = r1['spaces'][nm], r2['spaces'][nm]
        out.append('%s:%d,%d,cap=%d' % (nm, len(a) // k, len(b) // k, (len(a) + len(b) - rank(a + b)) // k))
    print(M.name, 'k=%d %s z=%d z\'=%d' % (k, label, z1, z2), ' '.join(out), flush=True)


def block_vero():
    M = model_vero(1)
    br, bad = fz.brent(M)
    print(M.name, 'm=%d' % len(M.q), 'raw Brent: brank=%d badbasis=%d' % (br, bad), flush=True)
    if bad:
        fz.bad_relations(M, 3)


if __name__ == '__main__':
    blk = sys.argv[1] if len(sys.argv) > 1 else 'all'
    blocks = dict(brent=block_brent, profil=block_profil, zwei=block_zwei, element=block_element,
                  zeile=block_zeile, vero=block_vero)
    t0 = time.time()
    for name, fun in blocks.items():
        if blk in (name, 'all'):
            print('== block', name, flush=True)
            fun()
    print('total time %.1fs' % (time.time() - t0))
