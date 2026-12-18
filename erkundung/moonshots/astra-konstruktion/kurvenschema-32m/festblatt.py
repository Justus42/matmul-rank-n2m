"""Leaves x^c fixed (no collapse possible), search only over W, V (bilinear problem).
rank4: x^5 = sum_{c<5} r_c x^c with random constants r_c (blade points dependent, K2);
rank5: five independent random leaves."""
import sys, json, numpy as np
from suche import Problem, run
omega, g, h, starts = (int(a) for a in sys.argv[1:5]); mode = sys.argv[5]
for seed in (1, 2):
    rng = np.random.default_rng(100 + seed)
    X0 = rng.normal(size=(5, 3, 2, g + 1))
    if mode == 'rank4':
        r = rng.normal(size=4); X0[4] = np.einsum('c,cjke->jke', r, X0[:4])
    P = Problem(3, 2, 5, omega, g, h, xmask=np.zeros((5, 3, 2, g + 1), bool), X0=X0)
    best, stats = run(P, starts, seed, maxfev=3000)
    res = np.array([s_[0] for s_ in stats])
    print(json.dumps(dict(omega=omega, g=g, h=h, mode=mode, leaves_seed=seed, free_unknowns=P.nW + P.nV,
                          equations=P.neq, starts=starts, best_res=float(best[0]), best_maxabs=float(best[1]),
                          median_res=float(np.median(res)))), flush=True)
