from all_width1 import *
from find_witness import main as find
if __name__=='__main__':
 Y,_=search();W=find();passed=[]
 for R,U in W:
  m,T,_=construction(R,U);Q=T+Y
  n=sum(fromC(Q,m,f)is not None for f in range(1,256))
  print(R,U,'C arbitrary width1 failures',n)
  if n==0:passed.append((R,U))
 print('arbitrary width1 pass',passed)
