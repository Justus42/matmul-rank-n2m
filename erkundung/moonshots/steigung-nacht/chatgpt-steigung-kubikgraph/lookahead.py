# exact improving second move search after one +1 barrier; direct sum 79er twice.
exec(open('anneal.py').read().split('best=len(T2)')[0])
from itertools import combinations

def pairings(a,b,x,y,R):
 return [(Bcoords(R[k][0],x)&Bcoords(R[k][1],y)).bit_count()%2 for k in (a,b)]
def solve_pair(a,b,B,C,R):
 if not B or not C:return None
 A=[ [Bcoords(R[k][0],x)for x in B] for k in (a,b)]; D=[[Bcoords(R[k][1],y)for y in C]for k in (a,b)]
 F=[[sum(((u&v).bit_count()%2)<<j for j,v in enumerate(D[k]))for u in A[k]]for k in (0,1)]
 if not all(any(f)for f in F):return None
 ix=next(i for i,f in enumerate(F[0])if f);iy=next(i for i,f in enumerate(F[1])if f)
 h=1<<ix
 if not F[1][ix]:h=1<<iy if F[0][iy] else h^(1<<iy)
 v,w=(Blin(f,h)for f in F);assert v and w
 j=next(j for j in range(len(C))if v>>j&1);k=next(j for j in range(len(C))if w>>j&1)
 z=1<<j
 if not w>>j&1:z=1<<k if v>>k&1 else z^(1<<k)
 assert (z&v).bit_count()%2 and (z&w).bit_count()%2
 return Blin(B,h),Blin(C,z)
def try_update(F,R,ids,x,y):
 rs=[];ms=[]
 for i in ids:
  M=[row^(y if x>>j&1 else 0)for j,row in enumerate(F[i])];new=decomp(M);rs.append(new);ms.append(M)
 return sum(len(new[0])-len(R[i][0])for i,new in zip(ids,rs)),rs,ms

def search_second(F,R,ids):
 # two drops required for -2. Any new reducing pair has at least one member of changed triple.
 for a,b in sorted({tuple(sorted((a,b)))for a in ids for b in range(1,64)if a!=b and R[b][0]}):
  B=inter(R[a][0],R[b][0]);C=inter(R[a][1],R[b][1]);c=a^b
  if not(B and C):continue
  # either b in col of third or c in row of third.
  for BB,CC in [(inter(B,R[c][0]),C),(B,inter(C,R[c][1]))]:
   z=solve_pair(a,b,BB,CC,R)
   if z:
    x,y=z;d,rs,ms=try_update(F,R,(a,b,c),x,y);assert d<=-2;return (a,b,c),x,y,d,rs,ms
 return None
R0=[decomp(M)for M in F0];active=[a for a in range(1,64)if R0[a][0]];n=0;seen=set();start=time.time()
for z in range(200000):
 q=pick(F0,R0,active)
 if not q:continue
 ids,x,y=q;key=tuple(sorted(ids))+(x,y)
 if key in seen:continue
 seen.add(key);d,rs,ms=try_update(F0,R0,ids,x,y)
 if d!=1:continue
 n+=1;R=R0[:];F=F0[:]
 for i,new,M in zip(ids,rs,ms):R[i]=new;F[i]=M
 ans=search_second(F,R,ids)
 if ans:
  j,x2,y2,d2,rs,ms=ans
  for i,new,M in zip(j,rs,ms):R[i]=new;F[i]=M
  TT=[(a,b,c)for a in range(1,64)for b,c in zip(*R[a])];assert len(TT)<len(T2) and brent(TT,m);print('WIN',len(TT),ids,x,y,j,x2,y2);json.dump({'m':m,'T':TT},open('lookahead13_WIN.json','w'));break
 if n%5000==0:print('tests',n,'sec',time.time()-start,flush=True)
else:print('no win',n,'distinct',len(seen),'sec',time.time()-start)
