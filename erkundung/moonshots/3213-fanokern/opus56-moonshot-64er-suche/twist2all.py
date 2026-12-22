"""Codimension 2 in twisted block sums with one (5k+1)-block (block widths 3..MAXW, the (5k+1)-block
of width <= PLUSW, functional pairs with sum_A c_A <= CM): the pure 66-spans of this form are the
candidate colour hulls of 64ers with theta = 2.  The (5k+1)-blocks are R_k + x_pi for an optimal block
class R_k (HK, flip-graph library, coordinate cuts) and a pure vector pi = (P (x) y) in colour c with
pi not in V_k: all pi for widths <= 6, a random sample of SAMPLE vectors for widths >= 7.  The new
blocks are grouped by the invariant (N, NK, histogram of (C, rank) of dump2 with C <= 12); one
representative per group.  Then twist2c for every partition of 13 into widths 3..10, every multiset
of optimal classes and every choice of the (5k+1)-block.  Output tw2/all.tsv, tw2/plus.json."""
import json, subprocess, itertools, collections, os, random, sys, io64
from purewalk import pure_product
from brute import path
SAMPLE = int(sys.argv[1]) if len(sys.argv) > 1 else 300
PLUSW = 5          # widths of the (5k+1)-block
MAXW = 7           # widths of all blocks
CM = 8
MAXB = 3           # at most three blocks
TLIM = 30          # seconds per twist2c run; longer runs are listed as not computed
os.makedirs('tw2', exist_ok=True)
reps = collections.defaultdict(list)
for k, v in json.load(open('lib/classes.json')).items():
    reps[json.loads(k)[0]].append(v[0])
for k, v in json.load(open('cb/classes.json')).items():
    if json.loads(k)[0] <= 7:
        reps[json.loads(k)[0]].append(v[0])
for w in (3, 4, 5):
    reps[w].append(f'hk{w}.txt')
CMLIM = 12         # combinations needing C > CMLIM are listed as not computed
os.makedirs('tw2/cache', exist_ok=True)
def d2(fn, m, cm=CM):
    out = fn[:-4] + '.d2' if cm == CM else f'tw2/cache/{fn.replace("/", "_")[:-4]}_{cm}.d2'
    if not os.path.exists(out):
        open(out, 'w').write(subprocess.run(['./hyp', str(m), fn, 'dump2', str(cm)], capture_output=True, text=True).stdout)
    return out
def width(fn):
    for line in open(fn):
        for tok in line.split():
            if tok.startswith('m='):
                return int(tok[2:])
def nk(fn):
    return int(open(fn[:-4] + '.d2').readline().split()[3])
# drop partner classes that coincide in the invariant (N, NK, full (|Act|, rank) histogram)
for w in list(reps):
    seen, keep = set(), []
    for fn in reps[w]:
        d = subprocess.run(['./hyp', str(w), fn, 'dump', '64'], capture_output=True, text=True).stdout.split('\n')
        key = (d[0], tuple(sorted(collections.Counter((bin(int(l.split()[1], 16)).count('1'), l.split()[2]) for l in d[1:] if l.strip()).items())))
        if key not in seen:
            seen.add(key); keep.append(fn)
    reps[w] = keep
for w in reps:
    for fn in reps[w]:
        d2(fn, w)
# (5k+1)-blocks
plus = {}
if os.path.exists('tw2/plus.json'):
    plus = json.load(open('tw2/plus.json'))
