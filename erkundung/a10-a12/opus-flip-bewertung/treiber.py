# Außerhalb der Stufen, ungeprüft, kein Status.
"""Runs one experiment: fgb (random K=1 vs scored) on a start point with several
seeds, 4 runs in parallel, each with a wall clock budget; writes logs and a
JSON line per run.  Usage:
  python3 treiber.py EXP START P TARGET SECONDS SEEDS "LABEL:ARGS" ["LABEL:ARGS" ...]
  SEEDS = a-b ; ARGS are passed to fgb (e.g. "-K 8 -B 1 -S 1 --naive")."""
import json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
exp, start, p, target, secs, seeds = sys.argv[1:7]
cfgs = [c.split(":", 1) for c in sys.argv[7:]]
s0, s1 = map(int, seeds.split("-"))
binp = os.path.join(HERE, "bin", "fgb" + p)
logd = os.path.join(HERE, "logs", exp); os.makedirs(logd, exist_ok=True)
hitd = os.path.join(HERE, "treffer", exp); os.makedirs(hitd, exist_ok=True)
json.dump(dict(exp=exp, start=start, p=int(p), target=int(target), budget=float(secs), seeds=seeds,
               configs=dict(cfgs)), open(os.path.join(logd, "meta.json"), "w"), indent=1)
jobs = [(lab, args, s) for s in range(s0, s1 + 1) for lab, args in cfgs]
NPAR = 4
def parse(path):
    txt = open(path).read(); hit = None
    for m in re.finditer(r"\[([0-9.]+)s\] new best r=(\d+) \(flips (\d+)", txt):
        if int(m.group(2)) <= int(target): hit = (float(m.group(1)), int(m.group(3))); break
    if "already after sweep" in txt: hit = (0.0, 0)
    e = re.search(r"end: .*best=(\d+) flips=(\d+).*time=([0-9.]+)s rate=(\d+)", txt)
    best = int(e.group(1)) if e else None
    bad = "violated=1" in txt or re.search(r"violated=[1-9]", txt) is not None
    return dict(hit=hit is not None, t=hit[0] if hit else None, flips=hit[1] if hit else None,
                best=best, total_flips=int(e.group(2)) if e else None, rate=int(e.group(4)) if e else None, violated=bad)
running = []; res = []
def reap(block):
    global running
    keep = []
    for pr, lab, args, s, lp in running:
        if block or pr.poll() is not None:
            pr.wait(); r = parse(lp); r.update(exp=exp, label=lab, args=args, seed=s, budget=float(secs), target=int(target))
            res.append(r); print(json.dumps(r), flush=True)
        else: keep.append((pr, lab, args, s, lp))
    running = keep
for lab, args, s in jobs:
    while len(running) >= NPAR:
        time.sleep(0.2); reap(False)
    lp = os.path.join(logd, "%s-s%d.log" % (lab, s))
    cmd = [binp, os.path.join(HERE, start), os.path.join(hitd, "%s-s%d" % (lab, s)), "-s", str(s), "-t", secs, "-T", target] + args.split()
    running.append((subprocess.Popen(cmd, stdout=open(lp, "w"), stderr=subprocess.STDOUT), lab, args, s, lp))
reap(True)
