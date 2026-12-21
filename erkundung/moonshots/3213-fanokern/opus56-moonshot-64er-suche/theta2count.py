"""Stage 1 of the theta = 2 test: count the 65-spans in twisted block sums with one (5k+1)-block
(codimension-1 hits with zero functionals allowed on every block).  Classifies hits into
'plus only' (an optimal block inside the (5k+1)-block) and 'glued' (other blocks active).
usage: theta2count.py MAXW out.tsv"""
import json, subprocess, collections, itertools, sys, os
MAXW = int(sys.argv[1])
reps = collections.defaultdict(list)
for k, v in json.load(open('lib/classes.json')).items():
    reps[json.loads(k)[0]].append(v[0])
for k, v in json.load(open('cb/classes.json')).items():
    if json.loads(k)[0] <= MAXW:
        reps[json.loads(k)[0]].append(v[0])
for w in (3, 4, 5):
    reps[w].append(f'hk{w}.txt')
def width(fn):
    for line in open(fn):
        for tok in line.split():
            if tok.startswith('m='):
                return int(tok[2:])
def dump(fn):
    d = fn[:-4] + '.dump'
    if not os.path.exists(d):
        open(d, 'w').write(subprocess.run(['./hyp', str(width(fn)), fn, 'dump', '64'], capture_output=True, text=True).stdout)
    return d
# dedupe partner classes by the full codim-1 data histogram
for w in list(reps):
    seen, keep = set(), []
    for fn in reps[w]:
        L = open(dump(fn)).read().split('\n')
        key = (L[0], tuple(sorted(collections.Counter((bin(int(l.split()[1], 16)).count('1'), l.split()[2]) for l in L[1:] if l.strip()).items())))
        if key not in seen:
            seen.add(key); keep.append(fn)
    reps[w] = keep
plus = json.load(open('tw2/plus.json'))
def nk(fn):
    return int(open(dump(fn)).readline().split()[3])
def parts(n, lo):
    if n == 0:
        yield []
    for p in range(lo, min(n, MAXW) + 1):
        for rest in parts(n - p, p):
            yield [p] + rest
out = open(sys.argv[2], 'w')
tot = collections.Counter()
for Pt in parts(13, 3):
    cnt = collections.Counter(Pt)
    choices = [list(itertools.combinations_with_replacement(range(len(reps[w])), c)) for w, c in sorted(cnt.items())]
    for combo in itertools.product(*choices):
        files = []
        for (w, c), idx in zip(sorted(cnt.items()), combo):
            files += [reps[w][i] for i in idx]
        for j in range(len(files)):
            if files[j] in files[:j] or files[j] not in plus:
                continue
            for pb in plus[files[j]]['groups']:
                blocks = files[:j] + [pb] + files[j + 1:]
                U = 1 + sum(nk(b) for b in blocks)
                hf = sys.argv[2] + '.hits'
                r = subprocess.run(['./twistc', 'perm.txt', str(U)] + [dump(b) for b in blocks], capture_output=True, text=True,
                                   env=dict(os.environ, ZERO='1', HITS=hf), timeout=600)
                c = collections.Counter()
                for line in open(hf):
                    p = line.split(); act = [int(p[2 * q]) != 0 for q in range(len(blocks))]
                    c['plus only' if sum(act) == 1 else 'glued'] += 1
                last = r.stdout.strip().split('\n')[-1]
                out.write(f'{Pt}\t{" ".join(blocks)}\tplus={j}\t{last}\tplus_only={c["plus only"]}\tglued={c["glued"]}\n'); out.flush()
                tot['runs'] += 1; tot['plus only'] += c['plus only']; tot['glued'] += c['glued']
print(dict(tot))
