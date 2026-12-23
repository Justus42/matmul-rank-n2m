# Compares the table of Dot's image.cpp with part A of check.rs, line by line.
import re, sys
dot = open(sys.argv[1]).read().splitlines()
own = open(sys.argv[2]).read().splitlines()
d = {}
for l in dot:
    mm = re.match(r"wall (\d) image (\d) cases (\d+) mixed3 (\d+) max (\d+) hist(.*)", l)
    if mm:
        e, j, c, m3, mx, h = mm.groups()
        d[(int(e), int(j))] = (int(c), int(m3), h.split())
o = {}
for l in own:
    mm = re.match(r"\[A\] W0 in image: (\d) j=(\d) spaces (\d+) .*mixed-rank-3 (\d+) max \S+ bound \S+ hist(.*)", l)
    if mm:
        e, j, c, m3, h = mm.groups()
        o[(int(e), int(j))] = (int(c), int(m3), h.split())
assert d.keys() == o.keys(), (d.keys(), o.keys())
for k in sorted(d):
    assert d[k] == o[k], (k, d[k], o[k])
print("Dot's image.cpp and check.rs part A agree in all %d rows (counts, mixed-rank-3 counts, rank histograms)" % len(d))
