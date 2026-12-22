"""Run 3: the colour quotient inequality on the rest register of pi' = 4.

Input: chatgpt-13-3-pi-vier-rest/ref/rest-general.jsonl (71 rows).  A width
signature is [inactive widths, beta, w, mask, models].  For a colour a with
beta_a = 5 and the other colours b, c the report shows 2 what_c + beta_b >= 24.
If both small colours have beta = 5, the third colour has what = w (report,
section 5).  So the signatures with beta = (5, 5, 11) up to order and w = 9 in
the large colour are empty.  The run also lists, for every signature class,
the excess e_c = 3 what_c - beta_c - 16 for the possible values of t_c.
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "chatgpt-13-3-pi-vier-rest" / "ref" / "rest-general.jsonl"


def falls(beta, w):
    """Signature excluded by the inequality (both five-colours rigid, t = 0 in the third)."""
    small = [c for c in range(3) if beta[c] == 5]
    if len(small) != 2:
        return False
    big = 3 - sum(small)
    for a in small:
        b = [c for c in small if c != a][0]
        if 2 * w[big] + beta[b] < 24:
            return True
    return False


def t_range(beta, w):
    """Possible t_c (0..2) from 3 (w_c + t_c) >= 16 + beta_c."""
    return [t for t in range(3) if 3 * (w + t) >= 16 + beta and w + t <= beta + 2]


def main():
    rows = [json.loads(line) for line in SRC.read_text().splitlines() if line.strip()]
    before = after = 0
    per_kappa = Counter()
    gone_rows = 0
    classes_before, classes_after = set(), set()
    out = []
    for row in rows:
        keep = []
        for sig in row["width_signatures"]:
            beta, w = sig[1], sig[2]
            classes_before.add((tuple(beta), tuple(w)))
            if falls(beta, w):
                per_kappa[row["kappa0"]] += 1
            else:
                keep.append(sig)
                classes_after.add((tuple(beta), tuple(w)))
        before += len(row["width_signatures"])
        after += len(keep)
        if not keep:
            gone_rows += 1
        new = dict(row)
        new["width_signatures"] = keep
        out.append(new)
    (HERE / "rest-nach-farbquotient.jsonl").write_text(
        "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in out))
    print(f"rows: {len(rows)}, rows without signature after the filter: {gone_rows}")
    print(f"width signatures: {before} -> {after}")
    print(f"signature classes (beta, w): {len(classes_before)} -> {len(classes_after)}")
    print("removed signatures by kappa0:", dict(sorted(per_kappa.items())))
    print("classes (beta sorted, w in the same order) with possible t_c and excess e_c:")
    seen = set()
    for beta, w in sorted(classes_after):
        key = tuple(sorted(zip(beta, w)))
        if key in seen:
            continue
        seen.add(key)
        info = []
        for b, ww in key:
            ts = t_range(b, ww)
            info.append(f"beta={b} w={ww} t in {ts} e in {[3 * (ww + t) - b - 16 for t in ts]}")
        print("   " + " | ".join(info))
    print(f"classes up to colour order after the filter: {len(seen)}")


if __name__ == "__main__":
    main()
