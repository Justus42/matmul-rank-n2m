"""Independent 216-bit raw-space verification for the 9-bit signature and fixed-(P25, WP) lift.

Checks:
1. All 168 GL3(I) automorphisms preserve X', Q, every one of the 17 chi=1 types, Z, and P*.
2. For every pair of chi=1 products (o1, o2) in the same (a, b) type, o1 ^ o2 lies in Q_raw.
3. The 9-bit signature (s0, c6) is in exact bijection with (chi*N, eps(o) mod P^3) on sample P25 masks
   (including D0=32 tight mask, capI=0 masks, and capI>0 mask).
4. Exact raw 216-bit (D, S, tar_rk) matches the 9-bit signature values on representative surviving (P25, WP) pairs.
5. For every pure hyperplane P26 = ker(f) containing a sample P25, projecting a target-20 W_P yields
   a target-19 signature space of dim <= 4 modulo Ymax(P26).
6. The seven Fano squares p^2 satisfy only the single linear relation sum_{p=1}^7 p^2 = 0.
"""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent.parent
DOT = HERE.parent / "chatgpt-m15-u-vier"
sys.path.insert(0, str(DOT / "src"))
from fixed import (  # noqa: E402
    par, pe, ax, square, eps, sigsum, wof, tau, representative,
    basis, red, restricted_kernel, coordinate, raw_all,
)

MODEL_LINE = "27 3 125 6 2 3 | 32 1024 32768 | planes 0"


def build_gl3():
    out = []
    for c0 in range(1, 8):
        for c1 in range(1, 8):
            if c1 == c0:
                continue
            for c2 in range(1, 8):
                if c2 in (0, c0, c1, c0 ^ c1):
                    continue
                perm = [0] * 8
                for x in range(8):
                    y = 0
                    if x & 1:
                        y ^= c0
                    if x & 2:
                        y ^= c1
                    if x & 4:
                        y ^= c2
                    perm[x] = y
                out.append(perm)
    assert len(out) == 168
    return out


def map_eta(e, perm):
    return (e & 56) | perm[e & 7]


def map_x(x, perm):
    out = 0
    for i in range(3):
        out |= map_eta((x >> (6 * i)) & 63, perm) << (6 * i)
    return out


def map_big(raw, perm):
    out = 0
    while raw:
        idx = (raw & -raw).bit_length() - 1
        raw &= raw - 1
        jp, kz = divmod(idx, 36)
        k, z = divmod(kz, 18)
        i, e = divmod(z, 6)
        if e < 3:
            ne = perm[1 << e]
            for b in range(3):
                if ne >> b & 1:
                    out ^= 1 << (36 * jp + 18 * k + 6 * i + b)
        else:
            out ^= 1 << idx
    return out


