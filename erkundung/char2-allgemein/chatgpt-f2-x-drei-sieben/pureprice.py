"""Small independent exhaustive check of the pure image inequality and the 79er."""
from core import *
from ledger import subs
from collections import Counter,defaultdict

def cross(a,b):
 return (((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1)) | (((a>>2&1)*(b&1)^(a&1)*(b>>2&1))<<1) | (((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2))

def pure(U,h):
 G=set(span(U));M={P:[a for a in range(1,1<<h)if tensor(P,a,h)in G]for P in range(1,8)}
 uu=rank(tensor(P,a,h)for P,B in M.items()for a in B)
 nn=rank(a for B in M.values()for a in B)
 v=rank(tensor(cross(P,q),a,h)for P,B in M.items()for a in B for q in (1,2,4))
 b=rank(tensor(P,tensor(P,a,h),3*h)for P,B in M.items()for a in B)
 DN=sum(len(U)-rank(tensor(P,a,h)for P,B in M.items()if dot(n,P)for a in B)for n in range(1,8))
 return uu,nn,v,b,DN

def brent(fn):
 j=json.load(open(fn));m=j['format'][2]if 'format'in j else j['m']
 actual=[0]*(6*2*m)
 for t in j.get('summanden',j.get('products',[])):
  u=bits(x for row in t['u']for x in row);v=bits(x for row in t['v']for x in row);w=bits(x for row in t['w']for x in row)
  for a in range(6):
   if u>>a&1:
    for b in range(2*m):
     if v>>b&1:actual[a*2*m+b]^=w
 expected=[0]*(6*2*m)
 for i in range(3):
  for k in range(2):
   for j0 in range(m):expected[(2*i+k)*2*m+k*m+j0]=1<<(i*m+j0)
 assert actual==expected
 return len(expected)

def main():
 hist=Counter();N=0
 for s in subs(tuple(1<<i for i in range(6))):
  U=basis(s);u=len(U);uu,h,v,b,DN=pure(U,2)
  if uu!=u or h!=2:continue
  ell=6-u;t=6-v
  assert ell>=2*t and DN>=3*t and b<=3*u-v and b<=2*u-(ell+1)//2
  hist[u,b,v,DN]+=1;N+=1
 print('all subspaces dimension six',len(subs(tuple(1<<i for i in range(6)))),'pure full coeff',N,'hist',sorted(hist.items()))
 # Intentionally false extension of PH: a rank-two generator, not pure-generated.
 U=(tensor(1,1,2)^tensor(2,2,2),)
 u=1;nn=rank((U[0]&3,(U[0]>>2)&3,(U[0]>>4)&3));uu,h,v,b,DN=pure(U,2)
 bound=2*u-(3*nn-u+1)//2
 assert nn==2 and uu==0 and b>bound
 print('negative PH without pure generation:',U,'S',b,'false upper',bound)
 # Invalid transfer of Lemma S from the separate colours to their sum.
 B0=(tensor(1,1,2),);B1=(tensor(1,3,2),);AK=tuple(tensor(p,2,2)for p in (1,2,4))
 f=len(inter(B0,AK,6))+len(inter(B1,AK,6));a=len(inter(basis(B0+B1),AK,6))
 assert f==0 and a==1 and rank(B0+B1)==2
 print('negative sum kernel: separate',f,'sum',a,'B0,B1,K',B0,B1,2)
 # 79er independent Brent check and PH on its whole aligned image.
 m,terms=load('pappus79.json');R=full_check(m,terms);H=aligned(m,terms);h=len(H)
 U=basis(projright(1<<j,H,m)for j in range(m));uu,hh,v,b,DN=pure(U,h);u=len(U)
 assert uu==u and hh==h and b<=2*u-(3*h-u+1)//2
 print('79er Brent entries',brent('pappus79.json'),'products',len(R),'pure u h v b DN',u,h,v,b,DN)
 # VP with actual chosen label fibres, first one-dimensional transporter selection.
 B=H[:1];d=3
 F=defaultdict(list)
 for p,q,x,y in terms:F[p|(q<<3)].append(x|(y<<m))
 F={l:basis(v)for l,v in F.items()}
 assert sum(map(len,F.values()))==len(R)
 N=null([sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in B],m)
 N2=N+tuple(x<<m for x in N)
 S=basis(tensor(l,w,2*m)for l,V in F.items()for w in inter(V,N2,2*m))
 Q={l:basis(projright(w&((1<<m)-1),B,m)|(projright(w>>m,B,m)<<d)for w in V)for l,V in F.items()}
 RQ=basis(tensor(l,w,2*d)for l,V in Q.items()for w in V);sQ=sum(map(len,Q.values()));chi=0
 tauK=basis(tau(a,x,m)for a in (1,2,4)for x in N)
 b=rank((*S,*tauK))-len(S);eta=len(R)-len(RQ)-len(S);p=eta-b
 assert eta==sQ-len(RQ)-chi and b>0
 assert len(R)>=len(RQ)+5*len(N)+p-b
 print('79er VP', 'width',m-len(N),'rQ',len(RQ),'sQ',sQ,'chi',chi,'S',len(S),'b,p',b,p,'eta',eta)
 print('negative direct splitting: b=',b,'would have to be zero')
if __name__=='__main__':main()
