from gale_profile2 import *
def spanint(X,Y,d):return null(null(X,d)+null(Y,d),d)
def get(T,m):
 O,w=load(T,m);o=len(O)
 H=[sum(q<<t for t,row in enumerate(O) for pp,x in [row[c]]if pp==P for q in [(x>>i)&1])for P in range(1,8)for c in range(3)for i in range(w)]
 L=null(H,o);b=len(L);v=[sum(((x>>t)&1)<<i for i,x in enumerate(L))for t in range(o)]
 F=[tuple(p for p,x in row)for row in O];N=[cross(t[0],t[1])for t in F]
 U={(p,c,n):basis(v[i]for i in range(o)if F[i][c]==p and N[i]==n)for p in range(1,8)for c in range(3)for n in range(1,8)if not(p&n).bit_count()%2}
 SS=0;HH=0;AA=0
 for p in range(1,8):
  for c in range(3):
   ns=[n for n in range(1,8)if not(p&n).bit_count()%2];Z=[U[p,c,n] for n in ns];S=rank(x for A in Z for x in A);hh=len(spanint(spanint(Z[0],Z[1],b),Z[2],b));aa=sum(map(len,Z));assert 2*S==aa-hh
   SS+=S;HH+=hh;AA+=aa
  
 nn=[rank(v[i]for i in range(o)if N[i]==n)for n in range(1,8)];an=[sum(len(u)for (p,c,k),u in U.items()if k==n)for n in range(1,8)]
 print('lambda',b,'S,H,A',SS,HH,AA,'N',nn,'A_n',an,'normal excess',sum(an)-3*sum(nn),'labels',[(p,[rank(x for n in range(1,8)if(p,c,n)in U for x in U[p,c,n])for c in range(3)])for p in range(1,8)])
 return b,SS,HH,AA
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];get(T,16)
 for f in sorted(glob.glob('*gf2.json')):get(*data(f))
