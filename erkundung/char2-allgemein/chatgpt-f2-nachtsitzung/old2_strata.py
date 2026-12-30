import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fibres import *
for i,(z,r) in enumerate(readforms()):
 if z[0]!='old' or z[1]!=2:continue
 hh,ss=scan(z,i,maxloss=2)
 print(i,z,hh,'survivors',len(ss),ss[:1],flush=True)
 hh,ss=scan(z,i,onlyj=3)
 print(i,'FULLCOMMON',hh,'survivors',len(ss),ss[:1],flush=True)
