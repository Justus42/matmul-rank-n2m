"""Cross-check every open branch in the report against count.py."""
import ast
import re
from collections import Counter
from pathlib import Path
from subprocess import check_output
from sys import executable

folder = Path(__file__).resolve().parent
result = check_output([executable, "-I", folder / "count.py"])
assert result == (folder / "ausgabe.txt").read_bytes()
expected = Counter()
seen = set()
for line in result.decode().splitlines()[:-2]:
    m, profile, delta, gamma, status, branches = re.fullmatch(
        r"(\d) (\(.*\)) D(\d)g(\d) (\w+) (.*)", line
    ).groups()
    key = (int(m), ast.literal_eval(profile), int(delta), int(gamma))
    assert key not in seen
    seen.add(key)
    active = False
    for branch in branches.split():
        q, t, code = re.fullmatch(r"q(\d+)t(\d+)=(.+)", branch).groups()
        if code.endswith("?"):
            active = True
            expected[key + (int(q), int(t))] += 1
    assert active == (status == "open")
actual = Counter()
report = folder.with_suffix(".md").read_text(encoding="utf-8").split("## 7. ")[1]
for row in report.splitlines():
    if row.startswith(("| 6 ", "| 7 ")):
        m, profile, delta, gammas, qs, ts = map(str.strip, row.strip("|").split("|"))
        for gamma in gammas.split(","):
            for q in qs.replace("–", "0").split(","):
                for t in ts.split(","):
                    actual[int(m), ast.literal_eval(profile), int(delta),
                           int(gamma), int(q), int(t)] += 1
assert expected == actual and len(seen) == 38
print("distinct states:", len(seen), "open branches:", sum(actual.values()))
