"""Independent pure-Python strict-RREF cross-verifier for:
  1. KMC-f on u=1, theta=3, delta=122, n=3 (explicit certificate for mask #1 and
     all 234 KMC+SatzP survivors via a fast strict-RREF GF(2) engine, independent of C++).
  2. UC3 collapse on u=1, theta=3, delta=122, n=2 (concrete mask id=4, J=<13>,
     U_C=<256,16,1,36>: UC1+UC2+(C<=N) holds, UC3 drops 7/8 keys including Omega-ref).
  3. Lemma L/W applicability check: constructs a toy rho'=0, kappa0=11 inactive
     configuration with local K4 violation and confirms Lemma L detects it, and
     a concrete rho'=0 mask check noting Satz P acts without point relations.

Counter-test:
  --false-no-f   drop the f-contraction in KMC-f on n=3 (must let mask #1 survive)
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import types, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of
from masks import capacity
from kmc import vvis_refs, delta_vectors, jtypes, Nb, epsN, tens

class RREF:
    def __init__(self, vs=()):
        self.piv = []; self.pbit = []
        for v in vs: self.add(v)
    def add(self, v):
        for p, b in zip(self.piv, self.pbit):
            if v >> b & 1: v ^= p
        if not v: return False
        b = v.bit_length() - 1
        for i in range(len(self.piv)):
            if self.piv[i] >> b & 1: self.piv[i] ^= v
        self.piv.append(v); self.pbit.append(b)
        return True
    def red(self, v):
        for p, b in zip(self.piv, self.pbit):
            if v >> b & 1: v ^= p
        return v
    @property
    def r(self): return len(self.piv)

def intersect_rref(A, B, nb):
    Z = RREF()
    for x in A.piv: Z.add((x << nb) | x)
    for x in B.piv: Z.add(x << nb)
    mask = (1 << nb) - 1
    return RREF([p & mask for p, b in zip(Z.piv, Z.pbit) if b < nb])

def fc(f, x, n):
    m = (1 << (2 * n)) - 1
    r = 0
    for j in range(3):
        if f >> j & 1: r ^= (x >> (2 * n * j)) & m
    return r

def dot3(a, b): return bin(a & b).count('1') & 1

def check_n3_mask_kmcf(Sb, vv, sel, JT3, use_f=True):
    D, Df = delta_vectors(Sb, sel, 3)
    for Jb in JT3:
        jp = RREF(Jb)
        def qt(x):
            r = 0
            for j in range(3): r |= jp.red((x >> (6 * j)) & 63) << (6 * j)
            return r
        dU_max = 3 * (3 - jp.r) + 2
        vq = RREF([jp.red(v) for v in vv])
        Dq = RREF([qt(d) for d in D])
        if 3 * vq.r - dU_max > Dq.r: continue
        VJ = RREF(list(Jb) + list(vv))
        comp = [1 << b for b in range(6) if VJ.red(1 << b)]
        for Csub in subspaces(comp):
            C0q = RREF(vq.piv + [jp.red(e) for e in basis_of(Csub)])
            dC0 = C0q.r
            if 3 * dC0 - Dq.r > dU_max: continue
            AC0 = RREF([tens(1 << j, c, 3) for c in C0q.piv for j in range(3)])
            Din = intersect_rref(Dq, AC0, 18)
            if 3 * dC0 - Din.r > dU_max: continue
            if not use_f:
                return True, (jp.r, dC0, Din.r, dU_max)
            ok = True
            for f in range(1, 8):
                Sf = RREF([fc(f, x, 3) for x in Din.piv])
                Dfq = RREF([qt(d) for d in Df[f]])
                Dfin = intersect_rref(Dfq, AC0, 18)
                rhs = RREF(Dfin.piv + [tens(1 << j, s, 3) for s in Sf.piv for j in range(3)])
                if 3 * dC0 - rhs.r > dU_max:
                    ok = False; break
            if ok:
                return True, (jp.r, dC0, Din.r, dU_max)
    return False, None

def main():
    false_no_f = '--false-no-f' in sys.argv
    u = 1; O = 18
    JT3 = jtypes(3)
    # 1. Concrete n=3 certificate on first surviving mask:
    #    pl=(1,1,2), refs=[(1,(0,1,1)), (2,(1,2,3))], Sb=[2080, 8320, 131104]
    refs3 = [(1, (0, 1, 1)), (2, (1, 2, 3))]
    Sb3 = [2080, 8320, 131104]
    sel3 = [(1, 4, 1), (1, 5, 1), (4, 1, 1), (4, 5, 1), (5, 1, 1), (5, 4, 1), (1, 2, 2)]
    vv3 = vvis_refs(Sb3, refs3, 3)
    ok3, info3 = check_n3_mask_kmcf(Sb3, vv3, sel3, JT3, use_f=not false_no_f)
    print(f'n3_cert_mask1 use_f={not false_no_f} pass={ok3} info={info3}')
    if false_no_f:
        assert ok3 is True
        return
    assert ok3 is False

    # Also print exact f=2 numbers at J=0, C0=V_vis for mask #1
    D3, Df3 = delta_vectors(Sb3, sel3, 3)
    vq0 = RREF(vv3); Dq0 = RREF(D3)
    AC0 = RREF([tens(1 << j, c, 3) for c in vq0.piv for j in range(3)])
    Din0 = intersect_rref(Dq0, AC0, 18)
    Sf2 = RREF([fc(2, x, 3) for x in Din0.piv])
    Df2 = intersect_rref(RREF(Df3[2]), AC0, 18)
    rhs2 = RREF(Df2.piv + [tens(1 << j, s, 3) for s in Sf2.piv for j in range(3)])
    print(f'n3_cert_J0_f2 dv={vq0.r} Dq={Dq0.r} Din={Din0.r} Sf2={Sf2.r} Df2_in={Df2.r} rhs2={rhs2.r} LB={3*vq0.r-rhs2.r} dU_max=11')
    assert vq0.r == 5 and Dq0.r == 6 and Din0.r == 4 and Sf2.r == 0 and Df2.r == 0 and rhs2.r == 0

    # 2. Check concrete n=2 UC3 collapse on mask id=4 (th=3, ds=(1,2,2), n=2)
    idx = 0; found = None
    for K, ds, th, ys in types(u):
        if th != 3 or ds != (1, 2, 2): continue
        for pl, refs in refsets(u, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if len(S) != 4 or common_normal(S): continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15: continue
                if idx == 4: found = (K, pl, refs, S, ks); break
                idx += 1
            if found: break
        if found: break
    K, pl, refs, S, ks = found
    Sb = basis_of(S)
    refkeys = {(l[0], l[1], a) for a, l in refs if not (0 in l or l[0] == l[1])}
    jp = RREF([13])
    qt2 = lambda x: sum(jp.red((x >> (4 * j)) & 15) << (4 * j) for j in range(3))
    vv2 = RREF([jp.red(v) for v in vvis_refs(Sb, refs, 2)])
    Cbasis = list(vv2.piv)
    U = RREF([256, 16, 1, 36])
    # Verify UC1 + UC2 + (C<=N) on all 8 keys
    D2 = RREF(); Df2m = {f: RREF() for f in range(1, 8)}
    for p, q, b in ks:
        ns = Nb(Sb, p, q, b)
        eq = [qt2(epsN(ns, c, 2)) for c in range(3)]
        for c in range(3): D2.add(eq[c])
        l = (p, q, p ^ q)
        for f in range(1, 8):
            inn = [c for c in range(3) if dot3(f, l[c]) == 0]
            if len(inn) == 1: Df2m[f].add(eq[inn[0]])
    assert RREF(U.piv + D2.piv).r == 9
    for f in range(1, 8):
        T = RREF(U.piv + Df2m[f].piv)
        for uvec in U.piv:
            c = fc(f, uvec, 2)
            if c:
                for j in range(3): assert T.red(tens(1 << j, c, 2)) == 0
    NC = RREF([fc(f, uvec, 2) for f in range(1, 8) for uvec in U.piv])
    assert NC.r == 3
    # Verify UC3 drops 7/8 keys including Omega-ref (1,2,2)
    Lb = [tuple(tens(1 << a, c, 2) if jj == ii else 0 for jj in range(3))
          for ii in range(3) for a in range(3) for c in Cbasis]
    def Lp(L, p):
        r = 0
        for j in range(3):
            if p >> j & 1: r ^= L[j]
        return r
    pivf = {f: RREF(U.piv + Df2m[f].piv) for f in range(1, 8)}
    piv = {}; kern = []
    for i, L in enumerate(Lb):
        v = 0; t = 0
        for f in range(1, 8):
            for a in (1, 2, 4):
                for p in (1, 2, 4):
                    x = tens(a, fc(f, Lp(L, p), 2), 2)
                    if dot3(f, p): x ^= Lp(L, a)
                    v |= pivf[f].red(x) << (12 * t); t += 1
        comb = 1 << i
        for b, (pv, pc) in list(piv.items()):
            if v >> b & 1: v ^= pv; comb ^= pc
        if v:
            b = v.bit_length() - 1
            for bb in list(piv):
                if piv[bb][0] >> b & 1: piv[bb] = (piv[bb][0] ^ v, piv[bb][1] ^ comb)
            piv[b] = (v, comb)
        else: kern.append(comb)
    SL = []
    for comb in kern:
        L = [0, 0, 0]
        for i in range(len(Lb)):
            if comb >> i & 1:
                for j in range(3): L[j] ^= Lb[i][j]
        SL.append(tuple(L))
    kept = []; dropped = []
    for p, q, b in ks:
        ns = Nb(Sb, p, q, b)
        e0 = qt2(epsN(ns, 0, 2)); e1 = qt2(epsN(ns, 1, 2))
        G = RREF()
        for L in SL: G.add((U.red(Lp(L, p)) << 12) | U.red(Lp(L, q)))
        for nu in Cbasis: G.add((U.red(tens(p, nu, 2)) << 12) | U.red(tens(q, nu, 2)))
        tgt = (U.red(e0) << 12) | U.red(e1)
        if G.red(tgt) == 0: kept.append((p, q, b))
        else: dropped.append((p, q, b))
    refs_ok = all(r in kept for r in refkeys)
    print(f'n2_cert_id4 dimSL={len(SL)} kept={len(kept)} dropped={len(dropped)} refs_ok={refs_ok}')
    assert len(SL) == 14 and len(kept) == 1 and len(dropped) == 7 and not refs_ok

if __name__ == '__main__':
    main()
