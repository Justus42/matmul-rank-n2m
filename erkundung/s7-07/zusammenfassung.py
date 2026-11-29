#!/usr/bin/env python3
"""S7-07: summary of ausgabe-alle.jsonl (output of einordnung.py <dir> alle 1).

Usage: python3 -I erkundung/s7-07/zusammenfassung.py erkundung/s7-07/ausgabe-alle.jsonl
Prints counts for the conditions used in erkundung/s7-07-einordnung-gegenbeispiel.md.
"""
import json
import sys
from collections import Counter

rows = [json.loads(line) for line in open(sys.argv[1])]
skipped = [d["file"] for d in rows if "uebersprungen" in d]
rows = [d for d in rows if "uebersprungen" not in d]
c = Counter()
for d in rows:
    m, r = d["m"], d["r"]
    four = d["excess"] == 0
    c["files"] += 1
    c["profile 4m/m" if four else "profile != 4m/m"] += 1
    for key in ("SN2", "FE", "Kpp_A_module", "Theta_in_Kpp", "G06_Kr_eq_Kpp_plus_b0Kp"):
        c[key + " true"] += bool(d[key])
    c["K^Omega in K''"] += d["dim_Kpp_cap_KOmega"] == d["Om"]
    c["dim S^ = 0"] += d["dimS"] == 0
    c["dim W2 = 0"] += d["dimW2"] == 0
    c["rk L = dim Q = m"] += d["rkL"] == d["dimQ"] == m
    c["dim Theta(J30) = m"] += d["dimTheta"] == m
    c["delta = excess + eps"] += d["delta"] == d["excess"] + d["eps"]
    c["|Om| - (6m-r) = D_Y - 2 eps"] += d["Om"] - (6 * m - r) == d["D_Y"] - 2 * d["eps"]
    c["dim K'' = 3m (R1 dimension)"] += d["delta"] == 0
    c["delta = 0 <=> (4m/m and eps = 0)"] += (d["delta"] == 0) == (four and d["eps"] == 0)
    c["4m/m with eps > 0"] += four and d["eps"] > 0
    c["!= 4m/m with eps = 0"] += (not four) and d["eps"] == 0
    c["!= 4m/m with eps > 0"] += (not four) and d["eps"] > 0
for k, v in c.items():
    print(f"{k}: {v}")
print("skipped (not integer):", skipped)
