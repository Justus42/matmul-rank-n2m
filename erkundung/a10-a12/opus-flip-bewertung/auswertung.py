# Außerhalb der Stufen, ungeprüft, kein Status.
"""Tables from logs/<exp>/ (meta.json + one log per run).  Hit = a line
'new best r=X' with X <= target.  Median time over all seeds, misses counted as
budget (so the median is '>budget' when at most half the seeds hit).
Usage: python3 auswertung.py [EXP ...]   (default: all)"""
import json, os, re, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
def parse(path, target):
    txt = open(path).read(); hit = None
    for m in re.finditer(r"\[([0-9.]+)s\] new best r=(\d+) \(flips (\d+)", txt):
        if int(m.group(2)) <= target: hit = (float(m.group(1)), int(m.group(3))); break
    e = re.search(r"end: .*best=(\d+) flips=(\d+).*time=([0-9.]+)s rate=(\d+)", txt)
    v = re.findall(r"violated=(\d+)", txt)
    return dict(hit=hit, best=int(e.group(1)) if e else None, flips=int(e.group(2)) if e else None,
                rate=int(e.group(4)) if e else None, viol=sum(int(x) for x in v))
def med(xs, budget):
    m = statistics.median(xs)
    return (">%g" % budget) if m >= budget else "%.1f" % m
def table(exp):
    d = os.path.join(HERE, "logs", exp); meta = json.load(open(os.path.join(d, "meta.json")))
    T, B = meta["target"], meta["budget"]
    print("\n### %s: %s, Ziel %d, Budget %g s je Lauf, Seeds %s\n" % (exp, meta["start"], T, B, meta["seeds"]))
    print("| Variante | Argumente | Treffer | ≤ Ziel+1 | Medianzeit (s) | Median Flips bis Treffer | Flips/s | bester Wert (Spanne) | verletzt |")
    print("|---|---|---|---|---|---|---|---|---|")
    for lab, args in meta["configs"].items():
        runs = [parse(os.path.join(d, f), T) for f in sorted(os.listdir(d)) if re.fullmatch(re.escape(lab) + r"-s\d+\.log", f)]
        if not runs: continue
        hits = [r for r in runs if r["hit"]]
        ts = [r["hit"][0] if r["hit"] else B for r in runs]
        fl = [r["hit"][1] for r in hits]
        bests = [r["best"] for r in runs if r["best"] is not None]
        print("| %s | `%s` | %d/%d | %d/%d | %s | %s | %.2g | %s | %d |" % (
            lab, args, len(hits), len(runs), sum(1 for b in bests if b <= T + 1), len(runs), med(ts, B),
            ("%.3g" % statistics.median(fl)) if fl else "–",
            statistics.median([r["rate"] for r in runs if r["rate"]] or [0]),
            "%d–%d" % (min(bests), max(bests)) if bests else "–", sum(r["viol"] for r in runs)))
if __name__ == "__main__":
    exps = sys.argv[1:] or sorted(x for x in os.listdir(os.path.join(HERE, "logs")) if os.path.exists(os.path.join(HERE, "logs", x, "meta.json")))
    for e in exps: table(e)
