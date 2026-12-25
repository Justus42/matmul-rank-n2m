import json
from collections import Counter
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
def main():
 for u in (0,1):
  C=Counter();width=Counter();K=Counter();H=Counter();NB=Counter();states=Counter()
  with open(BASE/'work'/f'plane-u{u}.jsonl')as f:
   for l in f:
    name,i,a,R=json.loads(l)
    tag=name if not u else "theta"+str(sum(v==2 for v in a[2]))
    C[tag]+=1; b,w=(a[1:3]if not u else a[3:5]);width[(tag,tuple(b),tuple(w))]+=1
    ks=set();hs=set()
    for b0,s in R:
     k,S,m=b0[:3]
     h=m[3]if not u else m[2]
     ks.add(k);hs.add(h);NB[(tag,k,h)]+=1;states[(tag,s)]+=1
    K[(tag,tuple(sorted(ks)))]+=1;H[(tag,tuple(sorted(hs)))]+=1
  print('u',u,'masks',sorted(C.items()),'widths',sorted(width.items()),'k',sorted(K.items()),'h',sorted(H.items()),'branches',sorted(NB.items()),'states',sorted(states.items()))
if __name__=='__main__':main()