rnd = random.Random(2026)
for w in sorted(reps):
    if w > PLUSW:
        continue
    for fn in reps[w]:
        if fn in plus:
            continue
        m, t = io64.load_txt(fn)
        ech = {}
        for A, B, *_ in t:
            v = path(A, B, m)
            while v:
                h = v.bit_length()
                if h not in ech:
                    ech[h] = v; break
                v ^= ech[h]
        def inV(v):
            while v:
                h = v.bit_length()
                if h not in ech:
                    return False
                v ^= ech[h]
            return True
        allpi = [(c, P, y) for c in range(3) for P in range(1, 8) for y in range(1, 1 << m)]
        pis = allpi if w <= 6 else rnd.sample(allpi, SAMPLE)
        groups = {}
        n_out = 0
        for c, P, y in pis:
            A, B = pure_product(c, P, y, m)
            if inV(path(A, B, m)):
                continue
            n_out += 1
            name = f'tw2/{os.path.basename(fn)[:-4]}_p{c}_{P}_{y}.txt'
            io64.write_txt(name, m, t + [(A, B, 0)], f'{fn} plus pure product c={c} P={P} y={y}')
            d = subprocess.run(['./hyp', str(m), name, 'dump2', str(CM)], capture_output=True, text=True).stdout
            lines = d.split('\n'); head = lines[0].split()
            hist = collections.Counter((int(l.split()[2]), int(l.split()[3 + 2 * int(l.split()[3]) + 1])) for l in lines[1:] if l.strip())
            key = json.dumps([head[1], head[3], sorted(hist.items())])
            if key not in groups:
                groups[key] = name; open(name[:-4] + '.d2', 'w').write(d)
            else:
                os.remove(name)
        plus[fn] = {'tested_pi': len(pis), 'outside_V': n_out, 'groups': list(groups.values())}
        json.dump(plus, open('tw2/plus.json', 'w'), indent=0)
        print('plus-blocks', fn, 'pi', len(pis), 'outside V', n_out, 'groups', len(groups), flush=True)
if os.environ.get('PLUSONLY'):      # run.sh: only the (5k+1)-blocks, the twist2c stage is too slow
    sys.exit(0)
def parts(n, lo):
    if n == 0:
        yield []
    for p in range(lo, min(n, MAXW) + 1):
        for rest in parts(n - p, p):
            yield [p] + rest
out = open('tw2/all.tsv', 'w'); tot = 0; totnodes = 0; skipped = 0
for Pt in parts(13, 3):
    if len(Pt) > MAXB:
        out.write(f'{Pt}\tnot computed: more than {MAXB} blocks\n'); continue
    cnt = collections.Counter(Pt)
    choices = [list(itertools.combinations_with_replacement(range(len(reps[w])), c)) for w, c in sorted(cnt.items())]
    for combo in itertools.product(*choices):
        files = []
        for (w, c), idx in zip(sorted(cnt.items()), combo):
            files += [reps[w][i] for i in idx]
        for j in sorted(set(range(len(files))), key=lambda j: files[j]):
            if files[j] in files[:j] or files[j] not in plus:
                continue          # same class already used as the (5k+1)-block
            for pb in plus[files[j]]['groups']:
                blocks = files[:j] + [pb] + files[j + 1:]
                CMAX = 2 + sum(nk(b) for b in blocks)
                if CMAX > CMLIM:
                    out.write(f'{Pt}\t{" ".join(blocks)}\tnot computed CMAX={CMAX}\n'); skipped += 1
                    continue
                dfs = [d2(b, width(b), max(CM, CMAX)) for b in blocks]
                try:
                    r = subprocess.run(['./twist2c', 'perm.txt', str(CMAX)] + dfs, capture_output=True, text=True, timeout=TLIM)
                except subprocess.TimeoutExpired:
                    out.write(f'{Pt}\t{" ".join(blocks)}\tnot computed: time limit\n'); out.flush(); skipped += 1
                    continue
                last = r.stdout.strip().split('\n')[-1]
                out.write(f'{Pt}\t{" ".join(blocks)}\t{last}\n'); out.flush(); tot += 1
                totnodes += int(last.split('nodes=')[1].split()[0])
                if 'hits=0' not in last:
                    print('HIT', Pt, blocks, r.stdout[:3000], flush=True)
print('runs', tot, 'nodes', totnodes, 'not computed (CMAX > %d or time limit %d s)' % (CMLIM, TLIM), skipped)
