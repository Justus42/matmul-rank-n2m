from pathlib import Path
a=iter(map(int,open('symkeys.txt').read().split()))
for _ in range(6):
 assert next(a)==1;gid=next(a);nat=[next(a)for i in range(6)]
 B=[(next(a),[[next(a)for i in range(3)]for j in range(7)])for _ in range(next(a))]
 K=[[next(a)for i in range(8)]for _ in range(next(a))]
 if gid!=909:continue
 assert len(K)==10
 def gamma(x):return sum(((x>>(5*j+1))&1)<<j for j in range(3))
 def eta(x):return sum((((x>>(5*j))&3).bit_count()%2)<<j for j in range(3))
 e=0
 for j,x in enumerate(nat):
  z=eta(x);assert z in (0,4);e|=(z!=0)<<j
 kk=[]
 for j,(_,p,q,t0,t1,x,y,z) in enumerate(K):
  aa=[v for v in (0,1) if eta(x)^(p*v) in (0,4) and eta(y)^(q*v) in (0,4)];assert len(aa)==1
  e|=(eta(x)^(p*aa[0])!=0)<<(6+2*j);e|=(eta(y)^(q*aa[0])!=0)<<(7+2*j)
  kk+=[p,q,t0,t1,gamma(x),gamma(y)]
 print(gid,e,*map(gamma,nat),*kk,len(B),*(z for c,R in B for z in [c,*(a for p,x,t in R for a in (p,gamma(x),eta(x),t))]))
