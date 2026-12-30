import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from closure import *
def direct_forced(Y,ks,g,M):
 F=[[[]for _ in PTS]for c in range(3)]
 for c in range(3):
  if g[c]!=0:continue
  j,vis,ps,N=localclosed(Y,ks,c)
  for l,P in ps.items():
   if len(P)<2:continue
   if len(P)>2:return None
   p,q=sorted(P);R=p^q
   if cross(p,q)!=l:return None # normal is l times epsilon_c
   if EPS[c]not in M[R]:return None
   F[c][R-1].append(EPS[c])
 return [[basis(a)for a in W]for W in F]
def forcecheck(Y,ks,g,M,k):
 F=direct_forced(Y,ks,g,M)
 if F is None:return False,'normal',None
 for c in range(3):
  d=sum(map(len,F[c]))
  if d-rank(tensor(P,v,5)for P,B in zip(PTS,F[c])for v in B)>k:return False,'right rank',F
 O=[]
 for P in PTS:
  X=[F[c][P-1]for c in range(3)];o=sum(map(len,X))-rank(v for B in X for v in B)
  if o>k:return False,'overlap',F
  O.extend([P]*o)
 if len(O)>3*k or k==1 and rank(O)!=len(O):return False,'joint overlap',F
 return True,None,F
if __name__=='__main__':
 H=Counter();E={}
 for i,z,rows in byform():
  n=0
  _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
  for ks,ch in rows:
   good=[]
   for b,g in ch:
    ok,x=checkclosed(Y,ks,b,g)
    if not ok:continue
    ok,reason,F=forcecheck(Y,ks,g,M,z[1]);H[z[1],'input']+=1
    if ok:H[z[1],'pass']+=1;good.append((b,g));E.setdefault(z[1],(i,ks,b,g,F))
    else:H[z[1],reason]+=1
   n+=bool(good)
   if good:print('KEEP',i,z,ks,tuple(good))
  H[z[1],'forms pass' if n else 'forms closed']+=1
 print('TOTAL',sorted(H.items()),E)
