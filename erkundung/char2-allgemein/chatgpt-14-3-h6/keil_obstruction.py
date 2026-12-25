"""Non-common scalar keil models for higher-theta local constraints.
These are not full lifts or Brent witnesses.
"""
from itertools import product
from collections import defaultdict
S=[{0},{0,1},{0,2},{0,3},{0,1,2,3}]
P=range(1,8)
def rank(vals):
    s={0}
    for v in vals:s|={x^v for x in s}
    return len(s).bit_length()-1
def support(k,a):return [c for c in range(3) if a not in k[c]]
def coset(k,a):return min(a^x for x in k)
def dot(a,b):return (a&b).bit_count()%2
def pos(k,a,y,vs):
    if y:
        for p in P:
            l=tuple(p if a not in k[c] else 0 for c in range(3))
            if all(dot(x,v)==0 for x,v in zip(l,vs)):return l
    else:
        for p,q in product(P,repeat=2):
            if p==q:continue
            l=(p,q,p^q)
            if all(dot(x,v)==0 for x,v in zip(l,vs)):return l
    return None

for u in (0,1,2):
    Y=set(range(1,3-u));found={}
    for k in product(S,repeat=3):
        if k[0]&k[1]&k[2]!={0}:continue
        d=tuple(2-rank(x) for x in k);theta=sum(d)-2
        if theta<2:continue
        if any(len(support(k,a))<2 or (a in Y and len(support(k,a))!=2) for a in (1,2)):continue
        bad=False
        for a in (1,2,3):
            s=support(k,a)
            if len(s)==1:
                c=s[0]
                if any(coset(k[c],a)==coset(k[c],b) for b in (1,2)):bad=True
        if bad:continue
        typ=(theta,tuple(sorted(d)), max(sum(a in k[c] for a in Y) for c in range(3)))
        if typ in found:continue
        for a,b,x,y in product(range(8),repeat=4):
            V=((a,x,a^x),(b,y,b^y),(a^b,x^y,a^b^x^y))
            if rank(z for v in V for z in v)<2:continue
            if any(V[c][i-1] for c in range(3) for i in k[c] if i):continue
            l1=pos(k,1,1 in Y,[v[0] for v in V])
            l2=pos(k,2,2 in Y,[v[1] for v in V])
            if l1 is None or l2 is None:continue
            found[typ]=(tuple(tuple(sorted(s)) for s in k),V,l1,l2)
            break
    print("u",u,"noncommon local keil types",len(found))
    for k,v in sorted(found.items()):print(k,v)
