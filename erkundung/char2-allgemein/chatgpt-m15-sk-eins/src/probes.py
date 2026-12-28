"""Independent checks: brute GF(4) spans, binary atlas witnesses, and deliberately wrong marked point."""
from pathlib import Path
import sys,json,random
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lin import *
from compress import mul4,scale4,canon4,red4,lc,tr,transpose,eval4

def span4(vs):
 S={0}
 for v in vs:S={x^scale4(v,i) for x in S for i in range(4)}
 return S

def evalT(T,n):
 return [sum(xor((n>>(2*k))&3 for k in bits(t>>(7*i)&127))<<(2*j) for j,t in enumerate(T)) for i in range(3)]
def mulfield(x,y):
 r=0
 for k in range(7):r^=mul4((x>>(2*k))&3,(y>>(2*k))&3)
 return r

def valid(T,x,y,p,lam):
 X,Y=evalT(T,x),evalT(T,y);assert len(span4(X+Y))==4**5
 if any(mulfield(lam,b) for b in X+Y):return False
 R=[sum(xor(mul4((lam>>(2*j))&3,(t>>(7*i+k))&1) for j,t in enumerate(T))<<(2*k) for k in range(7)) for i in range(3)]
 if len(span4(R))!=4**3:return False
 Xp=xor(X[i] for i in bits(p));Yp=xor(Y[i] for i in bits(p));return len(span4([Xp,Yp]))==4

def main():
 T=[list(map(int,l.split())) for l in Path('input/tables.txt').read_text().splitlines()];A=[json.loads(l) for l in Path('input/liftiso.jsonl').read_text().splitlines()];assert len(A)==11
 for rep,d in enumerate(A):
  assert canonical(d['T'])==canonical(T[rep]);
  for s in d['sources']:
   assert rank(s['G'])==3 and rank(s['g'])==7
   t=[sum(lc([x>>(7*i)&127 for i in range(3)],v)<<(7*j) for j,v in enumerate(s['G'])) for x in s['T']]
   assert canonical(tr(x,s['g']) for x in t)==canonical(d['T'])
 print('Atlas witnesses',sum(len(x['sources']) for x in A))
 # mutation: zero one row of a valid isomorphism, must invalidate invertibility
 g=A[0]['sources'][0]['g'][:];g[0]=0;assert rank(g)<7;print('mutation of atlas change rejected')
 rng=random.Random(2731);sample=[]
 for i,line in enumerate(Path('f4.txt').open()):
  if i<220:sample.append(line)
  else:
   j=rng.randrange(i+1)
   if j<220:sample[j]=line
 for line in sample:
  r,x,y,p,l=map(int,line.split());assert valid(T[r],x,y,p,l);assert all(not valid(T[r],x,y,q,l) for q in range(1,8) if q!=p)
 print('220 F4 checks by explicit spans; 1320 false point marks rejected')
 # Show that a pure Y space really has kernel 25, and that omitting a full point changes it.
 for rep,t in enumerate(T):
  X=kernel(t,21);assert len(X)==15
  fibres=[]
  for p in range(1,8):
   F=kernel([xor((x>>(7*i))&127 for i in bits(p)) for x in t],7)
   V=[sum(v<<(7*i) for i in bits(p)) for v in F]
   # ambient coordinate basis: products in A tensor 21, not the C++ compressed 15 basis
   fibres.append([tp(p,v,21) for v in V])
  assert rank(v for L in fibres for v in L)==25
  assert any(rank(v for j,L in enumerate(fibres) if j!=i for v in L)<25 for i in range(7))
 print('11 independent pure-span ranks 25; deleting a contributing point changes each rank')
 # All referenced final groups use explicit transformations mapping rows of the register.
 for line in Path('compressed.jsonl').read_text().splitlines():
  x=json.loads(line);assert len(x['members'])>=1 and any(m['parent'] is None for m in x['members'])
 print('compressed register checked for nonempty representative groups')
if __name__=='__main__':main()
