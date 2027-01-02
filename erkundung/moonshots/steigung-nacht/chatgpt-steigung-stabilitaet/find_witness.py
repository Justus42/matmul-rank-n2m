from gauge_full import *
def main():
 Y,_=search();F=unit(1);m=8
 GL3=[M for M in itertools.product(range(1,8),repeat=3)if rank(M)==3];GL2=[M for M in itertools.product(range(1,4),repeat=2)if rank(M)==2]
 # naive gauge C/B tests. Distinct label spaces after gauge may have duplicates; check all.
 Ts=[rotate(F,1,P,Q)for P,Q in itertools.product(GL3,GL2)]
 C=Counter();wl=[]
 for R in subs0:
  if not any(pure(R))or pure_rank1(R)!=0:continue
  for U in subs0:
   if not pair(R,U):continue
   m,T,_=construction(R,U);Q0=T+Y
   b=rawhom(Q0,m,Q0,m,2);c=rawhom(Q0,m,Q0,m,3)
   if rank([trans(e,m,m)for e in b]+c)!=1 or len(b)!=1 or len(c)!=1:continue
   C['scalar']+=1
   ok=True
   for TT in Ts:
    labs=set(a for a,b,c in TT);missing=[(a,b,c)for a,b,c in Q0 if a not in labs]
    dims=[rank((x>>(j*m))&((1<<m)-1)for a,b,c in missing for x in [b if d0==2 else c]for j in range(d0))for d0 in [2,3]]
    if any(dims[l-2]<m and rawhom(Q0,m,TT,1,l)for l in [2,3]):ok=False;break
   if ok:wl.append((R,U));print('witness',R,U,flush=True)
 print('counts',C,'all gauged naive pass',len(wl),flush=True)
 return wl
if __name__=='__main__':main()
