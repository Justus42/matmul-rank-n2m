"""Optimal blocks from coordinate cuts: restrictions of the binary 79er/84er/89er to w columns
(w = 3..10) whose product span has dimension 5w.  Classes by the invariant (w, N, NK, histogram of
(|Act|, rank) for |Act| <= 12).  Writes cb/w<w>_<tag>_<cols>.txt for one representative per class,
and cb/classes.json."""
import sys, itertools, subprocess, collections, json, os, io64
from cut import restrict, indep
os.makedirs('cb', exist_ok=True)
P = '/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
srcs = [('79', P + '3x2x16-r79-gf2.json'), ('84', P + '3x2x17-r84-gf2.json'), ('89', P + '3x2x18-r89-gf2.json')]
wmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
classes = {}
stat = collections.Counter()
for tag, fn in srcs:
    m, terms = io64.load_json(fn)
    for w in range(3, wmax + 1):
        for keep in itertools.combinations(range(m), w):
            k, t = restrict(m, terms, list(keep))
            sel = indep(k, t)
            stat[(tag, w, len(sel) - 5 * w)] += 1
            if len(sel) != 5 * w:
                continue
            f = f'cb/tmp.txt'; io64.write_txt(f, k, sel, f'{tag} keep {keep}')
            d = subprocess.run(['./hyp', str(k), f, 'dump', '12'], capture_output=True, text=True).stdout
            head = d.split('\n')[0].split()
            hist = collections.Counter((bin(int(l.split()[1], 16)).count('1'), int(l.split()[2])) for l in d.split('\n')[1:] if l.strip())
            key = json.dumps([w, int(head[1]), int(head[3]), sorted(hist.items())])
            if key not in classes:
                name = f'cb/w{w}_{tag}_{"-".join(map(str, keep))}'
                os.replace(f, name + '.txt'); open(name + '.dump', 'w').write(d)
                classes[key] = [name + '.txt', 1]
            else:
                classes[key][1] += 1
json.dump(classes, open('cb/classes.json', 'w'), indent=0)
print('excess histogram (source, width, span dim - 5w): count')
for k in sorted(stat):
    print(k, stat[k])
by = collections.Counter(json.loads(k)[0] for k in classes)
print('classes per width', sorted(by.items()))
for k, v in classes.items():
    kk = json.loads(k); print('w', kk[0], 'N', kk[1], 'NK', kk[2], 'count', v[1], v[0])
