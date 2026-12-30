import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fibres import *
def jdata(z):
 src,k,d,c,p1,p2,L,*_=z;_,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p1,p2,L)
 J=basis(set.intersection(*(set(M[P])for P in PTS)))
 def pr(x):return reduce(xor,(rem((x>>(5*a))&31,J)<<(5*a)for a in range(3)),0)
 Uq=basis(pr(u)for u in U);dU=len(Uq);m=15
 E={P:set(rem(v,J)for v in M[P])-{0}for P in PTS}
 marks=[(P,v,c)for P in PTS for v in sorted(E[P])for c in range(3)]
 # Each M_P/J is one-dimensional in the five forms.
 if any(len(E[P])>1 for P in PTS):return None
 Yp=[(p,q,pr(x),pr(y))for p,q,x,y in Y]
 path=lambda p,q,x,y:(tensor(p,x,m),tensor(q,y,m),tensor(p^q,x^y,m))
 ys=[path(*a)for a in Yp];keys=[]
 for p,q,l,g,e,x,y in V:
    choices=[]
    for n in sorted(set(M[p])&set(M[q])):
      xx=pr(x^tensor(p,n,5));yy=pr(y^tensor(q,n,5))
      gg=tuple(a^reduce(xor,(ys[j][i]for j in range(2)if l>>j&1),0)for i,a in enumerate(path(p,q,xx,yy)))
      choices.append((xx,yy,gg))
    keys.append((p,q,l,tuple(sorted(set(choices)))))
 return J,Uq,E,marks,Yp,keys
def scanq(z,return_masks=False):
 J,Uq,E,marks,Yp,keys=jdata(z);H=Counter();wit=None
 rhs=basis(tau(a,v,15)for a in (1,2,4)for v in Uq);r0=len(rhs);k=z[1];
 Evec=[tensor(a,u,15)for a in (1,2,4)for u in Uq]
 L0=[]
 for j in range(5):
    for w in (1,2,4):
        L0.append(bits(dot(a,cross(w,bits((u>>(5*i+j))&1 for i in range(3))))for a in (1,2,4)for u in Uq))
 L0=basis(L0);gap=17-3*len(J)-len(L0)
 Out=[reduce(xor,(Evec[j]for j in range(len(Evec))if v>>j&1),0)for v in null(L0,len(Evec))]
 def target(y):
    val=0
    for a in range(3):
        v=(y>>(15*a))&32767;val^=v<<(30*a+15);val^=v<<(30*(a+3))
    return val
 priceV=[target(y)for y in Out]
 threshold={1:1,2:3,3:4}[len(Uq)];masks=[]
 # local color pure pair product spans exactly their path group plus tau.
 for mask in range(1<<len(marks)):
    B=[[]for _ in range(3)];R=[];have={}
    for i,(P,v,c) in enumerate(marks):
        if not mask>>i&1:continue
        X=tensor(P,v,5);b=tensor(P,X,15);B[c].append(b);have[c,P,v]=True
        # actual paired products of given nonzero visible colour:
        # colour0: (P,0;X,0) and (P,P;X,0)
        # derive from path/section: two left-rank1 factors whose sole nonzero path is colour c.
        # enumerate all p,q in {0,P}, x,y in {0,X} with that path.
        for p,q,x,y in product((0,P),(0,P),(0,X),(0,X)):
          if not(p or q)or not(x or y):continue
          gg=(tensor(p,x,15),tensor(q,y,15),tensor(p^q,x^y,15))
          want=tuple(b if c==j else 0 for j in range(3))
          if gg==want:R.append(prodv(p,q,x,y,15))
    B=[basis(b)for b in B]
    # lower bound on sum of projected group ranks from Lemma S ker dimension 11.
    if sum(map(len,B))<threshold:H['pure-price']+=1;continue
    for p,q,x,y in Yp:R.append(prodv(p,q,x,y,15))
    RY=basis(R);price=rank(rem(t,RY)for t in priceV)
    if price>gap:H["output-price"]+=1;continue
    for p,q in FR2:
      for v in E[p]&E[q]&E[p^q]:
        if all((c,P,v)in have for c,P in enumerate((p,q,p^q))):
          R.append(prodv(p,q,tensor(p,v,5),tensor(q,v,5),15))
    # allow every locally compatible active key (relax actual number/global Y values)
    K=[]
    for p,q,l,opts in keys:
      ok=False
      for x,y,g in opts:
        if all(rem(t,B[c])==0 for c,t in enumerate(g)):
          ok=True;R.append(prodv(p,q,x,y,15))
      if ok:K.append((p,q,l))
    if allowed_count(K)<(6 if k==0 else 5):H['key']+=1;continue
    rr=basis(R)
    if any(rem(t,rr)for t in rhs):H['brent']+=1;continue
    H['pass']+=1;masks.append(mask)
    if wit is None:wit=(mask,K,len(rr))
 return (len(Uq),len(marks),H,wit,masks) if return_masks else (len(Uq),len(marks),H,wit)
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
    if z[0]!='new' and jdata(z) is not None:print(i,z[0],z[1],scanq(z),flush=True)
