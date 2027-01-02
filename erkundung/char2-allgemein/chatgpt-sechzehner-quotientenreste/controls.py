from base import *
def write(name,N,R,corrupt=False):
 U=null(R,N);s=[sum(((x>>i)&1)<<j for j,x in enumerate(U))for i in range(N)]
 assert len(set(s))==N and all(s)
 with open(name,'w')as f:
  print(0,len(U),N,N,file=f)
  for i,x in enumerate(s):
   w=x if not corrupt else (1<<i)
   print(x,w,i,file=f)
write('control8.txt',8,[15,240])
write('control8-bad.txt',8,[15,240],True)
write('control9.txt',9,[0b000111111,0b111000111])
