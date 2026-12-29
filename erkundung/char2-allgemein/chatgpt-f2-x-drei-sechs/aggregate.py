"""Aggregate the conditional core tests and the unconditional h=6 bounds."""
import ast,collections
H=collections.defaultdict(list)
for l in open('joint.txt'):
 a=l.split();t,d,c,p,r=map(int,a[1:6]);S=int(a[a.index('S')+1]);cap=int(a[a.index('cap')+1]);v=ast.literal_eval(l.split(' D ')[1].split(' wit ')[0]);H[t,S,c,cap].append(v)
for k,vs in sorted(H.items()):print(k,len(vs),[(n,max(v[i][1] for v in vs),sum(v[i][2]>0 for v in vs)) for i,(n,_,_) in enumerate(vs[0])])
print('Necessary h=6 windows: k2,t,a_lower,a_upper,loss_upper')
for k2 in range(3):
 for t in (1,2):
  lo=max(0,1+3*k2-t)
  print(k2,t,lo,3*k2,t-1)
