import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pilot import *
from purewindows import subspaces,fullwindow,lift
from extension import outspan,components
from ext4def2 import membership_pairs
from ext4 import basis,piv,red

def witnesses():
 T=load('s0');l1,l2,d=4,4096,6272;U=check_cut(direct(T,T,16,16),32,l1|(l2<<16),d|(d<<16),154)
 V=check_cut(U,31,268435536,14364,149)
 for f,m,S in [('mixed154.json',31,U),('mixed149.json',30,V)]:
  x=json.load(open(f));assert x=={'format':[3,2,m],'ring':'F2','terms':[list(t) for t in S]};verify(S,m)
 print('mixed witnesses independently checked',len(U),len(V))
 bad=V[:];a,b,c=bad[0];bad[0]=(a,b,c^1)
 try:verify(bad,30)
 except AssertionError:print('counterprobe corrupted output rejected')
 else:raise AssertionError('mutant accepted')
 try:project(T,16,1,2)
 except AssertionError:print('counterprobe degenerate cut rejected')
 else:raise AssertionError('degenerate cut accepted')

def remaining():
 S=subspaces()
 for f in NAMES:
  T=load(f);count=0
  for F in sorted(S[4],key=lambda x:tuple(sorted(x))):
   if fullwindow(T,F,16) is not None:continue
   terms=[t for t in T if t[0] in F];n=len(terms);d1=n-rk([b for a,b,c in terms]);d2=n-rk([c for a,b,c in terms]);
   if min(d1,d2)<3:continue
   z=1 if d2<=d1 else 2;J,terms,w,other,V,W=outspan(T,16,F,z);K=components(W,F,w);r0=rk([x for X in K.values() for x in X]);P=piv(W);Q={a:basis([red(lift(a,1<<j,w),P) for j in range(w)])for a in sorted(F-{0})}
   M,H,Qp=membership_pairs(Q);print('4D REST',f,tuple(sorted(F)),'n',n,'defects',d1,d2,'required color capacity',n-r0,'line multiplicities',sorted(Counter(x.bit_count()for x in M.values()).items()));count+=1
  assert count==6
if __name__=='__main__':witnesses();remaining()
