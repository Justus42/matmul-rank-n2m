"""Carrier condition (4) of F5 par. 4.2, solved independently for all 148 models.

For a colour c in {1, 2} the unknown binary map h is described on formal right
generators: one sum u_g per allowed nonzero role g = (a, d) (value h(u_g) = d * s_g),
the new direction y if t = 1 (value h(y) in A, free), and the wedge bit eps.
Linear constraints:
    D ^ h(r_*) = 0                         (only d = 1, extra pure tensor D (x) r_*)
    P_i ^ h(r_i) = eps (P_i ^ U),  i = 1, 2
with r_* = sum a_g[0] u_g, r_i = sum a_g[i] u_g + n_i y.
We look for ONE fixed combination v of the formal generators with h(v) = eps U
on the whole solution space.  Applied to h_1, h_2, h_3, phi_0, phi_1 this gives (4).

Allowed roles are derived here from the label set L of the model:
  d = 0: role (a, d) allowed iff a_1 t_1 P_1 + a_2 t_2 P_2 lies in <P, d> for every
         (P, t) of L with t != 0 (otherwise the role would delete (P, t)).
  d = 1: (class 9, colour (8,7)) only the representative (P1+P2, 3) is used, for
         every extra point D and every coefficient k of the extra pure tensor
         (variant "per k", as in F5) and with both k admitted ("union", larger).
"""
import os
import random

from common import POINTS, HERE, cross, load_jsonl, nullspace, solve
from normalen import carrier as find_U, normal_solutions

WIDTHS = {7: [(5, 5), (7, 7), (9, 9)], 9: [(5, 5), (8, 7), (8, 8)], 10: [(5, 5), (8, 8), (8, 8)]}


def roles_d0(P1, P2, L):
    out = []
    for a in (1, 2, 3):
        for d in POINTS:
            if all(((P1 if (a & 1) and (t & 1) else 0) ^ (P2 if (a & 2) and (t & 2) else 0))
                   in (0, P, d, P ^ d) for P, t in L if t):
                out.append(((a << 1), d))      # stored as 3-bit a: bit0 extra, bit1 pkg1, bit2 pkg2
    return out


def roles_d1(P1, P2, D, ks):
    """Roles (a in F_2^3, d) compatible with the representative (P1+P2, label 3) for some k in ks."""
    P = P1 ^ P2
    out = []
    for a in range(1, 8):
        for d in POINTS:
            for k in ks:
                F = (D if (a & 1) and k else 0) ^ (P1 if a & 2 else 0) ^ (P2 if a & 4 else 0)
                if F in (0, P, d, P ^ d):
                    out.append((a, d))
                    break
    return out


def carrier(P1, P2, U, roles, t, n, D):
    """Return (ok, combination) for the formal system; combination = (role mask, c_y)."""
    nr = len(roles)
    iy = nr                     # h(y): 3 unknowns
    ieps = nr + (3 if t == 1 else 0)
    nv = ieps + 1
    n1, n2 = n & 1, (n >> 1) & 1

    def expr_rows(Pw, coeff_index, ny, eps_vec):
        """rows of cross(Pw, sum_g a_g[idx] d_g s_g + ny h(y)) + eps * eps_vec = 0."""
        rows = [0, 0, 0]
        for g, (a, d) in enumerate(roles):
            if (a >> coeff_index) & 1:
                cv = cross(Pw, d)
                for b in range(3):
                    if (cv >> b) & 1:
                        rows[b] |= 1 << g
        if ny:
            for k in range(3):
                cv = cross(Pw, 1 << k)
                for b in range(3):
                    if (cv >> b) & 1:
                        rows[b] |= 1 << (iy + k)
        for b in range(3):
            if (eps_vec >> b) & 1:
                rows[b] |= 1 << ieps
        return rows

    eqs = []
    if D is not None:
        eqs += expr_rows(D, 0, 0, 0)
    eqs += expr_rows(P1, 1, n1, cross(P1, U))
    eqs += expr_rows(P2, 2, n2, cross(P2, U))
    sols = nullspace([r for r in eqs if r], nv)

    def values(x):
        vals = []
        for g, (a, d) in enumerate(roles):
            vals.append(d if (x >> g) & 1 else 0)
        if t == 1:
            vals.append((x >> iy) & 7)
        eps = (x >> ieps) & 1
        return vals, (U if eps else 0)

    ng = nr + (1 if t == 1 else 0)
    rows, rhs = [], []
    for x in sols:
        vals, target = values(x)
        for b in range(3):
            r = 0
            for g in range(ng):
                if (vals[g] >> b) & 1:
                    r |= 1 << g
            rows.append(r)
            rhs.append((target >> b) & 1)
    c = solve(rows, rhs, ng)
    if c is None:
        return False, None, len(sols)
    # confirmation on the basis and on 64 pseudo-random combinations (identity is linear)
    rng = random.Random(len(sols) * 7919 + nv)
    combs = [1 << k for k in range(len(sols))] + [rng.getrandbits(len(sols)) for _ in range(64)]
    for comb in combs:
        x = 0
        for k, s in enumerate(sols):
            if (comb >> k) & 1:
                x ^= s
        vals, target = values(x)
        acc = 0
        for g in range(ng):
            if (c >> g) & 1:
                acc ^= vals[g]
        assert acc == target
    return True, c, len(sols)


