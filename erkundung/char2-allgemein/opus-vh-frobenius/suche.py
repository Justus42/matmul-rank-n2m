"""Search that produced the toys T3 and T5 (fixed in daten.py).  Not part of run.sh:
it is time-limited, so a rerun need not return the same configurations.  pruefe.py re-checks
the fixed toys completely.  Idea: pick G(s) = G0 + s G1 (and a second H0 + s H1), list every
place (p, q, u, v) on which these are transporters (four binary coefficient equations), and
draw random subsets with (V-h) numerology dim V = 2m - 1, g = 0, theta >= 1, span X."""
import sys, os, random, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gf, rahmen
rng = random.Random(7)
s0 = rng.getrandbits(64)

def matvec2(G, x, m):  # G as 3m-bit mask, x m-bit -> 3-bit
    return sum(((bin((G >> (i*m)) & x).count('1') & 1) << i) for i in range(3))
def cross2(a, b):
    a = [a>>i&1 for i in range(3)]; b=[b>>i&1 for i in range(3)]
    c = [a[1]&b[2]^a[2]&b[1], a[2]&b[0]^a[0]&b[2], a[0]&b[1]^a[1]&b[0]]
    return c[0] | c[1]<<1 | c[2]<<2
def ok_place(G0, G1, p, q, u, v, m):
    g0u, g0v, g1u, g1v = (matvec2(G0,u,m), matvec2(G0,v,m), matvec2(G1,u,m), matvec2(G1,v,m))
    return (cross2(g0u,p)==0 and cross2(g1v,q)==0 and
            cross2(g0v^g1u,p)^cross2(g0u,q)==0 and cross2(g1v,p)^cross2(g0v^g1u,q)==0)

def search(m, hstar, n_t, trials, t_lim):
    t_end = time.time()+t_lim
    stats = collections.Counter(); hits=[]
    while time.time() < t_end and len(hits) < 3:
        G0, G1 = rng.getrandbits(3*m), rng.getrandbits(3*m)
        cands = [(p,q,u,v) for p in range(1,8) for q in range(1,8) if p!=q
                 for u in range(1,1<<m) for v in range(1,1<<m) if u!=v and ok_place(G0,G1,p,q,u,v,m)]
        if len(cands) < 2*m: continue
        for _ in range(trials):
            N = rng.randrange(2*m-1, 2*m+3)
            if N > len(cands): break
            P = rng.sample(cands, N)
            F = rahmen.Frame(P, m, s0, d=2)
            key = (F.dimV==2*m-1, F.span_right==m, F.g==0, F.theta>=1)
            if not all(key): continue
            stats[(F.n_lower,F.n_upper,F.n0,F.hstar,F.dimKos,F.kH)] += 1
            if F.n == n_t and F.n0 < n_t and F.hstar == hstar and F.dimKos == 3*n_t:
                hits.append((P, F.summary(), F.Gpoly and [bin(g) for g in F.twisted]))
                break
    return stats, hits
for m, h, n in [(3, 1, 1)]:
    st, hits = search(m, h, n, 30, 60)
    print(m, h, n, st.most_common(10))
    for x in hits: print(x)

def search2(m, t_lim, want_n0):
    t_end = time.time()+t_lim; stats=collections.Counter(); hits=[]
    while time.time() < t_end and len(hits) < 2:
        G0, G1 = rng.getrandbits(3*m), rng.getrandbits(3*m)
        if want_n0: H0, H1 = rng.getrandbits(3*m), 0
        else: H0, H1 = rng.getrandbits(3*m), rng.getrandbits(3*m)
        cands = [(p,q,u,v) for p in range(1,8) for q in range(1,8) if p!=q
                 for u in range(1,1<<m) for v in range(1,1<<m) if u!=v and ok_place(G0,G1,p,q,u,v,m) and ok_place(H0,H1,p,q,u,v,m)]
        if len(cands) < 2*m: continue
        for _ in range(40):
            N = rng.randrange(2*m-1, 2*m+4)
            if N > len(cands): break
            P = rng.sample(cands, N)
            F = rahmen.Frame(P, m, s0, d=2)
            if not (F.dimV==2*m-1 and F.span_right==m and F.g==0 and F.theta>=1): continue
            stats[(F.n_lower,F.n_upper,F.n0,F.hstar,F.dimKos,F.kH)] += 1
            if F.n == 2 and F.n0 < 2 and F.hstar == 0 and F.dimKos == 6:
                hits.append((P, F.summary())); break
    return stats, hits
for wn0 in (False, True):
    st, hits = search2(5, 120, wn0)
    print(wn0, st.most_common(8))
    for x in hits: print(x)
