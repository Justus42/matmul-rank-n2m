import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import KEYS,rank
from defect import cutrank
from quot import upper
root=Path(__file__).resolve().parents[1]
# Distinct elimination: least-bit pivot, no common source of high-pivot rank.
def rr(vs):
 B={}
 for v in vs:
  while v:
   p=v&-v
   if p not in B:B[p]=v;break
   v^=B[p]
 return B
for m in (9,10):
 D=[]
 for l in open(root/'work'/f'pat{m}.txt'):
  pat=[tuple(map(int,t))for t in l.split()];G=[0]*21
  for i,t in enumerate(pat):
   for c,p in enumerate(t):G[7*c+p-1]^=(1,2,3)[c]<<(2*i)
  D.append(2*m-len(rr(G)))
 print('independent raw rank',m,len(D),max(D))
# verify inherited W on all actual selections
ms=dict(map(json.loads,open(root/'input/rest.jsonl')))
for i,rs in map(json.loads,open(root/'input/rest-branches.jsonl')):
 a=ms[i]
 for r in rs:
  ok,W,V=cutrank(a[0],a[1],a[7],a[8],a[9],tuple(r[3]),(1,2,3),(0,0,0),2,5,r[2])
  assert ok and tuple(len(rr(w))for w in W)==tuple(len(rr(w))for w in r[4])
  assert all(len(rr(tuple(w)+tuple(v)))==len(rr(w))for w,v in zip(W,r[4]))
print('all inherited W rederived 8336')
# select one no-single case and one single case. Independently solve the complete linear system for all 252 supports.
S={};vectors={}
for l in open(root/'work/scalar.out'):
 a=list(map(int,l.split()));S[a[0]]=tuple(a[2:2+a[1]]),set(zip(a[3+a[1]::2],a[4+a[1]::2]))
for l in open(root/'work/scalar.in'):
 a=list(map(int,l.split()));v=[a[j:j+4]for j in range(2,len(a),4)]
 vectors[a[0]]=tuple(KEYS.index(((p,q,p^q),(b,c,b^c)))for p,q,b,c in v)
I=[next(i for i,s in S.items()if len(s[0])==n)for n in (0,1)]
for i in I:
 s,d=S[i];ss=tuple(x for x in range(21)if upper(vectors[i],(x,),(1,),1))
 dd={(x,y)for x,y in itertools.combinations_with_replacement(range(21),2)if upper(vectors[i],(x,y),(1,1),1)}
 if ss!=s or dd!=d:raise SystemExit('scalar linear solver disagreement')
 print('linear solver',i,len(s),len(d))
if '--false' in sys.argv:
 a=list(map(int,open(root/'work/false-scalar.out').readline().split()));i=a[0]
 if tuple(a[2:2+a[1]])!=S[i][0]:print('false label omission detected');raise SystemExit(1)
 raise SystemExit('false condition not detected')
