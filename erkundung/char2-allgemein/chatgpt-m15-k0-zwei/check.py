#!/usr/bin/env python3
"""Independent checks: normal-pair classification, rank-one criterion, direct X-coordinate target tests."""
from pathlib import Path
from itertools import product,combinations
import re
ROOT=Path(__file__).resolve().parent

def rank(xs):
    p={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in p:x^=p[j]
            else:p[j]=x;break
    return len(p)

def ker(rows,n):
    # column-image elimination, retaining the combination of basis vectors
    piv={};sol=[]
    for i in range(n):
        y=sum(((r>>i)&1)<<j for j,r in enumerate(rows));x=1<<i
        while y:
            j=y.bit_length()-1
            if j in piv:b,z=piv[j];y^=b;x^=z
            else:piv[j]=(y,x);break
        if not y:sol.append(x)
    return sol

def cross(a,b):
    return sum((((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
def dot(a,b):return (a&b).bit_count()%2

def field_classification():
    # -1 = absent support label, 0 = present but no common nonzero normal, 1..7 = common normal.
    checked=0; d2=0; one=0; two=0
    for a,b,c in product(range(-1,8),repeat=3):
        ls=(a,b,c)
        if sum(x>=0 for x in ls)<2:continue
        maps=[(x,y) for x,y in product(range(8),repeat=2) if all(l<0 or w in (0,l) for l,w in zip(ls,(x,y,x^y))) ]
        d=rank(x|(y<<3) for x,y in maps);assert len(maps)==1<<d and d<=2
        checked+=1
        if d==2:
            d2+=1;pos=[x for x in ls if x>=0];assert all(x>0 for x in pos)
            if len(pos)==3:assert len(set(pos))==1
            if len(set(pos))==1:one+=1
            else:assert len(pos)==2 and len(set(pos))==2;two+=1
            # K0 has a basis of single-normal maps, i.e. rank one in A x U.
            singles=[x|(y<<3) for x,y in maps if rank([x,y])==1]
            assert rank(singles)==2
    print('K0 support cases',checked,'dimension2',d2,'one-normal',one,'two-normal',two)
    # matrix criterion over F2: x . (a x Mx) = 0 as a polynomial iff M in F2 I + a tensor phi.
    pairs=0;I=1|(2<<3)|(4<<6)
    for a in range(1,8):
        models={d*I ^ sum((a if phi>>j&1 else 0)<<(3*j) for j in range(3)) for d,phi in product(range(2),range(8))}
        for M in range(512):
            c=[cross(a,(M>>(3*j))&7) for j in range(3)]
            zero=all(not(c[i]>>i&1) for i in range(3)) and all((c[i]>>j&1)==(c[j]>>i&1) for i,j in combinations(range(3),2))
            assert zero==(M in models);pairs+=1
    print('rank-one representative criterion',pairs,'matrix-point pairs')

def three_label_classification():
    # Optional transfer u=3: normalize three independent present labels to the axes.
    checked=d2=0
    for ns in product(range(8),repeat=3):
        base_mask=0;single=0;values={}
        for c in range(8):
            if any(c>>i&1 and not ns[i] for i in range(3)):continue
            base_mask|=1<<c
            v=[ns[i] if c>>i&1 else 0 for i in range(3)]
            if rank(v)==1:single|=1<<c
            values[c]=v
        opts=[]
        for e in (3,5,6,7):
            ms=[]
            for L in range(-1,8):
                bm=0
                for c,v in values.items():
                    y=0
                    for i in range(3):
                        if e>>i&1:y^=v[i]
                    if L<0 or y in (0,L):bm|=1<<c
                ms.append(bm)
            opts.append(ms)
        for a,b,c,d in product(*opts):
            m=base_mask&a&b&c&d;checked+=1
            if m.bit_count()==4:
                d2+=1;assert m&single
    print('optional u=3 support cases',checked,'dimension2',d2,'all contain a single-normal field')

def colg(z,g):return sum(((z>>(6*i+g))&1)<<i for i in range(3))
def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
    return r

def parse_fixed(line):
    ss=line.split('|');bs,c,idx,*p=map(int,ss[0].split());T=list(map(int,ss[1].split()));m=re.search(r'normals (\d+),(\d+)',line);N=tuple(map(int,m.groups())) if m else tuple(range(1,8));return c,p,T,N

def tensor(a,b):return sum(b<<(30*i) for i in range(6) if a>>i&1)
MONO=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def prepare(c,p,T,Ns,ss=None,q=None,swapped=True):
    X=ker(T,18);assert len(X)==15
    cols=[[colg(x,g) for x in X] for g in range(6)]
    # form values on A x X, independent from C++: use upper monomial lift symbolically
    qvals={}
    if q is not None:
        for a in range(8):
            qvals[a]=sum((sum(((a>>i)&1)*dot((q>>(6*k))&63,(x>>(6*j))&63) for k,(i,j) in enumerate(MONO))%2)<<l for l,x in enumerate(X))
    pf=[0]*c+p
    out=[]
    for a0,a1 in product(range(8),repeat=2):
        if not(a0 or a1):continue
        N=cross(a0,a1);active=N in Ns
        fam=pf if ss is None else [mul(x,ss[Ns.index(N)]) for x in pf] if active else [0]*6
        eq=[]
        for g in range(6):
            ww=[0]*9
            for i,y in enumerate(cols[g]):
                x0=cross(a0,y);x1=cross(a1,y)
                w0=(0,x0,x1) if swapped else (x0,x1,0)
                w1=(x0,x1,0) if swapped else (0,x0,x1)
                for j in range(3):
                    for l in range(3):
                        ww[3*j+l]|=((w0[j]>>l)&1)<<i
                        ww[3*j+l]|=((w1[j]>>l)&1)<<(15+i)
            if active:
                for j,l in product(range(3),repeat=2):
                    if fam[g]>>j&1 and N>>l&1:ww[3*j+l]|=1<<30
            eq.extend(ww)
        if not active:eq.append(1<<30)
        form=None
        if q is not None:form=[qvals[a0]<<15,qvals[a0]^(qvals[a1]<<15),qvals[a1]]
        out.append((a0|(a1<<3),N,active,eq,form))
    return out

def solve(prep,n=None):
    basis={}
    def add(x):
        while x:
            j=x.bit_length()-1
            if j in basis:x^=basis[j]
            else:basis[j]=x;return True
        return False
    for a,N,active,eq,form in prep:
        rows=eq
        if form is not None:
            e=[v|((dot(N,n[k]) if active else 0)<<30) for k,v in enumerate(form)]
            rows=eq+e
        for x in ker(rows,31):add(tensor(a,x&((1<<30)-1)))
    missing=0
    for i in range(3):
        for j in range(15):
            x=(1<<(30*i+j))^(1<<(30*(i+3)+15+j));missing+=add(x)
    return 45-missing

def main():
    field_classification()
    three_label_classification()
    count=0
    for name in ['msamp0.txt','msamp1.txt']:
        for l in (ROOT/'ref'/name).read_text().splitlines():
            tag,r,B,t0,t1,t2,n1,n2,s1,s2=l.split();assert tag=='R'
            r=int(r);T=list(map(int,[t0,t1,t2]));Ns=tuple(map(int,[n1,n2]));ss=tuple(map(int,[s1,s2]));v=solve(prepare(4,[1,2],T,Ns,ss));assert v==r,(l,v);count+=1
    print('moving direct X-coordinate samples',count,'agree')
    line=(ROOT/'ref'/'twomask.txt').read_text().splitlines()[0];c,p,T,Ns=parse_fixed(line)
    good=solve(prepare(c,p,T,Ns));wrong=solve(prepare(c,p,T,Ns,swapped=False));assert good==45 and wrong<45
    print('counterprobe: missing J2 swap',good,'->',wrong)
    # Independent exhaustive n(z)-choices for sample form classes, directly in X-coordinates.
    count=0
    for l in (ROOT/'ref'/'qsamples.txt').read_text().splitlines():
        c,p,T,Ns=parse_fixed(l[2:]);q=int(re.search(r'\| q ([0-9a-f]+)',l)[1],16);best=int(re.search(r'best (\d+)',l)[1]);
        plane=cross(*Ns);assert plane in (1,2,4);axes=[1<<i for i in range(3) if not(plane>>i&1)];vals=[0,axes[0],axes[1],axes[0]^axes[1]]
        P=prepare(c,p,T,Ns,q=q);vals2=[solve(P,n) for n in product(vals,repeat=3)];assert max(vals2)==best,(l,max(vals2));print('independent form sample',count+1,'best',best,'choices',len(vals2));count+=1
    print('independent form samples',count,'agree')
if __name__=='__main__':main()
