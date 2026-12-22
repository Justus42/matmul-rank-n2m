"""Pure 66-spans R65 + (pair product of a pure path vector) and the 65- and 64-spans inside.
For a pure 65-span R (theta = 0) and a pure vector pi = (P (x) y) in colour c not in V, R' = R + x_pi
is a pure 66-span (the colour hull of any 64er with theta = 2 inside it has this form when it
contains R).  hyp lists all 65-spans in R' (hyperplanes spanned by rank-one tensors); every 64er in
R' lies in one of them (H + one rank-one tensor of R' outside H).  Each 65-span is extracted and
tested with hyp.  usage: purewalk.py span.txt samples seed out.tsv"""
import sys, random, subprocess, os, io64
from brute import path

def pure_product(c, P, y, m):
    """One product of the pair of the pure vector (P (x) y) in colour c: path (P(x)y) in channel c only.
    c=0: col0 = P, rows (y, y); c=1: col1 = P, rows (y, y); c=2: col0 = P, rows (y, 0)."""
    if c == 0:
        return sum(((P >> i) & 1) << (i * 2) for i in range(3)), y | y << m
    if c == 1:
        return sum(((P >> i) & 1) << (i * 2 + 1) for i in range(3)), y | y << m
    return sum(((P >> i) & 1) << (i * 2) for i in range(3)), y

def hyp(m, fn):
    p = subprocess.run(['./hyp', str(m), fn], capture_output=True, text=True)
    return p, [int(l.split()[1].split('=')[1]) for l in p.stdout.split('\n') if l.startswith('HIT')]

def main():
    fn, n, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    m, t = io64.load_txt(fn); rnd = random.Random(seed)
    tmp = out + '.66.txt'; tmp2 = out + '.65.txt'
    with open(out, 'a') as f:
        for it in range(n):
            c, P, y = rnd.randrange(3), rnd.randrange(1, 8), rnd.randrange(1, 1 << m)
            A, B = pure_product(c, P, y, m)
            io64.write_txt(tmp, m, t + [(A, B, 0)], f'{fn} plus pure vector c={c} P={P} y={y}')
            p, hits = hyp(m, tmp)
            if 'not a valid' in p.stderr:
                f.write(f'{c}\t{P}\t{y}\tin V\n'); continue
            sub = 0; nontriv = 0; h64 = 0
            for phi in hits:
                r = subprocess.run(['python3', 'extract.py', str(m), tmp, str(phi), tmp2], capture_output=True, text=True)
                if 'brent errors 0' not in r.stdout:
                    continue
                sub += 1
                p2, h2 = hyp(m, tmp2)
                if p2.stderr.split('NK=')[1].split()[0] != p.stderr.split('NK=')[1].split()[0] or True:
                    pass
                if h2:
                    h64 += len(h2); os.replace(tmp2, out + f'.HIT_{c}_{P}_{y}_{phi}.txt')
            f.write(f'{c}\t{P}\t{y}\t65-spans {sub}\t64-hits {h64}\n'); f.flush()

if __name__ == "__main__":
    main()
