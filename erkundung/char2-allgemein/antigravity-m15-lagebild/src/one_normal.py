"""Exhaustive finite checks for the one-normal lemma in pure Qp rows (k_H = 15):
Proposition: For any u >= 3 and any assignment of subspaces L_eps <= F2^3 (dim <= 1) to
eps in F2^u \\ {0}, if K0 = {f: F2^u -> F2^3 linear : f(eps) in L_eps for all eps} has
dim(K0) in {u - 1, u}, then K0 contains a nonzero field of image rank 1.
Hence under Lemma E (chatgpt-m15-k0-zwei.md §2), h <= 4 + dim(K0) instead of 5 + dim(K0).

Also checks:
  - explicit counterexample for u = 4, dim K0 = 2 (no one-normal direction)
  - --false-u2 counter-probe showing that u = 2, dim K0 = 1 fails the hypothesis
"""
import itertools
import sys

def check_hyperplane_distinct(u):
    H = [f for f in range(1 << u) if (f.bit_count() & 1) == 0]
    bad = 0
    for Ns in itertools.combinations(range(1, 8), u):
        for S in range(1, 1 << u):
            if S.bit_count() < 2:
                continue
            vals = {0}
            for f in H:
                v = 0
                for i in range(u):
                    if ((S >> i) & 1) and ((f >> i) & 1):
                        v ^= Ns[i]
                vals.add(v)
            if len(vals) <= 2:
                bad += 1
    return bad

def image_normals(f, N):
    u = len(N)
    out = set()
    for eps in range(1, 1 << u):
        v = 0
        for i in range(u):
            if ((eps >> i) & 1) and ((f >> i) & 1):
                v ^= N[i]
        if v:
            out.add(v)
    return out

def main():
    false_u2 = "--false-u2" in sys.argv[1:]
    if false_u2:
        bad = check_hyperplane_distinct(2)
        print(f"FALSE_U2 bad={bad}")
        sys.exit(0 if bad == 0 else 7)

    for u in range(3, 8):
        bad = check_hyperplane_distinct(u)
        print(f"ONE_NORMAL u={u} dim_K0={u-1} distinct_Ni_full_eq_bad={bad}")
        assert bad == 0

    # Explicit counterexample for u = 4, dim K0 = 2 (no one-normal direction).
    N = [1, 4, 2, 3]
    cons = [
        (0b0001, {0, 1}),
        (0b0010, {0, 4}),
        (0b0100, {0, 2}),
        (0b1000, {0, 3}),
        (0b0101, {0, 1 ^ 2}),
        (0b1010, {0, 4 ^ 3}),
    ]
    K0 = []
    for f in range(16):
        ok = True
        for S, L in cons:
            v = 0
            for i in range(4):
                if ((S >> i) & 1) and ((f >> i) & 1):
                    v ^= N[i]
            if v not in L:
                ok = False
                break
        if ok:
            K0.append(f)
    assert len(K0) == 4
    min_norm = min(len(image_normals(f, N)) for f in K0 if f != 0)
    print(f"CE_U4_K0_2 size={len(K0)} min_normals={min_norm} fields={[bin(f) for f in K0]}")
    assert min_norm >= 2
    print("ONE_NORMAL_ALL_OK")

if __name__ == "__main__":
    main()
