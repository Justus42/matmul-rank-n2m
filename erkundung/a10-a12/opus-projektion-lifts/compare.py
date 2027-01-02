#!/usr/bin/env python3
"""Compare the rebuild (proj.cpp, raw counting: options nosurj bothd) with the
filed outputs of the original programs.  Reads only the filed text outputs,
not the original source code.

usage: python3 -I compare.py OUTDIR
  OUTDIR/orbits.txt, OUTDIR/case1-raw.txt, OUTDIR/case2-raw.txt
"""
import re
import sys
from pathlib import Path

out = Path(sys.argv[1])
here = Path(__file__).resolve().parent
ref1 = (here / "../chatgpt-c12-gemeinsamer-lift/ausgabe.txt").read_text().splitlines()
ref2 = (here / "../chatgpt-c12-atomreste/trio.txt").read_text().splitlines()
bad = 0

def say(ok, what):
    global bad
    print(("OK   " if ok else "DIFF ") + what)
    bad += not ok

# orbit counts: lines 1-5 of both filed outputs
mine = {}
for line in (out / "orbits.txt").read_text().splitlines():
    m = re.match(r"h (\d) orbits (\d+) subspaces (\d+)", line)
    if m:
        mine[int(m[1])] = (int(m[2]), int(m[3]))
for name, ref in (("ausgabe.txt", ref1), ("trio.txt", ref2)):
    for ln in range(5):
        m = re.match(r"h (\d) spaces (\d+) orbits (\d+)", ref[ln])
        h, sp, orb = int(m[1]), int(m[2]), int(m[3])
        say(mine.get(h) == (orb, sp), f"{name} line {ln+1}: h {h} spaces {sp} orbits {orb}; rebuild {mine.get(h)}")

def counts(text):
    m = re.search(r"spaces (\d+) regular (\d+) atoms \d+ trials (\d+) rank (\d+) compatible (\d+)", text)
    return tuple(int(x) for x in m.groups())

def refcounts(line):
    m = re.match(r"spaces (\d+) regular (\d+) trials (\d+) rank (\d+) compatible (\d+)", line)
    return tuple(int(x) for x in m.groups())

t1 = (out / "case1-raw.txt").read_text()
t2 = (out / "case2-raw.txt").read_text()
say(counts(t1) == refcounts(ref1[5]), f"ausgabe.txt line 6: {ref1[5]} ; rebuild {counts(t1)}")
say(counts(t2) == refcounts(ref2[5]), f"trio.txt line 6: {ref2[5]} ; rebuild {counts(t2)}")

# survivors
s1_ref = set()
for ln in range(6, 12):
    f = ref1[ln].split()
    assert f[0] == "survivor"
    s1_ref.add((int(f[1]), int(f[2]), int(f[4]), int(f[6])))
s1 = set()
for m in re.finditer(r"survivor space 1,160 h 2 x (\d+) y (\d+) left (\d+) sig (\d+)", t1):
    s1.add(tuple(int(x) for x in m.groups()))
other1 = [l for l in t1.splitlines() if l.startswith("survivor") and "space 1,160 " not in l]
say(s1 == s1_ref and not other1, f"ausgabe.txt lines 7-12: {len(s1_ref)} survivors (x, y, left, sig); rebuild {len(s1)}, other spaces {len(other1)}")

s2_ref = set()
for ln in range(6, len(ref2)):
    f = ref2[ln].split()
    if not f or f[0] != "survivor":
        continue
    s2_ref.add((int(f[3]), int(f[4]), int(f[6]), int(f[8])))
s2 = set()
for m in re.finditer(r"survivor space 1,160 h 2 x (\d+) y (\d+) left (\d+) delta (\d+)", t2):
    s2.add(tuple(int(x) for x in m.groups()))
other2 = [l for l in t2.splitlines() if l.startswith("survivor") and "space 1,160 " not in l]
say(s2 == s2_ref and not other2, f"trio.txt lines 7-42: {len(s2_ref)} survivors (x, y, left, delta); rebuild {len(s2)}, other spaces {len(other2)}")

print("comparison", "OK" if not bad else f"FAILED ({bad})")
sys.exit(1 if bad else 0)
