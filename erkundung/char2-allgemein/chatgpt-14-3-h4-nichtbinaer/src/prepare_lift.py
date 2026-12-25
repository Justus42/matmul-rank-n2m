import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbits import *
def type_normal(x,y):
 return 0 if not x and not y else 1 if x and not y else 2 if y and not x else 3 if x==y else 4

def canonical_dist(a,s):
 sig=sign(a);ret=None
 for A in GL:
  if {A[1],A[2]}!={1,2}:continue
  T=(0,1,2,3)if A[1]==1 else(0,2,1,3)
  norm=normalmap(A);inv=[T.index(t)for t in range(4)]
  sig1=tuple(norm[sig[inv[t]]]for t in (1,2))
  types=[]
  for typ in a[5]:
   x,y=TYPES[typ];rr=[0,x,y,x^y];types.append(type_normal(rr[inv[1]],rr[inv[2]]))
  for pi in PERMS:
   kk=tuple(sorted((tuple(A[KEYS[j][0][c]]for c in pi),tuple(T[KEYS[j][1][c]]for c in pi))for j in s))
   key=(tuple(a[3][c]for c in pi),tuple(a[4][c]for c in pi),tuple(types[c]for c in pi),sig1,kk)
   if ret is None or key<ret:ret=key
 return ret

def get_models():
 ms=dict(masks());orbs={}
 for l in open(BASE/'work'/'global-selections.jsonl'):
  i,rs=json.loads(l);a=ms[i]
  for h,name,k,s,W in rs:
   assert h==5 and name=='one'
   if k:continue
   can=(a[0]==a[1],canonical(a,s)if a[0]==a[1]else canonical_dist(a,s))
   orbs.setdefault(can,[]).append((i,s,W))
 print('orbits',len(orbs),'members',sum(map(len,orbs.values())), 'hist',collections.Counter(map(len,orbs.values())),flush=True)
 # start equal, then min beta=6, then remaining; prioritize small active count, smaller row class
 oo=sorted(orbs.values(),key=lambda m:(ms[m[0][0]][0]!=ms[m[0][0]][1],min(ms[m[0][0]][3]),len(m[0][1]),m[0][0],m[0][1]))
 return ms,oo

def main():
 ms,oo=get_models();N=0;mapout=[]
 with open(BASE/'work'/'lift.txt','w')as f:
  for oi,mem in enumerate(oo):
   i,s0,W0=mem[0];a=ms[i];s=tuple(s0);W=tuple(tuple(v)for v in W0)
   ls=tuple(relation_patterns(a,s,c)for c in range(3));ga=(1,2,3);gb=(0,0,0)
   gs=[localgraphs(ls[c],coeff(a,ga,gb,c),5,a[3][c]-a[4][c],a[3][c],0,rbar_table(a[0],a[1],a[5][c]),2,c==2)for c in range(3)]
   ids=[]
   for G in itertools.product(*gs):
    # global lower defect test (already necessary); retain exact graphs that pass it.
    if not pure_overlap(G,5,0):continue
    rr=basis(x&32767 for _,_,R,_ in G for x in R);lowtw=kernelimg((part(x,5,2,False),part(x,5,2,True))for x in rr)
    if len(lowtw)>5 or any(not any(reducev(x,lowtw)for x in B)for B in W):continue
    N+=1;ids.append(N)
    print(N,50000,len(s),*a[3],*a[4],file=f)
    rb=[rbar_table(a[0],a[1],a[5][c])for c in range(3)]
    print(*[x if x is not None else -1 for C in rb for P in C for x in P],file=f)
    print(len(W),*[x for B in W for x in (len(B),*B)],file=f)
    P=[(c,p,t,v)for c,Gc in enumerate(G)for p,v,t in Gc[3]]
    print(len(P),*[x for z in P for x in z],file=f)
    for j in s:
     l,ts=KEYS[j];tw=three_twists(a[0],a[1],a[7],a[8],a[9],j,ga,gb,5)
     print(j,l[0],l[1],ts[0],ts[1],*tw,file=f)
   mapout.append((oi,mem,ids))
 print('raw graph cases',N,'max per orbit',max(len(x[2])for x in mapout),flush=True)
 with open(BASE/'work'/'lift-map.jsonl','w')as f:
  for x in mapout:print(json.dumps(x,separators=(',',':')),file=f)
if __name__=='__main__':main()
