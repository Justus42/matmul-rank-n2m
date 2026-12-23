"""Independent direct GF(4) product enumeration, with explicit field table."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pencil import spaces,basis,red
from gf4general import test4,rank3
from collections import Counter
# 0,1,w,w+1
M=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
counts=Counter()
def direct(f,d,mode):
    sig={}
    for b in range(1<<(2*d)):
        lo=b&((1<<d)-1);hi=b>>d
        vals=[]
        for i in range(3):
            a,c=f[2*i:2*i+2]; z=0
            for j in range(d):
                av=((a>>j)&1)|(((c>>j)&1)<<1)
                bv=((lo>>j)&1)|(((hi>>j)&1)<<1)
                z^=M[av][bv]
            vals.append(z)
        sig.setdefault(tuple(vals),[]).append(b)
    rows=[]
    for a in range(1,64):
        A=[(a>>(2*j))&3 for j in range(3)]
        X,Y=(A[0],A[1]) if mode==0 else (M[2][A[0]]^A[1],A[2])
        for (j,k,i),bs in sig.items():
            if M[X][j]!=M[Y][k] or M[X][j]!=M[X^Y][i]:continue
            for b in bs:
                word=0
                for p in range(6):
                    if a>>p&1:word|=b<<(2*d*p)
                rows.append(word)
    P=basis(rows)
    targets=[(1<<(2*d*(2*i)+d+j)) ^ (1<<(2*d*(2*i+1)+j)) for i in range(3) for j in range(d)]
    miss=sum(bool(red(t,P)) for t in targets)
    return len(P),miss
for L in spaces(6):
    piv=basis(L); nonpiv=[j for j in range(6) if j not in piv]
    d=len(nonpiv); forms=[]
    for j in range(6):
        q=red(1<<j,piv);forms.append(sum(1<<i for i,p in enumerate(nonpiv) if q>>p&1))
    if not rank3(forms,d):continue
    for mode in (0,1):
        a=test4(forms,d,mode);b=direct(forms,d,mode);assert a==b,(mode,L,a,b)
        assert b[1]>0
        counts[mode,d]+=1
print("GF4 independent direct product enumeration agrees")
for k,v in sorted(counts.items()):print("mode",k[0],"dimension",k[1],"excluded",v)
