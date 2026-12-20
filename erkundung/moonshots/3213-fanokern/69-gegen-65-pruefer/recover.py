from liftopt import *
from pathlib import Path
def decode(P):
 VB=products(P);I=[];W=[]
 for j,V in enumerate(VB):
  if R(V,B(W)):W.append(V);I.append(j)
 f=coord(W);Z=[0]*len(W)
 for o,t in enumerate(T):
  for j in bits(f(t)): Z[j]^=1<<o
 L=[(P[k][0],P[k][1],z) for k,z in zip(I,Z) if z]
 verify(L);assert len(L)<=64
 y=sum(1 for a,v,w in L if len(B([(a>>i)&3 for i in [0,2,4]]))==1)
 json.dump(L,open('candidate.json','w'))
 print('All 6084 Brent coefficients; length and number of left rank-one terms:',len(L),y)
 if len(L)==64:print('Not saturated since y != 50' if y!=50 else 'y=50 alone does not determine k.')
def readhit(fn):
 return next((l.split() for l in Path(fn).read_text().splitlines() if l.startswith('HIT ')),None)
if __name__=="__main__":
 for f,i in [('tested.out','index.jsonl'),('tested2.out','index2.jsonl')]:
  if not Path(f).exists():continue
  hit=readhit(f)
  if not hit:continue
  p=json.loads(Path(i).read_text().splitlines()[int(hit[1])]);E,F=p[-2:]
  A=[int(hi)<<64|int(lo) for hi,lo in zip(hit[3::2],hit[4::2])]
  assert len(A)==(2 if f=='tested.out' else 3)
  ff=coord(E);Z=[]
  for a,L in F:
   K=ker([sum(((ff(embed(a,v,26))&z).bit_count()%2)<<j for j,z in enumerate(A)) for v in L])
   Z += [(a,reduce(xor,[L[i] for i in bits(k)],0),0) for k in K]
  decode(Z)
 w=readhit('whole-input.out') if Path('whole-input.out').exists() else None
 if w:
  # 'HIT' comes immediately before its case summary.
  txt=Path('whole-input.out').read_text().splitlines();i=txt.index(' '.join(w));j=int(txt[i+1].split()[0])
  X,Y,dirs,E,opts=json.load(open('whole-input.json'))[j]
  Z=[]
  for a,O,k in zip(dirs,opts,map(int,w[2:])):
   for t in O[k]:
    v=reduce(xor,[E[j] for j in bits(t)],0)
    b=v>>(26*((a&-a).bit_length()-1))&((1<<26)-1)
    assert embed(a,b,26)==v;Z.append((a,b,0))
  decode(Z)
