import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_hyper import *
def main():
 H=Counter();wit={}
 # Pair relations standardized: h_G = 1, z=0; other h_G=0,z=1.
 # Constant covectors Z_i in 3 bits and Y_i in 2 bits mod h.
 for S in subs(tuple(1<<j for j in range(5))):
  B=basis(coeff(S,tuple(1<<j for j in range(5))));r=len(B)
  if not any(z&1 for z in B):continue
  FG=((1,2),)+((1,0),)*r;d=3*len(FG)+1
  L1=1;L2=1<<(d-1)
  for j,v in enumerate(B):
   Z=v&7;Y=(v>>3)<<1
   L1|=Y<<(3*(j+1));L2|=Z<<(3*(j+1))
  L,h=close(FG,(L1,L2))
  H[r,len(L)]+=1
  print(B,'L',L,h,flush=True)
  if len(L)==2:wit.setdefault(r,(B,L,h))
 print('TOTAL',sorted(H.items()),'witness',wit)
if __name__=='__main__':main()
