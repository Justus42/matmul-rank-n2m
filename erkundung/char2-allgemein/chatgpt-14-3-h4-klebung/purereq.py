import json
t=iter(map(int,open('labkeys.txt').read().split()))
for i in range(23):
 assert next(t)==1
 gid=next(t);N=[next(t)for _ in range(6)]
 B=[(next(t),[[next(t)for _ in range(3)] for j in range(7)]) for _ in range(next(t))]
 K=[[next(t) for _ in range(8)]for _ in range(next(t))]
 R=[]
 for c in range(3):
  for p in range(1,8):
   if c==2 and p==4:continue
   S={(0,0)}
   for cc,row in B:
    if cc!=c:continue
    _,x,v=row[p-1];S|={(a^x,b^v)for a,b in S}
   if (sum(3<<(5*j)for j in range(3)if p>>j&1),0) in S:R.append(7*c+p-1)
 print(i,len(R),*R)
