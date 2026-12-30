import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_output import *
import re,ast
H=Counter();wit={}
for line in open('twist_hyper.txt'):
 if line.startswith('SUM'):continue
 a,b=line.split(' L ');m=re.match(r'(\d+) (\(.*?\)) (\d+) (\d+)',a)
 cc,e,k,z=int(m[1]),ast.literal_eval(m[2]),int(m[3]),int(m[4]);LL=ast.literal_eval(b[:b.index(' [')])
 if len(LL)!=1:continue
 if k==0 and z==1 and not e:continue # xi cannot be zero
 F=FAMES[cc]+((1,0),)*len(e)
 r=outputcheck(F,LL)[-1];H[cc,len(e),r]+=1
 if r<=1:print('KEEP',cc,e,k,z,LL,r);wit.setdefault(cc,(e,k,z,LL,r))
print('TOTAL',sorted(H.items()),'witness',wit)
