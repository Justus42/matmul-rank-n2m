import os,sys,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def readcases(p):
 with open(p)as f:
  while True:
   h=f.readline()
   if not h:break
   a=list(map(int,h.split()));Z=[h,f.readline(),f.readline(),f.readline()]
   Z.extend(f.readline()for _ in range(a[2]));n=f.readline();Z.append(n);Z.extend(f.readline()for _ in range(int(n)))
   yield a,''.join(Z)
if __name__=='__main__':
 R={int(l.split()[0]):l.split()[1]for l in open(root/'work/price-fast.out')}
 # all fast-pass cases, no symmetry needed; split deterministic for two cores.
 F=[open(root/'work'/f'joint-{i}.in','w')for i in range(2)]
 for a,z in readcases(root/'work/price.in'):
  if R[a[0]]=='PASS':F[a[0]%2].write(z)
 for f in F:f.close()
