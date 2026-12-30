import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from jquot import *
# Compact U/J coordinates for fast 36-bit products, not arbitrary 15-bit ambient.
def coords(U):
 r={}
 for mask in range(1<<len(U)):
    v=reduce(xor,(u for i,u in enumerate(U)if mask>>i&1),0)
    r[v]=mask
 return r
def stats(terms,d=3):
    R=basis(prodv(p,q,x,y,d)for p,q,x,y in terms)
    F=defaultdict(list)
    for p,q,x,y in terms:F[p|(q<<3)].append(x|(y<<d))
    return R,sum(rank(w)for w in F.values())
def run(z):
 J,Uq,E,marks,Yp,keys=jdata(z);H=Counter();wit=None
 Uc=coords(Uq);d=len(Uq);threshold={1:1,2:3,3:4}[d];k=z[1];minact=6 if k==0 else 5
 rhs=basis(tau(a,v,d)for a in (1,2,4)for v in (1<<j for j in range(d)))
 for mask in range(1<<len(marks)):
    B=[[]for _ in range(3)];R=[];have={}
    for i,(P,v,c) in enumerate(marks):
        if not mask>>i&1:continue
        X=tensor(P,v,5);b=tensor(P,X,15);B[c].append(b);have[c,P,v]=True
        for p,q,x,y in product((0,P),(0,P),(0,X),(0,X)):
          if not(p or q)or not(x or y):continue
          gg=(tensor(p,x,15),tensor(q,y,15),tensor(p^q,x^y,15))
          want=tuple(b if c==j else 0 for j in range(3))
          if gg==want:R.append((p,q,Uc[x],Uc[y]))
    B=[basis(b)for b in B]
    if sum(map(len,B))<threshold:H['pure-price']+=1;continue
    for p,q,x,y in Yp:R.append((p,q,Uc[x],Uc[y]))
    In=[]
    for p,q in FR2:
      for v in E[p]&E[q]&E[p^q]:
        if all((c,P,v)in have for c,P in enumerate((p,q,p^q))):
          In.append((p,q,Uc[tensor(p,v,5)],Uc[tensor(q,v,5)]))
    K=[]
    for p,q,l,opts in keys:
      O=[]
      for x,y,g in opts:
        if all(rem(t,B[c])==0 for c,t in enumerate(g)):O.append((p,q,Uc[x],Uc[y]))
      if O:
        assert len(set(O))==1,('not fixed active',p,q,l,O)
        K.append((p,q,l,O[0]))
    if allowed_count(K)<minact:H['key']+=1;continue
    if any(rem(t,stats((*R,*In,*(row[3]for row in K)),d)[0])for t in rhs):H['initial brent']+=1;continue
    H['mask']+=1
    for n in range(minact,len(K)+1):
      for KS in combinations(K,n):
        if allowed_count(KS)<n:continue
        RS=R+[r[3]for r in KS]
        for mask2 in range(1<<len(In)):
          TT=RS+[x for i,x in enumerate(In)if mask2>>i&1]
          Q,s=stats(TT,d);r=len(Q)
          if any(rem(t,Q)for t in rhs):H['brent']+=1;continue
          H['actual Q']+=1
          if s<2*r-(69-5*(14-d)):H['VP']+=1;continue
          H['pass']+=1;wit=(mask,[(p,q,l)for p,q,l,_ in KS],mask2,r,s);return H,wit
    # could stop at witness, but full enumeration valuable
 return H,wit
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
    if z[0]!='new' and jdata(z) is not None:print(i,z[0],z[1],run(z),flush=True)
