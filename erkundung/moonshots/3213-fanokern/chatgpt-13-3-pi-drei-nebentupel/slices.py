from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import relations as r
from normal import exact_masks
import json,itertools,collections
def run(u,src,out):
 C=collections.Counter();R=[]
 for l in open(src):
  v=json.loads(l)
  B,W,m,masks=v[:4];P,Qs,ds,ns,_,_=m
  exclude=False
  if v[11]:
   M=exact_masks(u,B,W,m,masks)
   exp=[B[c]+1+(ds[c]==2)>=11 for c in range(3)]
   if sum(exp)==1:
    a=exp.index(True)
    MM=[r.local(1,r.rels(P,Qs[c],ds[c],M[c]),exp[c]) for c in range(3)]
    if not any(x is None for x in MM):
     vals=[]
     for z in itertools.product(*MM):
      x=[a[0] for a in z]
      K=sum(v[0] for v in x)+r.dimension(ds,[v[1] for v in x])
      S=sum(v[2] for v in x)+r.dimension(ds,[v[3] for v in x])
      if K<=1 and S<=7:vals.append((B[a],int(ds[a]==2)+1,x[a][2],x[a][3],S))
     if vals:
      # S is saturated and the high color loses seven pure directions and all labels.
      exclude=all(pure==7 and S==7 and mask==(1<<(1<<h))-1 and (u or a!=2) and 16+2*(b-pure)<27 for b,h,pure,mask,S in vals)
      for z in vals:C[z]+=1
  if exclude:v[11]=False
  if v[11] or v[12]:R.append(v)
 print('u',u,'slice conditions',sorted(C.items()),'remain',len(R),flush=True)
 with open(out,'w') as f:
  for v in R:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):run(u,Path(sys.argv[1])/f'contract-{u}.jsonl',Path(sys.argv[2])/f'contract-{u}.jsonl')
