import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coherent import *
from collections import Counter
def models(S,slots,d,e,rows=None):
 s=len(slots);q=s-d
 assert q in (1,2)
 allowed=[w for w in range(1,1<<s)if rows is None or not XOR(rows[k]for k in range(s)if w>>k&1)]
 Opt={}
 for w in allowed:
  vis=tuple(sorted({(k//7,k%7+1)for j,k in enumerate(slots)if w>>j&1}))
  Opt[w]=options(S,vis)
 out=[]
 for w,L in sorted(Opt.items()):
  if e not in L or any(slots[j]%7!=3 for j in range(s)if w>>j&1):continue
  if q==1 and joint(S,slots,(w,),(e,)):out.append((w,e));continue
  if q==2:
   for v,M in sorted(Opt.items()):
    if v!=w and v<(v^w)and (v^w)in Opt:
     for t in sorted(M):
      if t^e in Opt[v^w]and joint(S,slots,(w,v),(e,t)):out.append((w,v,e,t))
 return out
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
 rows=list(map(json.loads,open(root/'work/joint-rest.jsonl')))
 out=[];counts=Counter()
 for i,(idx,r,si,P,Us)in enumerate(rows):
  a=ms[idx];S=tuple(r[3]);e=etatuple(a,r);kap=17-len(S)
  for g,t,d,pats in P:
   if pats[0]=='relaxed':
    assert i==38
    for slots,cols,E in map(json.loads,open(root/'work/relaxed7-rest.jsonl')):
     z=models(S,tuple(slots),2,e,cols);assert z
     out.append((i,g,t,d,slots,cols,z));counts[(kap,'expanded',len(slots)-d)]+=len(z)
   else:
    for slots in pats:
     z=models(S,tuple(slots),d,e);assert z
     out.append((i,g,t,d,slots,None,z));counts[(kap,'explicit',len(slots)-d)]+=len(z)
 with open(root/'work/qregister.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
 print('exact quotient records',len(out),'actual scalar-quotient tuple counts',sorted(counts.items()))
if __name__=='__main__':main()
