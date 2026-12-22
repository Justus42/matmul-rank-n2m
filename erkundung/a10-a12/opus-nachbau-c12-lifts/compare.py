"""Compare a fresh run with the stored reference outputs (ref/) and with
the outputs of the original programs (read-only, ../chatgpt-...).

Usage: python3 -I compare.py RUN_DIR
Exit code 0 iff every per-seed line of the fresh run equals the
corresponding reference line (timings ignored) and no run reports a hit.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)


def seed_lines(fn):
    out = {}
    if not os.path.exists(fn):
        return out
    for line in open(fn):
        if line.startswith("seed "):
            key = int(line.split()[1])
            out[key] = re.sub(r"\s+\d+s\s*$", "", line.rstrip())
    return out


def hits(fn):
    if not os.path.exists(fn):
        return 0
    return sum(1 for line in open(fn) if line.startswith("HIT"))


def field(line, name):
    m = re.search(name + r" (\d+)", line)
    return int(m.group(1)) if m else None


def main(argv):
    run = argv[0]
    ok = True
    print("== fresh run against stored reference outputs ==")
    pairs = [("case1.txt", ["case1-full.txt"]),
             ("case2.txt", ["case2-block1.txt", "case2-block2.txt"]),
             ("case2-xy161.txt", ["case2-xy161-block1.txt",
                                 "case2-xy161-block2.txt"])]
    for mine, refs in pairs:
        new = seed_lines(os.path.join(run, mine))
        if not new:
            continue
        ref = {}
        for r in refs:
            ref.update(seed_lines(os.path.join(HERE, "ref", r)))
        same = sum(1 for k in new if ref.get(k) == new[k])
        missing = [k for k in new if k not in ref]
        print("%-16s seeds %3d, equal to reference %3d, not in reference %d,"
              " hits %d" % (mine, len(new), same, len(missing),
                            hits(os.path.join(run, mine))))
        if same != len(new) - len(missing) or hits(os.path.join(run, mine)):
            ok = False
    print()
    print("== stored reference outputs against the original outputs ==")
    r1 = seed_lines(os.path.join(HERE, "ref", "case1-full.txt"))
    r2 = {}
    for r in ("case2-block1.txt", "case2-block2.txt"):
        r2.update(seed_lines(os.path.join(HERE, "ref", r)))
    o1 = os.path.join(UP, "chatgpt-c12-gemeinsamer-lift", "ausgabe.txt")
    o2 = os.path.join(UP, "chatgpt-c12-atomreste", "coverage.txt")
    if os.path.exists(o1):
        txt = open(o1).read()
        m = re.search(r"bank (\d+), five-row seeds (\d+)", txt)
        last = [ln for ln in txt.splitlines() if ln.startswith("seed ")][-1]
        print("case 1 original: bank %s, seeds %s, best slots %s, best "
              "exact lift rank %s" % (m.group(1), m.group(2),
                                      field(last, "best slots"),
                                      field(last, "best exact lift rank")))
    print("case 1 own:      bank 414, seeds %d, hits %d, max compatible "
          "at full states %s, max rank at full states %s" % (
              len(r1), hits(os.path.join(HERE, "ref", "case1-full.txt")),
              max((field(v, "full-max-compatible") for v in r1.values()),
                  default=None),
              max((field(v, "full-max-rank") for v in r1.values()),
                  default=None)))
    if os.path.exists(o2):
        print("case 2 original: " + open(o2).read().strip())
    print("case 2 own:      bank 446, seeds %d, hits %d, max compatible "
          "at full states %s, max rank at full states %s" % (
              len(r2), sum(hits(os.path.join(HERE, "ref", r)) for r in
                           ("case2-block1.txt", "case2-block2.txt")),
              max((field(v, "full-max-compatible") for v in r2.values()),
                  default=None),
              max((field(v, "full-max-rank") for v in r2.values()),
                  default=None)))
    print()
    print("comparison", "OK" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
