import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gauge import *
def reps(J,eta,s):
 group=auts(J);vs=[v for v in range(32)if (eta&v).bit_count()&1]
 d=s.bit_count();seen=set();out=[]
 for v in product(vs,repeat=d):
  if v in seen:continue
  orb={tuple(M[x]for x in v)for M in group}
  seen.update(orb);out.append((v,len(orb)))
 assert len(seen)==16**d and sum(n for v,n in out)==16**d
 return out
if __name__=='__main__':
 for l in open(sys.argv[1]):
  f,eta,E,*ss=l.split();eta=int(eta);_,_,k,n,b,g,MP,*_=read(Path(sys.argv[2])/(f+'.txt'));J=reduce(lambda x,y:x&y,MP)
  for s in map(int,ss):
   re=reps(J,eta,s)
   print(f,eta,E,s,len(re),file=sys.stderr)
   for v,n in re:print(f,eta,E,s,*v)
