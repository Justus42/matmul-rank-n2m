"""Flag line-group deficiency: exact computation on true binary algorithms."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from flag import *
import ff_frames as f
def intersect_dim(bs,n):
    annih=[]
    for b in bs:annih.extend(ker_eq(b,n))
    return n-rank(annih)
def price(rows,N,M,n):
    total=0;detailed=[]
    for c in range(1,4):
        vv=(c>>1)|((c&1)<<1)
        G={p:[] for p in range(1,8) if not dot(N,p)}
        k=0
        for a,b in rows:
            if not cross(a&7,a>>3) or lead(a,N,M)!=c:continue
            k+=1
            p=((a&7) if vv&1 else 0)^((a>>3) if vv&2 else 0)
            b0=b&((1<<n)-1);b1=b>>n
            rho=(b1 if vv&1 else 0)^(b0 if vv&2 else 0)
            assert p in G
            G[p].append(rho)
        b=[list(bas(g).values()) for g in G.values()]
        d=intersect_dim(b,n)
        rankpart=rank(sum(x<<(n*i) for i in range(3) if p>>i&1) for p,g in G.items() for x in g)
        assert rankpart==sum(map(len,b))-d
        total+=k-rankpart
        detailed.append((k-sum(map(len,b)),d))
    return total,tuple(detailed)
def global_price(rows,n):
    omega=[(a,b) for a,b in rows if cross(a&7,a>>3)]
    d=0;e=0
    for v in (1,2,3):
        G={p:[] for p in range(1,8)}
        for a,b in omega:
            a0,a1=a&7,a>>3;b0=b&((1<<n)-1);b1=b>>n
            p=(a0 if v&1 else 0)^(a1 if v&2 else 0)
            x=(b1 if v&1 else 0)^(b0 if v&2 else 0)
            G[p].append(x)
        gr=sum(rank(bs) for bs in G.values())
        pr=rank(sum(x<<(n*i) for i in range(3) if p>>i&1) for p,g in G.items() for x in g)
        d+=len(omega)-gr;e+=gr-pr
        I=[]
        for N in range(1,8):
            I.append(intersect_dim([G[p] for p in G if not dot(N,p)],n))
        assert 4*sum(I)<=7*(gr-pr)
    vals=[price(rows,N,M,n) for N,M in FLAGS]
    assert 4*sum(x[0] for x in vals)<=28*d+21*e
    return d,e,4*d+3*e
def main():
    for p in sorted(D.glob('3x*.json')):
        m,ts=f.load(p,188)
        if any(x not in (0,1) for a,b,c in ts for x in a+b+c):continue
        f.brent(m,ts)
        rows=[(sum(x<<(i//2+3*(i%2)) for i,x in enumerate(a)),sum(x<<i for i,x in enumerate(b))) for a,b,c in ts]
        vals=[price(rows,N,M,m) for N,M in FLAGS]
        d=[v[0] for v in vals];k=5*m-len(ts)
        assert min(d)>=2*k
        gp=global_price(rows,m);assert gp[2]>=24*k
        print(p.name,'Dgroup, etot, 4D+3e',gp,'path price min/max',min(d),max(d),'hist',sorted(Counter(d).items()),'positive triple intersections',sum(any(b for a,b in v[1]) for v in vals))
if __name__=='__main__':
    R=[sum(1<<(p-1) for p in range(1,8) if not dot(N,p)) for N in range(1,8)]
    assert rank(R)==4
    from itertools import combinations
    bases=[I for I in combinations(range(7),4) if rank(R[i] for i in I)==4]
    print('Fano line-relation bases',len(bases),'per line',Counter(i+1 for b in bases for i in b))
    main()
