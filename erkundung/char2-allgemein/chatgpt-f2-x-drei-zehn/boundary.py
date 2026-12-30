import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from qslice import *
def data(i):
 z=list(readforms())[i][0];J,Uq,E,marks,Yp,keys=jdata(z);Q=coords(Uq);Iw=basis(Q[tensor(p,v,5)] for p,q in FR2 for v in E[p]&E[q]&E[p^q]);assert len(Iw)==2
 h=null(Iw,3)[0];pr=lambda x:dot(h,Q[x]);return z,J,Uq,E,marks,Yp,keys,Q,Iw,h,pr

def j12(i,mutant=False):
 z,J,Uq,E,marks,Yp,keys,Q,Iw,h,pr=data(i);d=2;H=Counter();wit=None
 # Each pure quotient group outside the inactive plane has a prescribed
 # nonzero image in X/T'. Here exactly P=4 in all three colours.
 Pset={(P,c)for P,v,c in marks if pr(tensor(P,v,5))};assert {P for P,c in Pset}=={4}
 for s in product((1,3),repeat=3):  # functional to X/T' is low bit
  if rank(s)!=2:continue
  Bs=[(tensor(4,v,d),)for v in s];B=basis(x for b in Bs for x in b);assert len(B)==2
  for yz in product(range(4),repeat=4):
   if any((v&1)!=pr(Yp[j][2+a])for j in range(2)for a,v in enumerate(yz[2*j:2*j+2])):continue
   Y=[(Yp[j][0],Yp[j][1],yz[2*j],yz[2*j+1])for j in range(2)]
   pp=lambda p,q,x,y:(tensor(p,x,d),tensor(q,y,d),tensor(p^q,x^y,d))
   ys=[pp(*v)for v in Y];psi=[tensor(q,x^y,d)for p,q,x,y in Y]
   H['entries']+=1
   # LS on X_in of dim12 equality f12=22: projected V rank5, and
   # on a line of quotient V-intersection <= f13-f12=2.
   V=basis((*[tensor(1<<c,b,3*d)for c in range(3)for b in Bs[c]],*(path(*v,d)for v in Y)))
   if not mutant:
    if len(V)!=5:H['Vrank']+=1;continue
    if any(len(V)-rank(reduce(xor,(rem((v>>(a*d))&3,(q,))<<(a*d)for a in range(9)),0)for v in V)>2 for q in (1,2,3)):H['LS']+=1;continue
   opts=[]
   for p,q,l,ll in keys:
    # all of six keys required; image in quotient line is fixed, any
    # solution allowed in the other coordinate.
    qr={(pr(x),pr(y))for x,y,g in ll};assert len(qr)==1
    O=set()
    for x,y in product(range(4),repeat=2):
     if (x&1,y&1) not in qr:continue
     g=tuple(a^reduce(xor,(ys[j][c]for j in range(2)if l>>j&1),0)for c,a in enumerate(pp(p,q,x,y)))
     if any(rem(g[c],Bs[c])for c in range(3)):continue
     e=tensor(q,x^y,d)^reduce(xor,(psi[j]for j in range(2)if l>>j&1),0)
     O.add(e)
    opts.append(O)
   if any(not x for x in opts):H['missing key']+=1;continue
   if rank((*B,*(t for O in opts for t in O)))<6:H['span']+=1;continue
   if not any(rank((*B,*v))==6 for v in product(*opts)):H['simultaneous']+=1;continue
   H['pass']+=1;wit=(s,yz,tuple(tuple(sorted(x))for x in opts))
 return H,wit

if __name__=='__main__':
 for i in [80,81]:print(i,j12(i), 'MUT',j12(i,True))

def j11(i,mutant=False):
 z,J,Uq,E,marks,Yp,keys,Q,Iw,h,pr=data(i);d=3;H=Counter();wit=None
 # Three outside group vectors are pairwise distinct by the equality slice
 # f12-f11=1. Choose an ordered basis and h=low bit; stabilizer transitive.
 # 1,3,5 independent, h=1 all three.
 initial={(c,4):[v]for c,v in enumerate((1,3,5))};shapes=[]
 for c in range(3):
  for P in PTS:
   for v in (2,4,6):
    g={k:list(a)for k,a in initial.items()};g.setdefault((c,P),[]).append(v)
    gg={k:basis(a)for k,a in g.items()};B=[basis(tensor(P,w,d)for (cc,P),W in gg.items()if cc==c for w in W)for c in range(3)];BB=basis(x for a in B for x in a)
    Vb=basis(tensor(1<<c,w,3*d)for c in range(3)for w in B[c]);
    if len(Vb)!=4:continue
    # prefilter formula for equality case: at most one dimension on each line
    def cut(V,L):return len(V)-rank(reduce(xor,(rem((v>>(a*d))&7,L)<<(a*d)for a in range(9)),0)for v in V)
    if not mutant and any(cut(Vb,(q,))>1 for q in range(1,8)):H['pure line']+=1;continue
    shapes.append((c,P,v,B,BB,Vb))
 H['shapes']=len(shapes)
 for c0,P0,v0,Bs,B,Vb in shapes:
  yschoices=[[v for v in range(8)if (v&1)==pr(Yp[j][2+a])]for j in range(2)for a in range(2)]
  for yz in product(*yschoices):
   H['entries']+=1;Y=[(Yp[j][0],Yp[j][1],yz[2*j],yz[2*j+1])for j in range(2)];pp=lambda p,q,x,y:(tensor(p,x,d),tensor(q,y,d),tensor(p^q,x^y,d));ys=[pp(*v)for v in Y];psi=[tensor(q,x^y,d)for p,q,x,y in Y]
   V=basis((*Vb,*(path(*v,d)for v in Y)))
   if len(V)!=6:H['Vrank']+=1;continue
   if not mutant and any(cut(V,L)>({1:1,2:3}[len(L)])for LL in subs((1,2,4))for L in [basis(LL)]if 0<len(L)<3):H['slice']+=1;continue
   opts=[]
   for p,q,l,ll in keys:
    qr={(pr(x),pr(y))for x,y,g in ll};assert len(qr)==1;O=set()
    for x,y in product(range(8),repeat=2):
     if (x&1,y&1) not in qr:continue
     g=tuple(a^reduce(xor,(ys[j][c]for j in range(2)if l>>j&1),0)for c,a in enumerate(pp(p,q,x,y)))
     if any(rem(g[c],Bs[c])for c in range(3)):continue
     e=tensor(q,x^y,d)^reduce(xor,(psi[j]for j in range(2)if l>>j&1),0);O.add(e)
    opts.append(O)
   if any(not x for x in opts):H['missing key']+=1;continue
   if rank((*B,*(t for O in opts for t in O)))<9:H['span']+=1;continue
   if not any(rank((*B,*v))==9 for v in product(*opts)):H['simultaneous']+=1;continue
   H['pass']+=1;wit=(c0,P0,v0,yz,tuple(tuple(sorted(x))for x in opts))
 return H,wit
if __name__=='__main__':
 for i in [80,81]:print('j11',i,j11(i),flush=True)
