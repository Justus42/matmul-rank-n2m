import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
root=Path(__file__).resolve().parents[1]
def main():
 rows=list(map(json.loads,open(root/'input/raw-reps.jsonl')))
 Us={};N={};stat=Counter()
 for l in open(root/'work/fast-full.out'):
  if l.startswith('U '):
   v=list(map(int,l.split()[1:]));Us.setdefault(v[0],[]).append(v[1:])
  else:
   v=l.split();N[int(v[0])]=int(v[1]);stat.update({k:int(n)for k,n in (s.split('=')for s in v[3:])})
 assert len(N)==39 and set(N)==set(Us)
 assert all(len(x)==1 for x in Us.values())
 U=[16384,8192,4096,2048,1024,512,256,128,96,16,8,4,3]
 assert all(x==[U]for x in Us.values())
 print('U total',sum(N.values()),'hist',sorted(stat.items()))
 out=[];cnt=Counter()
 for k,(idx,r,si,P,ids)in enumerate(rows):
  pnew=[]
  for g,t,d,pats in P:
   if pats and pats[0]=='relaxed':pnew.append([g,t,d,['relaxed',max(pats[1],23-t-13),pats[2]]])
   else:
    v=[p for p in pats if 23-len(p)-t<=13 and any((q%7)==3 for q in p)]
    cnt['input_explicit']+=len(pats);cnt['after_explicit']+=len(v)
    if v:pnew.append([g,t,d,v])
  assert pnew
  out.append((idx,r,si,pnew,Us[k]))
 print('slot counts',dict(cnt))
 with open(root/'work/plane-rest.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
