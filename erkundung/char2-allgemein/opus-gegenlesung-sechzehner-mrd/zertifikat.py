"""Independent rebuild of the finite MRD certificate (report fano-mrd, sections 2-4).

Only the verbal description of the report is used: the operator L, the
residual vectors r_B, the subspace H, the pruning by pairs of normals and
the class filter CF0 on the three extra normal solutions.
"""
import sys
import itertools
import gf2
from fano import FRAMES, BOXES, box, frame_boxes, incident_frames, pdot, line

NB = 21
NF = 42

# ---------- section 2: scalar normal operator L (84 x 63) ----------

def build_L():
    cols = [0] * 63            # column 3B+j as 84-bit int
    for ei, (n, P0, P1, P2) in enumerate(FRAMES):
        Ps = (P0, P1, P2)
        for c in (1, 2):
            row = 2 * ei + (c - 1)
            for B in (box(P0, 0), box(Ps[c], c)):
                for j in range(3):
                    if (n >> j) & 1:
                        cols[3 * B + j] ^= 1 << row
    return cols


O_C = (1, 2, 1)
H_C = (3, 1, 2)
MASK_C = (0x16, 0x15, 0x15)


def build_R(mask_c=MASK_C):
    R = []
    for B in range(NB):
        P, c = BOXES[B]
        r = 0
        for i, ei in enumerate(incident_frames(B)):
            blk = O_C[c] ^ (H_C[c] if (mask_c[c] >> i) & 1 else 0)
            if blk & 1:
                r |= 1 << (2 * ei)
            if blk & 2:
                r |= 1 << (2 * ei + 1)
        R.append(r)
    return R


def fano_kernel_rows():
    """8 rows (as 21-bit masks) of the map B=(P,c) -> (1,P) (x) C_c."""
    C = {0: (1, 0), 1: (0, 1), 2: (1, 1)}
    rows = []
    for u in range(4):
        for w in range(2):
            row = 0
            for B, (P, c) in enumerate(BOXES):
                pu = 1 if u == 0 else (P >> (u - 1)) & 1
                if pu and C[c][w]:
                    row |= 1 << B
            rows.append(row)
    return rows


def syndrome(Lcols, R):
    Q = gf2.nullspace(Lcols, 84)          # left kernel of L = cokernel dual
    rows = []
    for q in Q:
        row = 0
        for B in range(NB):
            if gf2.dot(q, R[B]):
                row |= 1 << B
        rows.append(row)
    return Q, rows


def same_space(A, B):
    return gf2.rank(A) == gf2.rank(B) == gf2.rank(A + B)

# ---------- section 4.1: scalar code K ----------

def reduced_columns(Lcols):
    """For each box the first two independent columns j of its block."""
    sel = []
    for B in range(NB):
        chosen = []
        for j in range(3):
            if gf2.rank([Lcols[3 * B + jj] for jj in chosen] + [Lcols[3 * B + j]]) == len(chosen) + 1:
                chosen.append(j)
            if len(chosen) == 2:
                break
        sel.append(tuple(chosen))
    return sel


def hbit(B, k):
    return 1 << (2 * B + k)


def abit(B):
    return 1 << (42 + B)


def sub_where(basis_list, masks):
    """Subspace of span(basis_list) on which every functional dot(mask, .) vanishes."""
    if not basis_list:
        return []
    rows = []
    for m in masks:
        row = 0
        for i, v in enumerate(basis_list):
            if gf2.dot(m, v):
                row |= 1 << i
        rows.append(row)
    ker = gf2.nullspace(rows, len(basis_list))
    out = []
    for x in ker:
        v = 0
        for i in range(len(basis_list)):
            if (x >> i) & 1:
                v ^= basis_list[i]
        out.append(v)
    return gf2.basis(out)


def z_masks():
    """Six forms z0^i, z1^i (i = point e_i) as 63-bit masks; bit order z0^0..z0^2, z1^0..z1^2."""
    zs = []
    for i in range(3):
        P = 1 << i
        zs.append(abit(box(P, 0)) | abit(box(P, 2)))
    for i in range(3):
        P = 1 << i
        zs.append(abit(box(P, 1)) | abit(box(P, 2)))
    return zs


def h_forms(H):
    """Functionals (63-bit masks) cutting out z in span(H) (H given as 6-bit masks)."""
    Hperp = gf2.nullspace(H, 6) if H else [1 << i for i in range(6)]
    zs = z_masks()
    forms = []
    for phi in Hperp:
        m = 0
        for i in range(6):
            if (phi >> i) & 1:
                m ^= zs[i]
        forms.append(m)
    return forms


def frame_mask(e):
    m = 0
    for B in frame_boxes(e):
        m |= hbit(B, 0) | hbit(B, 1) | abit(B)
    return m


