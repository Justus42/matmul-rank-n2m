"""E13 par. 3 regenerated: class 13, colours (6,7,8) with beta = w, pattern (2,1,0).

Own local models:
  t = 2 : only local labels (klasse14.simple_labels with I = 0);
  t = 1 : one right relation, brute-force tensors (klasse14.colour_models);
  t = 0 : two right relations; closure over roles (a, d), a in F_2^2, d a point:
          a role keeps (P, t) iff a_1 t_1 P_1 + a_2 t_2 P_2 in <P, d>,
          it keeps the dependency label t iff that value lies in <d>;
          admissible final states have no dependency label left.
Then key count (>= 8), binary normal system, and comparison with the 20 models
of E13 ref/models.jsonl.
"""
from itertools import product

from common import POINTS, load_jsonl, rank, repo_path
from klasse14 import colour_models, keys
from normalen import carrier, normal_solutions

PAIRS = [(P, t) for P in POINTS for t in (1, 2, 3)]


def t0_models(P1, P2, steps=12):
    full_L = (1 << len(PAIRS)) - 1
    roles = []
    for a in (1, 2, 3):
        for d in POINTS:
            lm = 0
            for k, (P, t) in enumerate(PAIRS):
                F = (P1 if (a & 1) and (t & 1) else 0) ^ (P2 if (a & 2) and (t & 2) else 0)
                if F in (0, P, d, P ^ d):
                    lm |= 1 << k
            dm = 0
            for t in (1, 2, 3):
                F = (P1 if (a & 1) and (t & 1) else 0) ^ (P2 if (a & 2) and (t & 2) else 0)
                if F in (0, d):
                    dm |= 1 << (t - 1)
            roles.append((lm, dm))
    states = {(full_L, 7)}
    for _ in range(steps):
        new = set(states)
        for L, D in states:
            for lm, dm in roles:
                new.add((L & lm, D & dm))
        if new == states:
            break
        states = new
    out = set()
    for L, D in states:
        if D == 0:
            out.add(frozenset(PAIRS[k] for k in range(len(PAIRS)) if (L >> k) & 1))
    return states, out


def main():
    e13 = load_jsonl(repo_path("chatgpt-13-3-klassen-elf-bis-dreizehn", "ref", "models.jsonl"))
    e13_sets = {tuple(frozenset(tuple(x) for x in L if x[1]) for L in m["point_label_sets"]) for m in e13}
    found = set()
    for P1, P2, name in ((1, 2, "distinct"), (1, 1, "equal")):
        states, L8s = t0_models(P1, P2)
        L7s = [L for _, L in colour_models(P1, P2, 1)]
        L6s = [L for _, L in colour_models(P1, P2, 2)]
        print(f"{name}: t=0 closure states {len(states)}, admissible {len(L8s)}; t=1 models {len(L7s)}; t=2 models {len(L6s)}")
        total = ge8 = 0
        ndim = {}
        for Ls in product(L6s, L7s, L8s):
            total += 1
            if len(keys(Ls)) < 8:
                continue
            ge8 += 1
            sols = normal_solutions(Ls)
            comps = set()
            for n1, n2 in sols:
                comps.update((n1, n2))
            d = rank(list(comps))
            ndim[d] = ndim.get(d, 0) + 1
            if d == 2:
                U = carrier(P1, P2, sols)
                assert U is not None and P1 != P2
                found.add(tuple(Ls))
        print(f"  (2,1,0): models {total}, >= 8 keys {ge8}, dim N: {dict(sorted(ndim.items()))}")
    print(f"dim N = 2 models: {len(found)}; identical to the 20 E13 models: {found == e13_sets}")


if __name__ == "__main__":
    main()
