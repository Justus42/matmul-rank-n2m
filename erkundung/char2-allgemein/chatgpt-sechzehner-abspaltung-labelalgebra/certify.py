from paired import alltest
from conductor_model import direct_test
from affinetable import run
from conductor_cut import cond
from field import check, tr, mult_structure
from fieldcuts import mode8
from fieldverify import verify
from cuts import *
from algebra import *
def main():
 alltest()
 run()
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','left2-positive.json','eta-scalar13.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','aug1.json','aug3.json','mixed-mult.json','basis-bad.json','weight-counter.json'):
  m,T=load(tag);brent(T,m);print(tag,m,len(T),flush=True);cond(T,m)
 direct_test()
 for tag in ('s0.json','k4-actual.json','left2-positive.json','mixed-mult.json'):
  m,T=load(tag);K=local(T);A=blocks(K,m);N,U=transport(T,m)
  print(tag,'blocks',len(A),'transport',N,'ker',len(U),'hull',hull(A,U,m)[:2],flush=True)
  V=min(A.values(),key=rank)
  if rank(V)==1:
   AA={k:tr(W,m)for k,W in A.items()}
   x=next(x for x in V if x);y=next(x for x in tr(V,m)if x)
   print(tag,'rank one block forward/dual hull',hull(A,[x],m)[:2],hull(AA,[y],m)[:2],flush=True)
 S=check();m,T=load('mixed-mult.json');K=local(T);ST=tr(S,m)
 for n,d,V in ((2,0,S),(3,1,ST)):mode8(K,m,n,d,V)
 verify()
if __name__=='__main__':main()
