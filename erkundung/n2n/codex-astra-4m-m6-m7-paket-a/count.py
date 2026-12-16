"""Enumerate necessary conditions, not decompositions. Python 3.10+."""
import ast
import re
from collections import Counter
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "opus-vorsortierung-4m-m6-m7/ausgabe.txt"


def possible(m, L, cap, kernel, n=4):
    # L is an upper bound after projection. Use the actual dimension ell.
    for ell in range(L + 1):
        g = (n - 1) * m - ell
        for d in range(1, min(m, cap, ell) + 1):
            for k in range(min(kernel, ell - d) + 1):
                if g > (n - 1) * d - k:
                    continue
                if k == 0 and g > d:
                    continue
                if n == 4:
                    u = max(1, (ell - 1) // 2 - 1)
                    if k == 1 and g > d + u:
                        continue
                    if k == 2 and g > max(2*d, d+4, d+2*u+1, d+(ell-1)//2+1):
                        continue
                    if m == 2 and g > 2:
                        continue
                return True
    return False


def test(m, profile, delta, gamma, q, t):
    rho, l, h, defect, s = profile
    k = l - rho
    if not delta and defect and m == 6:
        return "T"
    # First test without projection, then use the forced fibre if available.
    ranks = [1] if (k, t) == (2, 1) else range(1, 5) if (k, t) == (3, 2) else []
    upper = l-q-2 if gamma else 2 if delta else 0
    if gamma and (k, t) == (2, 1):
        # A fixed block decreases the slice dimension by two.
        # A moving block gives two full blocks in the hull.
        for e in range(2, upper+1):
            if possible(m-2, l+e-6, m-2, e-2):
                return "?"
        upper -= 2
    for e in ([0] if not delta else range(1, upper+1)):
        if not possible(m, l+e, min(m, rho+e)-defect, k+e):
            continue
        if not ranks:
            return "?"
        for r in ranks:
            loss = 3*r - r*(r-1)//2
            # Pair defect is one for rank four. A fixed line removes only two.
            if possible(m-r, l+e-loss, m-r, e + (r == 4) + (k == 3 and r == 1)):
                return "?"
    if gamma:
        # Three-dimensional slice, including the fixed line alternative.
        if possible(m, l-2, rho, l, 3):
            if not ranks or list(ranks) != [1] or possible(m-1, l-4, rho, l, 3):
                return "V?"
    return "F" if ranks else "Z"


def states():
    for line in source.read_text(encoding="utf-8").splitlines():
        if line.startswith("===="):
            m = int(line.split("m = ")[1][0])
        if line.startswith("(") and " ts=" in line:
            profile = ast.literal_eval(line.split(" j=")[0])
            ts = ast.literal_eval(re.search(r"ts=(\[.*?\])", line)[1])
        if line.startswith("    D"):
            state = line
        if re.match(r" +-> \(.\) (K0:|K1-|S1-c:)", line):
            delta, gamma = int(state[5]), int(state[7])
            branches = ast.literal_eval(state.split("surv(q,t)=")[1].split(" dimS")[0]) if delta else [(0,t) for t in ts]
            yield m, profile, delta, gamma, branches


counts = Counter()
for m, profile, delta, gamma, branches in states():
    results = {(q,t): test(m, profile, delta, gamma, q, t) for q,t in branches}
    status = "open" if any("?" in value for value in results.values()) else "out"
    counts[m, status] += 1
    print(m, profile, f"D{delta}g{gamma}", status, " ".join(
        f"q{q}t{t}={results[q,t]}" for q,t in branches))
for m, total in [(6,27), (7,11)]:
    assert counts[m,"out"] + counts[m,"open"] == total
    print(m, "out", counts[m,"out"], "open", counts[m,"open"])
