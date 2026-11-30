#!/usr/bin/env python3
"""S10-07: summarise the JSON lines of hk_invarianten.py per file.

For every file: which values are the same for all seeds, which differ.
Usage: python3 -I erkundung/s10-07/zusammenfassung.py OUTPUT.jsonl...
"""
import json
import sys
from collections import OrderedDict

SEED_DEP = ("seed", "range", "tries", "FE", "fibres")

rows = OrderedDict()
for path in sys.argv[1:]:
    for line in open(path):
        x = json.loads(line)
        rows.setdefault(x["file"], []).append(x)

viol = 0
for f, xs in rows.items():
    keys = [k for k in xs[0] if k not in SEED_DEP]
    var = [k for k in keys if len({json.dumps(x[k]) for x in xs}) > 1]
    x = xs[0]
    print(f"{f}  ({len(xs)} runs; seeds/ranges {sorted({(y['range'], y['seed']) for y in xs})})")
    print(f"  n={x['n']} m={x['m']} r={x['r']} alpha {x['profile_alpha']} beta {x['profile_beta']}"
          f" w {x['profile_w']} sum rk alpha={x['sum_rk_alpha']} |Y|={x['Y']} |Omega|={x['Omega']}")
    print(f"  dim J*P_d = {x['hilbert_J']}   dim K'*P_d = {x['hilbert_Kp']}")
    print(f"  e={x['e']} delta={x['delta']} eta={x['eta']} dim D_N={x['dimDN']} dim V_0={x['dimV0']}"
          f"  J*P_1=K': {x['JP1_eq_Kp']}  K^Om in K'': {x['KOmega_in_Kpp']}"
          f"  dim K' cap K^Om={x['dim_Kp_cap_KOmega']}")
    fe = sum(1 for y in xs if y["FE"])
    print(f"  (FE) holds in {fe} of {len(xs)} runs; fibres per run: {sorted({y['fibres'] for y in xs})}")
    a_ok = all(y["lemmaA_dimV0_le_2e"] for y in xs)
    b_ok = all(y["ineqB_e_le_2delta_2eta"] for y in xs)
    b_fe = all(y["ineqB_e_le_2delta_2eta"] for y in xs if y["FE"])
    print(f"  dim V_0 <= 2e in all runs: {a_ok};  e <= 2delta+2eta in all runs: {b_ok}"
          f" (in runs with (FE): {b_fe})")
    print(f"  values differing between runs (besides FE, fibres): {var or 'none'}")
    viol += (not a_ok) + (not b_ok) + len(var)
print(f"files={len(rows)} problems={viol}")
