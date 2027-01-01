from collections import Counter,defaultdict
exec(open('pencil-gen.py').read().split('if __name__')[0])
D={}
for line in open('rank1-lift.out'):
 a=line.split()
 if a[:2]!=['LIFT','PASS']:continue
 name=a[2];i,p,d,L,P,x,y=map(int,a[3:10]);side=int(a[11]);vals=[((L>>j)&1)|(((L>>(7+j))&1)<<1)|(((P>>(3*j))&7)<<2) for j in range(7)]
 fix=tuple(vals[j] for j in (0,1,2,5,6));b=basis(fix)
 free=tuple(sorted(basis(red(vals[j],b) for j in (3,4)).values()))
 # use canonical RREF for quotient comparison
 bb=basis(free)
 for pi in sorted(bb):
  for j in bb:
   if j>pi and bb[j]>>pi&1:bb[j]^=bb[pi]
 key=(name,p,d,fix,tuple(bb[i] for i in sorted(bb)),side)
 if key in D:
  old=D[key];L0,P0=old[4],old[5]
  vv=[((L0>>j)&1)|(((L0>>(7+j))&1)<<1)|(((P0>>(3*j))&7)<<2) for j in range(7)]
  assert all(vv[j]==vals[j] for j in (0,1,2,5,6))
  opts=[0,vv[3],vv[4],vv[3]^vv[4]]
  assert any(red(vals[3]^opts[u],b)==red(vals[4]^opts[v],b)==0 for u in (1,2,3) for v in (1,2,3) if u!=v)
 D.setdefault(key,(name,i,p,d,L,P,x,y,side))
print('orbits',len(D),Counter(x[0] for x in D.values()))
with open('rank1-point-input.txt','w') as f:
 for x in sorted(D.values()):print(*x,file=f)
