"""Independent recount of the profile arithmetic in branch 28/36.

Reads ../zweig-28-36-pruefer/profile.csv, re-enumerates the 48 width/kernel
profiles and the 220 width/kernel/output profiles from the integer filters,
and applies
  Theorem 1  : d_j >= 5 + 2 k_j            (d_j = 13 - r_j)
  Step A     : two slack-0 colours force r_c0 + k_c0 = 5 for the third colour c0
  Step B     : two slack-0 colours and Theorem 2 force k_c0 <= sigma_c0
Only integer arithmetic; it does not check any derivation.
"""
import ast, csv
from itertools import product
from pathlib import Path

T = 5
CSV = Path(__file__).resolve().parent.parent / "zweig-28-36-pruefer" / "profile.csv"

def canon(p):
    return tuple(sorted(p))

def enumerate_profiles():
    cand = [(r, k) for k in range(0, 6) for r in range(0, 14) if T - k <= r <= 13 - 3 * k]
    out = set()
    for a, b, c in product(cand, repeat=3):
        if a[0] + b[0] + c[0] == 13 and 2 <= a[1] + b[1] + c[1] <= 5:
            out.add(canon((a, b, c)))
    return out

def enumerate_output_profiles(profiles):
    out = set()
    for p in profiles:
        for g in product(range(11), repeat=3):
            if sum(g) == 10 and all(g[j] >= 2 * p[j][1] for j in range(3)):
                out.add(canon(tuple((p[j][0], p[j][1], g[j]) for j in range(3))))
    return out

def slack(p):
    return [13 - r - (T + 2 * k) for r, k in p]

def theorem1(p):
    return all(s >= 0 for s in slack(p))

def k5_steps(p):
    s = slack(p)
    zero = [j for j in range(3) if s[j] == 0]
    if len(zero) < 2:
        return "no two slack-0 colours"
    res = []
    for c0 in range(3):
        if c0 in zero:
            continue
        r, k = p[c0]
        a_ok = (r + k == T)
        b_ok = (k <= s[c0])
        res.append((c0, r, k, s[c0], a_ok, b_ok))
    if len(zero) == 3:
        return "all slack 0"
    c0, r, k, sc, a_ok, b_ok = res[0]
    return f"c0={c0} (r,k)=({r},{k}) sigma={sc}: StepA {'passes' if a_ok else 'fails'}, StepB {'passes' if b_ok else 'fails'}"

def main():
    rows = list(csv.DictReader(open(CSV)))
    csv_prof = {int(r["ID"]): ast.literal_eval(r["(r_i,k_i)"]) for r in rows}
    enum = enumerate_profiles()
    print("profiles in csv:", len(csv_prof), " enumerated:", len(enum),
          " same set:", set(canon(p) for p in csv_prof.values()) == enum)
    outp = enumerate_output_profiles(enum)
    killed_out = [q for q in outp if not theorem1(tuple((r, k) for r, k, g in q))]
    print("output profiles:", len(outp), " emptied by Theorem 1:", len(killed_out),
          " open:", len(outp) - len(killed_out))
    byK = {}
    for i, p in sorted(csv_prof.items()):
        K = sum(k for r, k in p)
        byK.setdefault(K, []).append((i, p))
    total_killed = 0
    for K in sorted(byK, reverse=True):
        kill = [i for i, p in byK[K] if not theorem1(p)]
        keep = [i for i, p in byK[K] if theorem1(p)]
        total_killed += len(kill)
        print(f"K={K}: {len(byK[K])} profiles, Theorem 1 empties {len(kill)} {kill}, open {keep}")
        if K == 5:
            for i in keep:
                p = csv_prof[i]
                print(f"   ID {i}: {p} slack {slack(p)} -> {k5_steps(p)}")
    print("Theorem 1 empties", total_killed, "of", len(csv_prof))
    # Generic K = 5 statement: total slack is 1, so a survivor of Theorem 1 has
    # slack pattern (0,0,1); Step A needs k_c0 = 2, Step B needs k_c0 <= 1.
    for i, p in csv_prof.items():
        if sum(k for r, k in p) == 5 and theorem1(p):
            assert sorted(slack(p)) == [0, 0, 1]
            c0 = slack(p).index(1)
            r, k = p[c0]
            assert r + 2 * k == 7
            assert not (r + k == 5 and k <= 1)
    print("every K=5 survivor of Theorem 1 violates Step A or Step B")

if __name__ == "__main__":
    main()
