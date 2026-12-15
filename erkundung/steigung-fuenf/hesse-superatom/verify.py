"""Ausserhalb der Stufen, ungeprueft, kein Status.

Exact re-check of kernels printed by hsearch (lines tagged FOUND, RAND or INIT).
For every line: recompute l, D, rk R, rk Psi, x with the Gegenprobe code and compare with the C numbers.
For FOUND lines (x = 0): build the method by Satz A, test all unit pairs (Brent equations) and, with --json DIR,
write the certificate in the repo format.
Usage: python3 verify.py [--json DIR] [--no-build] FILE...   (reads stdin if no file)
"""
import re, sys, os
from hesse_lib import Field, hesse, evaluate, algorithm, write_json

def parse(line):
    head, body = line.split('|', 1)
    tag = head.split()[0]
    nums = {k: int(v) for k, v in re.findall(r'(\w+)=(-?\d+)', head)}
    kernel = []
    for tok in body.split():
        li, tri, w = tok.split(':')
        kernel.append((int(li), tuple(int(x) for x in tri.split(',')), tuple(int(c, 16) for c in w)))
    return tag, nums, kernel

def main():
    args = sys.argv[1:]; outdir = None; build = True
    if '--json' in args: i = args.index('--json'); outdir = args[i + 1]; del args[i:i + 2]
    if '--no-build' in args: args.remove('--no-build'); build = False
    lines = []
    for f in (args or ['-']):
        lines += (sys.stdin if f == '-' else open(f)).read().splitlines()
    cache = {}; bad = 0; n = 0
    for line in lines:
        if not line.startswith(('FOUND', 'RAND', 'INIT')): continue
        tag, nums, kernel = parse(line); q = nums['q']; n += 1
        if q not in cache: F = Field(q); cache[q] = (F, hesse(F))
        F, G = cache[q]
        info, T, null = evaluate(F, G, kernel)
        same = all(info[k] == nums[k] for k in ('l', 'D', 'rkR', 'rkPsi', 'x', 'm', 'r'))
        msg = '%s q=%d l=%d: exact %s | C numbers %s' % (tag, q, info['l'], {k: info[k] for k in ('e', 'D', 'rkR', 'rkPsi', 'x', 'm', 'r', 'sigma')}, 'agree' if same else 'DIFFER')
        if not same: bad += 1
        if tag == 'FOUND' and info['x'] == 0 and build:
            prods, m, fails = algorithm(F, T, null)
            slope_ok = 11 * len(prods) < 54 * m
            msg += ' | Satz A: m=%d r=%d 5m-r=%d unit-pair failures=%d | r < 54m/11: %s' % (m, len(prods), 5 * m - len(prods), fails, slope_ok)
            if fails: bad += 1
            if outdir and not fails:
                ident = '3x2x%d-r%d-gf%d-hesse-%d' % (m, len(prods), q, n)
                write_json(F, prods, m, os.path.join(outdir, ident + '.json'), ident,
                           'Kern auf der Hesse-Konfiguration, gefunden mit hsearch; ungeprueft.')
                msg += ' | wrote ' + ident + '.json'
        print(msg)
    print('checked %d kernels, %d problems' % (n, bad))
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
