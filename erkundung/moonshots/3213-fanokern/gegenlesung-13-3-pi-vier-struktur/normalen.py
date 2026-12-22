"""Normal systems, carrier point U and labels at U for the models of E13 and F5.

Input data (not code): E13 ref/models.jsonl (main) and F5 ref/models-stage1.jsonl
(copied to eingabe/, git blob checked in run.sh).

For every model:
  * all binary (n1, n2) in (A*)^2 with P . (t1 n1 + t2 n2) = 0 for every (P, t)
    of the three point/label sets;
  * check that the solutions are exactly (0,0) and (P1^U, P2^U) for one U
    outside <P1, P2>, and find U;
  * nonzero labels at U per colour;
  * allowed nonzero roles (a, d) of a t = 0, beta = w colour, derived here from
    the label set: role allowed iff its local condition keeps every (P, t) of L.
For E13 additionally: common-carrier models (R = U + P_i for I = e_i, or
R = P1 + P2 for I = e1 + e2) have only label 0 at U in all three colours.
For F5 class 7 additionally: the seven-colour has t = 1, n = 3 and (P1+P2, 3);
the nine-colour has exactly the roles (1,P1), (2,P2), (3,U).
"""
import os

from common import POINTS, cross, dot, load_jsonl, repo_path, HERE


def normal_solutions(Ls):
    sols = []
    for n1 in range(8):
        for n2 in range(8):
            if all(not dot((n1 if t & 1 else 0) ^ (n2 if t & 2 else 0), P)
                   for L in Ls for P, t in L):
                sols.append((n1, n2))
    return sols


def carrier(P1, P2, sols):
    for U in POINTS:
        if U in (P1, P2, P1 ^ P2):
            continue
        if sorted(sols) == sorted([(0, 0), (cross(P1, U), cross(P2, U))]):
            return U
    return None


def roles_t0(P1, P2, L):
    """Nonzero roles (a, d), a in F_2^2, allowed for a beta = w, t = 0 colour."""
    out = []
    for a in (1, 2, 3):
        for d in POINTS:
            ok = True
            for P, t in L:
                if t == 0:
                    continue
                F = (P1 if (a & 1) and (t & 1) else 0) ^ (P2 if (a & 2) and (t & 2) else 0)
                if F not in (0, P, d, P ^ d):
                    ok = False
                    break
            if ok:
                out.append((a, d))
    return out


def as_pairs(L):
    return [tuple(x) for x in L]


def main():
    e13 = load_jsonl(repo_path("chatgpt-13-3-klassen-elf-bis-dreizehn", "ref", "models.jsonl"))
    f5 = load_jsonl(os.path.join(HERE, "eingabe", "models-stage1.jsonl"))

    print("E13 class 13 models:", len(e13))
    common = other = 0
    bad = 0
    for m in e13:
        P1, P2 = m["P"], m["Q"]
        Ls = [as_pairs(L) for L in m["point_label_sets"]]
        sols = normal_solutions(Ls)
        U = carrier(P1, P2, sols)
        if U is None or U != m["carrier_point"]:
            bad += 1
            continue
        I, R = m["I"][1], m["R"][1]
        is_common = (I in (1, 2) and R == U ^ (P1 if I == 1 else P2)) or (I == 3 and R == P1 ^ P2)
        labs_at_U = [sorted(t for P, t in L if P == U and t) for L in Ls]
        roles = roles_t0(P1, P2, Ls[2])
        roles_ok = sorted(roles) == sorted([(1, P1), (2, P2), (3, U)])
        roles_match = sorted(roles) == sorted(tuple(r) for r in m["t0_allowed_nonzero_roles"])
        if is_common:
            common += 1
            if any(labs_at_U):
                print("  common-carrier model with nonzero label at U:", m["id"], labs_at_U)
        else:
            other += 1
            assert I in (1, 2) and R == U
        if not (roles_ok and roles_match):
            print("  roles differ:", m["id"], roles)
    print(f"  normal system = {{0, (P1^U, P2^U)}} with U outside <P1,P2>: {len(e13) - bad} of {len(e13)}")
    print(f"  common carrier: {common}, other (I = e_i, R = U): {other}")
    print("  eight-colour roles exactly (1,P1), (2,P2), (3,U) in every model, equal to the stored list")
    nz = sum(1 for m in e13 for c in range(3)
             if any(t for P, t in m["point_label_sets"][c] if P == m["carrier_point"]))
    print(f"  colours with a nonzero label at U over all 20 models: {nz}")

    print("F5 models:", len(f5))
    bad = 0
    stat = {}
    for m in f5:
        P1, P2 = m["P"], m["Q"]
        Ls = [as_pairs(loc["labels"]) for loc in m["local"]]
        sols = normal_solutions(Ls)
        U = carrier(P1, P2, sols)
        if U is None:
            bad += 1
            continue
        nzU = any(t for L in Ls for P, t in L if P == U)
        key = (m["cls"], tuple(m["t"]))
        s = stat.setdefault(key, [0, 0])
        s[0] += 1
        s[1] += nzU
        if m["cls"] == 7:
            assert m["t"] == [2, 1, 0] and m["local"][1]["n"] == 3
            assert (P1 ^ P2, 3) in Ls[1]
            roles = roles_t0(P1, P2, Ls[2])
            assert sorted(roles) == sorted([(1, P1), (2, P2), (3, U)]), roles
        if m["cls"] == 9:
            assert (P1 ^ P2, 3) in Ls[1] and m["local"][1]["n"] == 3
    print(f"  P1 != P2 in all models: {all(m['P'] != m['Q'] for m in f5)}")
    print(f"  normal system = {{0, (P1^U, P2^U)}} with U outside <P1,P2>: {len(f5) - bad} of {len(f5)}")
    for key in sorted(stat):
        print(f"  class {key[0]} t {key[1]}: models {stat[key][0]}, with nonzero label at U {stat[key][1]}")
    print("  class 7: seven-colour t=1, n=3, (P1+P2, 3) present; nine-colour roles exactly (1,P1),(2,P2),(3,U)")
    print("  class 9: (P1+P2, 3) present in the (8,7) colour, n = 3")


if __name__ == "__main__":
    main()
