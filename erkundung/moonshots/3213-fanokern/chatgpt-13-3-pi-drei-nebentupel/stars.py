from itertools import permutations
from collections import Counter
import json,sys
def main(u,src,out):
 C=Counter();N=[]
 for l in open(src):
  v=json.loads(l)
  B,W,m=v[:3];P,Qs,ds,ns,_,_=m
  WW=[W[c]+ns[c][2] for c in range(3)]
  h=[1+(d==2) for d in ds]
  good=True
  for a,b,c in permutations(range(3)):
   if WW[a]!=B[a]+h[a]:continue
   e=3*WW[a]-B[a]-16+int(u==0 and a==2)
   assert e>=0
   if 2*WW[c]+B[b]+h[b]+e<26:good=False
  C[(tuple(sorted(B)),good)]+=1
  if good:N.append(v)
 print('u',u,'after star quotient',len(N), 'stats',sorted(C.items()),flush=True)
 with open(out,'w') as f:
  for v in N:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 from pathlib import Path
 for u in (0,1):main(u,Path(sys.argv[1])/f'contract-{u}.jsonl',Path(sys.argv[2])/f'contract-{u}.jsonl')
