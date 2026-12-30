import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from boundary import *
def data(i):
 z=list(readforms())[i][0];J,Uq,E,marks,Yp,keys=jdata(z);Q=coords(Uq)
 Iw=basis(Q[tensor(p,v,5)] for p,q in FR2 for v in E[p]&E[q]&E[p^q])
 assert len(Iw)==len(Uq)-1
 h=null(Iw,len(Uq))[0];pr=lambda x:dot(h,Q[x])
 return z,J,Uq,E,marks,Yp,keys,Q,Iw,h,pr

def test(i,j,gset,need,mutant=False):
 z,J,Uq,E,marks,Yp,keys,Q,Iw,h,pr=data(i);d=14-j;H=Counter();wit=None
 # k_in=1, rho=0, e=0, rank T=10. s_B=25-j-10.
 budget=15-j
 # Canonical outside tuple for at most 3 known marked groups. If j=11 and g=3, distinct by slice LS.
 # At d=2 there are exactly two nonzero outside vectors; use all tuples, no symmetry needed.
 starts=list(product(tuple(v for v in range(1,1<<d,2)),repeat=len(gset)))
 if d==3 and len(gset)==3:starts=[(1,3,5)]
 if d==3 and len(gset)==2:raise ValueError('invoke OGL Q for j11/g2 instead')
 ex=budget-len(gset);assert 0<=ex<=1
 shapes=set()
 for start in starts:
  base={(c,4):[v]for c,v in zip(gset,start)}
  extras=[None] if ex==0 else [(c,P,v)for c in range(3)for P in PTS for v in range(2,1<<d,2)]
  for extra in extras:
   g={k:list(a)for k,a in base.items()};
   if extra:c,P,v=extra;g.setdefault((c,P),[]).append(v)
   if sum(rank(a)for a in g.values())!=budget:continue
   if rank(x for a in g.values()for x in a)!=d:continue # pure-width
   Bs=[basis(tensor(P,w,d)for (cc,P),W in g.items()if cc==c for w in W)for c in range(3)];B=basis(x for a in Bs for x in a);Vb=basis(tensor(1<<c,w,3*d)for c in range(3)for w in Bs[c]);
   # For j11/12 equality S, dim projected B exactly budget. For j13 only B_in dimension23, still projection ranks <=2, and both marked slots independent in separate colors, so equals2.
   if len(Vb)!=budget:continue
   def cut(V,L):return len(V)-rank(reduce(xor,(rem((v>>(a*d))&((1<<d)-1),L)<<(a*d)for a in range(9)),0)for v in V)
   fl={11:21,12:22,13:24,14:27};binrank=j+10
   sub=[basis(L)for L in subs(tuple(1<<a for a in range(d)))];sub=[L for L in sub if len(L)<d]
   if not mutant and any(cut(Vb,L)>fl[j+len(L)]-binrank for L in sub):H['pure slice']+=1;continue
   shapes.add(tuple(Bs))
 H['shapes']=len(shapes)
 for Bs in sorted(shapes):
  B=basis(x for a in Bs for x in a);Vb=basis(tensor(1<<c,w,3*d)for c in range(3)for w in Bs[c]);yschoices=[[v for v in range(1<<d)if (v&1)==pr(Yp[j][2+a])]for j in range(2)for a in range(2)]
  pp=lambda p,q,x,y:(tensor(p,x,d),tensor(q,y,d),tensor(p^q,x^y,d))
  for yz in product(*yschoices):
   H['entries']+=1;Y=[(Yp[k][0],Yp[k][1],yz[2*k],yz[2*k+1])for k in range(2)];ys=[pp(*v)for v in Y];psi=[tensor(q,x^y,d)for p,q,x,y in Y];V=basis((*Vb,*(path(*v,d)for v in Y)))
   if len(V)<27-fl[j]:H['Vrank']+=1;continue
   # Need at least 27 - f(j+dim L) on quotient by each L. This is
   # not cut(V,L)<=... with j=13 where V-kernel may be > B_in.
   if not mutant and any(len(V)-cut(V,L)<27-fl[j+len(L)] for L in sub):H['slice']+=1;continue
   opts=[]
   for p,q,l,ll in keys:
    qr={(pr(x),pr(y))for x,y,g in ll};assert len(qr)==1;O=set()
    for x,y in product(range(1<<d),repeat=2):
     if (x&1,y&1) not in qr:continue
     g=tuple(a^reduce(xor,(ys[k][c]for k in range(2)if l>>k&1),0)for c,a in enumerate(pp(p,q,x,y)))
     if any(rem(g[c],Bs[c])for c in range(3)):continue
     e=tensor(q,x^y,d)^reduce(xor,(psi[k]for k in range(2)if l>>k&1),0);O.add(e)
    if O:opts.append((p,q,l,O))
   if allowed_count(opts)<need:H['missing key']+=1;continue
   if rank((*B,*(t for _,_,_,O in opts for t in O)))<3*d:H['span']+=1;continue
   H['pass']+=1;wit=(Bs,yz,tuple((p,q,l,tuple(sorted(O)))for p,q,l,O in opts))
 return H,wit

if __name__=='__main__':
 for i in range(24,30):
  for need in ([5,6] if i in (24,25,26,28) else [6]):
   for j in (11,12):
    h,w=test(i,j,(0,1,2),need)
    print(i,need,j,sorted(h.items()),w,flush=True)
