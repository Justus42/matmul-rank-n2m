import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coherent import *
from quot import ker
from collections import Counter
root=Path(__file__).resolve().parents[1]
# independent low pivot GF2 basis
def low(vs):
 B={}
 for v in vs:
  while v:
   p=(v&-v).bit_length()-1
   if p in B:v^=B[p]
   else:B[p]=v;break
 return B
def contains(x,B):
 while x:
  p=(x&-x).bit_length()-1
  if p not in B:return False
  x^=B[p]
 return True
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
 rows=list(map(json.loads,open(root/'input/raw-reps.jsonl')))
 # All seven point fibres and all 42 left pairs, independent direct coordinate test.
 B=low(U);M={v for v in range(32)if par(v&3)==0}
 for p in range(1,8):
  V={v for v in range(32)if contains(tn(p,v,5),B)}
  assert V==(set(range(32))if p==4 else M)
 for p,q in itertools.permutations(range(1,8),2):
  V={v for v in range(32)if contains(tn(p,v,5),B)and contains(tn(q,v,5),B)}
  assert V==M
 print('independent point fibres: all 7 points and 42 ordered pairs, M dimension 4')
 # Independent low-pivot recomputation of eta quotient for first representative, including labels.
 a=ms[rows[0][0]];S=tuple(rows[0][1][3]);e=etatuple(a,rows[0][1]);slots=(17,)
 assert e in options(S,((2,4),)) and joint(S,slots,(1,),(e,))
 # Hand-coded width-one product matrix (not coherent.joint)
 C=[]
 def add(p,q,x,y):
  C.append(sum(((p>>j)&1)*x<<j for j in range(3))|
           sum(((p>>j)&1)*y<<(3+j) for j in range(3))|
           sum(((q>>j)&1)*x<<(6+j) for j in range(3))|
           sum(((q>>j)&1)*y<<(9+j) for j in range(3)))
 add(4,0,0,1);add(0,4,1,0)
 for j,k in enumerate(S):
  p,q,_=KEYS[k][0];add(p,q,e>>(6+2*j)&1,e>>(7+2*j)&1)
 for e0,p in ((0,1),(3,2)):
  x,y,z=(e>>(e0+j)&1 for j in range(3))
  add(0,p,y^z,y);add(p,0,x,x^z);add(p,p,x,y)
 R=low(C);assert len(R)==8 and all(contains(v*72,R)for v in (1,2,4))
 print('independent scalar quotient 0: exact span',len(R),'native mask',e&63)
 # Deliberately falsified input: claim eta is in the common inactive coefficient subspace.
 # Direct fibre test must find the incompatible (1,2) pair.
 bad=M|{1}
 assert any(not (contains(tn(1,v,5),B)and contains(tn(2,v,5),B))for v in bad)
 if '--false' in sys.argv:
  assert all(contains(tn(1,v,5),B)and contains(tn(2,v,5),B)for v in bad),'false extra coefficient detected'
 # Negative quotient pattern with slot-free eta cannot span X.
 assert not coherent(S,(),0,e)
 print('negative eta/slot test: slot-free quotient rejected')
if __name__=='__main__':main()
