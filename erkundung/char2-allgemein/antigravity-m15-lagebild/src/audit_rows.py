"""Audit all 51 rows of {15.9, 15.10} from chatgpt-m15-theta/rows.json against
all subsequent m=15 reports and this report's new results.
"""
import json
import sys
from collections import Counter

def classify(r):
    p, kh, u, do, q = r['profile'], r['kh'], r['u'], r['do'], r['q']
    D = do + q
    l0 = D - u
    if kh == 14:
        if p == '15.9':
            return 'R3e'
        return 'R3l' if D == 2 else 'R3h'
    if D == 1 and u == 0:
        return 'Q1c'
    if D == 1 and u == 1:
        return 'D1u1'
    if D >= 2 and l0 == 0:
        return 'Qp'
    return 'Qm'

def main():
    rows = json.load(open(sys.argv[1]))
    assert len(rows) == 51
    c = Counter((r['profile'], classify(r)) for r in rows)
    for k, v in sorted(c.items()):
        print(f"CLASS {k[0]} {k[1]} {v}")

    # Verify exact status counts after this report (assuming all cited reports including non-counter-read ones).
    excl_prior_all = 0
    excl_prior_gg = 0
    for r in rows:
        cls = classify(r)
        p, u, do, q = r['profile'], r['u'], r['do'], r['q']
        # Excluded in prior reports (theta, theta-zwei, theta-drei, qp-rest, u-drei, u-vier, u-vier-rest, k0-zwei)
        if cls in ('D1u1', 'R3l', 'R3e'):
            excl_prior_all += 1
        elif cls == 'R3h' and r['l0'] == 0 and r['D'] == 3:
            excl_prior_all += 1
        elif cls == 'Qp' and (p, u, do, q) in (('15.9', 2, 1, 1), ('15.10', 2, 2, 0)):
            excl_prior_all += 1
        # Counter-read full-row exclusions: only 15.10 (2,2,0) (with dim K0=1 forced)!
        if cls == 'Qp' and (p, u, do, q) == ('15.10', 2, 2, 0):
            excl_prior_gg += 1
    print(f"TOTAL_ROWS 51 EXCL_PRIOR_ALL_REPORTS {excl_prior_all} OPEN_AFTER_PRIOR {51 - excl_prior_all}")
    print(f"EXCL_FULL_ROW_GG_ONLY {excl_prior_gg}")
    assert excl_prior_all == 16 and 51 - excl_prior_all == 35
    print("AUDIT_ROWS_OK")

if __name__ == "__main__":
    main()