def describe(roles, t, c):
    # role written as u(a1 a2, d) with the package bits a1, a2; "+x" marks a coefficient
    # in the extra pure right r_* (only d = 1)
    parts = [f"u({(a >> 1) & 1}{(a >> 2) & 1}{'+x' if a & 1 else ''},{d})"
             for g, (a, d) in enumerate(roles) if (c >> g) & 1]
    if t == 1 and (c >> len(roles)) & 1:
        parts.append("y")
    return " + ".join(parts) if parts else "0"


def main():
    models = load_jsonl(os.path.join(HERE, "eingabe", "models-stage1.jsonl"))
    tally = {}
    spotlight = {}
    for m in models:
        P1, P2 = m["P"], m["Q"]
        Ls = [[tuple(x) for x in loc["labels"]] for loc in m["local"]]
        U = find_U(P1, P2, normal_solutions(Ls))
        for c in (1, 2):
            beta, w = WIDTHS[m["cls"]][c]
            t, n = m["t"][c], m["local"][c]["n"]
            if beta == w:
                variants = [("d=0", None, roles_d0(P1, P2, Ls[c]))]
            else:
                assert beta - w == 1 and t == 1 and n == 3 and (P1 ^ P2, 3) in Ls[c]
                variants = []
                for D in POINTS:
                    for ks, nm in (((0,), "k=0"), ((1,), "k=1"), ((0, 1), "k=0/1")):
                        variants.append((f"D={D} {nm}", D, roles_d1(P1, P2, D, ks)))
            for name, D, roles in variants:
                ok, comb, dim = carrier(P1, P2, U, roles, t, n, D)
                kind = "union over k (not needed)" if name.endswith("k=0/1") else "as in F5"
                tt = tally.setdefault(kind, [0, 0, []])
                tt[0] += 1
                tt[1] += ok
                if not ok:
                    tt[2].append(f"m{m['id']}/c{c}/{name.split()[0]}")
                key = (m["cls"], tuple(m["t"]), c, D is not None)
                if key not in spotlight:
                    spotlight[key] = (m["id"], U, name, len(roles), dim, describe(roles, t, comb) if ok else "-")
    for kind in sorted(tally):
        tt = tally[kind]
        print(f"carrier systems, {kind}: solved {tt[1]} of {tt[0]}")
        if tt[2]:
            print("  unsolved:", " ".join(tt[2]))
    print("first instance per (class, t, colour):")
    for key in sorted(spotlight):
        mid, U, name, nroles, dim, desc = spotlight[key]
        print(f"  class {key[0]} t {key[1]} colour {key[2]} model {mid} U={U} {name}: "
              f"{nroles} roles, solution space dim {dim}, v = {desc}")


if __name__ == "__main__":
    main()
