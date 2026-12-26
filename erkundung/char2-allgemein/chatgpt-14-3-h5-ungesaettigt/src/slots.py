import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ckrow
from rest import orbitkey
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
# Three column types of a 2-dimensional missing relation space; for each, slots form a clique.
# Triples across all three column types must be admissible too. Slots are ordered by color but need not be distinct across types.
def feasible(ext,sur,duo,triple):
 D={tuple(sorted(map(tuple,x)))for x in duo};T={tuple(sorted(map(tuple,x)))for x in triple};verts=sorted({v for e in D for v in e});allv=tuple((c,p)for c in range(3)for p in range(1,8));cl=[()]+[(x,)for x in allv]
 for n in (2,3):cl.extend(x for x in itertools.combinations(verts,n)if all((a,b)in D for a,b in itertools.combinations(x,2)))
 def count(x):return tuple(sum(v[0]==c for v in x)for c in range(3))
 # symmetry of the three nonzero column types. A nonzero internal relation in surplus color must be witnessed by two types restricted to that color.
 high=[x for x in cl if all(v[0]==sur for v in x)]
 for A in cl:
  a=count(A)
  if any(x>y for x,y in zip(a,ext)):continue
  for B in high:
   b=count(B)
   if any(x+y>z for x,y,z in zip(a,b,ext)):continue
   for C in high:
    if B>C:continue
    c=count(C)
    if tuple(x+y+z for x,y,z in zip(a,b,c))!=ext or sum(bool(x)for x in (A,B,C))<2:continue
    if B==C==():continue # the row must be nonzero
    if all(tuple(sorted((x,y,z)))in T for x,y,z in itertools.product(A,B,C)):
     return A,B,C
 return None

def main():
 TR={(eq,nm,i,k,tuple(S)):T for eq,nm,i,a,k,S,T in map(json.loads,open(BASE/'ref/triple-orbits.jsonl'))};ct=Counter();out=[]
 for eq,nm,i,a,k,S,sing,duo in map(json.loads,open(BASE/'ref/scalar-orbits.jsonl')):
  if len(S)!=8:continue
  P,Q,e,B,w,ts,n,C=ckrow(a,0);sur=next(c for c in range(3)if B[c]>w[c]);T=TR[(eq,nm,i,k,tuple(S))];res=[]
  for bc in sorted(set(itertools.permutations((5,6,6)))):
   ext=tuple(x-y for x,y in zip(B,bc));v=feasible(ext,sur,duo,T)
   ct['config']+=1
   if v is not None:res.append((bc,v));ct['pass']+=1
  if not res:ct['orbit-out']+=1
  out.append((eq,nm,i,k,S,res))
 print('relation9 slot test',dict(ct))
 with open(BASE/'ref/slots9.jsonl','w')as f:
  for x in out:print(json.dumps(x,separators=(',',':')),file=f)
if __name__=='__main__':main()
