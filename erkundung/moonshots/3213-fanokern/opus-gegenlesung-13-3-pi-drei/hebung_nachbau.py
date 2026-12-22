#!/usr/bin/env python3
"""Own rebuild of the lifting exclusion for (0,1,1) at pi'=3.

Input: the 26 quotient maps of N011 (rest-models.jsonl) and its 3-row register.
Own code, Python standard library only; nothing is imported from Dot's folder.

Checks, each written from the derivation in the report, not from check.py:
  H1  dimension count dim K0 + dim K1 + dim K2 = 2 kappa - j for the 3 rows
  H3  decomposition coefficients lambda, mu, nu per active key; slot options
  H5  kappa = 6, 7: scalar functional test for the two carriers
  H7  kappa = 8: index types under the common multiplier words
  H8  moving parity (0,0,1,1) in the span of the types with delta_i = 1
  loc localisation of both carriers on one left matrix (d = 4)
  cut rank of the forced paths over the four-dimensional moving block
Points of A = F2^3 are bit vectors 1..7. Normalisation of the input:
P = 1, Q = 2, U = 4, V* = 5, W* = 6.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import json, sys

BASE = Path(__file__).resolve().parent.parent / 'chatgpt-13-3-pi-drei-null-eins-eins/ref'
rows = [json.loads(l) for l in (BASE / 'rest.jsonl').read_text().splitlines() if l.strip()]
maps = [json.loads(l) for l in (BASE / 'rest-models.jsonl').read_text().splitlines() if l.strip()]
P, Q, U, VS, WS = 1, 2, 4, 5, 6
out = []
def say(*a):
    out.append(' '.join(str(x) for x in a))
def par(x):
    return bin(x).count('1') & 1
def rank2(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)
def in_span(target, vs):
    return rank2(list(vs) + [target]) == rank2(vs)

# ------------------------------------------------------------------ H1
for r in rows:
    k, j, D = r['kappa0'], r['j'], r['D']
    # normalised colour order: missing colour last, r = (r0, r1, r2)
    sig = r['width_signatures'][0]
    beta = sig[1]
    order = sorted(range(3), key=lambda c: (beta[c] != 8, c))  # visible 8,8 first, the 6 last
    rn = [r['r'][c] for c in order]
    dims = [k - x for x in rn]
    say('H1 kappa', k, 'j', j, 'D_in', D, 'r normalised', rn, 'dim K_c', dims,
        'sum', sum(dims), '2kappa-j', 2 * k - j, 'equal', sum(dims) == 2 * k - j)

# ------------------------------------------------------------------ H3
def two_point(g, a, b):
    """Coefficient of a in the unique expression g = x a + y b, a != b."""
    sol = [x for x, y in product((0, 1), repeat=2) if (a * x) ^ (b * y) == g]
    return sol[0] if len(sol) == 1 else None

def keys_of(m):
    slots = m['slot_order'][:-1]
    mp = m['map']
    chi = m['chi']
    iu = slots.index([0, U, 0])
    res = []
    for p, q, key, xb, yb in m['active_keys']:
        a0, a1, b = key & 1, key >> 1 & 1, key >> 2 & 1
        a2 = a0 ^ a1
        L = p ^ q
        assert p != U and q not in (VS, WS) and p != q
        assert a2 == 0 or L == P
        lam = two_point(a0 * P ^ b * Q, p, U)
        mu = two_point(a1 * P, q, VS)
        nu = two_point(b * Q, q, WS)
        assert None not in (lam, mu, nu)
        own = [i for i, (c, pt, _) in enumerate(slots) if pt == (p, q, L)[c]]
        opts = set()
        for sub in range(1 << len(own)):
            S = [own[t] for t in range(len(own)) if sub >> t & 1]
            xq = (mp[iu] if lam else 0)
            yq = zq = 0
            for i in S:
                c = slots[i][0]
                if c == 0: xq ^= mp[i]
                elif c == 1: yq ^= mp[i]
                else: zq ^= mp[i]
            if a2:
                zq ^= mp[-1]
            if xq ^ yq ^ zq:
                continue
            if par(xq & chi) != xb or par(yq & chi) != yb:
                continue
            word = 0
            for i in S:
                word |= 1 << i
            if a2:
                word |= 1 << len(slots)
            opts.add(word)
        assert opts
        res.append(dict(p=p, q=q, a2=a2, lam=lam, mu=mu, nu=nu, xb=xb, yb=yb, opts=sorted(opts)))
    return res

# ------------------------------------------------------------------ H5
small_left = 0
for m in maps:
    K = keys_of(m)
    kap = 16 - len(K)
    if kap == 8:
        continue
    slots = m['slot_order'][:-1]
    nslot = len(slots) + 1                     # last bit: r2
    fixed = [slots.index([0, U, 0])]
    if kap == 6:
        fixed.append(slots.index([0, 3, 0]))
    # the fixed slots together with J span X: check in X/J
    assert rank2([m['map'][i] for i in fixed]) == m['k']
    res = {}
    for name, qi in (('v', VS), ('w', WS)):
        hits = []
        for pi in range(1, 8):
            for f in range(1 << nslot):
                if any(f >> i & 1 for i in fixed):
                    continue
                ok = True
                for key in K:
                    if key['p'] == pi:
                        continue
                    want = key['mu'] if name == 'v' else key['nu']
                    if not any(par(f & o) == want for o in key['opts']):
                        ok = False
                        break
                if ok:
                    hits.append((pi, f, pi != qi))
        res[name] = hits
    lifted = bool(res['v']) and bool(res['w'])
    small_left += lifted
    say('H5 config', m['config'], 'kappa', kap, 'map', m['map'],
        'v-solutions', [(a, b) for a, b, _ in res['v']], 'w-solutions', [(a, b) for a, b, _ in res['w']],
        'both carriers possible', lifted)
say('H5 maps with kappa 6 or 7 surviving:', small_left)

# ------------------------------------------------------------------ H7, H8, loc
def span_contains_12(mask):
    return in_span(12, [t for t in range(1, 16) if mask >> t & 1])
SPAN12 = [span_contains_12(m) for m in range(1 << 16)]

big = Counter()
for m in maps:
    K = keys_of(m)
    if len(K) != 8:
        continue
    assert m['slot_order'] == [[0, U, 0], [1, U, 0], ['extra', 'r2']]
    for key in K:
        # the only option: e (slot 1) with coefficient chi(y), r2 with a2
        assert key['opts'] == [key['yb'] << 1 | key['a2'] << 2]
    # per index type (p, q, cv, cw): set of combined multiplier words lam with
    # some free (E_i, T_i) solving H7 on all keys j with p_j != p and q_j != q
    def g_of(key):
        # coefficient of e (U slot in colour 1) is chi(y); of r2 is a2
        return key['yb']
    allowed = {}
    for p, q in product(range(1, 8), repeat=2):
        if p == q:
            continue
        rel = [j for j, key in enumerate(K) if key['p'] != p and key['q'] != q]
        for cv, cw in ((0, 0), (1, 0), (0, 1)):
            if cv and q != VS: continue
            if cw and q != WS: continue
            good = set()
            for lam in range(256):
                for E, T in product((0, 1), repeat=2):
                    if all((g_of(K[j]) * E ^ K[j]['a2'] * T ^ K[j]['mu'] * cv ^ K[j]['nu'] * cw ^ (lam >> j & 1)) == 0
                           for j in rel):
                        good.add(lam)
                        break
            allowed[p, q, cv, cw] = good
    zero_ok = any(0 in allowed[p, q, cv, cw] for (p, q, cv, cw) in allowed if cv or cw)
    say('H7 config', m['config'], 'a carrier bit with both relation bits zero possible:', zero_ok)
    for d in (3, 4):
        pts = {3, 5, 6} if d == 3 else set(range(1, 8))
        passed = 0
        loc_ok = 0
        # type masks split by which relation bits the index carries
        T00 = 0
        T10 = [[0] * 256 for _ in range(8)]
        T01 = [[0] * 256 for _ in range(8)]
        T11 = [[[0] * 256 for _ in range(8)] for _ in range(8)]
        for (p, q, cv, cw), good in allowed.items():
            if p not in pts or q not in pts:
                continue
            tail = cv << 2 | cw << 3
            for lam in good:
                if lam == 0:
                    T00 |= 1 << tail
                T10[p][lam] |= 1 << (1 | tail)
                T01[q][lam] |= 1 << (2 | tail)
                T11[p][q][lam] |= 1 << (3 | tail)
        for p0, q0 in product(range(1, 8), repeat=2):
            for l0 in range(256):
                for l1 in range(256):
                    mask = T00 | T10[p0][l0] | T01[q0][l1] | T11[p0][q0][l0 ^ l1]
                    if not SPAN12[mask]:
                        continue
                    passed += 1
                    # localisation, all delta values allowed now
                    sizes = []
                    for qc, (cvb, cwb) in ((VS, (1, 0)), (WS, (0, 1))):
                        best = None
                        for sigma in ((0, 1) if qc == q0 else (0,)):
                            ps = set()
                            for p in range(1, 8):
                                if p == qc: continue
                                for k0, k1, car in product((0, 1), repeat=3):
                                    if k0 and p != p0: continue
                                    if k1 and qc != q0: continue
                                    key = (p, qc, cvb * car, cwb * car)
                                    lam = (l0 if k0 else 0) ^ (l1 if k1 else 0)
                                    if lam not in allowed[key]: continue
                                    if car ^ (sigma & k1):
                                        ps.add(p)
                            if best is None or len(ps) < best:
                                best = len(ps)
                        sizes.append(best)
                    if max(sizes) <= 1:
                        loc_ok += 1
                    big[(m['config'], d, tuple(sizes))] += 1
        say('H8 config', m['config'], 'd', d, 'cases', 49 * 65536, 'parity passes', passed,
            'both carriers on one left matrix', loc_ok)
say('loc summary', sorted(big.items()))

# ------------------------------------------------------------------ cut
# Coordinates of the moving block M ~ Z4 = <(U,0),(0,1),(0,2),(0,4)>:
# bit 0 = (U,0), bits 1..3 = second component.
def mvec(first_is_U, second):
    return (1 if first_is_U else 0) | (second << 1)
def tensor(point, right):
    # A (x) M as 12 bits: point bit a, M bit b -> bit 4a + b
    t = 0
    for a in range(3):
        if point >> a & 1:
            for b in range(4):
                if right >> b & 1:
                    t |= 1 << (4 * a + b)
    return t
def path(c0, c1, c2):
    return c0 | c1 << 12 | c2 << 24
vu, vv, vw = mvec(1, 0), mvec(0, VS), mvec(0, WS)
mins = []
for pv, pw in product(range(1, 8), repeat=2):
    if pv == VS or pw == WS:
        continue
    Xv, Zv = mvec(0, pv), mvec(0, pv ^ VS)
    Xw, Zw = mvec(0, pw), mvec(0, pw ^ WS)
    pure = [path(tensor(U, vu), 0, 0), path(0, tensor(VS, vv), 0), path(0, tensor(WS, vw), 0),
            path(tensor(pv, Xv), 0, 0), path(0, 0, tensor(pv ^ VS, Zv)),
            path(tensor(pw, Xw), 0, 0), path(0, 0, tensor(pw ^ WS, Zw))]
    defect = [path(tensor(P, vu), tensor(P, vv), 0), path(tensor(Q, vu), tensor(Q, vw), 0)]
    rp = rank2(pure)
    ra = rank2(pure + defect)
    mins.append((ra, rp, pv, pw))
say('cut pairs', len(mins), 'min rank pure', min(x[1] for x in mins), 'min rank with both defect classes',
    min(x[0] for x in mins), 'defect classes always independent mod pure:', all(x[0] == x[1] + 2 for x in mins))
say('cut Lemma S bound 64 - 12 - 45 =', 64 - 12 - 45)

sys.stdout.write('\n'.join(out) + '\n')
