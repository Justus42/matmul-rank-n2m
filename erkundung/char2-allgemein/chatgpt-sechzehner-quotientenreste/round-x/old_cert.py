"""One-quotient-line exchange certificate; exact across every characteristic-2 extension."""
from base import *
from fast import fi,lat,fk
from random import Random
from collections import defaultdict

def prod(a,b,m):return sum(b<<(2*m*j)for j in range(6)if a>>j&1)

def coord(U,x):
    D={}
    for i,y in enumerate(U):
        h=1<<i
        while y:
            j=y.bit_length()-1
            if j in D:z,k=D[j];y^=z;h^=k
            else:D[j]=y,h;break
    h=0
    while x:
        j=x.bit_length()-1
        if j not in D:return None
        y,k=D[j];x^=y;h^=k
    return h

def wedge(x,y,n):
    return sum((((x>>i&1)*(y>>j&1))^((x>>j&1)*(y>>i&1)))<<k for k,(i,j)in enumerate(combinations(range(n),2)))

def setup(T,m):
    brent(T,m)
    R0=[prod(a,b,m)for a,b,c in T];R=basis(R0);assert len(R)==len(T)
    B={a:basis(c for p,b,c in T if p==a)for a in range(1,64)}
    A={a:basis(b for p,b,c in T if p==a)for a in range(1,64)}
    F={a:canonical(red(prod(a,1<<i,m),R)for i in range(2*m))for a in A}
    sat={a:fk([red(prod(a,1<<i,m),R)for i in range(2*m)])for a in A}
    assert all(len(sat[a])==len(A[a])==len(B[a])==sum(p==a for p,b,c in T)for a in A)
    return R,F,A,B

def small_density(B):
    I=[a for a,U in B.items()if U]
    # Every three distinct nonempty output spaces stand in direct sum.
    for J in combinations(I,3):
        U=sum((B[a]for a in J),[]);assert rank(U)==len(U)
    print('nonempty labels',len(I),'triple direct tests',len(list(combinations(I,3))))
    for n in (5,6):
        cases=tests=relations=0;hist=Counter()
        for J in combinations(I,n):
            cases+=1
            U=sum((B[a]for a in J),[]);K=fk(U);s=len(K)
            if s<2:continue
            relations+=1;hist[s]+=1
            dims=[len(B[a])for a in J];off=[sum(dims[:i])for i in range(n)]
            R=[basis(sum(((x>>(o+j))&1)<<i for i,x in enumerate(K))for j in range(d))for o,d in zip(off,dims)]
            W=[[wedge(x,y,s)for x,y in combinations(V,2)]for V in R];nn=s*(s-1)//2
            # 5 labels: one may have two independent vectors.
            # 6 labels: every fibre is one-dimensional.
            for ex in ([-1]if n==6 else list(range(5))):
                assert rank(sum((V for i,V in enumerate(W)if i!=ex),[]))==nn
                tests+=1
        print('exterior',n,'subsets',cases,'relation cases',relations,'kernel dimensions',sorted(hist.items()),'rank tests',tests)
    # Independent F2 check: no 3 different-label pairs have the same nonzero sum.
    V=[(a,xor(x for i,x in enumerate(U)if s>>i&1))for a,U in B.items()for s in range(1,1<<len(U))]
    D=defaultdict(list)
    for (a,x),(b,y)in combinations(V,2):
        if a!=b:D[x^y].append(((a,x),(b,y)))
    assert max(map(len,D.values()))==2
    print('binary pair sum histogram',sorted(Counter(map(len,D.values())).items()))
    # Deliberate limit: a 5-space with 7 independent per-label rows exists.
    C4={tuple(sorted(H[0]+H[1]))for H in D.values()if len(H)==2};X=defaultdict(list)
    for Q in C4:
        for v in Q:X[v].append(Q)
    found=False
    for Q in sorted(C4):
        for v in Q:
            for R in X[v]:
                W=set(Q+R)
                if len(W)!=7:continue
                C={}
                for a,x in W:C.setdefault(a,[]).append(x)
                if sum(map(rank,C.values()))==7 and rank([x for a,x in W])<=5:
                    found=True;break
            if found:break
        if found:break
    assert found
    print('counterprobe dimension 5: 7 selected rows, span',rank([x for a,x in W]))
    return V

def sample_repair(T,m,R,F,B,delta):
    I=[a for a,V in F.items()if not red(delta,V)]
    assert len(I)==5
    R0=[prod(a,b,m)for a,b,c in T];add=[]
    for a in I:
        coeff=coord([prod(a,1<<i,m)for i in range(2*m)]+R0,delta);assert coeff is not None
        b=coeff&((1<<(2*m))-1);add.append((a,b,0))
    K=fk(R0+[prod(a,b,m)for a,b,c in add]);assert len(K)==4
    rng=Random(513);H=Counter()
    for trial in range(20):
        W=[rng.randrange(1<<(3*m))if i<trial%5 else 0 for i in range(4)]
        h=rank(W);S=basis(W)
        U=[(a,b,c^xor(W[j]for j,w in enumerate(K)if w>>i&1))for i,(a,b,c)in enumerate(T+add)]
        brent(U,m)
        cost=sum(rank(c for p,b,c in U if p==a)for a in range(1,64))
        s=sum(len(fi(S,V))for V in B.values())
        activation=sum(bool(c)for a,b,c in U[len(T):])
        assert cost>=len(T)-s+activation>=len(T)
        H[h,cost]+=1
    print('20 actual exchange lifts: rank/cost hist',sorted(H.items()))

if __name__=='__main__':
    m,T=load('s0.json');R,F,A,B=setup(T,m)
    L=lat(list(F.values()));H=Counter();rays=[]
    for U in L:
        I=[a for a,V in F.items()if all(not red(x,V)for x in U)]
        H[len(I)]+=1
        if len(I)==5:rays.extend(U)
    assert max(H)==5 and len(rays)==2
    print('full quotient intersection lattice',len(L),sorted(H.items()))
    print('all saturated label dimensions sum',sum(map(len,A.values())))
    small_density(B)
    sample_repair(T,m,R,F,B,min(rays))
    # Counterprobe: two new quotient lines can create 10 new label dimensions,
    # hence the effective one-line exchange argument does not automatically generalize.
    Q=canonical(rays);g=sum(len(fi(Q,V))for V in F.values());assert len(Q)==2 and g==10
    print('counterprobe two new directions: added quotient dimensions',len(Q),'label gains',g,'kernel',g-len(Q))
    # Counterprobe: three pairwise independent labels are not enough for density ≤ h+1.
    # A binary [6,2,4] code has six coordinate vectors modulo the code, every triple
    # independent, and all six lie in a 4-space.
    D=basis([0b001111,0b110011]);K=null(D,6)
    V=[sum(((x>>i)&1)<<j for j,x in enumerate(K))for i in range(6)]
    assert rank(V)==4 and all(rank(J)==3 for J in combinations(V,3))
    print('counterprobe triple direct only: six vectors rank four')
    from dual_price import lift_check
    for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json'):
        m,T=load(p);lift_check(T,m,p)
    print('OK')
