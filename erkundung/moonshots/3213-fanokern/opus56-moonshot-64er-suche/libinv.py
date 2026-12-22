"""Convert library runs to 'A B C' text, check Brent, and group spans by an invariant:
(width, N generators, NK relations, multiset of (|Act|, rank Im) over all nonzero phi).
Writes lib/k<k>_s<seed>.txt and lib/classes.json (one representative file per class)."""
import glob, json, subprocess, collections, fgconv, io64, os, sys

def invariant(fn, m):
    out = subprocess.run(['./hyp', str(m), fn, 'dump', '64'], capture_output=True, text=True).stdout.split('\n')
    head = out[0].split()
    hist = collections.Counter()
    for line in out[1:]:
        if line.strip():
            p = line.split(); hist[(bin(int(p[1], 16)).count('1'), int(p[2]))] += 1
    return (m, int(head[1]), int(head[3]), tuple(sorted(hist.items())))

classes = {}
if os.path.exists('lib/classes.json'):
    classes = {tuple(json.loads(k)): v for k, v in json.load(open('lib/classes.json')).items()}
seen = {f for v in classes.values() for f in v}
for fg in sorted(glob.glob('lib/k*_s*.fg')):
    txt = fg[:-3] + '.txt'
    if txt in seen:
        continue
    m, t = fgconv.fg2abc(fg)
    if len(t) != 5 * m:
        continue
    assert io64.brent_errors(m, t) == 0, fg
    io64.write_txt(txt, m, t, 'flip graph from standard, ' + os.path.basename(fg))
    key = invariant(txt, m)
    key = (key[0], key[1], key[2], json.dumps(key[3]))
    classes.setdefault(key, []).append(txt)
json.dump({json.dumps(k): v for k, v in classes.items()}, open('lib/classes.json', 'w'), indent=0)
by = collections.Counter(k[0] for k in classes)
print('classes per width', sorted(by.items()))
for k, v in sorted(classes.items(), key=lambda kv: (kv[0][0], kv[0][2])):
    print('width', k[0], 'N', k[1], 'NK', k[2], 'files', len(v), v[0])
