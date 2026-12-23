import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pencil import *
from collections import Counter
def mul(a,b):
    v=pmul(a,b)
    if v&4:v^=7
    return v
def tensor6(a,b,d):
    return sum(b<<(2*d*j) for j in range(6) if a>>j&1)
def test4(forms,d,mode):
    allprods=[]
    vals=[]
    for i in range(3):
        p,q=forms[2*i:2*i+2]
        row=[]
        for j in range(2*d):
            b0=(1<<j)&((1<<d)-1);b1=(1<<j)>>d
            z=((p&b0).bit_count()%2)^((q&b1).bit_count()%2) | ((((q&b0).bit_count()^(p&b1).bit_count()^(q&b1).bit_count())%2)<<1)
            row.append(z)
        vals.append(row)
    for a in range(1,64):
        A=[(a>>(2*i))&3 for i in range(3)]
        X,Y=(A[0],A[1]) if mode==0 else (mul(2,A[0])^A[1],A[2])
        ls=(X,Y,X^Y)
        checks=[[mul(l,z) for z in row] for l,row in zip(ls,vals)]
        eqs=[sum((((checks[0][j]^checks[k][j])>>l)&1)<<j for j in range(2*d)) for k in (1,2) for l in (0,1)]
        off=lin_solve(eqs,[0]*4,2*d)
        allprods.extend(tensor6(a,v,d) for v in off[1])
    P=basis(allprods)
    targets=[(1<<(2*d*(2*i)+d+j)) ^ (1<<(2*d*(2*i+1)+j)) for i in range(3) for j in range(d)]
    miss=sum(bool(red(t,P)) for t in targets)
    return len(P),miss
def rank3(forms,d):
    from itertools import combinations,permutations
    for cols in combinations(range(d),3):
        q=[[((forms[2*i]>>c)&1)|(((forms[2*i+1]>>c)&1)<<1) for c in cols] for i in range(3)]
        v=0
        for perm in permutations(range(3)):v^=mul(mul(q[0][perm[0]],q[1][perm[1]]),q[2][perm[2]])
        if v:return True
    return False
def run():
  for mode in (0,1):
    counts=Counter()
    for L in spaces(6):
        piv=basis(L); nonpiv=[j for j in range(6) if j not in piv]
        d=len(nonpiv); forms=[]
        for j in range(6):
            q=red(1<<j,piv)
            forms.append(sum(1<<i for i,p in enumerate(nonpiv) if q>>p&1))
        if not rank3(forms,d):continue
        r,miss=test4(forms,d,mode)
        counts[d,miss==0]+=1
    print(mode, sorted(counts.items()))
if __name__=="__main__":run()
