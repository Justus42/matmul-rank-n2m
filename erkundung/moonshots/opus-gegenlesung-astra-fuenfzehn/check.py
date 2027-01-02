"""Independent probes for the review of astra-summenkern-vierzehn and
astra-gegenbeispiel-fuenfzehn. Patches are applied to temporary copies only."""
import os
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
GF = os.path.normpath(os.path.join(HERE, '..', 'astra-gegenbeispiel-fuenfzehn'))
AK = os.path.normpath(os.path.join(HERE, '..', 'astra-lean-kuerzung'))
SV = os.path.normpath(os.path.join(HERE, '..', 'astra-summenkern-vierzehn'))
FK = os.path.normpath(os.path.join(HERE, '..', '..', 'char2-allgemein',
                                   'chatgpt-m15-frobenius-koszul'))
ENV = dict(os.environ, PYTHONPATH=':'.join((GF, AK, SV)))
sys.path[:0] = [GF, AK, SV]


def patched(src, old, new, dst):
    text = open(src).read()
    assert text.count(old) == 1, (src, old)
    with open(dst, 'w') as out:
        out.write(text.replace(old, new))
    return dst


def swap_closure():
    # cores.rank is evaluated only for POS; the swapped Lage needs a closed orbit.
    from support import core_orbits
    orbit = {frozenset(t) for t in core_orbits()[12]}
    swapped = {frozenset((a, c, b) for a, b, c in t) for t in orbit}
    print('twelve orbit', len(orbit), 'closed under swapping colors 1,2:', orbit == swapped)


def field():
    f = (1 << 9) | 3

    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> 9 & 1:
                a ^= f
        return r
    ok = all(any(mul(a, b) == 1 for b in range(1, 512)) for a in range(1, 512))
    print('s^9+s+1 gives a field:', ok)


def rank_one_count(tmp):
    # frozen.py keys rank-one matrices by their point. Count them without keys.
    src = os.path.join(GF, 'frozen.py')
    dst = os.path.join(tmp, 'frozen_count.py')
    patched(src, '            axes[sum(1 << i for i, x in enumerate(a) if x)] = max(a)\n',
            '            axes[sum(1 << i for i, x in enumerate(a) if x)] = max(a)\n'
            '            COUNT[0] += 1\n', dst)
    patched(dst, '    h = len(axes)\n',
            '    h = len(axes)\n    assert COUNT[0] == h, (COUNT[0], h)\n    COUNT[0] = 0\n', dst)
    patched(dst, 'from windows import', 'COUNT = [0]\nfrom windows import', dst)
    out = subprocess.run([sys.executable, '-B', '-S', dst], cwd=FK, check=True,
                         capture_output=True, text=True,
                         env=dict(ENV, PYTHONPATH=FK + ':' + GF)).stdout
    print('rank-one matrices counted without point keys, table unchanged:')
    print(out, end='')


def dual_mutants(tmp):
    src = os.path.join(GF, 'dual.py')
    before = os.path.join(GF, 'before-dual.txt')
    cases = {
        'without rank-one exclusion': ("    if n != 6:\n        return len(basis)",
                                       "    if True:\n        return len(basis)"),
        'without separate': ("        separate(groups,vectors,rel)\n", ""),
    }
    for name, (old, new) in cases.items():
        dst = patched(src, old, new, os.path.join(tmp, 'dual_mutant.py'))
        out = subprocess.run([sys.executable, '-B', '-S', dst, before,
                              os.path.join(tmp, 'rest')], check=True,
                             capture_output=True, text=True, env=ENV).stdout
        print('dual', name + ':', out.split(':', 1)[1].strip() if ':' in out else out.strip())


def scan_small(tmp):
    # Run the scan of section 2/3 also at m=12..14 for every n and u.
    src = os.path.join(GF, 'scan.cpp')
    masks = subprocess.run([sys.executable, '-B', '-S', os.path.join(GF, 'masks.py')],
                           check=True, capture_output=True, text=True, env=ENV).stdout
    for name, extra in (('rho>=0', None), ('rho>=1', ('int need=max(0,', 'int need=max(1,'))):
        cpp = patched(src, 'for(int m=(size==6&&u!=2?12:15);m<=15;m++){',
                      'for(int m=12;m<=14;m++){', os.path.join(tmp, 'scan_small.cpp'))
        if extra:
            patched(cpp, *extra, cpp)
        exe = os.path.join(tmp, 'scan_small')
        subprocess.run(['g++', '-std=c++17', '-O3', cpp, '-o', exe], check=True)
        out = subprocess.run([exe], input=masks, check=True, capture_output=True, text=True).stdout
        counts = Counter(tuple(map(int, line.split()[:3])) for line in out.splitlines())
        print('scan m<=14', name, sorted(counts.items()))


if __name__ == '__main__':
    swap_closure()
    field()
    with tempfile.TemporaryDirectory() as tmp:
        rank_one_count(tmp)
        dual_mutants(tmp)
        scan_small(tmp)
