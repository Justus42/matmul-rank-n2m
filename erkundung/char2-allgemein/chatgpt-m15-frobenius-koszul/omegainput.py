from windows import *
from pathlib import Path
for name,p,l,d,F,s,G,Y in windows():
 P=comp(induced(read(p),l,d),0)
 rk2=lambda u:len(basis([(u>>i)&3 for i in (0,2,4)]))==2
 old=sum(rk2(t[0]) for t in P if t[0] not in F)
 mask=sum(1<<j for j,u in enumerate(F) if rk2(u))
 target,num=map(int,Path(name+'.txt').read_text().splitlines()[0].split())
 data=Path(name+'.txt').read_text().splitlines()[1:]
 assert len(data)==num
 full=(1<<31)-1
 with open(name+'.omega','w') as f:
  print(target,num+2,file=f)
  print(mask,16-old,file=f)
  print(full^mask,target-24+old,file=f)
  for line in data:print(line,file=f)
 print(name,old,mask,flush=True)
