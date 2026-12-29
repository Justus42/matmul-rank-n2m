# Random sampler of inactive models for Fall I, k = 0, slackS = 0 or e = r forced:
#   kappa0 = NIN oriented lines, local codes L_c (no weight-1 word), sum_c dim L_c = TOT = 2 NIN - J - R,
#   relation colour 0 (dim L_0 <= CAP = 16 - J - R, Lemma F (i) with k = 0),
#   sets S_P (one per colour-0 group), K = K_loc + <r_alpha> (OGL Lemma K), dim K / K_loc = R.
# Checks (as ../opus-14-3-h6-r-alpha/src/ralpha.py, function evaluate): kerT (dim K_loc = TOT, k = 0),
#   rdim, dimX, wpts (w_P != 0 at >= 6 points), zero, locrel, exactly one point relation (colour 0),
#   nondirect, K4, f1.
# A sampler, not an enumeration: it shows that models exist, it excludes nothing.
# MODE=plain: random lines, random codes, all S.  MODE=target (for R = 2): random lines and S, a random
#   alpha0, and l = r_alpha0 put into L_1 and L_2 (so that r_alpha0 lies in K_loc), the rest random.
# Environment: NIN, R, J, TRIALS, SEED, MODE, NOK4=1 (falsified: K4 not checked), MAXOUT.
# Output: lines "MODEL [types] [L_0, L_1, L_2] [S_P in point order]" and a statistics line.
import os, sys, random
from collections import Counter
from itertools import product
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'opus-14-3-h6-r-alpha', 'src'))
NIN = int(os.environ['NIN']); R = int(os.environ['R']); J = int(os.environ['J'])
TOT = 2 * NIN - J - R; CAP = 16 - J - R
os.environ['TOT'] = str(TOT)
import ralpha as ra
from common import OTYPES, pts3
ra.NIN = NIN; ra.R = R; ra.J = J; ra.TOT = TOT; ra.W = 2 * NIN
ra.NOK4 = os.environ.get('NOK4') == '1'
MODE = os.environ.get('MODE', 'plain')
TRIALS = int(os.environ.get('TRIALS', '1000'))
MAXOUT = int(os.environ.get('MAXOUT', '40'))
rng = random.Random(int(os.environ.get('SEED', '1')))
def weight(x): return bin(x).count('1')
def add_random_word(L, Tp, c):
    q = rng.randrange(1, 8)
    mem = [i for i in range(NIN) if Tp[i][c] == q]
    if len(mem) < 2: return False
    gm = sum(1 << i for i in mem)
    w = sum(1 << i for i in mem if rng.random() < 0.5)
    if weight(w) < 2: return False
    cur = [x for x in L[c] if x & gm]
    if ra.rank(cur + [w]) != len(cur) + 1: return False
    if any(weight(x) == 1 for x in ra.span(cur + [w])): return False
    if 2 * (len(cur) + 1) > len(mem): return False      # capacity (ORR Lemma G (4))
    L[c].append(w); return True
st = Counter(); found = 0
def check_file(fn):
    # re-check stored MODEL lines (from any sampler) with the same conditions
    import ast
    n = 0; bad = 0
    for line in open(fn):
        if not line.startswith('MODEL'): continue
        types, L, S = ast.literal_eval('(' + line[line.index('['):].strip().replace('] [', '], [') + ')')
        types = [OTYPES.index(tuple(t)) for t in types]
        Tp = [pts3(OTYPES[t]) for t in types]
        pts = sorted(set(t[0] for t in Tp))
        Kl = ra.Basis()
        for cc in range(3):
            for w in L[cc]: Kl.add(sum(ra.cval(i, cc) for i in range(NIN) if w >> i & 1))
        ok = Kl.r == TOT and len(L[0]) <= CAP and len(pts) >= 6 and len(S) == len(pts)
        if ok:
            red = [(p, Kl.red(sum(ra.cval(i, 0) for i in range(NIN) if x >> i & 1))) for p, x in zip(pts, S)]
            rav = [0, 0, 0]
            for t in range(3):
                for p, rv in red:
                    if p >> t & 1: rav[t] ^= rv
            K = Kl.copy()
            for v in rav: K.add(v)
            ok = ra.rank(rav) == R and 2 * NIN - K.r == J and sum(1 for p, rv in red if K.red(rv)) >= 6
            ok = ok and ra.evaluate(Tp, K, [0]) == 'ok'
        n += 1; bad += not ok
    print('checked %d stored models, %d fail' % (n, bad))
    sys.exit(0 if bad == 0 else 1)
