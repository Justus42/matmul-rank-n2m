#!/usr/bin/env python3
"""Binary quotient of width 4; all three classes of each plane counted jointly."""
from collections import Counter
import json

def ten(p,x,w):
    return sum(x << (i*w) for i in range(3) if (p>>i)&1)
def pf(p,q,x,y,w):
    return ten(p,x,w) | (ten(q,y,w)<<(3*w)) | (ten(p^q,x^y,w)<<(6*w))
def si(p,q,x,y,w):
    return ten(p,x,w)|(ten(p,y,w)<<(3*w))|(ten(q,x,w)<<(6*w))|(ten(q,y,w)<<(9*w))
def red(x,B):
    for i,b in B.items():
        if x>>i&1:x^=b
    return x
def basis(xs):
    B={}
    for x in xs:
        x=red(x,B)
        if x:B[x.bit_length()-1]=x
    return dict(sorted(B.items(),reverse=True))
def test(w,B,needO,needA,rankwant, cut=None):
    """cut optional list of (map,rank_required), unused in width four run."""
    zmap=Counter(); omap=Counter(); lifts={}; inact=[]
    for p in range(8):
      for q in range(8):
        if not (p or q):continue
        vs=set()
        for x in range(1<<w):
          for y in range(1<<w):
            if not (x or y):continue
            u=red(pf(p,q,x,y,w),B)
            t=si(p,q,x,y,w)
            if u:lifts.setdefault(u,[]).append(t);vs.add(u)
            else:inact.append(t)
        zmap.update(vs)
        if p and q and p!=q:omap.update(vs)
    # A true plane has at least two supported nonzero classes.  Count each
    # once via the first two supported numeric representatives in the plane.
    seen=passing=full=0
    z=list(sorted(zmap))
    hist=Counter()
    for i,u in enumerate(z):
      for v in z[i+1:]:
        w0=u^v
        if w0<v and w0 in zmap:continue
        seen+=1
        a=zmap[u]+zmap[v]+zmap[w0]
        o=omap[u]+omap[v]+omap[w0]
        if a<needA or o<needO:continue
        passing+=1
        m=len(basis(inact+lifts[u]+lifts[v]+lifts.get(w0,[])))
        hist[m]+=1
        if m==rankwant:full+=1
        assert m<=rankwant
    return seen,passing,full,hist

def main():
    H=Counter();tot=Counter();bybases=set()
    for p in range(1,8):
      for q in range(1,8):
        if p==q:continue
        ps=(1,2,3,p,q,p^q);xs=(1,2,3,4,8,12)
        B=basis(ten(l,r,4)<<(12*(k%3)) for k,(l,r) in enumerate(zip(ps,xs)))
        assert len(B)==6
        key=tuple(B.values())
        if key in bybases:continue
        bybases.add(key)
        cnt,pa,full,h=test(4,B,4,7,20)
        H.update(h);tot.update(seen=cnt,pass_count=pa,full=full)
    print('Rahmen',len(bybases))
    print('Ebenen',tot['seen'],'Paare bestanden',tot['pass_count'],'Rang 20',tot['full'])
    print('Ranghistogramm',sorted(H.items()))
if __name__=='__main__':main()
