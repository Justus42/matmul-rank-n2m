from pilot import *
for i in [0,2,3,4,5]:
 S=load(i);test(S,16);assert len(S)==79
 with open(f'cut{i}.txt','w') as f:
  for a,b,c in S:f.write(f'{a} {b}\n')
print("Five input tensors: full Brent test passed")