def main():
    # Verify model appears in ref/rest.jsonl and matches the 6 open models
    rest = [json.loads(l) for l in (DOT / "ref/rest.jsonl").read_text().splitlines() if l.strip()]
    assert len(rest) == 6
    assert all(r["rep"] == 3 for r in rest)
    assert any(r["model"] == MODEL_LINE for r in rest)

    h, T, pl, L, P, A, tar = raw_all(MODEL_LINE)
    assert h == [27, 3, 125, 6, 2, 3] and T == [32, 1024, 32768] and pl == 0
    assert len(P) == 27

    # 6. Unique relation among Fano squares
    sq_vecs = [ax(p, p) for p in range(1, 8)]  # not needed; check 6-bit monomials of p^2
    # p^2 has coords p0, p1, p2, p0p1, p0p2, p1p2
    def p2_vec(p):
        p0, p1, p2 = p & 1, (p >> 1) & 1, (p >> 2) & 1
        return p0 | (p1 << 1) | (p2 << 2) | ((p0 & p1) << 3) | ((p0 & p2) << 4) | ((p1 & p2) << 5)
    p2s = [p2_vec(p) for p in range(1, 8)]
    p2_ker = restricted_kernel((p2s[i], 1 << i) for i in range(7))
    assert p2_ker == [0b1111111], f"unexpected p^2 kernel: {p2_ker}"
    print("check 6: unique Fano square relation sum_{p=1}^7 p^2 = 0 OK")

    # 1. All 168 GL3(I) automorphisms
    gl3 = build_gl3()
    def xok(b):
        return all(not par(b & t) for t in T)
    X_bas = restricted_kernel((sum(par((1 << i) & t) << j for j, t in enumerate(T)), 1 << i) for i in range(18))
    assert len(X_bas) == 15
    Q_set = {z for n, z, *_ in A if n == 0}
    C1_by_type = {}
    for n, z, p, q, e in A:
        if n:
            C1_by_type.setdefault((p, q), set()).add(z)
    assert len(C1_by_type) == 17
    Z_bas = basis(tar)
    P_bas = basis(P.values())
    for gi, perm in enumerate(gl3):
        for x in X_bas:
            assert xok(map_x(x, perm)), f"X' fail at {gi}"
        assert {map_big(z, perm) for z in Q_set} == Q_set, f"Q fail at {gi}"
        for tp, zs in C1_by_type.items():
            assert {map_big(z, perm) for z in zs} == zs, f"C1 {tp} fail at {gi}"
        for t in tar:
            assert not red(map_big(t, perm), Z_bas), f"Z fail at {gi}"
        for p in range(1, 8):
            for e in L[p]:
                if e:
                    assert not red(square(p, map_eta(e, perm)), P_bas), f"P* fail at {gi}"
    print("check 1: all 168 GL3(I) automorphisms preserve X', Q, 17 C1 types, Z, P* OK")

    # 2. Type difference closure: o1 ^ o2 in Q_raw for every pair in the same (a, b) type
    diff_pairs = 0
    for tp, zs in C1_by_type.items():
        zlist = list(zs)
        for i in range(len(zlist)):
            for j in range(i + 1, len(zlist)):
                assert (zlist[i] ^ zlist[j]) in Q_set, f"diff not in Q for {tp}"
                diff_pairs += 1
    print(f"check 2: all {diff_pairs} same-type chi=1 differences lie in Q_raw OK")

    # Build P3, co, and bsco in exact C++ order (a in 1..7, b in 1..7, e in 0..63)
    P3 = basis(w << (54 * v) for w in P.values() for v in range(3))
    co = coordinate(P)
    bs_piv = {}
    bs_pay = {}
    bs_rk = 0

    def bs_add(s):
        nonlocal bs_rk
        acc = 0
        while s:
            k = s.bit_length() - 1
            if k not in bs_piv:
                q = 1 << bs_rk
                bs_rk += 1
                bs_piv[k] = s
                bs_pay[k] = acc ^ q
                return q
            s ^= bs_piv[k]
            acc ^= bs_pay[k]
        return acc

    def bs_get(s):
        acc = 0
        while s:
            k = s.bit_length() - 1
            s ^= bs_piv[k]
            acc ^= bs_pay[k]
        return acc

    for n, z, p, q, e in sorted(A, key=lambda x: (x[2], x[3], x[4], x[0])):
        if n:
            bs_add(red(eps(z), P3) | (n << 162))
    assert bs_rk == 3

    # 3. 9-bit signature bijection on representative masks (incl. tight[0], capI=0, capI>0)
    masks = [list(map(int, l.split())) for l in (DOT / "ref/p27-remaining.txt").read_text().splitlines()]
    assert len(masks) == 368293
    tight_line = next(l for l in (DOT / "ref/p27target.out").read_text().splitlines() if l.startswith("tight ") and not l.startswith("tight unique"))
    tight0 = list(map(int, tight_line.split()[1:]))
    capI_idx = next(i for i, m in enumerate(masks) if (m[0] & m[1] & m[2] & m[3] & m[4] & m[5] & m[6]) != 1)

    def check_sig_bijection(label, m):
        N = [[]] + [[e for e in range(64) if v >> e & 1] for v in m]
        B = basis(square(p, e) for p in range(1, 8) for e in N[p])
        assert len(B) == 25
        f1, f2 = restricted_kernel((sum(par((1 << i) & co(x)) << j for j, x in enumerate(B.values())), 1 << i) for i in range(27))
        BP3 = basis(x << (54 * v) for x in B.values() for v in range(3))
        s9_to_raw = {}
        for n, z, p, q, e in A:
            ev = eps(z)
            rem_e = red(ev, P3)
            s0 = 0 if n == 0 else bs_get(rem_e | (n << 162))
            ep = ev ^ rem_e
            c6 = 0
            for v in range(3):
                u = co((ep >> (54 * v)) & ((1 << 54) - 1))
                c6 |= (par(f1 & u) | (par(f2 & u) << 1)) << (2 * v)
            s9 = s0 | (c6 << 3)
            rs = red(ev, BP3) | (n << 162)
            if s9 in s9_to_raw:
                assert s9_to_raw[s9] == rs
            else:
                s9_to_raw[s9] = rs
        assert len(set(s9_to_raw.values())) == len(s9_to_raw)
        return len(s9_to_raw)

    bij_samples = [("tight0", tight0), ("m[0]", masks[0]), ("m[4]", masks[4]), (f"capI[{capI_idx}]", masks[capI_idx]), ("m[335984]", masks[335984])]
    bij_info = [(lbl, check_sig_bijection(lbl, m)) for lbl, m in bij_samples]
    print(f"check 3: 9-bit signature bijection verified on {bij_info} OK")

    # 4. Exact raw 216-bit (D, S, tar_rk) AND 5. projection to pure P26 hyperplanes
    cases = [
        (335984, 20505888, 2107392, 8, [0, 8, 4, 12, 4, 12, 0, 8], 30, 16, 20),
        (320160, 8397088, 39856448, 12, [0, 12, 32, 44, 32, 44, 0, 12], 30, 16, 20),
        (353280, 38339584, 60016640, 32, [0, 0, 0, 0, 0, 0, 0, 0], 29, 16, 20),
        (358432, 48235520, 65699840, 32, [0, 0, 0, 0, 0, 0, 0, 0], 31, 16, 20),
        (303968, 51840032, 102172672, 32, [0, 0, 0, 0, 2, 2, 2, 2], 31, 16, 20),
        (354752, 111158272, 112723968, 4, [0, 0, 4, 4, 0, 0, 4, 4], 31, 16, 20),
    ]
    p26_checked = 0
    for idx, f1, f2, q0, wmap, exp_D, exp_S, exp_t in cases:
        m = masks[idx]
        N = [[]] + [[e for e in range(64) if v >> e & 1] for v in m]
        B = basis(square(p, e) for p in range(1, 8) for e in N[p])
        assert len(B) == 25
        assert all(not par(f1 & co(x)) and not par(f2 & co(x)) for x in B.values())
        BP3 = basis(x << (54 * v) for x in B.values() for v in range(3))
        Y = []
        for p in range(1, 8):
            for e in N[p]:
                for v in range(3):
                    Y.append(representative(p, v, e))
                    Y.append(tau(square(p, e)))
        YB = basis(Y)
        chosen = []
        chosen_s9 = set()
        for n, z, p, q, e in A:
            ev = eps(z)
            rem_e = red(ev, P3)
            s0 = 0 if n == 0 else bs_get(rem_e | (n << 162))
            ep = ev ^ rem_e
            c6 = 0
            for v in range(3):
                u = co((ep >> (54 * v)) & ((1 << 54) - 1))
                c6 |= (par(f1 & u) | (par(f2 & u) << 1)) << (2 * v)
            r = c6 ^ wmap[s0]
            if r == 0 or r == q0:
                chosen.append((red(ev, BP3) | (n << 162), z))
                chosen_s9.add(s0 | (c6 << 3))
        P0 = basis(restricted_kernel(chosen))
        E0 = basis(eps(x) for x in P0.values())
        S = len(basis(sigsum(e) for e in E0.values()))
        W0 = basis(wof(x) for x in restricted_kernel((eps(x), x) for x in P0.values()))
        D = len(basis(list(B.values()) + list(W0.values())))
        R = basis(red(z, YB) for _, z in chosen)
        tar_rk = 20 - len(basis(red(red(t, YB), R) for t in tar))
        assert (D, S, tar_rk) == (exp_D, exp_S, exp_t), f"m[{idx}] got {(D, S, tar_rk)} expected {(exp_D, exp_S, exp_t)}"
        assert len(basis(chosen_s9)) <= 4

        # Check projection to every pure P26 = ker(fi) containing P25
        for fi in (f1, f2, f1 ^ f2):
            NH = [[]] + [[e for e in L[p] if not par(fi & co(square(p, e)))] for p in range(1, 8)]
            BH = basis(square(p, e) for p in range(1, 8) for e in NH[p])
            if len(BH) != 26:
                continue
            YH = []
            for p in range(1, 8):
                for e in NH[p]:
                    for v in range(3):
                        YH.append(representative(p, v, e))
                        YH.append(tau(square(p, e)))
            YHB = basis(YH)
            RH = basis(red(z, YHB) for _, z in chosen)
            tar_h = 19 - len(basis(red(red(t, YHB), RH) for t in tar))
            assert tar_h == 19, f"P26 projection failed for m[{idx}] fi={fi}: {tar_h}"
            p26_checked += 1

    print(f"check 4: all 6 representative (P25, WP) pairs match raw 216-bit (D, S, tar_rk) OK")
    print(f"check 5: all {p26_checked} pure P26 projections cover target rank 19 OK")


if __name__ == "__main__":
    main()
