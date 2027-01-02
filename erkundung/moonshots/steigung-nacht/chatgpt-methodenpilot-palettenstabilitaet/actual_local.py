from rebasis import *
from local_model import frames
from itertools import product
def main():
  A=[p|(q<<2)for p,q in frames] # convert col major 2x2 -> row major outer 3
  A=[((a&1)|((a>>2&1)<<1)|((a>>1&1)<<2)|((a>>3&1)<<3))for a in A]
  spaces=[(),(1,),(2,),(3,),(1,2)]
  tar=[(1<<0)|(1<<3),(1<<4)|(1<<7)]
  C=Counter();examples=[]
  for B in product(spaces,repeat=6):
    cols=[ten(a,b,2)for a,Ba in zip(A,B)for b in Ba]
    r=len(cols)
    if r<4 or r>6 or rank(cols)!=r:continue
    if rank(cols+tar)!=r:continue
    # no rank-one-A products in local S
    if any(rank(cols+[ten(a,b,2)])==r for a in range(1,16) if not cross((a&1)|((a>>2&1)<<1),((a>>1&1)|((a>>3&1)<<1))) for b in (1,2,3)):continue
    P=[(a,b)for a,Ba in zip(A,B)for b in Ba]+[(16,1),(32,2)]
    T,_=complete_products(P,1)
    rr,o,sig,q=stat(T,1)
    u=rr-3 # subtract Y contributions? U_C supported only O: |O|-rank C_O.
    co=[c for a,b,c in T if a<16]
    u=len(co)-rank(co)
    eps=rr+o-6;D=eps-u;delta=D-2*q
    C[rr,o,sig,q,delta]+=1
    if sig and delta==0 and q:examples.append((B,T))
  print('genuine local 2x2x1+one row, exchange-free',sorted(C.items()),'positive sigma q Delta0',len(examples))
  if examples:print(examples[0])
if __name__=='__main__':main()
