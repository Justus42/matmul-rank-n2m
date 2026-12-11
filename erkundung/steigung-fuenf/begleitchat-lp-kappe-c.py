"""Sweep of the hypothetical cap |Omega| <= m + c*Delta_A in the N0+/Hasse LP.

Loads the LP rows verbatim from Appendix A of chatgpt-moonshot-hasse-paarraum.md,
adds the derived rows Hasse-pair, Hasse-rank, Hasse-dir (not the conditional H3?),
then adds the cap as (1 - x)/5 <= (c - 1)(g + u + dO + q) in units m = 1.
Also tests the row D_S <= Delta_A from the Fable M3 answer.
Run from the repository root: python3 erkundung/steigung-fuenf/begleitchat-lp-kappe-c.py
"""
import os, sys, tempfile
src = open("erkundung/steigung-fuenf/chatgpt-moonshot-hasse-paarraum.md").read()
code = src.split("```python\n", 1)[1].split("```", 1)[0].split("p=solve('BASE')")[0]
ns = {}
exec(code, ns)
A, E, row, V, linprog = ns["A"], ns["E"], ns["row"], ns["V"], ns["linprog"]
le = ns["le"]
le('Hasse-pair', s=2, EE=2, DS=-2, u=2, us=-3, nu=-2)
le('Hasse-rank', B=1, EE=1, DS=-1, u=1, us=-1)
le('Hasse-dir', eps=1, sig=1, DS=-1, u=1, us=-1)


def run(c, extra=()):
    rows = [(r, b) for _, r, b in A] + list(extra)
    if c is not None:
        rows.append((row(x=-0.2, g=-(c - 1), u=-(c - 1), dO=-(c - 1), q=-(c - 1)), -0.2))
    z = linprog(row(x=1), A_ub=[r for r, _ in rows], b_ub=[b for _, b in rows],
                A_eq=[r for _, r, _ in E], b_eq=[b for *_, b in E], bounds=(0, None), method='highs')
    assert z.success
    return (24 + z.x[0]) / 5, z.x


print("no cap: r/m =", run(None)[0])
for c in [1.5, 4/3, 1.25, 59/48, 1.2, 7/6, 1.15, 1.12, 1.1, 1.08, 1.06, 1.05, 1.04, 1.02, 1.0]:
    print(f"c={c:.4f}  r/m={run(c)[0]:.6f}")


def threshold(t, strict):
    lo, hi = 1.0, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        v = run(mid)[0]
        if (v > t + 1e-9) if strict else (v >= t - 1e-12):
            lo = mid
        else:
            hi = mid
    return lo


print("largest c giving >= 4.9:", threshold(4.9, False), " (21/20 =", 21/20, ")")
print("largest c giving > 354/73:", threshold(354/73, True), " (59/48 =", 59/48, ")")
s, x = run(1.1)
print("primal at c=1.1:", {k: round(v, 5) for k, v in zip(V, x) if v > 1e-9})
print("with D_S <= Delta_A, no cap: r/m =", run(None, [(row(DS=1, g=-1, u=-1, dO=-1, q=-1), 0)])[0])

# Gemini part 4: ceiling at Delta_A = 0, and the bypass row x >= gamma * Delta_A
z = linprog(row(x=1), A_ub=[r for _, r, _ in A], b_ub=[b for *_, b in A],
            A_eq=[r for _, r, _ in E] + [row(g=1, u=1, dO=1, q=1)], b_eq=[b for *_, b in E] + [0],
            bounds=(0, None), method='highs')
print("Delta_A = 0 forced: r/m =", (24 + z.x[0]) / 5, " (44/9 =", 44/9, ")")
for gam in [0.375, 0.5, 0.75, 1, 1.5, 2, 4]:
    print(f"x >= {gam} * Delta_A: r/m = {run(None, [(row(x=-1, g=gam, u=gam, dO=gam, q=gam), 0)])[0]:.6f}")
