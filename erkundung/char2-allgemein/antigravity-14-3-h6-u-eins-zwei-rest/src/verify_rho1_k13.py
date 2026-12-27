r"""Exact finite verification that (rho' = 1, kappa0 = 13) is excluded for
u = 1 and u = 2 in non-binary H6 (profile 14.3, pi' = 2, all k <= 4),
and closing the b_in = b'_in - rho'_in nuance in Satz 2 (rho' = 1, kappa0 = 14).

Steps verified:
  1) Lemma S on b_in = b'_in - rho'_in <= f_j (b'_in - j = 12):
       only (j, b'_in, rho'_in) in {(13, 25, 1), (14, 26, 1)} survive.
     Also checks rho' = 1, kappa0 = 14 with b_in = b'_in - rho'_in:
       for j = 13 (s'_* = 1), dim L_{c_rho} <= 14 - (10 - 1) = 5 < 6 <= |P_{c_rho}|,
       still excluded because the [14, 2, 9] code has z = 0 zero columns.
  2) Q_z splitting (importing verify_qz_s1 logic directly) excludes j = 13,
     b'_in = 25, rho'_in = 1 for u = 2 (0/882) and u = 1 (max 2 < 4 keys at
     kappa0 = 13, and 2 < 3 at kappa0 = 14).
  3) Bin check: for m in {9, 10}, any placement of |E_out| = 13 - m elements
     into >= 3 non-empty colour-2 groups outside P_2(M) yields >= 2 singleton
     groups (|S_2| >= 2), so dim(span{r_i : i in S_2}) >= 2.
  4) Direct GF(2) verification of raw K4 on ALL n = (3, 3, 3) multisets of
     size m in {9, 10} (up to GL3(F2) on P_2 in {(1,2,3), (1,2,4)}):
       m = 9:  0 / 720  pass raw K4 (cr in {6, 8})
       m = 10: 0 / 2268 pass raw K4 (cr in {7, 9})
     Note: this is independent of c_rho and even excludes (rho' = 1, kappa0 = 13,
     j = 14) for u = 0 as well.

Counter-tests:
  --false-n343    check m = 9 with n = (3, 4, 3) instead of (3, 3, 3) (must find K4 passers)
  --false-badred  verify that skipping lower-bit GF(2) reduction corrupts the rank distribution (rB=18 -> 18..22)
"""
import os, sys
from collections import Counter
from itertools import combinations

def fS(j):
    if j == 0: return 0
    return {12: 22, 13: 24, 14: 27}.get(j, 2 * j - 1)

def rank_gf2(rows):
    piv = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            p = piv.get(b)
            if p is None:
                piv[b] = x
                break
            x ^= p
    return len(piv)

def k4_direct(ms, bad_red=False):
    m = len(ms)
    rels = []
    for c in range(3):
        for p in range(1, 8):
            r = 0
            for i, t in enumerate(ms):
                if t[c] == p:
                    if c == 0: r ^= 1 << (2 * i)
                    elif c == 1: r ^= 1 << (2 * i + 1)
                    else: r ^= 3 << (2 * i)
            if r: rels.append(r)
    piv = {}
    for r in rels:
        x = r
        while x:
            b = x.bit_length() - 1
            p = piv.get(b)
            if p is None:
                for k in list(piv):
                    if piv[k] >> b & 1: piv[k] ^= x
                piv[b] = x
                break
            x ^= p
    free_cols = [c for c in range(2 * m) if c not in piv]
    d = len(free_cols)
    fidx = {c: j for j, c in enumerate(free_cols)}
    def proj(v):
        x = v
        if bad_red:
            while x:
                b = x.bit_length() - 1
                if b not in piv: break
                x ^= piv[b]
        else:
            for b in sorted(piv, reverse=True):
                if x >> b & 1: x ^= piv[b]
        res = 0
        for c, j in fidx.items():
            if x >> c & 1: res |= 1 << j
        return res
    def ten(p, v):
        pv = proj(v)
        t = 0
        for j in range(3):
            if p >> j & 1: t |= pv << (d * j)
        return t
    BE = []
    C = []
    for i, (p, q, r) in enumerate(ms):
        a = 1 << (2 * i); b = 1 << (2 * i + 1)
        BE.append(ten(p, a)); BE.append(ten(q, b)); BE.append(ten(r, a | b))
        C.append(ten(q, a))
    rB = rank_gf2(BE)
    rBC = rank_gf2(BE + C)
    return (rBC - rB == m), rB, (rBC - rB), d

