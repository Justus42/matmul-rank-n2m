"""Exact, standard-library-only verification of the Fano normal syndrome certificate.
Bit vectors are row/column masks over F2; no external inputs other than the two Brent controls."""
from itertools import permutations, combinations
from pathlib import Path
import json
from collections import Counter
import random

def xor(xs):
    z=0
    for x in xs:z^=x
    return z
def basis(xs):
    b={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k not in b:b[k]=x;break
            x^=b[k]
    return [b[k]for k in sorted(b)]
def rank(xs):return len(basis(xs))
def null(rows,n):
    b={x.bit_length()-1:x for x in basis(rows)}
    out=[]
    for j in range(n):
        if j in b:continue
        x=1<<j
        for k,r in sorted(b.items()):
            if (r&x).bit_count()%2:x^=1<<k
        out.append(x)
    return out
def inter(A,B,n):return null(null(A,n)+null(B,n),n)
def cols(rows,n):return [sum(((r>>j)&1)<<i for i,r in enumerate(rows))for j in range(n)]
def cross(a,b):
    return next(n for n in range(1,8)if not((a&n).bit_count()%2 or (b&n).bit_count()%2))
def ten(p,x,m):return sum(x<<(m*j)for j in range(3)if p>>j&1)

FR=sorted((cross(a,b),(a,b,a^b))for a in range(1,8)for b in range(1,8)if a!=b)
K4=[(n,F)for n,F in FR if F[0]<4 and F[1]>=4 and F[2]>=4]
BX=sorted({(p,c)for n,F in K4 for c,p in enumerate(F)})
ED=[(n,F,c)for n,F in K4 for c in (1,2)]
LR=[sum(1<<(3*BX.index((F[d],d))+j)for d in (0,c)for j in range(3)if n>>j&1)for n,F,c in ED]
L=cols(LR,3*len(BX))
H=null(L,len(ED))
def sy(r):return sum(((r&h).bit_count()%2)<<j for j,h in enumerate(H))
R={}
for p in range(4,8):
    for c in (1,2):
        I=[i for i,(n,F,d)in enumerate(ED)if F[c]==p]
        # All opposite-coordinate rows plus the own coordinate at the first incident edge.
        r=sum(1<<i for i in I if ED[i][2]!=c)
        r|=1<<next(i for i in I if ED[i][2]==c)
        R[p,c]=r
assert len(K4)==12 and len(BX)==11 and rank(L)==19 and len(H)==5
assert len({sy(r)for r in R.values()})==1 and sy(next(iter(R.values())))
print('K4: normal matrix',len(LR),len(L),'rank',rank(L),'common syndrome',sy(next(iter(R.values()))))
print('syndrome representatives',[(p,c,hex(r))for (p,c),r in sorted(R.items())])

def group_data(F,b):
    U={(p,c):basis(a for n,fr,a in F if fr[c]==p)for p in range(1,8)for c in range(3)}
    S=sum(map(len,U.values()))
    N={n:basis(a for q,fr,a in F if n==q)for n in range(1,8)}
    return U,S,N
def norm_excess(F,b):
    U,S,N=group_data(F,b)
    # g variables in ambient 3*b per box, explicit annihilator-on-box kernel
    Z=[]
    keys=[k for k,V in U.items()if V]
    for n,fr,a in F:
        for c in (1,2):
            Z.append(sum(a<<(3*b*keys.index((fr[d],d))+j*b)for d in (0,c)for j in range(3)if n>>j&1))
    # normal rank independent of adding unused representative directions
    return 2*S-3*b-rank(Z)

def circ_tests():
    hist=Counter()
    for r in range(2,9):
        b=r-1
        for I in combinations(range(8),r):
            A=[[]for _ in range(8)]
            for j,i in enumerate(I):A[i]=[1<<j if j<b else (1<<b)-1]
            F=[(n,fr,a)for n,fr in K4 for a in null(A[fr[1]-4]+A[fr[2]],b)]
            U,S,N=group_data(F,b)
            # only check true input hypotheses: six full normal spans plus central colour and actual deficits
            if any(len(N[n])!=b for n in range(1,8)if n!=4):continue
            if [null(U[p,c],b)for c in (1,2)for p in range(4,8)]!=A:continue
            assert norm_excess(F,b)>=1
            hist[r]+=1
    print('circuit controls (full normal spans, exact deficits)',sorted(hist.items()))

def uniform_terms(A,B,b):
    return [(n,fr,a)for n,fr in K4 for a in null(A[fr[1]-4]+B[fr[2]-4],b)]
def rand_tests():
    rng=random.Random(286)
    checked=Counter()
    for b in (2,3,4,8,12,24):
        for j in range(80):
            A=[[]for _ in range(4)];B=[[]for _ in range(4)]
            for _ in range(rng.randrange(1,2*b+1)):
                W=rng.choice(A+B);W.append(rng.randrange(1,1<<b))
            F=uniform_terms(A,B,b);U,S,N=group_data(F,b)
            if any(len(N[n])!=b for n in range(1,8)if n!=4):continue
            d=max(0,10*b-S)
            assert norm_excess(F,b)>=d
            checked[b]+=1
    print('wide K4 controls',sorted(checked.items()))

def universal(F,b):
    o=len(F)
    group_eq=[]
    for p in range(1,8):
        for c in range(3):
            for i in range(b):
                group_eq.append(xor(((1<<(2*j+c))if c<2 else 3<<(2*j))for j,(n,fr,a)in enumerate(F)if fr[c]==p and a>>i&1))
    W=null(group_eq,2*o);m=len(W)
    q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W))
    T=[[(p,q((1<<(2*j+c))if c<2 else 3<<(2*j)))for c,p in enumerate(fr)]for j,(n,fr,a)in enumerate(F)]
    D=[ten(p,x,m)for row in T for p,x in row]
    classes=[ten(row[0][0],row[1][1],m)for row in T]
    D0=rank(D);cr=rank(D+classes)-D0
    deficit=sum(rank(x for row in T for p0,x in [row[c]]if p0==p)for p in range(1,8)for c in range(3))-D0
    return m,o,D0,cr,deficit