def normals_prune(Ee):
    """W = intersection over pairs n != n' of (E_n + E_n')."""
    En = {}
    for ei, e in enumerate(FRAMES):
        En.setdefault(e[0], []).extend(Ee[ei])
    En = {n: gf2.basis(v) for n, v in En.items()}
    W = None
    for n, n2 in itertools.combinations(sorted(En), 2):
        S = gf2.basis(En[n] + En[n2])
        W = S if W is None else gf2.intersect(W, S)
        if not W:
            return []
    return W


def vec_mod_P(x, P, sel):
    """Coordinates (bit k for column sel[k]) of x in V/P w.r.t. complement span(e_sel0, e_sel1)."""
    for a in range(2):
        for b in range(2):
            for g in range(2):
                y = (a << sel[0]) ^ (b << sel[1]) ^ (P if g else 0)
                if y == x:
                    return a | (b << 1)
    raise ValueError


def rep(bits2, sel):
    return ((bits2 & 1) << sel[0]) ^ (((bits2 >> 1) & 1) << sel[1])


def normal_solutions(Ee, sel):
    """Section 4.3: normal system on the fixed model. Returns data dict."""
    WB = []
    for B in range(NB):
        vs = []
        for ei in incident_frames(B):
            vs.extend(Ee[ei])
        WB.append(gf2.basis(vs))
    off = []
    tot = 0
    for B in range(NB):
        off.append(tot)
        tot += 2 * len(WB[B])
    nvar = tot
    coef_cache = {}

    def coef(B, w):
        key = (B, w)
        if key not in coef_cache:
            coef_cache[key] = gf2.coords(WB[B], w)
        return coef_cache[key]

    rows = []
    for ei, e in enumerate(FRAMES):
        n = e[0]
        Bs = frame_boxes(e)
        for w in Ee[ei]:
            for c in (1, 2):
                row = 0
                for B in (Bs[0], Bs[c]):
                    cf = coef(B, w)
                    for i in range(len(WB[B])):
                        if (cf >> i) & 1:
                            for k in range(2):
                                if (n >> sel[B][k]) & 1:
                                    row ^= 1 << (off[B] + 2 * i + k)
                rows.append(row)
    sols = gf2.nullspace(rows, nvar)
    rk = nvar - len(sols)

    # global solutions: linear maps v from the target span to V
    target = gf2.basis([w for L_ in Ee for w in L_])
    glob = []
    for j in range(len(target)):
        for bitv in range(3):
            g = 0
            for B in range(NB):
                P = BOXES[B][0]
                for i, b in enumerate(WB[B]):
                    cf = gf2.coords(target, b)
                    val = (1 << bitv) if (cf >> j) & 1 else 0
                    g |= vec_mod_P(val, P, sel[B]) << (off[B] + 2 * i)
            glob.append(g)
    solpiv = gf2.reduce_basis(sols)
    assert all(gf2.in_span(solpiv, g) for g in glob)
    nglob = gf2.rank(glob)
    # complete global solutions to a basis of all solutions
    piv = gf2.reduce_basis(glob)
    extra = []
    for s in sols:
        if not gf2.in_span(piv, s):
            extra.append(s)
            piv = gf2.reduce_basis(list(piv.values()) + [s])
    return dict(WB=WB, off=off, nvar=nvar, rank=rk, nsol=len(sols), nglob=nglob,
                sols=sols, extra=extra, coef=coef, sumWB=sum(len(x) for x in WB),
                nrows=len(rows))


def solve2(x, A, B):
    """(alpha, gamma) with alpha*A + gamma*B == x, or None."""
    for a in range(2):
        for g in range(2):
            if ((A if a else 0) ^ (B if g else 0)) == x:
                return a, g
    return None


def cf0_cut(Ee, sel, ns, which):
    """Cut every E_e with gamma = gamma' for the given normal solutions."""
    WB, off, coef = ns["WB"], ns["off"], ns["coef"]
    newE = []
    for ei, e in enumerate(FRAMES):
        n, P0, P1, P2 = e
        Bs = frame_boxes(e)
        basisE = Ee[ei]
        rows = []
        for g in which:
            row = 0
            for idx, w in enumerate(basisE):
                vals = []
                for B in Bs:
                    cf = coef(B, w)
                    x = 0
                    for i in range(len(WB[B])):
                        if (cf >> i) & 1:
                            x ^= rep((g >> (off[B] + 2 * i)) & 3, sel[B])
                    vals.append(x)
                g0, g1, g2 = vals
                s = g0 ^ g2
                t = g1 ^ g2
                assert pdot(s, n) == 0 and pdot(t, n) == 0
                _, gam = solve2(s, P0, P2)
                _, gam2 = solve2(t, P1, P2)
                if gam ^ gam2:
                    row |= 1 << idx
            rows.append(row)
        ker = gf2.nullspace(rows, len(basisE))
        out = []
        for x in ker:
            v = 0
            for i in range(len(basisE)):
                if (x >> i) & 1:
                    v ^= basisE[i]
            out.append(v)
        newE.append(gf2.basis(out))
    return newE


