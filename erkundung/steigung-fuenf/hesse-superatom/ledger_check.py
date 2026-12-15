"""Ausserhalb der Stufen, ungeprueft, kein Status.

Places the known kernels S+S, F27 and F40 on the Hesse configuration over GF(p), p = 2^31 - 1 (p = 1 mod 3, so the
field contains the cube roots of unity), builds the methods by Satz A, tests all unit pairs (Brent equations) and
writes them as JSON into OUTDIR. Then erkundung/grundfragen-programme/kernel_ledger.py is run on these files
(it works modulo the same p). The JSON files are intermediate results and are not meant for the repo.
Usage: python3 ledger_check.py OUTDIR
"""
import os, subprocess, sys
from hesse_lib import BigField, hesse, evaluate, algorithm, write_json, net_kernel, HERE

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    F = BigField(2 ** 31 - 1); G = hesse(F); files = []; bad = 0
    for name in ('SS', 'F27', 'F40'):
        info, T, null = evaluate(F, G, net_kernel(F, G, name))
        prods, m, fails = algorithm(F, T, null); bad += fails != 0 or info['x'] != 0
        path = os.path.join(out, '3x2x%d-r%d-hesse-%s.json' % (m, len(prods), name.lower()))
        write_json(F, prods, m, path, os.path.basename(path)[:-5], 'Known kernel %s placed on the Hesse configuration; intermediate result.' % name)
        files.append(path)
        print('%s on Hesse over GF(2^31-1): l=%d e=%d D=%d rkR=%d rkPsi=%d x=%d m=%d r=%d unit-pair failures=%d'
              % (name, info['l'], info['e'], info['D'], info['rkR'], info['rkPsi'], info['x'], m, len(prods), fails))
    root = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
    rc = subprocess.call([sys.executable, os.path.join(root, 'erkundung', 'grundfragen-programme', 'kernel_ledger.py')] + files, cwd=root)
    sys.exit(1 if bad or rc else 0)

if __name__ == '__main__': main()