def counterprobes():
    tests=[('mixed 2-circuit',[[1],[],[],[]],[[],[1],[],[]],1,(6,7,12,6,0)),
           ('pure 4-circuit',[[],[],[],[]],[[1],[2],[4],[7]],3,(22,24,42,24,1)),
           ('mixed 4-circuit',[[1],[2],[],[]],[[4],[],[7],[]],3,None)]
    for name,A,B,b,expect in tests:
        F=uniform_terms(A,B,b);z=universal(F,b)
        if expect is not None:assert z==expect,(name,z)
        print('universal counterprobe',name,'m,o,D0,class rank,defect',z)
        assert z[3]<z[1] or z[4]>0
def normal_patterns():
    for pattern in ((0,0,1),(0,1,2)):
        FF=[(n,fr)for n,fr in FR if n!=4 and any(fr[c]==p for p,c in enumerate(pattern,1))]
        count=Counter((p,c)for n,fr in FF for c,p in enumerate(fr)if p>=4)
        if pattern==(0,0,1):
            # colour 0 is available once, every frame on the other centre uses it
            assert all(count[p,0]==1 for p in range(4,8))
            print('two equal centres: rare colour incidence 1 at each outer point')
        else:
            assert set(count.values())=={2}
            for b in (1,2,4,8):
                F=[(n,fr,1<<i)for n,fr in FF for i in range(b)]
                U,S,N=group_data(F,b)
                assert S==15*b and norm_excess(F,b)>=3*b
                print('three distinct centres',b,'S',S,'normal excess',norm_excess(F,b))

def load():
    P=Path(__file__).parent
    t=json.loads((P/'s0.json').read_text())
    mask=lambda x:sum(int(a)<<i for i,a in enumerate(sum(x,[])))
    J=json.loads((P/'k4-actual.json').read_text())
    return [(79,16,[tuple(mask(t0[k])for k in ('u','v','w'))for t0 in t]),(109,J['m'],J['terms'])]
