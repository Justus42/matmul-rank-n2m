import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from normgap import *
def brute(r,sig):
 if not r:return 0
 forced=set(range(1,1<<r))
 for R in PTS:
  d,space,_=allmaps(r,sig,(R,))
  forced={l for l in forced if not any(ev(z,l,d)for z in space)}
 if not forced:return 0
 for S in REL:
  d,space,_=allmaps(r,sig,S)
  if any(all(ev(z,l,d)for l in forced)for z in space):return 1
 return 2
if __name__=='__main__':
 # Enumerate independently direct point intersections and actual maps.
 sigs=set()
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new':continue
  _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);n=len(V);target=3*len(U)-len(SI);E=[rem(a[4],SI)for a in V]
  for a in range(1<<n):
   sz=a.bit_count()
   if not 5<=sz<=12:continue
   if rank(E[j]for j in range(n)if a>>j&1)<target:continue
   KS=[V[j][:3]for j in range(n)if a>>j&1]
   if allowed_count(KS)<sz:continue
   bi=label_info(Y,KS)
   if not any(sum(minbeta(bi,rc))<=25 for rc in ([-1] if z[1]==0 else [-1,0,1,2])if sz>=6 or rc>=0):continue
   sigs.update(places(Y,KS))
 H=Counter();examples={}
 for r,sig in sorted(sigs):
  k=gap(r,sig);b=brute(r,sig);assert k==b;H[r,k]+=1
  examples.setdefault((r,k),(r,sig))
 print('audit signatures',len(sigs),sorted(H.items()),flush=True)
 # Deliberate mutant: testing label classes separately ignores their linear
 # relation. Select r=2 pattern where each class individually is at most
 # two-point but the joint bound is positive.
 for r,sig in sorted(sigs):
  if r!=2 or gap(r,sig)==0 or not all(gap(1,(s,))==0 for s in sig if s):continue
  print('mutant independent labels accepts',r,sig,'joint gap',gap(r,sig),flush=True);break
 else:raise AssertionError('no mutant')
