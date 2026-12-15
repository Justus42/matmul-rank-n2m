"""Ausserhalb der Stufen, ungeprueft, kein Status.

Star balance of a kernel on the Hesse configuration.

For every star s (colour c, point P) with terms t in s:
    k_s   = number of terms,
    rho_s = rank of the weights a_t,
    psi_s = rank of the tensors a_t (x) eta_t   (eta_t = normal of the line of t).
Two solution spaces over the terms (one scalar per term):
    Sol_sc  = { z in K^l : z restricted to s lies in the row space of (a_t[i])           for all s },
    Sol_vec = { y in K^l : y restricted to s lies in the row space of (a_t[i] eta_t[j])  for all s }.
Then  rk R = D - dim Sol_sc,  rk Psi = sum psi_s - dim Sol_vec,  hence

    x = sum_s (2 rho_s - psi_s) + dim Sol_vec - 3 dim Sol_sc.

The script prints both sides and compares them with the exact numbers of the Gegenprobe code.

Usage: python3 stars.py FILE...   (lines tagged FOUND, RAND, INIT or FINAL as printed by hsearch)
       python3 stars.py --net q    (the known kernels S+S, F27, F40 placed on the Hesse configuration)
"""
import sys
from hesse_lib import Field, hesse, evaluate, net_kernel, gp
from verify import parse


def rowspace_constraints(F, rows, k):
    """rows: generators of a subspace U of K^k. Returns a basis of the annihilator {c : c.u = 0 for u in U}."""
    rk, null = gp.rank_and_null(F, rows, k) if rows else (0, [[1 if i == j else 0 for i in range(k)] for j in range(k)])
    return rk, null


def balance(F, G, kernel):
    l = len(kernel); e = len(kernel[0][2])
    stars = {}
    for ti, term in enumerate(kernel):
        for c, pid in enumerate(term[1]): stars.setdefault((c, pid), []).append(ti)
    out = {'l': l, 'stars': [], 'D': 0, 'sum_psi': 0, 'deficit': 0, 'slack': 0}
    cons_sc, cons_vec = [], []
    for (c, pid), ts in sorted(stars.items()):
        k = len(ts)
        A = [[kernel[t][2][i] for t in ts] for i in range(e)]
        eta = [G['lines'][kernel[t][0]]['normal'] for t in ts]
        M = [[F.mul(kernel[t][2][i], eta[n][j]) for n, t in enumerate(ts)] for i in range(e) for j in range(3)]
        rho, annA = rowspace_constraints(F, A, k)
        psi, annM = rowspace_constraints(F, M, k)
        nlines = len({kernel[t][0] for t in ts})
        out['stars'].append({'colour': c, 'point': pid, 'k': k, 'rho': rho, 'psi': psi, 'lines': nlines})
        out['D'] += rho; out['sum_psi'] += psi; out['deficit'] += 2 * rho - psi; out['slack'] += k - 2 * rho
        for ann, cons in ((annA, cons_sc), (annM, cons_vec)):
            for z in ann:
                row = [0] * l
                for n, t in enumerate(ts): row[t] = z[n]
                cons.append(row)
    out['dim_sc'] = l - gp.rank(F, cons_sc, l)
    out['dim_vec'] = l - gp.rank(F, cons_vec, l)
    out['x_formula'] = out['deficit'] + out['dim_vec'] - 3 * out['dim_sc']
    return out


def report(F, G, kernel, name):
    info, _, _ = evaluate(F, G, kernel)
    b = balance(F, G, kernel)
    hist = {}
    for s in b['stars']:
        key = (s['k'], s['rho'], s['psi'], s['lines']); hist[key] = hist.get(key, 0) + 1
    ok = b['x_formula'] == info['x'] and b['D'] == info['D'] and info['rkR'] == b['D'] - b['dim_sc'] and info['rkPsi'] == b['sum_psi'] - b['dim_vec']
    print('%s: l=%d e=%d D=%d rkR=%d rkPsi=%d x=%d | deficit=%d slack=%d dimSol_sc=%d dimSol_vec=%d x_formula=%d %s'
          % (name, info['l'], info['e'], info['D'], info['rkR'], info['rkPsi'], info['x'], b['deficit'], b['slack'],
             b['dim_sc'], b['dim_vec'], b['x_formula'], 'agree' if ok else 'DIFFER'))
    print('   stars (k, rho, psi, lines): count  ' + '  '.join('%s: %d' % (k, v) for k, v in sorted(hist.items())))
    return ok


def main():
    args = sys.argv[1:]; bad = 0
    if args and args[0] == '--net':
        F = Field(int(args[1])); G = hesse(F)
        for name in ('SS', 'F27', 'F40'):
            bad += not report(F, G, net_kernel(F, G, name), name)
    else:
        cache = {}
        for f in args:
            for line in open(f):
                if not line.startswith(('FOUND', 'RAND', 'INIT', 'FINAL')): continue
                tag, nums, kernel = parse(line); q = nums['q']
                if q not in cache: Fq = Field(q); cache[q] = (Fq, hesse(Fq))
                bad += not report(cache[q][0], cache[q][1], kernel, tag)
    print('problems: %d' % bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