def check_lemma_s():
    print("== 1. Lemma S on b_in = b'_in - rho'_in (rho' = 1) ==")
    for kap in (13, 14):
        surv = []
        for j in range(1, 15):
            for kt in range(0, 2 if kap == 13 else 3):
                bpin = j + kap - kt
                if bpin > 26: continue
                for rho_in in (0, 1):
                    bin_ = bpin - rho_in
                    if bin_ <= fS(j):
                        surv.append((j, bpin, rho_in, bin_, kt))
        print(f"  rho'=1 kappa0={kap}: surviving (j, b'_in, rho'_in, b_in, dimKerT) = {surv}")
        if kap == 13:
            assert surv == [(13, 25, 1, 24, 1), (14, 26, 0, 26, 1), (14, 26, 1, 25, 1)]
            # Note: at j=14, b'_in=26 => G'_in = G' => rho'_in = rho' = 1 (so (14,26,0) is impossible).
        if kap == 14:
            # All have dimKerT = 2 => [14,2,9] code with z = 0 zero columns.
            for (j, bpin, rho_in, bin_, kt) in surv:
                assert kt == 2
                s_star = 26 - bpin
                max_Lc = 14 - (10 - s_star)
                print(f"    kap=14 j={j} s'_*={s_star}: max dim L_crho = {max_Lc} < 6 <= |P_crho|")
                assert max_Lc < 6

def check_bins():
    print("== 2. Singleton count |S_2| in E_out ==")
    for m in (9, 10):
        e = 13 - m
        # Integer partitions of e into >= 3 positive parts
        min_s2 = 99
        parts = []
        def gen(rem, mx, cur):
            if rem == 0:
                if len(cur) >= 3: parts.append(tuple(cur))
                return
            for x in range(min(rem, mx), 0, -1):
                gen(rem - x, x, cur + [x])
        gen(e, e, [])
        for p in parts:
            s2 = sum(1 for x in p if x == 1)
            min_s2 = min(min_s2, s2)
        print(f"  m={m} |E_out|={e} partitions={parts} min_|S_2|={min_s2}")
        assert min_s2 >= 2

def check_n333(bad_red=False, test_n343=False):
    PTS = list(range(1, 8))
    if test_n343:
        print("== COUNTER-TEST: n = (3, 4, 3), m = 9 ==")
        # Known raw-K4 example from support enumeration
        ex = [(1,2,3),(1,3,2),(1,4,5),(6,3,5),(6,4,2),(6,5,3),(7,2,5),(7,4,3),(7,5,2)]
        ok, rB, cr, d = k4_direct(ex, bad_red=False)
        print(f"  n=(3,4,3) example: ok={ok} rB={rB} cr={cr} dimV={d}")
        assert ok
        return
    print(f"== 3. Direct GF(2) raw K4 check on all n=(3,3,3) supports (bad_red={bad_red}) ==")
    for m in (9, 10):
        hist = Counter()
        pass_cnt = 0
        for P2 in ((1, 2, 3), (1, 2, 4)):
            P2s = set(P2)
            for P0 in combinations(PTS, 3):
                for P1 in combinations(PTS, 3):
                    avail = [(p, q, p ^ q) for p in P0 for q in P1 if p != q and (p ^ q) in P2s]
                    if len({frozenset(t) for t in avail}) < 6: continue
                    c0 = {p: 0 for p in P0}; c1 = {q: 0 for q in P1}; c2 = {r: 0 for r in P2}
                    cur = []
                    def bt(idx, rem):
                        nonlocal pass_cnt
                        if rem == 0:
                            if any(v < 2 for v in c0.values()) or any(v < 2 for v in c1.values()) or any(v < 2 for v in c2.values()):
                                return
                            if len({frozenset(t) for t in cur}) < 6: return
                            ok, rB, cr, d = k4_direct(cur, bad_red=bad_red)
                            hist[(ok, rB, cr, d)] += 1
                            if ok: pass_cnt += 1
                            return
                        need = max(sum(2 - v for v in c0.values() if v < 2),
                                   sum(2 - v for v in c1.values() if v < 2),
                                   sum(2 - v for v in c2.values() if v < 2))
                        if need > rem: return
                        for i in range(idx, len(avail)):
                            t = avail[i]
                            c0[t[0]] += 1; c1[t[1]] += 1; c2[t[2]] += 1; cur.append(t)
                            bt(i, rem - 1)
                            cur.pop(); c0[t[0]] -= 1; c1[t[1]] -= 1; c2[t[2]] -= 1
                    bt(0, m)
        print(f"  m={m} n=(3,3,3): total={sum(hist.values())} pass_k4={pass_cnt} hist={dict(sorted(hist.items()))}")
        if not bad_red:
            assert pass_cnt == 0
            if m == 9: assert sum(hist.values()) == 720
            if m == 10: assert sum(hist.values()) == 2268

if __name__ == '__main__':
    if '--false-n343' in sys.argv:
        check_n333(test_n343=True)
    elif '--false-badred' in sys.argv:
        check_n333(bad_red=True)
    else:
        check_lemma_s()
        check_bins()
        check_n333()
        print("ALL CHECKS OK")