def brent(T,m):
    C=[0]*(6*2*m)
    for a,b,c in T:
        for i in range(6):
            if a>>i&1:
                for j in range(2*m):
                    if b>>j&1:C[i*2*m+j]^=c
    for i in range(6):
        for j in range(2*m):
            target=1<<((i//2)*m+j%m)if i%2==j//m else 0
            assert C[i*2*m+j]==target
def algorithm(T,m,label):
    brent(T,m)
    O=[];D=[]
    for a,b,c in T:
        p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
        x=b>>m;y=b&((1<<m)-1)
        row=((p,x),(q,y),(p^q,x^y))
        D.extend(ten(p0,x0,m)for p0,x0 in row)
        if p and q and p!=q:O.append(row)
    groups={(p,c):[(j,x)for j,row in enumerate(O)for p0,x in [row[c]]if p0==p]for p in range(1,8)for c in range(3)}
    L0=null([sum(((x>>i)&1)<<j for j,x in vv)for vv in groups.values()for i in range(m)],len(O))
    b=len(L0)
    F=[]
    for j,row in enumerate(O):
        fr=tuple(p for p,x in row);F.append((cross(*fr[:2]),fr,sum(((z>>j)&1)<<i for i,z in enumerate(L0))))
    U,S,N=group_data(F,b)
    D0=[ten(p,x,m)for row in O for p,x in row]
    classes=[ten(row[0][0],row[1][1],m)for row in O]
    assert rank(D+classes)-rank(D)==len(O)
    defect=sum(rank(x for j,x in V)for V in groups.values())-rank(D0)
    z=norm_excess(F,b)
    assert 0<=z<=defect and S+defect>=10*b
    print('Brent control',label,'m',m,'r',len(T),'b',b,'S',S,'normal excess',z,'defect',defect)
    return O,F
def rotate(T,m):
    out=[]
    for a,b,c in T:
        aa=sum((((a>>(2*i+1))&1)<<(2*i)) | ((((a>>(2*i))^(a>>(2*i+1)))&1)<<(2*i+1))for i in range(3))
        x=b>>m;y=b&((1<<m)-1)
        out.append((aa,(x^y)|(y<<m),c))
    return out
def direct(blocks):
    m=sum(w for w,T in blocks);off=0;out=[]
    for w,T in blocks:
        for a,b,c in T:
            bb=sum(((b>>(i*w))&((1<<w)-1))<<(i*m+off)for i in range(2))
            cc=sum(((c>>(i*w))&((1<<w)-1))<<(i*m+off)for i in range(3))
            out.append((a,bb,cc))
        off+=w
    return m,out
def central_projector_test(F):
    b=rank(a for n,fr,a in F)
    assert b==max(a.bit_length()for n,fr,a in F)
    U,S,N=group_data(F,b)
    # central partitions on the coefficient dual: each basis vector has one central colour,
    # and same partition at all three points; verify by direct sum of common intersections.
    Z=[inter(inter(U[1,c],U[2,c],b),U[3,c],b)for c in range(3)]
    assert sum(map(len,Z))==rank(sum(Z,[]))==b
    assert all(U[p,c]==Z[c] or rank(U[p,c]+Z[c])==len(Z[c])==len(U[p,c])for p in (1,2,3)for c in range(3))
    print('commuting-centre Brent positive: joint colour dimensions',list(map(len,Z)))
def main():
    circ_tests();rand_tests();counterprobes();normal_patterns()
    for label,m,T in load():algorithm(T,m,label)
    label,m,T=load()[0];T1=rotate(T,m);T2=rotate(T1,m)
    w,W=direct([(m,T),(m,T1),(m,T2)])
    _,F=algorithm(W,w,'three colour-cycled 79ers')
    central_projector_test(F)
if __name__=='__main__':main()
