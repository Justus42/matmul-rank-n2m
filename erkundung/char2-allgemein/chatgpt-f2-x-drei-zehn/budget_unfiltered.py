import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fibres import *
def label_info(Y,KS):
 yc=[0 if not p else 1 if not q else 2 for p,q,*_ in Y];YP=[p or q for p,q,*_ in Y];out=[]
 for c in range(3):
  vis=[j for j in range(2)if yc[j]!=c];places=defaultdict(set)
  for j in vis:places[1<<j].add(YP[j])
  for p,q,l in KS:
   t=sum(1<<j for j in vis if l>>j&1)
   if t:places[t].add((p,q,p^q)[c])
  nt=tuple(t for t,P in sorted(places.items())if len(P)>1);gap=max([0]+[1 if len(P)==3 else 2 if len(P)>=4 else 0 for P in places.values()]);tmax=len(vis)-rank(nt)
  out.append((2-len(vis),tmax,gap))
 return tuple(out)
def minbeta(info,rc):return tuple(max(0,(17-j-3*t+3*max(g,2*(c==rc))+1)//2)for c,(j,t,g)in enumerate(info))
def go(i,z):
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);H=Counter();wits={};n=len(V);target=3*len(U)-len(SI);E=[rem(a[4],SI)for a in V]
 for mask in range(1<<n):
  sz=mask.bit_count()
  if sz<5 or sz>12:continue # rho=1 with <=5 actives: excluded by old ORA and SR1
  if rank(E[j]for j in range(n)if mask>>j&1)<target:continue
  KS=[V[j][:3]for j in range(n)if mask>>j&1]
  if allowed_count(KS)<sz:continue
  info=label_info(Y,KS)
  # Prior rho=1 cap6 removal also valid: cap <=6 if kappa>=11. 
  for rc in ([-1] if z[1]==0 else ([-1,0,1,2] if sz>=6 else [0,1,2])):
   if rc==-1 and sz<6:continue
   H['test',rc>=0]+=1
   b=minbeta(info,rc)
   if sum(b)>25:H['budget',rc>=0]+=1;continue
   H['pass',rc>=0]+=1;H['n',rc>=0,sz]+=1;wits.setdefault(rc>=0,(KS,info,b))
 return H,wits
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new':continue
  H,w=go(i,z);print(i,z[0],z[1],sorted(H.items()),w,flush=True)
