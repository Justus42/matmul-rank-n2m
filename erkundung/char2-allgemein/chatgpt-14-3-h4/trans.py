from itertools import product, permutations
from collections import Counter
def sx(vs):
    a=0
    for v in vs:a^=v
    return a
def rank(V):
    b={}
    for v in V:
        while v:
            k=v.bit_length()-1
            if k in b:v^=b[k]
            else:b[k]=v;break
    return len(b)
def tn(a,b,d=2):return sum(b<<(i*d) for i in range(a.bit_length()) if a>>i&1)
def trip(G,p):
    return next((a for a in range(4) if tn(p,a)==G),None)
TYPES=[(0,0),(1,0),(0,1),(1,1),(1,2)]
def sigs():
    for b in [(6,6,11),(6,7,10),(6,8,9),(7,7,9),(7,8,8)]:
      for w in product(*[range(1,n+1) for n in b]):
       for typ in product(range(5),repeat=3):
        t=tuple(rank(TYPES[i]) for i in typ)
        if any(3*(ww+tt)<17+bb for ww,tt,bb in zip(w,t,b)):continue
        if sum(w)<14:continue
        yield b,w,typ,t
def get_keys(P,Q,typ):
    alpha=[TYPES[i] for i in typ]
    keys=[]
    ff=next(f for f in (4,) if True)
    for p,q in permutations(range(1,8),2):
      l=(p,q,p^q)
      for a,b in product(range(4),repeat=2):
       if not (a or b):continue
       ts=(a,b,a^b)
       rr=[trip(sx(tn(r,alpha[c][i]) for i,r in enumerate((P,Q)) if t>>i&1),pc) for c,(pc,t) in enumerate(zip(l,ts))]
       if None in rr:continue
       keys.append((l,ts,tuple(rr)))
    return keys
def filters(keys,b,w,typ):
    # outside either active on outer point; for P=Q L chosen 1,2
    if not any(any(p&4 for p in l) for l,ts,r in keys):return False
    if len(keys)<3:return False
    for c in range(3):
      for e in range(3):
        if e==c:continue
        mu=max(0,17+b[c]-3*w[c])
        if rank(tn(l[e],r[c]) for l,ts,r in keys)<mu:return False
    return True
if __name__=='__main__':
    allsig=list(sigs()); print('signatures',len(allsig),Counter(b for b,w,typ,t in allsig))
    for P,Q in [(1,1),(1,2)]:
      out=[]
      for b,w,typ,t in allsig:
        keys=get_keys(P,Q,typ)
        if filters(keys,b,w,typ):out.append((b,w,typ,t,len(keys)))
      print(P,Q,len(out),Counter(b for b,w,typ,t,n in out))
      print('t patterns',sorted(set((b,t) for b,w,typ,t,n in out)))
