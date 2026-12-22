"""Einerquotient (K13 par. 5), recomputed from the E13 data.

Entries: (surviving signature, model with I = e_i and R = U, selected key set).
c* = the canonical colour with beta_c - r_c = 1.  P* runs over the four points
outside <P1, P2>.  The six package bits rbar_ic (i = 1, 2; c = 0, 1, 2) are free
except for the carrier bits:
  colour 2: rbar_12 = rbar_22 = ubar, ubar = 1 only if c* = 2 and P* = U;
  colour 1: rbar_{i0,1} = vbar (I = e_{i0}), vbar = 1 only if c* = 1 and P* = D = P_{i0} + U.
Key test: every selected key (p, q, a, b) needs a right bit pair (x, y) with
  l_c rho_c + sum_i t_{c,i} P_i rbar_ic  in  Bbar_c   for c = 0, 1, 2,
where rho = (x, y, x+y), Bbar_{c*} = <P*>, Bbar_c = 0 otherwise.
The projected-dimension filter of K13 (dim Vbar >= 3) is reported but not used
for the final count.
"""
from itertools import combinations

from common import Basis, load_jsonl, repo_path


def path_dim(P1, P2, cstar, Pstar, rb):
    """dim Vbar: projected pure path plus the six projected package paths."""
    Pi = {1: P1, 2: P2}
    vbar = Basis()
    pure = [0, 0, 0]
    pure[cstar] = Pstar
    vbar.add(pure[0] | (pure[1] << 3) | (pure[2] << 6))
    for i in (1, 2):
        v = [Pi[i] if rb[(i, c)] else 0 for c in range(3)]
        vbar.add(v[0] | (v[1] << 3))
        vbar.add(v[0] | (v[2] << 6))
        vbar.add((v[1] << 3) | (v[2] << 6))
    return vbar.rank


def key_ok(P1, P2, cstar, Pstar, rb, key):
    Pi = {1: P1, 2: P2}
    p, q, a, b = key
    ell = (p, q, p ^ q)
    tt = (a, b, a ^ b)
    for x in (0, 1):
        for y in (0, 1):
            rho = (x, y, x ^ y)
            good = True
            for c in range(3):
                val = ell[c] if rho[c] else 0
                for i in (1, 2):
                    if (tt[c] >> (i - 1)) & 1 and rb[(i, c)]:
                        val ^= Pi[i]
                if val not in ((0, Pstar) if c == cstar else (0,)):
                    good = False
                    break
            if good:
                return True
    return False


def label_independent(keyset):
    """(a, b) in F_2^4 independent for every fixed ordered left matrix (p, q)."""
    groups = {}
    for p, q, a, b in keyset:
        groups.setdefault((p, q), []).append(a | (b << 2))
    return all(Basis(v).rank == len(v) for v in groups.values())


def main():
    models = {m["id"]: m for m in load_jsonl(repo_path("chatgpt-13-3-klassen-elf-bis-dreizehn", "ref", "models.jsonl"))}
    sigs = load_jsonl(repo_path("chatgpt-13-3-klassen-elf-bis-dreizehn", "ref", "surviving-signatures.jsonl"))

    def is_other(m):
        U = m["carrier_point"]
        return m["I"][1] in (1, 2) and m["R"][1] == U

    entries = []
    rows_seen = set()
    for s in sigs:
        rk = s["row_key"]
        r_orig, beta_orig = s["signature"][0], s["signature"][1]
        c2o = s["canonical_color_to_original"]
        for sel in s["selected_model_keys"]:
            m = models[sel["id"]]
            if not is_other(m):
                continue
            rows_seen.add((rk["kappa0"], rk["j"], rk["D"]))
            deficits = [beta_orig[c2o[c]] - r_orig[c2o[c]] for c in range(3)]
            entries.append((s, m, [tuple(m["keys"][i]) for i in sel["key_indices"]], deficits))
    print(f"entries with I = e_i, R = U: {len(entries)}; rows (kappa0, j, D_in): {sorted(rows_seen)}")
    print(f"deficit vectors beta_c - r_c (canonical): {sorted(set(tuple(e[3]) for e in entries))}")

    total = carrier_ok = dim_ok = keys_ok = keys_ok_nodim = 0
    for s, m, keys, deficits in entries:
        assert sorted(deficits) == [0, 0, 1]
        cstar = deficits.index(1)
        P1, P2, U = m["P"], m["Q"], m["carrier_point"]
        i0 = m["I"][1]                      # 1 or 2
        Pi0 = P1 if i0 == 1 else P2
        Dpt = Pi0 ^ U
        outside = [x for x in range(1, 8) if x not in (P1, P2, P1 ^ P2)]
        for Pstar in outside:
            for bits in range(64):
                total += 1
                rb = {(i, c): (bits >> (3 * (i - 1) + c)) & 1 for i in (1, 2) for c in range(3)}
                ub = rb[(1, 2)]
                if rb[(2, 2)] != ub:
                    continue
                if ub and not (cstar == 2 and Pstar == U):
                    continue
                vb = rb[(i0, 1)]
                if vb and not (cstar == 1 and Pstar == Dpt):
                    continue
                carrier_ok += 1
                dimok = path_dim(P1, P2, cstar, Pstar, rb) >= 3
                dim_ok += dimok

                if all(key_ok(P1, P2, cstar, Pstar, rb, k) for k in keys):
                    keys_ok_nodim += 1
                    keys_ok += dimok
    print(f"P* and package bit assignments: {total}")
    print(f"carrier bits compatible: {carrier_ok}")
    print(f"projected path dimension >= 3 (product span >= 6): {dim_ok}")
    print(f"all selected keys realisable, with dimension filter: {keys_ok}")
    print(f"all selected keys realisable, without dimension filter: {keys_ok_nodim}")

    # Robustness: all eight models, every colour c*, all nine generous keys,
    # only the label independence at a fixed left matrix (E13 par. 4.1) as subset filter.
    best = 0
    survivors = []
    for m in models.values():
        if not is_other(m):
            continue
        P1, P2, U = m["P"], m["Q"], m["carrier_point"]
        i0 = m["I"][1]
        Dpt = (P1 if i0 == 1 else P2) ^ U
        keys = [tuple(k) for k in m["keys"]]
        for cstar in range(3):
            for Pstar in [x for x in range(1, 8) if x not in (P1, P2, P1 ^ P2)]:
                for bits in range(64):
                    rb = {(i, c): (bits >> (3 * (i - 1) + c)) & 1 for i in (1, 2) for c in range(3)}
                    if rb[(1, 2)] != rb[(2, 2)]:
                        continue
                    if rb[(1, 2)] and not (cstar == 2 and Pstar == U):
                        continue
                    if rb[(i0, 1)] and not (cstar == 1 and Pstar == Dpt):
                        continue
                    if path_dim(P1, P2, cstar, Pstar, rb) < 3:
                        continue
                    good = [k for k in keys if key_ok(P1, P2, cstar, Pstar, rb, k)]
                    best = max(best, len(good))
                    for sub in combinations(good, 8):
                        if label_independent(sub):
                            survivors.append((m["id"], cstar, Pstar, bits))
    print(f"robustness: eight models, any c*, all nine keys: at most {best} realisable keys (8 needed)")
    print(f"robustness: eight-sets of realisable keys with independent labels per left matrix: {len(survivors)}")


if __name__ == "__main__":
    main()
