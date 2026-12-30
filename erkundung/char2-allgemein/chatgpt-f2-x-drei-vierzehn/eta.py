import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
def data(z):
 i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
 J=[x for x in range(32)if all(v>>x&1 for v in MP)];eta,=null(basis(J),5);L=[P for P in range(1,8)if MP[P-1].bit_count()==32];alpha,=null(basis(L),3)
 def et(x):return reduce(xor,(x[j]for j in range(5)if eta>>j&1),0)
 def pr(x):return tuple(et(x[a*5:a*5+5])for a in range(len(x)//5))
 def ev(x):assert all(v<=1 for v in x);return bits(x)
 assert len(J)==16 and len(L)==3 and L[0]^L[1]==L[2]
 assert all(et(x) in (0,1) and (P in L or not et(x)) for c in range(3) for P in range(1,8) for x in F[c][P-1])
 assert all(not et(mu[c][P-1])for c in range(3)for P in range(1,8))
 E=[ev(pr(x))for x in EC]
 flags=tuple(sum(1<<l for l,P in enumerate(L)if any(et(x)for x in F[c][P-1]))for c in range(3))
 # Each projection of each local active block into A/P and eta.
 BA=[[[rem(ev(pr(block[P-1])),(P,))for P in L]for block in B[c]]for c in range(3)]
 j=[sum(not (p,q,p^q)[c]for (p,q),_,_ in YY)for c in range(3)]
 slack=[2*b[c]-3*g[c]+3*td[c]+j[c]-17 for c in range(3)]
 A=[l for pql,_,_ in VV for l in [pql[2]]]
 invs=[sum(1<<a for a,((p,q),_,_)in enumerate(YY)if not(p,q,p^q)[c])for c in range(3)]
 locs=[(p,q)for p in L for q in L if p!=q]
 return L,flags,BA,slack,A,invs,locs,E
def solve(z,mut=False,global_test=False):
 L,flags,BA,slack,A,invs,locs,E=data(z);ne=len(A)
 ok=[];h=Counter()
 for fl in product(*[[m for m in range(8)if m&f==f]for f in flags]):
  # Mandatory projection rank of pure symmetric L0 directions, plus all active.
  P0=basis(tensor(P,P,3)for l,P in enumerate(L)if any(v>>l&1 for v in fl))
  for mask in range(64):
   if mask.bit_count()>17-ne:continue
   ps=[locs[j]for j in range(6)if mask>>j&1]
   if any(any(not(fl[c]>>L.index(P)&1)for c,P in enumerate((p,q,p^q)))for p,q in ps):continue
   if global_test and rank((*P0,*E,*(tensor(q,p,3)for p,q in ps)))!=6:h['global']+=1;continue
   valid=True
   for c in range(3):
    ia=[rem((q,p,q)[c],((p,q,p^q)[c],))<<(3*L.index((p,q,p^q)[c])) for p,q in ps]
    # Build actual projected active columns, preserving invisible bits.
    aa=[sum(v<<(3*l)for l,v in enumerate(bb)if fl[c]>>l&1)|((A[i]&invs[c])<<9)for i,bb in enumerate(BA[c])]
    r=rank((*aa,*ia))
    demand=2*fl[c].bit_count()+invs[c].bit_count()-slack[c]
    if r<demand and not mut:valid=False;break
   if valid:ok.append((fl,mask))
   else:h['local']+=1
 return ok,h
def same(z):
 L,flags,BA,slack,A,invs,locs,E=data(z)
 lo,hi=z[5].index(7),z[5].index(10)
 assert slack[lo]==slack[hi]==0 and not invs[lo] and not invs[hi]
 assert flags[lo].bit_count()==1
 # All nonzero eta-active block projections are on forced slots, tested
 # on the full affine functions by data(). Extra slots have outer row zero.
 for c in range(3):
  af=sum(1<<l for l in range(3)if any(bb[l]for bb in BA[c]))
  assert af==flags[c]
 l=(flags[lo]&-flags[lo]).bit_length()-1;P=L[l]
 assert flags[hi]>>l&1
 r=rank(bb[l]for bb in BA[hi]);assert r==1
 v=next(x for x in L if x!=P)
 assert rank([bb[l]for bb in BA[hi]]+[rem(v,(P,))])==2
 return flags[hi].bit_count(),r
if __name__=='__main__':
 H=Counter();M=Counter()
 for f in open('rows.txt').read().split():
  z=read('data/'+f);L,flags,*_=data(z)
  if not f.startswith('231'):
   H[same(z)]+=1
   # Direct mask calculation is a separate check of the one-slot argument.
   ok,h=solve(z);assert not ok
   m,_=solve(z,mut=True,global_test=True);assert m
  else:
   ok,h=solve(z)
   assert ok==solve(z,global_test=True)[0]
   M[len(ok)]+=1
   print(f,'flags',flags,'survive',ok,'local reject',h['local'])
 print('same-null uniform local obstruction (high occupied slots, deficient rank)',sorted(H.items()))
 print('mutant permit independent orientation at forbidden high slot: rank 2 for all',sum(H.values()))
 print('mixed rows by remaining scalar patterns',sorted(M.items()))
 assert sum(H.values())==64 and M=={0:8,1:2}
