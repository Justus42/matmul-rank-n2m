from itertools import product
import json

def add_basis(xs):
    b = {}
    for x in xs:
        while x:
            i = x.bit_length() - 1
            if i in b: x ^= b[i]
            else: b[i] = x; break
    return b

def kernel_rows(cols):
    b, ker = {}, []
    for i, x in enumerate(cols):
        t = 1 << i
        while x:
            j = x.bit_length() - 1
            if j in b:
                v,u = b[j]; x ^= v; t ^= u
            else:
                b[j] = x,t; break
        if not x: ker.append(t)
    return ker

def rank(xs): return len(add_basis(xs))

def masks(xs):
    return [sum(int(v) << j for j,v in enumerate(row)) for row in zip(*xs)]

def lincomb(v, xs):
    z = 0
    while v:
        t = v & -v; z ^= xs[t.bit_length()-1]; v ^= t
    return z

def load(fn):
    if fn.endswith('.json'):
        o = json.load(open(fn))
        return o['m'], [(p['u'],p['v'],p['w']) for p in o['products']]
    lines = [x for x in open(fn).read().splitlines() if x.strip()]
    m,_,N = map(int,lines[0].split())
    out = []
    for line in lines[1:]:
        a,b,c = [list(map(int,s)) for s in line.split()]
        out.append(([a[i:i+2] for i in range(0,6,2)], [b[:m],b[m:]],
                    [c[i:i+m] for i in range(0,3*m,m)]))
    assert len(out) == N
    return m,out

def fm(a,b):
    v=0
    while b:
        if b&1:v^=a
        a <<= 1
        if a&16:a ^=19
        b >>= 1
    return v
MT = [[fm(a,b) for b in range(16)] for a in range(16)]
INV = [0]+[l.index(1) for l in MT[1:]]

def array_rank(rows):
    b={}
    for v in rows:
        v=v[:]
        for j in range(len(v)):
            c=v[j]
            if not c:continue
            if j in b:
                v=[x^y for x,y in zip(v, MTrows(c,b[j]))]
            else:
                b[j]=MTrows(INV[c],v); break
    return len(b)

def MTrows(c,row):return [MT[c][x] for x in row]
def ev(a,b,z):return [(a>>i&1)^MT[z][b>>i&1] for i in range(R)]

def check(fn):
    global R
    m,prods=load(fn); R=len(prods)
    W = [sum(x<<i for i,x in enumerate(sum(w,[]))) for _,_,w in prods]
    L = [masks([a[i] for a,_,_ in prods]) for i in range(3)]
    p = [masks([[b[0][j],b[1][j]] for _,b,_ in prods]) for j in range(m)]
    A = [l[0]&q[0] for l,q in product(L,p)]
    X = [l[0]&q[1] for l,q in product(L,p)]
    Y = [l[1]&q[0] for l,q in product(L,p)]
    T = [l[1]&q[1] for l,q in product(L,p)]
    eye=[1<<i for i in range(3*m)]
    assert [lincomb(x,W) for x in A]==eye==[lincomb(x,W) for x in T]
    assert all(lincomb(x,W)==0 for x in X+Y)
    Gcols=W
    K=kernel_rows(Gcols)
    M=[[l[t]&k for l,k in product(L,K)] for t in (0,1)]
    G=[[lincomb(x,W) for x in j] for j in M]
    N=[[x^lincomb(z,A) for x,z in zip(j,g)] for j,g in zip(M,G)]
    ds=[X,Y,[a^x^y^t for a,x,y,t in zip(A,X,Y,T)]]
    B=sum(ds,[])
    D=[rank(d) for d in ds]
    MD=[rank(G[0]),rank(G[1]),rank(x^y for x,y in zip(*G))]
    BR=rank(B)
    U=rank(B+sum(N,[]))
    assert rank(sum(N,[]))==R-3*m
    assert U==R-3*m
    assert sum(3*m-x for x in MD)<=3*m
    residual_ranks=[]
    for z in range(2,11):
        # Degree four 2-by-2 minors: nine distinct nonbinary points suffice.
        # Rank identities themselves are checked at each point, not just inferred.
        mu=[ev(x,y,z) for x,y in zip(*M)]
        zd=MT[z][z]; z3=MT[zd][z]; kap=zd^z
        DD=[[ (xa>>i&1) ^ MT[z3][ya>>i&1] ^ MT[z][a>>i&1] ^
              MT[zd][t>>i&1] for i in range(R)] for xa,ya,a,t in zip(X,Y,A,T)]
        g=[[(x>>i&1)^MT[z][y>>i&1] for i in range(3*m)]
           for x,y in zip(*G)]
        E=[]
        for mm,gg in zip(mu,g):
            w=MTrows(kap,mm)
            for x,row in zip(gg,DD):
                if x: w=[a^b for a,b in zip(w,MTrows(x,row))]
            E.append(w)
        rr=array_rank(E)
        assert rr==array_rank(mu)-3*m
        residual_ranks.append(rr)
    assert set(residual_ranks)==({0} if R==65 else {1})
    print(fn, 'm,r=',(m,R),'D=',D,'G=',MD, 'B=',BR,'B+N=',U,
          'ranks_E_at_nine_points=',residual_ranks)

def profiles():
    out={}
    for k,L,u,e,q in product(range(7,13),range(26),range(3),range(2),range(2)):
        t=3*k-L-12
        if not 0<=t<=2 or u>e+q:continue
        if max(0,L-u)+12+6*(13-k)-3*(2-t)>40:continue
        out.setdefault((k,L),[]).append((u,e,q))
    assert list(out)==[(10,18),(11,20),(11,21),(12,22),(12,23),(12,24)]
    for kL, vals in out.items():print(kL, vals)
    print('arithmetische Hilfstupel:',sum(map(len,out.values())))

if __name__=='__main__':
    profiles()
    check('in65.txt')
    check('bin69.json')
