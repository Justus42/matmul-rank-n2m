from itertools import product, permutations
from collections import Counter
from explore import rank, tn, sx, trip, kerimg
from trans import TYPES,sigs,get_keys,filters
def gamma_models():
    res=[('only1',1,0,(1,2,3),(0,0,0),2,1),('only2',0,1,(0,0,0),(1,2,3),2,1),('equal',1,1,(1,2,3),(1,2,3),2,1),('indep',1,2,(1,2,3),(4,8,12),4,2),('proportional4',1,2,(1,2,3),(4,8,12),4,1)]
    for u,v in permutations((1,2,3),2):
      res.append((f'{u}/{v}',1,2,(v,v<<1,v^(v<<1)),(u,u<<1,u^(u<<1)),3,1))
    return res
def delta_models(gdim):
    bases=range(1<<gdim)
    # all normal forms relative to span of gammas: 0 extension, one new, two new
    vals=list(bases)+[1<<gdim]
    for d1 in vals:
      for d2 in list(bases)+[ (1<<gdim)|v for v in bases]+[1<<(gdim+1)]:
        # second new independent only if d1 already new
        if d2==1<<(gdim+1) and d1!=(1<<gdim):continue
        # first in base, second new -> normalize its base component to zero
        if d1 < (1<<gdim) and (d2>>gdim) and d2!=1<<gdim:continue
        yield d1,d2
def ndot(p,s):
    return sx(v for i,v in enumerate(s) if (p>>i)&1)
def ssum(a,b):return tuple(x^y for x,y in zip(a,b))
def allowed_keil(P,Q,g1,g2,d1,d2):
    s1=(0,g1,d1);s2=(0,g2,d2) if P==Q else (g2,0,d2)
    S=[(0,0,0),s1,s2,ssum(s1,s2)]
    if not any(s1+s2):return None
    # common binar normal point obstruction: both S_i are multiples of fixed n
    for n in range(1,8):
        if all(all(s[j]==(s[next(i for i in range(3) if n>>i&1)] if n>>j&1 else 0) for j in range(3)) for s in (s1,s2)):
            return None
    return S
def projected(P,Q,a,b,d,key):
    l,ts=key
    G=[sx(tn(r,abc[c],d) for i,(r,abc) in enumerate(((P,a),(Q,b))) if t>>i&1) for c,t in enumerate(ts)]
    inn=[c for c,p in enumerate(l) if not p&4]
    aa={c:trip(G[c],l[c],d) for c in inn}
    if None in aa.values():return None
    if len(inn)==3:
      if sx(aa.values()):return None
      Z=tn(l[1],aa[0],d)
    else:
      c=inn[0]
      if c==0:Z=tn(l[1],aa[0],d)
      elif c==1:Z=sx(G)^tn(l[0],aa[1],d)
      else:Z=G[1]^tn(l[1],aa[2],d)
    # subtract linear label map (Y contribution as in all-inner proof)
    Z^=sx(tn(r,abc[0],d) for i,(r,abc) in enumerate(((P,a),(Q,b))) if ts[1]>>i&1)
    return Z
def allkeys():
    return [( (p,q,p^q),(a,b,a^b)) for p,q in permutations(range(1,8),2) for a,b in product(range(4),repeat=2) if a or b]
def main():
  keys=allkeys()
  for P,Q in [(1,1),(1,2)]:
    ar=list(sigs()); ss=[]
    for b,w,typ,t in ar:
        k=get_keys(P,Q,typ)
        if filters(k,b,w,typ):ss.append((b,w,typ,t,{(l,ts):r for l,ts,r in k}))
    univer=Counter(); full=Counter(); has=Counter(); maxrank=Counter(); hmax=Counter()
    for name,g1,g2,ga,gb,d,r in gamma_models():
      gdim=rank((g1,g2)); hmin=4+d-r
      for d1,d2 in delta_models(gdim):
        S=allowed_keil(P,Q,g1,g2,d1,d2)
        if S is None:continue
        zvals={}
        for key in keys:
          l,ts=key
          if any(ndot(p,S[t]) for p,t in zip(l,ts)):continue
          z=projected(P,Q,ga,gb,d,key)
          if z is not None:zvals[key]=z
        zrk=rank(zvals.values())
        maxrank[name]=max(maxrank[name],zrk)
        if zrk<3*hmin-14:continue
        univer[name]+=1
        for b,w,typ,t,trans in ss:
          inter=zvals.keys() & trans.keys()
          ik=[(l,ts,trans[(l,ts)]) for l,ts in inter]
          if not filters(ik,b,w,typ):continue
          rk=rank(zvals[k] for k in inter)
          if rk<3*hmin-14:continue
          full[name]+=1
          has[b]+=1
          hmax[min(8,(rk+14)//3)]+=1
    print(P,Q,'univer',univer,'maxrank',maxrank,'full',full,'beta',has,'maxh',hmax)
if __name__=='__main__':main()
