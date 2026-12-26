import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from defect import *
def main():
 ct=Counter();stat=Counter();cache={};out=[]
 for eq in(1,0):
  for l in open(BASE/'input'/f'final-u0-{eq}.jsonl'):
   nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
   for row in R:
    k,S,model=row[0][:3]
    if k or len(S)!=7:continue
    key=orbitkey(P,Q,e,B,w,ts,C,k,5,tuple(S))
    if key not in cache:cache[key]=test(a,k,tuple(S),freeze(model),0,stat)
    ct[(eq,cache[key])]+=1;out.append((eq,nm,i,k,S,cache[key]))
 print('rank-ten k0 color map',sorted(ct.items()),'cache',len(cache),'checks',dict(stat))
 with open(BASE/'ref/defect-direct.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
