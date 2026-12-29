from itertools import product
from collections import Counter
import closure as c
import keil_full as keil
import sys
def cap(mask):
 return sum(min(2,((mask>>(3*i))&7).bit_count()) for i in range(42))
def main():
 mode=sys.argv[1] if len(sys.argv)>1 else 'joint'
 minimum=int(sys.argv[2]) if len(sys.argv)>2 else 4
 threshold=int(sys.argv[3]) if len(sys.argv)>3 else 5
 for p,q in [(1,1),(1,2)]:
  C=Counter();H=Counter();w={}
  for d in product(*(range(c.dot(n,p)+c.dot(n,q)+1) for n in c.P)):
   s=sum(d)
   if s<minimum:continue
   for c1,c2 in product(range(3),repeat=2):
    H[s,'all']+=1
    ms=keil.masks(p,q,c1,c2) if mode.startswith('joint') else (c.ALL,)
    for mask in ms:
     if cap(mask)<threshold:continue # kappa<=12, 17 Omega
     r=c.solve(d,p,q,c1,c2,C,initial=mask,mincap=threshold)
     if r:
      H[s,'pass']+=1
      if mode=="joint-signatures":print("signature",p,q,c1,c2,*d)
      if s not in w:w[s]=(d,p,q,c1,c2,mask,r[0],r[1][:2])
      break
  print(p,q,sorted(H.items()),dict(sorted(C.items())),flush=True)
  for s in sorted(w):print('witness',s,w[s],flush=True)
if __name__=='__main__':main()
