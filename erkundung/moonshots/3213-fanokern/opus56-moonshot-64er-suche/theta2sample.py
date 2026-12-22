"""Theta = 2 probe: random twisted 66-sums that contain a glued 65-span.
For each sampled hit of stage 1 (twistc with ZERO=1, HITS=...) the twisted 66-sum is built and
tested completely: all 65-subspans with 'hyp m file', and for each of them all 64-subspans with
'hyp m file codim2 phi'.  usage: theta2sample.py hitsfile nsample seed out.tsv block1 block2 ..."""
import sys, random, subprocess, io64, twist
hf, ns, seed, outf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
blocks = [io64.load_txt(f) for f in sys.argv[5:]]
lines = [l.split() for l in open(hf)]
glued = [p for p in lines if sum(int(p[2 * q]) != 0 for q in range(len(blocks))) > 1]
random.seed(seed)
smp = random.sample(glued, min(ns, len(glued)))
tmp = sys.argv[4] + '.cur.txt'
out = open(outf, 'w'); tot65 = tot64 = 0
for p in smp:
    parts = [(m, twist.twist_terms(twist.G[int(p[2 * q + 1])], m, t)) for q, (m, t) in enumerate(blocks)]
    M, terms = io64.direct_sum(parts)
    io64.write_txt(tmp, M, terms)
    r = subprocess.run(['./hyp', str(M), tmp], capture_output=True, text=True).stdout
    phis = [int(l.split()[1][4:]) for l in r.split('\n') if l.startswith('HIT ')]
    nh = int(r.strip().split('hits=')[-1])
    assert nh == len(phis), 'more than 20 hits: extend hyp output'
    h64 = 0
    for ph in phis:
        r2 = subprocess.run(['./hyp', str(M), tmp, 'codim2', str(ph)], capture_output=True, text=True).stdout
        h64 += int(r2.strip().split('hits=')[-1])
    tot65 += nh; tot64 += h64
    out.write(' '.join(p) + f'\tspans65={nh}\thits64={h64}\n'); out.flush()
print(f'samples={len(smp)} of glued={len(glued)} spans65={tot65} hits64={tot64}')
