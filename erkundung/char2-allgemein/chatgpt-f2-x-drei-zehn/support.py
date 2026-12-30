import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from directforce import *
from ownership import decomposition
def supportdata(M,S,Y,V):
 dec=decomposition(M,S);J=set.intersection(*(set(M[P])for P in PTS));D={}
 for p,q,l,g,e,x,y in V:
  rr=[]
  for c,P in enumerate((p,q,p^q)):
   own={P}
   for j in range(2):
    if l>>j&1:
     a,b,*_=Y[j];R=(a,b,a^b)[c]
     if R:own.add(R)
   L=span(basis(own));raw=dec(g[c]);out={raw[R-1]for R in PTS if R not in L}
   if len(L)==8:rr.append(('free',()));continue
   if len(out)!=1 or next(iter(out))not in J:rr.append(('fail',()));continue
   gamma=next(iter(out))
   rr.append(('fixed',tuple((R,raw[R-1]^gamma)for R in PTS if R not in own and (raw[R-1]^gamma))))
  D[p,q,l]=rr
 return D
def check(KS,D,G,k,b,rho,mut=False):
 F=[[[]for P in PTS]for c in range(3)]
 for key in KS:
  for c,(mode,vs) in enumerate(D[key]):
   if G[c]:continue
   if mode=='fail' and not mut:return False,'support'
   for P,v in vs:F[c][P-1].append(v)
 F=[[basis(a)for a in W]for W in F]
 for c in range(3):
  n=sum(map(len,F[c]))
  if n>b[c]:return False,'beta'
  if n-rank(tensor(P,v,5)for P,B in zip(PTS,F[c])for v in B)>k:return False,'right rank'
 O=[]
 for P in PTS:
  X=[F[c][P-1]for c in range(3)];o=sum(map(len,X))-rank(v for B in X for v in B)
  if o>k:return False,'point overlap'
  if o:O.extend([P]*o)
 if len(O)>3*k or k==1 and rank(O)!=len(O):return False,'joint overlap'
 return True,'pass'
def go(i,z):
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);H=Counter();wits={};n=len(V);target=3*len(U)-len(SI);E=[rem(a[4],SI)for a in V];D=supportdata(M,S,Y,V)
 for mask in range(1<<n):
  sz=mask.bit_count()
  if not 5<=sz<=12:continue
  if rank(E[j]for j in range(n)if mask>>j&1)<target:continue
  KS=[V[j][:3]for j in range(n)if mask>>j&1]
  if allowed_count(KS)<sz:continue
  bi=label_info(Y,KS);rcs=([-1] if z[1]==0 else [-1,0,1,2]);rcs=[rc for rc in rcs if sz>=6 or rc>=0]
  rcok=[rc for rc in rcs if sum(minbeta(bi,rc))<=25]
  if not rcok:continue
  info=newinfo(Y,KS)
  for rc in rcok:
   if sum(minbeta(info,rc))>25:continue
   H['test',rc>=0]+=1
   w=None
   for b,g in budget_choices(info,rc):
    ok,reason=check(KS,D,g,z[1],b,rc)
    if ok:w=(b,g);break
    H['branch',reason]+=1
   if w is None:H['fail',rc>=0]+=1;continue
   H['pass',rc>=0]+=1;H['n',rc>=0,sz]+=1
   wits.setdefault(rc>=0,(KS,w))
 return H,wits
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new':continue
  H,w=go(i,z);print(i,z[0],z[1],sorted(H.items()),w,flush=True)
