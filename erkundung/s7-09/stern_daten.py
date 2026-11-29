#!/usr/bin/env python3
"""S7-09: check the inequality (*) of erkundung/s7-02-restfall-m12.md 4.3 and
erkundung/s7-06-zaehlung-k2.md section 2,

    dim K'' <= 3 dim K' - 3m + dim f_0(N),

on every public scheme for <3,2,m> that the project checkers accepted.
Exploration only, proves nothing.

Usage (from the repository root):
    python3 -I erkundung/s7-09/stern_daten.py <dir> <ergebnis.tsv> [seeds...]

<dir> is the output directory of erkundung/s7-04/gegenprobe.py (project-format
files, kept outside the repository, licence rule PROTOKOLL.md 11.3), and
<ergebnis.tsv> is the table that gegenprobe.py printed for that run.  Only
files with ring Z and checker result ANGENOMMEN are read (hk_invarianten reads
integers only).  For each file and seed the normal form is built by
analyse() from erkundung/s7-01/hk_invarianten.py (random change of basis
mod p = 2^31-1, scaling); then (*) and three side quantities are printed:

  slack  = 3 dimK' - 3m + dimN - dimK''   (must be >= 0 if (*) holds)
  low    = dimK'' - (r - dimK')            (K-24 lower bound, needs rk L = dim Q)
  excess = |Omega| - (6m - r)              (sum of ranks of alpha_t minus 6m)

Output: one tab-separated line per file and seed, then a summary.
"""
import csv
import importlib.util
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "hk", os.path.join(HERE, "..", "s7-01", "hk_invarianten.py"))
hk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hk)


def main():
    d, tsv = sys.argv[1], sys.argv[2]
    seeds = [int(s) for s in sys.argv[3:]] or [1]
    names = []
    with open(tsv) as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["ring"] == "Z" and row["pruefer"].startswith("ANGENOMMEN"):
                names.append(row)
    files = sorted(os.listdir(d))
    print("file\tseed\tm\tr\tdimJ\tdimKp\tdimN\trkL\tdimQ\tdimKpp\tslack\tlow\texcess")
    n = bad = skipped = 0
    slack_hist = {}
    tight_by_kind = {"5m": [0, 0], "other": [0, 0]}
    for f in files:
        if not f.endswith(".json"):
            continue
        for s in seeds:
            try:
                res = hk.analyse(os.path.join(d, f), random.Random(s))
            except (AssertionError, ValueError, KeyError) as e:
                skipped += 1
                print(f"{f}\t{s}\tSKIP {type(e).__name__}: {e}")
                continue
            m, r = res["m"], res["r"]
            slack = 3 * res["dimKp"] - 3 * m + res["dimN"] - res["dimKpp"]
            low = res["dimKpp"] - (r - res["dimKp"])
            excess = res["Om"] - (6 * m - r)
            n += 1
            if slack < 0:
                bad += 1
            slack_hist[slack] = slack_hist.get(slack, 0) + 1
            kind = "5m" if r == 5 * m else "other"
            tight_by_kind[kind][0] += 1
            tight_by_kind[kind][1] += (slack == 0)
            print(f"{f}\t{s}\t{m}\t{r}\t{res['dimJ']}\t{res['dimKp']}\t{res['dimN']}\t"
                  f"{res['rkL']}\t{res['dimQ']}\t{res['dimKpp']}\t{slack}\t{low}\t{excess}")
    print(f"# accepted Z files in table: {len(names)}")
    print(f"# analysed (file, seed) pairs: {n}, skipped: {skipped}")
    print(f"# (*) violated: {bad}")
    print(f"# slack histogram: {dict(sorted(slack_hist.items()))}")
    print(f"# tight (slack 0) / total: length 5m {tight_by_kind['5m'][1]}/{tight_by_kind['5m'][0]}, "
          f"other lengths {tight_by_kind['other'][1]}/{tight_by_kind['other'][0]}")


if __name__ == "__main__":
    main()