def certificate(H, mask_c=MASK_C, verbose=True, rounds=1):
    log = []
    Lcols = build_L()
    R = build_R(mask_c)
    sel = reduced_columns(Lcols)
    cols = []
    for B in range(NB):
        for k in range(2):
            cols.append(Lcols[3 * B + sel[B][k]])
    cols += R
    K = gf2.nullspace(gf2.transpose(cols, 84), 63)
    log.append(("dim K", len(K)))
    KH = sub_where(K, h_forms(H)) if H is not None else K
    log.append(("dim K_H", len(KH)))
    Ee = [sub_where(KH, [frame_mask(e)]) if False else sub_where(KH, [1 << b for b in range(63) if (frame_mask(e) >> b) & 1]) for e in FRAMES]
    log.append(("dims E_e (set)", sorted(set(len(x) for x in Ee))))
    W = normals_prune(Ee)
    log.append(("dim W after normal-pair pruning", len(W)))
    Ee = [gf2.intersect(x, W) for x in Ee]
    log.append(("dims E_e cap W (set)", sorted(set(len(x) for x in Ee))))
    tgt = gf2.basis([w for x in Ee for w in x])
    log.append(("dim target span", len(tgt)))
    final = tgt
    for rnd in range(rounds):
        if not final:
            break
        ns = normal_solutions(Ee, sel)
        log.append(("round %d: sum dim W_B" % (rnd + 1), ns["sumWB"]))
        log.append(("round %d: variables, equations, rank" % (rnd + 1), (ns["nvar"], ns["nrows"], ns["rank"])))
        log.append(("round %d: solutions, global, extra" % (rnd + 1), (ns["nsol"], ns["nglob"], len(ns["extra"]))))
        Eall = cf0_cut(Ee, sel, ns, ns["sols"])
        Eext = cf0_cut(Ee, sel, ns, ns["extra"])
        assert [len(a) for a in Eall] == [len(b) for b in Eext]
        Ee = Eext
        log.append(("round %d: dims E_e after CF0 (set)" % (rnd + 1), sorted(set(len(x) for x in Ee))))
        final = normals_prune(Ee)
        log.append(("round %d: dim of final normal-pair intersection" % (rnd + 1), len(final)))
        if final:
            Ee = [gf2.intersect(x, final) for x in Ee]
    if verbose:
        for k, v in log:
            print("  %-48s %s" % (k, v))
    return len(final), log


def main():
    Lcols = build_L()
    print("L: 84 x 63, rank", gf2.rank(Lcols), "; kernel dim", 63 - gf2.rank(Lcols))
    # kernel of L equals trivial solutions (3 global + 21 point-parallel)
    triv = []
    for j in range(3):
        v = 0
        for B in range(NB):
            v |= 1 << (3 * B + j)
        triv.append(v)
    for B in range(NB):
        P = BOXES[B][0]
        triv.append(P << (3 * B))
    Lrows = gf2.transpose(Lcols, 84)
    kerL = gf2.nullspace(Lrows, 63)
    print("ker L equals global + point-parallel:", same_space(kerL, triv), len(kerL))
    R = build_R()
    Q, srows = syndrome(Lcols, R)
    print("cokernel dim", len(Q))
    synd_rank = gf2.rank(gf2.transpose(srows, NB)) if srows else 0
    print("rank of the 21 syndromes sigma(r_B):", synd_rank)
    kerS = gf2.nullspace(srows, NB)
    kerF = gf2.nullspace(fano_kernel_rows(), NB)
    print("kernel dim sigma:", len(kerS), "; kernel dim (1,P)(x)C_c:", len(kerF), "; equal:", same_space(kerS, kerF))
    # each r_B supported on incident frames of B
    for B in range(NB):
        inc = incident_frames(B)
        allowed = 0
        for ei in inc:
            allowed |= 3 << (2 * ei)
        assert R[B] & ~allowed == 0
    print("every r_B supported on the six frames incident to B: True")
    # kernel form (4): linear functionals P -> P.z
    lin = [sum(1 << (P - 1) for P in range(1, 8) if pdot(P, z)) for z in range(1, 8)]
    Prow = [sum(1 << (P - 1) for P in range(1, 8))] + [sum(1 << (P - 1) for P in range(1, 8) if (P >> j) & 1) for j in range(3)]
    print("kernel of P -> (1,P) on 7 points = linear forms P.z:", same_space(gf2.nullspace(Prow, 7), lin))
    # H: MRD check
    H = [17, 34, 28]
    rk2 = True
    for x in range(1, 8):
        v = 0
        for i in range(3):
            if (x >> i) & 1:
                v ^= H[i]
        z0, z1 = v & 7, v >> 3
        if gf2.rank([z0, z1]) != 2:
            rk2 = False
    print("H = <17,34,28>: dim", gf2.rank(H), ", every nonzero element has rank 2:", rk2)
    print()
    print("Certificate with H = <17,34,28> (report masks):")
    f, _ = certificate(H)
    print("  => final dimension", f)
    return f


if __name__ == "__main__":
    main()
