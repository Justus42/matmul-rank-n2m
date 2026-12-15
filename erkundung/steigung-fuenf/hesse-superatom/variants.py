"""Ausserhalb der Stufen, ungeprueft, kein Status.

Classifies the kernels found by the exhaustive neighbourhood mode of hsearch (nbhd=1, 2 or 3).
The added terms are the terms of a FOUND line that are not terms of the INIT line of the same file.
The script reports for every found kernel

    net        all added terms lie on lines used by the init kernel, and every flex corner
               has a colour that the init kernel uses at that flex point,
    recoloured an added term uses a flex point in a colour the init kernel does not use there,
    new line   an added term lies on a line the init kernel does not use.

Every FOUND kernel is recomputed exactly (hesse_lib.evaluate); with --build the method of Satz A is built for
each of them and all unit pairs are tested.
Usage: python3 variants.py [--build] FILE...
"""
import sys
from hesse_lib import Field, hesse, evaluate, algorithm
from verify import parse


def main():
    args = sys.argv[1:]; build = '--build' in args
    if build: args.remove('--build')
    cache = {}; bad = 0
    for f in args:
        init = None; found = []
        for line in open(f):
            if line.startswith('INIT'): init = parse(line)
            elif line.startswith('FOUND'): found.append(parse(line))
        if init is None: print('%s: no INIT line' % f); continue
        q = init[1]['q']
        if q not in cache: F = Field(q); cache[q] = (F, hesse(F))
        F, G = cache[q]
        used_lines = {t[0] for t in init[2]}; init_terms = set(init[2])
        colour = {}
        for t in init[2]:
            for c, pid in enumerate(t[1]):
                if pid < 9: colour.setdefault(pid, set()).add(c)
        kinds = {}; seen = set(); checked = 0
        for tag, nums, kernel in found:
            key = tuple(sorted(kernel))
            if key in seen: continue
            seen.add(key)
            info, T, null = evaluate(F, G, kernel)
            ok = info['x'] == 0 and all(info[k] == nums[k] for k in ('l', 'D', 'rkR', 'rkPsi', 'x', 'm', 'r'))
            if ok and build:
                prods, m, fails = algorithm(F, T, null); ok = fails == 0 and m == info['m'] and len(prods) == info['r']
            checked += 1; bad += not ok
            added = [t for t in kernel if t not in init_terms]
            if any(t[0] not in used_lines for t in added): kind = 'new line'
            elif any(pid < 9 and c not in colour.get(pid, set()) for t in added for c, pid in enumerate(t[1])): kind = 'recoloured'
            else: kind = 'net'
            verts = sum(pid >= 9 for t in added for pid in t[1])
            k = (kind, 'vertices among the corners: %d' % verts, 'm=%d r=%d' % (info['m'], info['r']))
            kinds[k] = kinds.get(k, 0) + 1
        print('%s: q=%d, init l=%d on %d lines; %d FOUND lines, %d different kernels, exact check%s: %s'
              % (f.split('/')[-1], q, len(init[2]), len(used_lines), len(found), len(seen), ' with Satz A' if build else '',
                 'all agree' if not bad else 'PROBLEMS'))
        for k, v in sorted(kinds.items()): print('    %-10s | %s | %s : %d' % (k + (v,)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
