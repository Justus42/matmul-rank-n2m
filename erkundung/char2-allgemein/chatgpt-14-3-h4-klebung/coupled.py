import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from relations import *
# enumeration of all linear relation solutions, allowing simultaneous pure and right quotient constraints
# normalize only const projection of largest color. All colors can then be combined in its coordinates.
def rbar_table(P,Q,ty):
 a,b=TYPES[ty];return tuple(tuple(triple(tn(P,a if t&1 else 0)^tn(Q,b if t&2 else 0),p) for t in range(4))for p in range(1,8))

@lru_cache(None)
def localgraphs(ls,C,h,price,beta,k,rb,tw,normalize):
 R=rr(ls);T=templates(ls,C,h,price)
 if T is None:return ()
 n=len(R).bit_length()-1
 vv=[dict(z)for z in T];allowed=[set(z)for z in vv]
 results=set()
 # use right quotient values to enforce actual kernel price;
 # pure groups include all zero label slots, including differences of lifts with same label.
 def rec(vals,used):
  j=len(vals).bit_length()-1
  if j==n:
   # canonical lower graph and local point pure image spaces
   pure=[set()for _ in range(7)];D=[];RV=[];allpr=[]
   for i in range(1,len(vals)):
    r=R[i];v=vv[i][vals[i]]
    for p,x in enumerate(v,1):
     t=(r>>(2*(p-1)))&3;q=rb[p-1][t]
     if x or t:D.append(tn(p,x,3*h)|(t<<(9*h)))
     if x or q:RV.append(x|(q<<(3*h)))
     if not t and x:pure[p-1].add(x)
     if x or t:allpr.append((p,x,t))
   # graph supports per point, including all relation-derived images.
   B=tuple(basis(pure0)for pure0 in pure)
   res=(B,basis(D),basis(RV),tuple(sorted(set(allpr))))
   results.add(res);return
  for x in sorted(allowed[1<<j]):
   const=x>>tw
   if normalize and const>=1<<used and (const!=(1<<used) or used>=h-tw):continue
   ex=[y^x for y in vals]
   if any(y not in allowed[(1<<j)+i]for i,y in enumerate(ex)):continue
   new=vals+ex;pure=[set()for _ in range(7)];RV=[]
   for i in range(1,len(new)):
    r=R[i];v=vv[i][new[i]]
    for p,xv in enumerate(v,1):
     t=(r>>(2*(p-1)))&3;q=rb[p-1][t]
     if not t and xv:pure[p-1].add(xv)
     if xv or q:RV.append(xv|(q<<(3*h)))
   pd=sum(rank(P)for P in pure);rd=rank(x for P in pure for x in P)
   if pd>beta or pd-rd>price+k:continue
   if rank(RV)-rank(x&((1<<(3*h))-1)for x in RV)>k:continue
   rec(new,used+int(normalize and const==1<<used))
 rec([0],0)
 return tuple(sorted(results))

def to_h(d,ga,gb,n0,h):return h-n0

def main():
 C=collections.Counter();R=[];sub=[];branches=collections.Counter()
 ms=dict(masks())
 with open(BASE/'work'/'local-selections.jsonl')as f:
  for line in f:
   i,rs=json.loads(line);a=ms[i];rem=[]
   for h,name,k,s0 in rs:
    s=tuple(s0);m=next(m for m in coefficient_models(a,h)if m[0]==name);_,d,ga,gb,n0=m;tw=h-n0
    graphs=[]
    for c in range(3):
     g=localgraphs(relation_patterns(a,s,c),coeff(a,ga,gb,c),h,a[3][c]-a[4][c],a[3][c],k,rbar_table(a[0],a[1],a[5][c]),tw,c==2)
     if not g:break
     graphs.append(g)
    if len(graphs)<3:continue
    rem.append((h,name,k,s,tuple(map(len,graphs))))
   if rem:R.append((i,a));sub.append((i,rem));branches[(a[0]==a[1],max(a[8:10])>1)]+=1
   else:C['coupledlocal']+=1
   if len(R)%100==0:print('progress',i,len(R),localgraphs.cache_info(),flush=True)
 print('filter',C,'rest',len(R),'branches',branches,'selection-branches',sum(len(v)for i,v in sub),'cache',localgraphs.cache_info())
 print('size distribution',collections.Counter(tuple(z[-1])for i,rs in sub for z in rs).most_common(10))
 with open(BASE/'work'/'coupled-rest.jsonl','w')as f:
  for i,a in R:print(json.dumps([i,a],separators=(',',':')),file=f)
 with open(BASE/'work'/'coupled-selections.jsonl','w')as f:
  for i,rs in sub:print(json.dumps([i,rs],separators=(',',':')),file=f)
if __name__=='__main__':main()
