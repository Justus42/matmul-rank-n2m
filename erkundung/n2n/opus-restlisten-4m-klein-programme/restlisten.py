"""Residue lists for <4,2,m> at length 6m+2, m = 6..9 (inventory, no proofs).

Pipeline per m:
  1. family count (opus-gegenlesung-familie-4m-programme/zaehlung.py, read only):
     (ZB), (Lmin), states (Delta, gamma, eps) with (PZ+_m), Lemma 2, Delta<=1 cases
     (eps = 0 slice; at Delta = 0 constant R_z and strict RH 3m - l < 3 rho);
     the eta bounds eta1 <= 3l - h, eta2 <= 4 lambda are added (they hold by definition).
  2. kernel bound (HK) with (QS) and (P-sub): for m <= 9 (QS) forces d0 = 0, so (HK) is s <= 3k - h.
  3. constant state (Delta = 0, R_z constant): free return 4s <= m and root bound
     3m - l <= 3(rho - delta) (SV).  Applied to every Delta = 0 state, not only at slack 0.
  4. kappa / R3 number tests for delta = 1, j = 2 (KL) and for the line case of j = 1 (SL):
     kappa = 3 rho - h >= 0 and ceil((l - rho)/2) <= h - 2 rho - 1.
  5. Pattern match of the surviving (profile, states) against the exclusion patterns of
     chatgpt-4211..4214 (chain + K7, kappa = 0 + P5, line/plane cases of SL, image plane
     for delta = 2, slack-one tools CS / FR-constant / zero loss / VZ / RP / EXT support).
     A match only says: all numerical preconditions of that pattern hold for every
     remaining state.  It is not a proof for the profile at this m.

Run from this directory:  python3 -I restlisten.py > ausgabe.txt
                           python3 -I restlisten.py md > tabellen.md
"""
import os, sys
from collections import Counter, defaultdict

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'opus-gegenlesung-familie-4m-programme'))
sys.dont_write_bytecode = True
import zaehlung as Z  # noqa: E402

MS = (6, 7, 8, 9)
USE_G5 = True   # G5 of the m=10 chain: rho >= 3 (Yang Lemma 14), read by Fable (#1183)


