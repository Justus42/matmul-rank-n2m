# Independent recount of the residual profile list (check point 1) and of the
# arithmetic consequences of (G1)-(G3) (check point 2).
# Inputs used (taken over, see report): DIM at s=0, Lemma F (2n<=m), the
# coupling price K, saturation K+ (g=0), zero-defect Q0 (d=0), Frobenius-Koszul SK.
import itertools

IDS = {  # (m,g,d,e) -> name as in chatgpt-f2-kubik-m12-15.md section 2
    (10,0,0,0):'A10', (11,0,0,0):'A11', (11,0,1,0):'E11',
    (12,0,0,0):'12.1', (12,0,1,0):'12.3', (13,0,0,0):'13.1', (13,0,0,1):'13.2',
    (13,0,1,0):'13.3', (13,1,0,0):'13.5', (13,1,1,0):'13.7',
    (14,0,0,0):'14.1', (14,0,0,1):'14.2', (14,0,1,0):'14.3', (14,1,0,0):'14.5',
    (14,0,1,1):'14.7', (14,0,2,0):'14.8', (14,1,1,0):'14.9',
    (15,0,0,0):'15.1', (15,0,0,1):'15.2', (15,0,1,0):'15.3', (15,1,0,0):'15.6',
    (15,0,1,1):'15.9', (15,0,2,0):'15.10', (15,1,1,0):'15.12', (15,2,1,0):'15.17',
    (19,0,0,0):'19'}

def rho_range(m, k, g, d, e, n):
    """Possible rho_H = 3n - k_H allowed by k_H<=m, K (rho<=g+2d), K+ (g=0, rho>0 -> rho<=2d-1)."""
    out = []
    for rho in range(0, 3*n + 1):
        kH = 3*n - rho
        if kH > m:            # HP1 inside J
            continue
        if rho > g + 2*d:     # K: rho <= u_S <= d+q-nu, q<=g+d
            continue
        if g == 0 and rho > 0 and rho > 2*d - 1:   # K+
            continue
        out.append(rho)
    return out

def profiles(m, kmin):
    res = []
    stages = {'DIM': 0, 'F': 0, 'K': 0, 'K+': 0, 'Q0': 0, 'SK': 0}
    for k in range(kmin, m + 1):
        for g, d, e in itertools.product(range(m + 1), repeat=3):
            h = m - 8*k - 2*g - 3*d - 3*e
            if h < 0:
                continue
            n = 3*k + g + d + e
            stages['DIM'] += 1
            if 2*n > m:                      # Lemma F (F3)
                continue
            stages['F'] += 1
            # K without K+: some rho in [max(0,3n-m), g+2d]
            if max(0, 3*n - m) > g + 2*d:
                continue
            stages['K'] += 1
            rr = rho_range(m, k, g, d, e, n)
            if not rr:
                continue
            stages['K+'] += 1
            if d == 0 and 6*n > 2*m - k - g:  # Q0
                continue
            stages['Q0'] += 1
            sk = 2*g <= d + e
            if sk:
                stages['SK'] += 1
            res.append(((k, g, d, e, h, n), rr, sk))
    return stages, res

print("== check point 1: residual profiles (k,g,d,e,h*,n) ==")
tot = {}
for m in [10, 11, 12, 13, 14, 15, 19]:
    kmin = 2 if m == 19 else 1
    st, res = profiles(m, kmin)
    tot[m] = (len(res), sum(1 for r in res if r[2]))
    print(f"m={m} stages={st}")
    for p, rr, sk in res:
        k, g, d, e, h, n = p
        name = IDS.get((m, g, d, e), '??')
        print(f"   {name:6} {p} rho_H in {rr}  SK {'keeps' if sk else 'removes'}")
    # side claims
    for p, rr, sk in res:
        k, g, d, e, h, n = p
        assert m >= 9*k + 2*g + d + 3*e
        if d == 0:
            assert 2*m >= 19*k + 7*g + 6*e
        if sk:
            assert g == 0
            if k == 1:
                assert d + e <= 2
print("counts after K/K+/Q0 and after SK:", [tot[m] for m in tot])

print()
print("== check point 2: arithmetic of (G1)-(G3) on the SK residue with d>0 ==")
# (G1) 3L >= 6kH - 3k - d - e ; (G2) L <= 3kH - 3n ; L <= dim S ; kH=m -> L=dim S
for m in [11, 12, 13, 14, 15]:
    st, res = profiles(m, 1)
    for p, rr, sk in res:
        k, g, d, e, h, n = p
        if not sk or d == 0:
            continue
        dimS = 2*m - k - g
        before = sorted(3*n - r for r in rr)
        pairs = []
        for r in rr:
            kH = 3*n - r
            for L in range(0, dimS + 1):
                if 3*L < 6*kH - 3*k - d - e:   # (G1)
                    continue
                if L > 3*kH - 3*n:              # (G2)
                    continue
                if kH == m and L != dimS:       # HP1=J -> HP2=S
                    continue
                pairs.append((kH, L))
        # Omega tuples (u, dOm, q): 0<=dOm,q<=d, rho<=u<=dOm+q, u<=d+q, rho>0 -> rho<dOm+q
        tup = {}
        for kH, L in pairs:
            r = 3*n - kH
            c = 0
            for dOm, q in itertools.product(range(d + 1), repeat=2):
                for u in range(r, dOm + q + 1):
                    if u > d + q:
                        continue
                    if r > 0 and not r < dOm + q:
                        continue
                    c += 1
            tup[(kH, L)] = c
        name = IDS[(m, g, d, e)]
        print(f"   {name:6} kH before (G3): {before}  pairs after (G1)-(G2): {pairs}  tuples {tup}")
        for kH, L in pairs:
            assert 3*n - kH <= 1
            if 3*n - kH == 1:
                assert L == 6*n - 3
            else:
                assert L in (6*n - 1, 6*n)
print()
print("== check point 3: partial lift arithmetic for d=0 (Dot section 2.2) ==")
for m in [10, 11, 12, 13, 14, 15, 19]:
    st, res = profiles(m, 2 if m == 19 else 1)
    for p_, rr, sk in res:
        k, g, d, e, h, n = p_
        if d != 0 or not sk:
            continue
        c = m - 3*n                    # complement of HP1 in J (k_H = 3n at d=0)
        delta = (2*m - k - g) - 6*n    # dim S/HP2 with dim HP2 = 6n
        dimB0 = 3*c - delta            # kernel of A*(x)F^c -> S/HP2 (surjective)
        assert delta == 2*c - k - g and dimB0 == c + k + g == h
        assert 3*n + dimB0 == m + k + g      # augmented row length = |Omega| when g=d=0
        print(f"   {IDS[(m,g,d,e)]:6} n={n} c={c} delta={delta} dim B0={dimB0} = h*={h}")
print("all asserts passed")
