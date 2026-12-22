# Außerhalb der Stufen, ungeprüft, kein Status.
"""Sum the outputs of the enumc parts: statistics and surviving colour-0 configurations."""
import re, sys
from collections import defaultdict

stats = defaultdict(lambda: defaultdict(int))
surv = defaultdict(lambda: [0, None])
for fn in sys.argv[1:]:
    for line in open(fn):
        m = re.match(r"W=(\d+) pp=\((\d+),(\d+)\) (.*)", line)
        if m:
            key = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
            for k, v in re.findall(r"(\w+)=(\d+)", m.group(4)):
                stats[key][k] += int(v)
            continue
        m = re.match(r"S=\(([\d,]+)\) surviving_items=(\d+) example (.*)", line)
        if m:
            key = (fn.split("_")[-2], m.group(1))
            surv[key][0] += int(m.group(2))
            if surv[key][1] is None:
                surv[key][1] = m.group(3)
for key in sorted(stats):
    print("w=%d pp=(%d,%d)" % key, " ".join("%s=%d" % kv for kv in stats[key].items()))
for key in sorted(surv):
    print("case", key[0], "S=(%s)" % key[1], "surviving_items=%d" % surv[key][0], "example", surv[key][1])