def ceil_half(x):
    return -(-x // 2)


def ups(P):
    return P[1] + 6 - P[2]


# ---------------------------------------------------------------- step 1 + 2 + 3

def hk_ok(m, P):
    """(HK), (QS), (P-sub) as in begleitchat-hk-teilraum/hk_teilraum.py."""
    rho, l, h, delta, s = P
    k = m - s
    for d0 in range(s + 1):
        if d0 >= 1 and d0 + 9 > m:          # (QS)
            continue
        if d0 >= 2 and d0 + 5 > s:          # (P-sub)
            continue
        if s - d0 <= 3 * k - h:             # (HK)
            return True
    return False


def const_ok(m, P):
    """Tests for a constant product dual space (Delta = 0): FR and SV."""
    rho, l, h, delta, s = P
    return 4 * s <= m and 3 * m - l <= 3 * (rho - delta)


def states_after_const(m, P):
    st = Z.states(m, P, eta=True)
    out = [x for x in st if not (x[0] == 0 and not const_ok(m, P))]
    return st, out


def residue(m):
    base, fam = Z.rest(m, eta=True)
    rows = []
    for P in sorted(fam):
        ts, st = fam[P]
        hk = hk_ok(m, P)
        _, st2 = states_after_const(m, P)
        rows.append(dict(P=P, ts=ts, st=st, hk=hk, st2=st2))
    return base, rows


# ---------------------------------------------------------------- step 4 + 5

def r3_bounds(P):
    rho, l, h, delta, s = P
    return ceil_half(l - rho), h - 2 * rho - 1        # lower, upper for d_pair (and tau)


def chain(m, P, kappa):
    """Conductor chain of Rest6 / 4211-4214 in m-form, given SAT, c = 1, n = m + 2 - rho.
    Returns (closed, text)."""
    rho, l, h, delta, s = P
    n = m + 2 - rho
    if kappa == 0:
        return None, 'kappa=0'
    if kappa == 1:
        if n - 1 >= 2:
            return True, f'kappa=1, n={n}: KQ gives dim E2 >= {n-1}, W2 gives <= {n-2}'
        return False, f'kappa=1, n={n}: W2 not applicable'
    if kappa >= 3:
        return False, f'kappa={kappa}: KQ does not force the chain'
    dims = [m + 1, n]                       # E0, E1
    while dims[-1] - 2 >= 2:                # forced step: KQ lower = W2 upper
        dims.append(dims[-1] - 2)
    # K7 end: b in E_{i+2} cap B (dim E_{i+2}-1 >= 1, forced i+2 >= 2), A^2 b in E_i, i >= 0
    for i in range(0, len(dims) - 2):
        e_i, e_b = dims[i], dims[i + 2] - 1
        if e_b >= 1 and e_i <= 6:
            return True, f'kappa=2, chain {dims}: K7 on E{i} (dim {e_i}) with E{i+2}∩B (dim {e_b})'
        if e_b >= 2 and e_i == 7:
            return True, f'kappa=2, chain {dims}: K7 + coordinate on E{i} (dim 7) with E{i+2}∩B (dim {e_b})'
    return False, f'kappa=2, chain {dims}: no K7 end'


def sat_all(P, st):
    return all(D == ups(P) for D, g, e in st)


def kl_pattern(m, P, st, line=False):
    """delta = 1, j = 2 (KL), or the line case c' = 1 of j = 1 (SL)."""
    rho, l, h, delta, s = P
    kappa = 3 * rho - h
    lo, up = r3_bounds(P)
    if kappa == 0:
        if s >= 2:
            return True, 'KL' + ('/SL-line' if line else '') + ', kappa=0: G(D) in U_C (dim <= 3) < 5 = P5'
        return False, 'kappa=0 but s<=1: P5 unavailable'
    if not sat_all(P, st):
        return False, 'chain needs both saturations (Delta = upsilon) in every state'
    if lo != up:
        return False, f'R3 not tight ({lo} < {up}): c = 1 not forced'
    ok, txt = chain(m, P, kappa)
    return ok, ('KL' if not line else 'SL-line') + f', R3 tight d_pair={lo}, c=1, ' + txt


def sl_pattern(m, P, st):
    """delta = 1, j = 1: c' = dim of the span of the generic image lines."""
    rho, l, h, delta, s = P
    cs = [c for c in range(1, rho + 1) if l - rho <= 2 * (rho - c)]
    res = []
    for c in cs:
        if c == 1:
            ok, txt = kl_pattern(m, P, st, line=True)
        else:
            if ceil_half(l - rho) >= rho - c and s >= 2 and c + 1 < 5:
                ok, txt = True, f"SL plane c'={c}: quotient Koszul kernel 0, G(D) in U_C (dim {c+1}) < 5"
            else:
                ok, txt = False, f"SL c'={c}: stacked rank not maximal or P5 unavailable"
        res.append((c, ok, txt))
    return all(ok for _, ok, _ in res), '; '.join(f"c'={c}: {t}" for c, _, t in res)


def plane_pattern(m, P, st):
    """delta = 2: fixed image plane (4212 §5, 4211 §6)."""
    rho, l, h, delta, s = P
    j = m - s - rho
    if j < 3:
        return False, f'delta=2, j={j} < 3: image plane construction needs j >= 3'
    if l != 3 * rho - 4:
        return False, f'delta=2, l={l} != 3rho-4={3*rho-4}: C-blocks not forced to rank rho-2'
    if h != 3 * rho:
        return False, f'delta=2, h={h} != 3rho: C^3 in im H not forced'
    if not sat_all(P, st):
        return False, 'delta=2 plane needs both saturations'
    return True, f'image plane, ker H\'=0, c=2, E1 invariant of dim {m-rho+4} with codim-2 cut: SN'


def slack1_pattern(m, P, st):
    """upsilon = 1, all Delta = 0 states removed: CS, FR-constant, zero loss, VZ, RP/EXT.
    A two-slice Z inside S^perp exists for dim S <= 2; the tools 'dim N_v < s', zero loss and VZ
    do not use dim S.  RP/EXT (q < rho) need dim S = 2; for dim S <= 1 the constant 3-slice is used."""
    rho, l, h, delta, s = P
    if any(D == 0 for D, g, e in st):
        return False, 'constant state survives FR/SV'
    notes, ok2, sfree = [], True, True
    qlo = max(ceil_half(m), l + 2 * m - 4 * rho)
    for q in range(qlo, min(rho, l) + 1):
        g, J0 = l - q, 2 * q - m
        if m - q < s:
            notes.append(f'q={q}: dim N_v<s'); continue
        if m - q == s:
            if 4 * s > m:
                notes.append(f'q={q}: zero loss, FR-constant'); continue
            ok2 = sfree = False; notes.append(f'q={q}: zero loss but 4s<=m'); continue
        if q == rho:
            if 4 * s > m:
                notes.append(f'q={q}: VZ, B_z in J0, FR-constant'); continue
            if g == 2 * J0:
                notes.append(f'q={q}: VZ, G_z = S_Z (x) J0, R_z constant, FR/SV'); continue
            ok2 = sfree = False
            notes.append(f'q={q}: VZ gives no contradiction (g={g}, 2dimJ0={2*J0}, 4s<=m)'); continue
        sfree = False
        if 4 * s <= m:
            ok2 = False; notes.append(f'q={q}: 4s<=m, FR-constant gives nothing'); continue
        d = m - q - s
        cap = 2 * d + J0
        if ceil_half(g) > cap:
            notes.append(f'q={q}: support bound ceil(g/2)>{cap} (dimS=2)'); continue
        if ceil_half(g) == cap and g - 1 > J0 + 2 * (d - 1):
            notes.append(f'q={q}: RP (nonstable) / EXT + B_z∩B_w (stable) (dimS=2)'); continue
        ok2 = False
        notes.append(f'q={q}: support bound not tight (ceil(g/2)={ceil_half(g)}, cap {cap}, d={d}, J0={J0})')
    if sfree:
        n1, ok1 = 'dimS<=1: same two-slice argument', True
    elif 3 * s > m:
        n1, ok1 = 'dimS<=1: RH on 3-slice 3s>m', True
    elif 4 * s > m and s >= m // 3:
        n1, ok1 = 'dimS<=1: 3-slice kernel = D(v), FR-constant 4s>m', True
    else:
        n1, ok1 = 'dimS<=1: open', False
    return ok1 and ok2, '; '.join([n1] + notes)


def classify(m, row):
    P, st = row['P'], row['st2']
    rho, l, h, delta, s = P
    j = m - s - rho
    u = ups(P)
    if not row['hk']:
        return 'Z', 'HK'
    if USE_G5 and rho < 3:
        return 'Z', 'G5'
    if not st:
        return 'Z', 'FR/SV on the constant state'
    # kappa / R3 number tests (KL for j = 2; for j = 1 only if every c' branch is the line case)
    if delta == 1 and j == 2:
        kappa = 3 * rho - h
        lo, up = r3_bounds(P)
        if kappa < 0:
            return 'Z', 'kappa<0'
        if kappa > 0 and lo > up:
            return 'Z', f'R3 ({lo}>{up})'
    # image plane block form (4212 §5.1) for delta = 2, j >= 3: rk C'_i <= rho - 2, both C-images span L0
    if delta == 2 and j >= 3:
        if l - rho > 2 * (rho - 2):
            return 'Z', f'plane block rank (l-rho={l-rho} > 2(rho-2))'
        if l - rho == 2 * (rho - 2) and h > 3 * rho:
            return 'Z', 'plane: h > 3 rho with ker H\'=0'
    if any(D >= 3 for D, g, e in st):
        return 'N', f'Delta>=3 possible (upsilon={u}); no test'
    if u == 0:
        return 'N', 'upsilon=0: constant state survives FR/SV'
    if u == 1:
        ok, txt = slack1_pattern(m, P, st)
        return ('M:S1' if ok else 'N'), txt
    # upsilon = 2
    if not sat_all(P, st):
        return 'N', 'upsilon=2 with a state Delta<=1 (no saturation): ' + str(sorted({D for D, _, _ in st}))
    if delta == 0:
        return 'N', 'upsilon=2, delta=0: no pattern'
    if delta == 1 and j == 2:
        ok, txt = kl_pattern(m, P, st)
        tag = 'M:K0' if (3 * rho - h) == 0 else 'M:K'
        return (tag if ok else 'N'), txt
    if delta == 1 and j == 1:
        ok, txt = sl_pattern(m, P, st)
        return ('M:SL' if ok else 'N'), txt
    if delta == 2:
        ok, txt = plane_pattern(m, P, st)
        return ('M:E' if ok else 'N'), txt
    return 'N', f'upsilon=2, delta={delta}, j={j}: no pattern'


def fmt_st(st):
    dd = defaultdict(set)
    for D, g, e in st:
        dd[D].add(g)
    return ' '.join(f'D{D}:g{sorted(x for x in gs if x is not None)}' if D <= 2 else f'D{D}'
                    for D, gs in sorted(dd.items()))


def main():
    total = {}
    for m in MS:
        base, rows = residue(m)
        fam = [r['P'] for r in rows]
        hk = [r['P'] for r in rows if r['hk']]
        # begleitchat rough list: HK and the slack-0 rule
        rough = [r['P'] for r in rows if r['hk'] and (ups(r['P']) != 0 or const_ok(m, r['P']))]
        cl = [(r, *classify(m, r)) for r in rows]
        by = Counter(c for _, c, _ in cl)
        s_b = Counter(ups(P) for P in base)
        print(f'=== m={m}: (ZB) base {len(base)} slack {dict(sorted(s_b.items()))}; family states {len(fam)}; '
              f'HK {len(hk)}; begleitchat rough {len(rough)}')
        # Lemma 1 check: s >= 2 => upsilon <= 2 inside the base
        bad = [P for P in base if P[4] >= 2 and ups(P) > 2]
        print(f'    Lemma-1 check (s>=2 => upsilon<=2 in (ZB) base): {not bad}; max upsilon at s<=1: '
              f'{max((ups(P) for P in base if P[4] <= 1), default=None)}')
        print(f'    classes: {dict(sorted(by.items()))}')
        keep = [(r, c, t) for r, c, t in cl if c != 'Z']
        sl = Counter(ups(r['P']) for r, c, t in keep)
        print(f'    after number tests: {len(keep)} profiles, slack {dict(sorted(sl.items()))}')
        for r, c, t in keep:
            P = r['P']; rho, l, h, d, s = P
            print(f'    {c:5s} {P} ups {ups(P)} k {m-s} j {m-s-rho} t {r["ts"]} kappa {3*rho-h} '
                  f'n {m+2-rho} states {fmt_st(r["st2"])} | {t}')
        zz = [(r['P'], t) for r, c, t in cl if c == 'Z']
        print(f'    dropped by number tests: ' + ', '.join(f'{P}[{t}]' for P, t in zz))
        total[m] = by
    # effect of G5 alone
    global USE_G5
    USE_G5 = False
    for m in MS:
        _, rows = residue(m)
        cl = [(r['P'], classify(m, r)) for r in rows]
        keep = [P for P, (c, t) in cl if c != 'Z']
        print(f'without G5, m={m}: {len(keep)} profiles; with rho<3: {[P for P in keep if P[0] < 3]}')
    USE_G5 = True


if __name__ == '__main__' and len(sys.argv) == 1:
    main()


def category(m, P, c, t):
    rho, l, h, d, s = P
    j = m - s - rho
    if c != 'N':
        return c
    if t.startswith('Delta>=3'):
        return 'N-D3'
    if t.startswith('upsilon=0'):
        return 'N-U0'
    if ups(P) == 1:
        return 'N-S1'
    if t.startswith('upsilon=2 with a state'):
        return 'N-U2sat'
    if d == 0:
        return 'N-d0'
    if d == 1 and j == 2:
        return 'N-KL'
    if d == 1 and j == 1:
        return 'N-SL'
    if d == 2:
        return 'N-E'
    return f'N-d{d}j{j}'


def summary():
    for m in MS:
        _, rows = residue(m)
        tab = defaultdict(list)
        for r in rows:
            c, t = classify(m, r)
            if c == 'Z':
                continue
            tab[(ups(r['P']), category(m, r['P'], c, t))].append(r['P'])
        print(f'--- m={m}')
        for key in sorted(tab):
            print(f'    slack {key[0]} {key[1]:8s} {len(tab[key]):3d}: {tab[key]}')
        # hint for N-U2sat: split the states
        for P in tab.get((2, 'N-U2sat'), []):
            r = [x for x in rows if x['P'] == P][0]
            st2 = [x for x in r['st2'] if x[0] == 2]
            st1 = [x for x in r['st2'] if x[0] == 1]
            st0 = [x for x in r['st2'] if x[0] == 0]
            rho, l, h, d, s_ = P
            j = m - s_ - rho
            if d == 1 and j == 2:
                a = kl_pattern(m, P, st2)
            elif d == 1 and j == 1:
                a = sl_pattern(m, P, st2)
            elif d == 2:
                a = plane_pattern(m, P, st2)
            else:
                a = (False, f'delta={d}: no pattern')
            b = slack1_pattern(m, P, st1) if not st0 else (False, 'Delta=0 state')
            print(f'      hint {P}: Delta=2 states -> {a[0]} ({a[1][:90]}); Delta=1 states via slack-1 tools '
                  f'(eta=1, transfer unchecked) -> {b[0]} ({b[1][:120]})')


if __name__ == '__main__' and len(sys.argv) == 1:
    summary()


SHORT = {'M:K': 'Kette + K7', 'M:K0': 'κ = 0 + P5', 'M:SL': 'SL (Gerade/Ebene)',
         'M:E': 'Bildebene δ = 2', 'M:S1': 'Schlupf-1-Werkzeuge',
         'N-U0': 'neu: konstanter Zustand', 'N-S1': 'neu: Schlupf 1', 'N-U2sat': 'neu: Δ ≤ 1 bei υ = 2',
         'N-KL': 'neu: κ = 0 bei s ≤ 1', 'N-E': 'neu: δ = 2, j = 2', 'N-D3': 'neu: Δ ≥ 3'}

DE = [('upsilon=0: constant state survives FR/SV', 'Δ = 0 erzwungen, FR und SV erfüllt'),
      ('constant state survives FR/SV', 'Zustand Δ = 0 übersteht FR und SV'),
      ('dimS<=1: same two-slice argument', 'dim S ≤ 1 wie dim S = 2'),
      ('dimS<=1: RH on 3-slice 3s>m', 'dim S ≤ 1: RH auf Dreierscheibe, 3s > m'),
      ('dimS<=1: 3-slice kernel = D(v), FR-constant 4s>m', 'dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m'),
      ('dimS<=1: open', 'dim S ≤ 1: offen'),
      ('4s<=m, FR-constant gives nothing', '4s ≤ m, FR-konstant greift nicht'),
      ('VZ gives no contradiction', 'VZ ohne Widerspruch'),
      ('VZ, G_z = S_Z (x) J0, R_z constant, FR/SV', 'VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV'),
      ('VZ, B_z in J0, FR-constant', 'VZ, B_z ⊆ J₀, FR-konstant'),
      ('zero loss, FR-constant', 'Nullverlust, FR-konstant'), ('zero loss but 4s<=m', 'Nullverlust, aber 4s ≤ m'),
      ('support bound not tight', 'Trägerbilanz nicht scharf'),
      ('RP (nonstable) / EXT + B_z∩B_w (stable) (dimS=2)', 'RP / EXT (dim S = 2)'),
      ('support bound', 'Trägerbilanz'), ('dim N_v<s', 'dim N_v < s'),
      ('upsilon=2 with a state Delta<=1 (no saturation): ', 'Δ ∈ '),
      ('kappa=0 but s<=1: P5 unavailable', 'κ = 0, aber s ≤ 1: P5 fehlt'),
      ('delta=2, j=2 < 3: image plane construction needs j >= 3', 'Bildebene braucht j ≥ 3'),
      ('Delta>=3 possible', 'Δ ≥ 3 möglich'), ('; no test', ', kein Test'),
      ('KL, R3 tight', 'R3 scharf'), ('SL-line, R3 tight', 'Gerade: R3 scharf'),
      ('KL/SL-line, kappa=0: G(D) in U_C (dim <= 3) < 5 = P5', 'Gerade: κ = 0, P5'),
      ('KL, kappa=0: G(D) in U_C (dim <= 3) < 5 = P5', 'G(D) ⊆ U_C, P5'),
      ('SL plane c\'=2: quotient Koszul kernel 0, G(D) in U_C (dim 3) < 5', 'Ebene: Koszul-Kern 0, P5'),
      ('KQ gives dim E2 >= ', 'KQ: dim E₂ ≥ '), (', W2 gives <= ', ', W2: ≤ '),
      ('chain ', 'Kette '), ('K7 + coordinate on ', 'K7 + Koordinate auf '), ('K7 on ', 'K7 auf '),
      (' with ', ' mit '), ('(dim ', '(Dim. '),
      ('image plane, ker H\'=0, c=2, E1 invariant of dim ', 'Bildebene, c = 2, E₁ invariant, Dim. '),
      (' with codim-2 cut: SN', ', SN'), ('kappa', 'κ'), ('d_pair', 'd_pair'), ('ceil(g/2)', '⌈g/2⌉'),
      ('cap ', 'Schranke '), ('2dimJ0', '2 dim J₀')]


def de(t):
    for a, b in DE:
        t = t.replace(a, b)
    return t


def markdown():
    for m in MS:
        _, rows = residue(m)
        print(f'\n#### m = {m}\n')
        print('| (ρ,l,h,δ,s) | υ | j | κ | Δ | Typ | Begründung (Programmausgabe) |')
        print('|---|---:|---:|---:|---|---|---|')
        for r in sorted(rows, key=lambda r: (ups(r['P']), r['P'])):
            c, t = classify(m, r)
            if c == 'Z':
                continue
            P = r['P']
            cat = category(m, P, c, t)
            Ds = ','.join(str(D) for D in sorted({D for D, _, _ in r['st2']}))
            print(f'| {P} | {ups(P)} | {m-P[4]-P[0]} | {3*P[0]-P[2]} | {Ds} | {SHORT[cat]} | {de(t)} |')


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'md':
    markdown()
