"""Twisted block sums over the library: all partitions of 13 into widths 3..10 (argument cb: with the
blocks from coordinate cuts, cutblocks.py), every multiset of
span classes per partition (one representative per invariant class of libinv.py), twistc search.
The HK schemes are added as extra classes.  Output: tw/all.tsv"""
import json, subprocess, itertools, collections, os
cls = {tuple(json.loads(k)): v for k, v in json.load(open('lib/classes.json')).items()}
reps = collections.defaultdict(list)
for k, v in cls.items():
    reps[k[0]].append((v[0], k[2]))
for w in (3, 4, 5):
    reps[w].append((f'hk{w}.txt', None))
import sys
if len(sys.argv) > 1 and sys.argv[1] == 'cb':      # add the blocks from coordinate cuts
    for k, v in json.load(open('cb/classes.json')).items():
        reps[json.loads(k)[0]].append((v[0], json.loads(k)[2]))
for w in reps:
    for fn, _ in reps[w]:
        d = fn[:-4] + '.dump'
        if not os.path.exists(d):
            open(d, 'w').write(subprocess.run(['./hyp', str(w), fn, 'dump', '64'], capture_output=True, text=True).stdout)
def nk(fn):
    return int(open(fn[:-4] + '.dump').readline().split()[3])
def parts(n, lo):
    if n == 0:
        yield []
    for p in range(lo, min(n, 10) + 1):
        for rest in parts(n - p, p):
            yield [p] + rest
os.makedirs('tw', exist_ok=True)
out = open('tw/all_cb.tsv' if len(sys.argv) > 1 else 'tw/all.tsv', 'w')
tot = 0
for P in parts(13, 3):
    if any(p not in reps for p in P):
        out.write(f'{P}\tmissing width\n'); continue
    cnt = collections.Counter(P)
    choices = [list(itertools.combinations_with_replacement(range(len(reps[w])), c)) for w, c in sorted(cnt.items())]
    for combo in itertools.product(*choices):
        files = []
        for (w, c), idx in zip(sorted(cnt.items()), combo):
            files += [reps[w][i][0] for i in idx]
        U = 1 + sum(nk(f) for f in files)
        r = subprocess.run(['./twistc', 'perm.txt', str(U)] + [f[:-4] + '.dump' for f in files], capture_output=True, text=True)
        last = r.stdout.strip().split('\n')[-1]
        out.write(f'{P}\t{" ".join(files)}\t{last}\n'); out.flush(); tot += 1
        if 'hits=0' not in last:
            print('HIT', P, files, r.stdout[:2000], flush=True)
print('combinations', tot)
