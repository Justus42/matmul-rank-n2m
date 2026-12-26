import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from planespilot import *
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
 rows=list(map(json.loads,open(root/'input/raw-reps.jsonl')))
 start=int(os.environ.get('START','0'));end=int(os.environ.get('END',len(rows)))
 for idx,(i,r,j,P,ids) in enumerate(rows):
  if not start<=idx<end:continue
  assert r[2]==1
  a=ms[i];S=r[3];W=Ws(a,S);Us=ubig(W)
  C=tuple(coeff(a,(1,2,3),(0,0,0),c)for c in range(3))
  print(idx,len(S),len(Us),*(sv(C[c],e,5)for e in (1,2)for c in range(3)),flush=True)
  for key in S:
   p,q,_=KEYS[key][0];v=three_twists(1,2,a[7],a[8],a[9],key,(1,2,3),(0,0,0),5)
   print(p,q,v[0],v[1])
  for U in Us:print(*U)
  sys.stdout.flush()
if __name__=='__main__':main()