if os.environ.get('CHECK'): check_file(os.environ['CHECK'])
for trial in range(TRIALS):
    types = [rng.randrange(42) for _ in range(NIN)]
    Tp = [pts3(OTYPES[t]) for t in types]
    pts = sorted(set(t[0] for t in Tp))
    if len(pts) < 6: st['points'] += 1; continue
    L = [[], [], []]
    if MODE == 'target':
        S = {}
        for p in pts:
            mem = [i for i in range(NIN) if Tp[i][0] == p]
            s = 0
            while s == 0: s = sum(1 << i for i in mem if rng.random() < 0.6)
            S[p] = s
        a0 = rng.randrange(1, 8); l = 0
        for p in pts:
            if weight(p & a0) % 2: l ^= S[p]
        ok = True
        for c in (1, 2):
            for q in range(1, 8):
                w = l & sum(1 << i for i in range(NIN) if Tp[i][c] == q)
                if w:
                    if weight(w) < 2: ok = False
                    L[c].append(w)
        if not ok: st['weight1'] += 1; continue
    tries = 0
    while sum(len(x) for x in L) < TOT and tries < 100:
        tries += 1
        c = rng.randrange(3)
        if c == 0 and len(L[0]) >= CAP: continue
        add_random_word(L, Tp, c)
    if sum(len(x) for x in L) != TOT or len(L[0]) > CAP: st['codes'] += 1; continue
    Kl = ra.Basis()
    for cc in range(3):
        for w in L[cc]: Kl.add(sum(ra.cval(i, cc) for i in range(NIN) if w >> i & 1))
    if Kl.r != TOT: st['kerT'] += 1; continue
    groups = []
    for p in pts:
        mem = [i for i in range(NIN) if Tp[i][0] == p]
        code = [w for w in L[0] if w & sum(1 << i for i in mem)]
        groups.append((p, ra.coset_reps(mem, code)))
    if MODE == 'target':
        choices = [[(p, S[p]) for p in pts]]
    else:
        choices = product(*[[(p, x) for x in reps] for p, reps in groups])
    for choice in choices:
        red = [(p, x, Kl.red(sum(ra.cval(i, 0) for i in range(NIN) if x >> i & 1))) for (p, x) in choice]
        rav = []
        for t in range(3):
            v = 0
            for (p, x, rv) in red:
                if p >> t & 1: v ^= rv
            rav.append(v)
        if ra.rank(rav) != R: st['rdim'] += 1; continue
        K = Kl.copy()
        for v in rav: K.add(v)
        if 2 * NIN - K.r != J: st['dimX'] += 1; continue
        if sum(1 for (p, x, rv) in red if K.red(rv)) < 6: st['wpts'] += 1; continue
        res = ra.evaluate(Tp, K, [0]); st[res] += 1
        if res == 'ok':
            found += 1
            if found <= MAXOUT:
                print('MODEL', [OTYPES[t] for t in types], L, [x for (p, x, rv) in red])
            break
print('NIN=%d R=%d J=%d TOT=%d CAP=%d MODE=%s TRIALS=%d models=%d %s' % (
    NIN, R, J, TOT, CAP, MODE, TRIALS, found, ' '.join('%s=%d' % kv for kv in sorted(st.items()))))
