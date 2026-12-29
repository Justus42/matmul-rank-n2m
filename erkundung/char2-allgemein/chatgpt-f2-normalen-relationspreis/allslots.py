from itertools import product
from collections import Counter
import external as e
def subs():
 return sorted({tuple(sorted({0,*b} | {x^y for x in b for y in b} | {x^y^z for x in b for y in b for z in b})) for b in product(range(8),repeat=3)})
def arr(P,Q):
 ss=subs();out=set()
 for T in product(ss,repeat=3):
  if e.rank(z for z,s in enumerate(T,1) if len(s)>1)!=2:continue
  J=tuple(e.annihilator(2,[z for z,s in enumerate(T,1) if any(e.dot(n,p) for p in s)]) for n in e.P)
  if all(len(j)<=e.dot(n,P)+e.dot(n,Q) for n,j in zip(e.P,J)):out.add(J)
 return out
def main():
 H=Counter();S=[];C=Counter()
 for P,Q in [(1,1),(1,2)]:
  js=arr(P,Q)
  print('anchors',P,Q,'arbitrary-slots J arrangements',len(js),flush=True)
  hi=[e.dot(n,P)+e.dot(n,Q) for n in e.P]
  for J in sorted(js):
   for d in product(*(range(len(j),h+1) for j,h in zip(J,hi))):
    if sum(d)<7:continue
    for c1,c2 in product(range(3),repeat=2):
     H[P==Q,sum(d),'all']+=1
     ok,res=e.solve(d,J,2,P,Q,c1,c2,C)
     if ok:H[P==Q,sum(d),'pass']+=1;S.append((d,J,P,Q,c1,c2,res[0]))
 print([(b,[(s,H[b,s,'all'],H[b,s,'pass'])for s in (7,8)])for b in (True,False)],C)
 print('pass',len(S))
 for s in S[:10]:print(s)
if __name__=="__main__":main()
