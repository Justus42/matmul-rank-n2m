from cut_constraints import *
m,T=load('s0.json');E={int(v):d for v,d in json.load(open('round-x/exception-lines.json')).items()if d in (3,4)}
for v,g in sorted(E.items()):
 h,base,D=constraints(T,m,v)
 assert all(z.bit_count()==1 for U in D for z in U.values())
 with open(f'case-{v}.txt','w') as f:
  V=sorted((s,w,z.bit_length()-1)for s,U in enumerate(D)for w,z in U.items())
  print(v,h,base-74,len(V),file=f)
  for s,w,a in V:print(s,w,a,file=f)
print('22 cases exported')
