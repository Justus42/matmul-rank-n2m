import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lift import *
def lin(v,x):return XOR(v[j] for j in range(len(v))if x>>j&1)
GL=[tuple(lin(v,x)for x in range(8))for v in itertools.product(range(1,8),repeat=3)if rank(v)==3]
assert len(GL)==168
# maps wedge vectors under GL3 by direct wedge of transformed point pairs
@lru_cache(None)
def normalmap(A):
 return (0,)+tuple(next(wedge(A[p],A[q])for p,q in itertools.permutations(range(1,8),2)if wedge(p,q)==n)for n in range(1,8))
PERMS=list(itertools.permutations(range(3)))
def sign(a):
 g=a[7];g1=int(g!='only2');g2=int(g!='only1');n1=(g1<<1)|(a[8]<<2);n2=(g2<<1)|(a[9]<<2) if a[0]==a[1] else g2|(a[9]<<2)
 return (0,n1,n2,n1^n2)

def canonical(a,s):
 # normalize equal packet P=Q=1; sigma maps T to normals of plane through P.
 assert a[0]==a[1]==1 and max(a[8:10])<=1
 sig=sign(a);ret=None
 for A in GL:
  if A[1]!=1:continue
  norm=normalmap(A);T=[norm[n]>>1 for n in sig]
  assert sorted(T)==list(range(4))
  inv=[T.index(t)for t in range(4)]
  types=[]
  for typ in a[5]:
   x,y=TYPES[typ];rr=[0,x,y,x^y];types.append(TYPES.index((rr[inv[1]],rr[inv[2]])))
  for pi in PERMS:
   # canonical key in relaxed model; packet basis may be relabelled since both native labels at P.
   kk=tuple(sorted((tuple(A[KEYS[j][0][c]]for c in pi),tuple(T[KEYS[j][1][c]]for c in pi))for j in s))
   key=(tuple(a[3][c]for c in pi),tuple(a[4][c]for c in pi),tuple(types[c]for c in pi),kk)
   if ret is None or key<ret:ret=key
 return ret

def main():
 ms=dict(masks());orbs={}
 for l in open(BASE/'work'/'global-selections.jsonl'):
  i,rs=json.loads(l);a=ms[i]
  if a[0]!=a[1]:continue
  for h,name,k,s,W in rs:
   assert h==5 and k==0;can=canonical(a,s);orbs.setdefault(can,[]).append((i,s,W))
 print('equal orbits',len(orbs),'members',sum(map(len,orbs.values())), 'hist',collections.Counter(map(len,orbs.values())),flush=True)
 rows=[]
 for mem in orbs.values():
  i,s0,W0=mem[0];a=ms[i];s=tuple(s0);W=tuple(tuple(v)for v in W0)
  ls=tuple(relation_patterns(a,s,c)for c in range(3));ga=(1,2,3);gb=(0,0,0)
  Gs=[localgraphs(ls[c],coeff(a,ga,gb,c),5,a[3][c]-a[4][c],a[3][c],0,rbar_table(a[0],a[1],a[5][c]),2,c==2)for c in range(3)]
  res=[]
  for G in itertools.product(*Gs):
   v,n,b,rej=try_model(a,s,G,W,nodecap=200000);res.append((v,n,b,rej))
   if v!='OUT':break
  print('rep',i,'sel',len(s),'orbit',len(mem),'result',res[-1],flush=True)
  rows.append((mem,res))
 with open(BASE/'work'/'equal-orbits.jsonl','w')as f:
  for v in rows:print(json.dumps(v,separators=(',',':')),file=f)
if __name__=='__main__':main()
