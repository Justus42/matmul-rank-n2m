"""Coordinate cuts of a larger binary scheme to width 13 and exhaustive search for 64ers in the
resulting product spans.
For every set S of columns to drop: restrict v and w to the kept columns, drop terms with v' = 0 or
w' = 0, take the product span R of the remaining terms (it contains tau(E_13)).
dim R = 64: direct hit.  dim R = 65: hyp over all hyperplanes.  dim R = 66: hyp lists all 65-spans in
R (hyperplanes spanned by rank-one tensors); each is extracted and tested with hyp again.
usage: cut.py scheme.json maxdim out.tsv"""
import sys, itertools, subprocess, io64, os
from brute import prod

def restrict(m, terms, keep):
    k = len(keep); out = []
    for A, B, C in terms:
        B2 = 0; C2 = 0
        for q, l in enumerate(keep):
            for j in range(2):
                if B >> (j * m + l) & 1: B2 |= 1 << (j * k + q)
            for i in range(3):
                if C >> (i * m + l) & 1: C2 |= 1 << (i * k + q)
        if B2 and C2:
            out.append((A, B2, C2))
    return k, out

def indep(m, terms):
    e, sel = {}, []
    for t in terms:
        v = prod(t[0], t[1], m)
        while v:
            h = v.bit_length()
            if h not in e:
                e[h] = v; sel.append(t); break
            v ^= e[h]
    return sel

def hyp(m, fn):
    p = subprocess.run(['./hyp', str(m), fn], capture_output=True, text=True)
    hits = [int(l.split()[1].split('=')[1]) for l in p.stdout.split('\n') if l.startswith('HIT')]
    return p, hits

def main():
    m, terms = io64.load_json(sys.argv[1]); maxdim = int(sys.argv[2]); out = sys.argv[3]
    tag = os.path.basename(sys.argv[1])
    stats = {}
    with open(out, 'w') as f:
        for S in itertools.combinations(range(m), m - 13):
            keep = [l for l in range(m) if l not in S]
            k, t = restrict(m, terms, keep)
            sel = indep(k, t); d = len(sel)
            stats[d] = stats.get(d, 0) + 1
            if d > maxdim:
                continue
            assert io64.brent_errors(k, [(A, B, 0) for A, B, _ in sel]) >= 0
            fn = out + '.span.txt'; io64.write_txt(fn, k, sel, f'{tag} cut {S}')
            if d == 64:
                f.write(f'{S}\t64\tDIRECT\n'); continue
            p, hits = hyp(k, fn)
            if d == 65:
                f.write(f'{S}\t65\t{len(hits)}\n')
                if hits: os.replace(fn, out + f'.hit{S}.txt')
            elif d == 66:
                sub = 0; sub64 = 0
                for phi in hits:
                    fn2 = out + '.sub.txt'
                    r = subprocess.run(['python3', 'extract.py', str(k), fn, str(phi), fn2], capture_output=True, text=True)
                    if 'brent errors 0' not in r.stdout:
                        continue
                    sub += 1
                    p2, h2 = hyp(k, fn2)
                    if h2:
                        sub64 += len(h2); os.replace(fn2, out + f'.hit{S}_{phi}.txt')
                f.write(f'{S}\t66\t65-subspans {sub}\t64-hits {sub64}\n')
            f.flush()
    print(tag, 'span dims over all cuts', sorted(stats.items()))

if __name__ == "__main__":
    main()
