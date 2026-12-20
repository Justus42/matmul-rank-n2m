from windows import *
for name,p,l,d,F,s,G,Y in windows():
 S=system(F,G)
 with open(name+'.txt','w') as f:
  print(s-1,len(S),file=f)
  for a,b,c,*_ in S:print(a,c,file=f)
 print(name,flush=True)
