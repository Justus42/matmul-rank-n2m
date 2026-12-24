"""Independent exact check of selected Omega pools recorded by cardinality.cpp."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from flag import *
def path(a,b,n=18):
    a0=a&7;a1=a>>3
    b0=b&((1<<n)-1);b1=b>>n
    vals=[(a0,b1),(a1,b0),(a0^a1,b0^b1)]
    return sum(sum(x<<(n*i) for i in range(3) if p>>i&1)<<(3*n*c) for c,(p,x) in enumerate(vals))
def right_from(a,v):
    a0=(a&-a).bit_length()-1
    right=(v>>(36*a0))&((1<<36)-1)
    assert v==tensor(a,right,18)
    return right
def inter(B,T):
    return [conv(x,T) for x in ker_cols([rem(B,t) for t in T])]
def audit(T,u,rta,dk,rows):
    X,S=model(T);n=18
    Y={a:S[a] if not cross(a&7,a>>3) else [] for a in range(1,64)}
    YB=bas(x for b in Y.values() for x in b)
    target=[tau(p,x,n) for p in (1,2,4) for x in X]
    assert rank([rem(YB,t) for t in target])==rta
    omega=[]
    for a,v,nn,j in rows:
        assert cross(a&7,a>>3) and not rem(bas(S[a]),v)
        omega.append((a,v,j))
    assert len(omega)==19+u
    # In fact all these recorded rows have independent original products.
    assert rank(v for a,v,j in omega)==len(omega)
    ext=[v|(j<<216) for a,v,j in omega]
    assert rank(j for a,v,j in omega)==dk
    full=bas(list(YB.values())+ext)
    assert all(not rem(full,t) for t in target)
    assert len(full)-len(YB)==rta+dk
    lA=lP=99
    for N,M in FLAGS:
        tg=[tau(p,x,n) for p in ker_eq([N],3) for x in X]
        D0=[]
        for c in range(1,4):
            B=bas([v for a in PART[N,M][c-1] for v in Y[a]]+[v|(j<<216) for a,v,j in omega if lead(a,N,M)==c])
            D0+=inter(B,tg)
        da=rank(D0);dp=rank(rem(YB,t) for t in D0)
        lA=min(lA,da);lP=min(lP,dp)
        assert da>=2 and dp>=max(0,2-(19+u-(rta+dk)))
    # Exact same local-price relaxation on this *selected* pool.
    Ypaths={p:[] for p in range(1,8)}
    for a,vecs in Y.items():
        p=(a&7) or (a>>3)
        if not vecs:continue
        for v in vecs:Ypaths[p].append(path(a,right_from(a,v)))
    wp={}
    for p in range(1,8):
        wp[p]=len(ker_eq(list(T)+[sum(1<<(6*i+g) for i in range(3) if cross(p,1<<i)>>ell&1) for g in range(6) for ell in range(3)],18))
    costs=[]
    for p in range(1,8):
        others=bas(x for q,bs in Ypaths.items() if q!=p for x in bs)
        d=rank(rem(others,path(a,right_from(a,v)))|(j<<162) for a,v,j in omega)
        costs.append(max(0,d-u))
    over=sum(max(0,c-wp[p]) for p,c in enumerate(costs,1))
    ok=max(sum(costs),23+over)<=27-u
    print('witness',T,'u',u,'rta/dk',rta,dk,'flag minima',lA,lP,'point costs',costs,'point price passes',ok)
    return u,ok
def main():
    lines=(D/'cardinal-witnesses.txt').read_text().splitlines();i=0;counts=Counter()
    while i<len(lines):
        a=lines[i].split();i+=1
        if not a or a[0]!='WITNESS':continue
        T=tuple(map(int,a[1:5]));u=int(a[6]);rta=int(a[8]);dk=int(a[10]);num=int(a[14]);rows=[]
        for l in lines[i:i+num]:
            v=l.split();assert v[0]=='ROW';a0=int(v[1]);x=sum(int(v[j+2])<<(64*j) for j in range(4));rows.append((a0,x,int(v[6]),int(v[7])))
        i+=num
        counts[audit(T,u,rta,dk,rows)]+=1
    print('witness totals (u,point price)',sorted(counts.items()))
    assert sum(counts.values())==11
if __name__=='__main__':main()
