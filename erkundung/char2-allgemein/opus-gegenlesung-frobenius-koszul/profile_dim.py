# Independent recount: DIM1/DIM2 at r = 5m-1 with s = 0, the identities
# n = 3k+g+d+e, rho = m+k+g, and the new bound 2g <= d+e, compared against
# the table in erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md section 2.
import re, sys
from pathlib import Path
src = Path(__file__).resolve().parents[1] / "chatgpt-f2-kubik-m12-15.md"
rows = {}
for line in src.read_text().splitlines():
    mt = re.match(r"\| (1[2-5]\.\d+) \| `\((.*?)\)` \| (\d+) \| (.*?) \|", line)
    if mt:
        rows[mt.group(1)] = (tuple(map(int, mt.group(2).split(","))), int(mt.group(3)), mt.group(4).strip())
print("rows parsed", len(rows))
k = 1
for m in (13, 14, 15):
    r = 5 * m - k
    x = 5 * r - 24 * m
    # all nonnegative (v,g,d,e,h*) with DIM1, DIM2 and s = 0
    sols = []
    for g in range(0, 20):
        for d in range(0, 20):
            for e in range(0, 20):
                for v in range(0, 40):
                    h = x - v - g - 2 * d - 2 * e
                    if h < 0: continue
                    if 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h != 0: continue  # 5s = ..., s = 0
                    n = v
                    rho = m + k + g
                    dimS = 2 * m - k - g
                    assert dimS == r - 3 * m - g and rho == 3 * m - dimS
                    assert n == 3 * k + g + d + e
                    assert h == rho - 3 * n  # h* = rho - 3n + s
                    U = 6 * m - 3 * rho + n
                    assert U == 3 * m + d + e - 2 * g
                    sols.append(((v, g, d, e, h, n, 0), U, 2 * g <= d + e))
    for tup, U, ok in sols:
        ids = [i for i, (t, *_) in rows.items() if t == tup and i.startswith(str(m))]
        tag = rows[ids[0]][2] if ids else "not in table"
        print(m, tup, "upper", U, "lower", 3 * m, "survives" if ok else "EXCLUDED", ids, tag)
    # table rows with s = 0 that are not among DIM solutions
    for i, (t, K, tag) in rows.items():
        if i.startswith(str(m) + ".") and t[6] == 0:
            assert any(t == s[0] for s in sols), i
            assert K == 3 * m + t[1] + t[2], (i, K)  # dim K'' = 3m+g+d
rest = {i for i, (t, K, tag) in rows.items() if tag == "Rest"}
new = {i for i in rest if not (2 * rows[i][0][1] <= rows[i][0][2] + rows[i][0][3])}
print("Rest rows excluded by 2g<=d+e:", sorted(new, key=lambda s: tuple(map(int, s.split(".")))))
for m in (12, 13, 14, 15):
    left = sorted((i for i in rest - new if i.startswith(f"{m}.")), key=lambda s: int(s.split(".")[1]))
    print(m, "remaining Rest rows:", left)
