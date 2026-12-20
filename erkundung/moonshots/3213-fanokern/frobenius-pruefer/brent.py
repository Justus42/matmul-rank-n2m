import json
P=json.load(open('bin69.json'))
m,r=P['m'],len(P['products'])
assert (m,r)==(13,69)
S=0
for t in P['products']:
 a,b,c=[[int(x) for r in t[k] for x in r] for k in ('u','v','w')]
 assert list(map(len,(a,b,c)))==[6,26,39] and all(x in [0,1] for x in a+b+c)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:
     for k,z in enumerate(c):
      if z:S^=1<<((26*i+j)*39+k)
E=0
for i in range(3):
 for j in range(2):
  for k in range(m):E^=1<<((26*(2*i+j)+m*j+k)*39+m*i+k)
assert S==E
print('Binary Brent: all',6*26*39,'coefficients,',r,'products')
