from normalbox import get
from hyperplane import Dspaces
from gale_profile2 import load,data
import glob
from k4_search import *
from construct import construct
from pilot import hspace,unit

def circuit(s):
 t=3*s;B=[[1<<(3*i+j)for i in range(s)]for j in range(3)]+[[7<<(3*i)for i in range(s)]];A=[[]for _ in range(4)];F=setup(A,B,t);m,T=get_terms(F,t);D,dp,k=prop(T,m);r,c,P=sat(D,m,T)
 assert (m,len(F),dp,sum(map(len,D))-dp,r,c,k)==(22*s,24*s,42*s,s,24*s,24*s,s)
 # full outer rectangle W = intersection of all seven saturated uncoloured point spaces
 E=null(sum(D,[]),3*m);W=null([((x>>(j*m))&((1<<m)-1))for x in E for j in range(3)],m);assert not W
 print('circuit multiplicity',s,'m,o,D0,xi,S,k',m,len(F),dp,sum(map(len,D))-dp,univ(A,B,t)[0],k,'outer rectangle',len(W))
 if s==1:
  U=construct(m,D,P);assert len(U)==109;return U

def check_actual(T,m):
 O,w=load(T,m);o=len(O);H=[sum(((x>>i)&1)<<t for t,row in enumerate(O) for pp,x in [row[c]]if pp==P)for P in range(1,8)for c in range(3)for i in range(w)];L=null(H,o);b=len(L)
 v=[sum(((x>>t)&1)<<i for i,x in enumerate(L))for t in range(o)];F=[tuple(p for p,x in row)for row in O];N=[cross(t[0],t[1])for t in F]
 U={(p,c):basis(v[i]for i in range(o)if F[i][c]==p)for p in range(1,8)for c in range(3)}
 bad=[n for n in range(1,8)if not any(v[i]for i in range(o)if N[i]==n)];assert len(bad)==1;n0=bad[0];central=[p for p in range(1,8)if not(p&n0).bit_count()%2];out=[p for p in range(1,8)if p not in central]
 c0=next(c for c in range(3)if all(not U[p,j]for p in central for j in range(3)if j!=c));cs=[c for c in range(3)if c!=c0];c1=next(c for c in cs if all(len(U[p,c])==b for p in out));c2=next(c for c in cs if c!=c1);B=[null(U[p,c2],b)for p in out];Dsum=sum(map(len,B));s=Dsum-rank(sum(B,[]));xi=sum(map(len,Dspaces(T,m)))-rank(sum(Dspaces(T,m),[]));assert all(rank(sum([B[j]for j in range(4)if j!=i],[]))==Dsum-len(B[i])for i in range(4));assert s<=xi
 S=sum(map(len,U.values()));assert S>=10*b-xi;print('actual hypothesis',m,'lambda, S, xi, circuit rank',b,S,xi,s,'missing normal,central/outer full colours',n0,c0,c1)
if __name__=='__main__':
 T=circuit(1);circuit(2);circuit(3);check_actual(T,22)
 B=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];check_actual(B,16)
 for f in sorted(glob.glob('*gf2.json')):B,m=data(f);check_actual(B,m)
 print('Group price for 109: lambda=3, S=29, rho=26, xi=1; bare rank9lambda is false outside straff.')
 print('Endomorphism dimensions 109: saturated',len(hspace(T,22,T,22)), 'Hom naive',len(hspace(unit(1),1,T,22)))
