import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modell import Model
from suche import Search
n0, n1 = int(sys.argv[1]), int(sys.argv[2])
eta = int(sys.argv[3], 0) if len(sys.argv) > 3 and sys.argv[3] != '-' else None
a0 = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != '-' else None
rounds = int(sys.argv[5]) if len(sys.argv) > 5 else 50
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
M = Model(n0, n1, eta, a0)
S = Search(M, seed)
t = time.time()
print('m', M.m, 'start', S.dim(), flush=True)
b = S.run(rounds, log=lambda r, d: print(' round', r, 'best', d, round(time.time()-t,1), flush=True))
print('best', b, 'covers', S.covers(), 'time', round(time.time() - t, 1))
