#include "base.h"
#include "defect.h"
#include "affine.h"
// Exact Y-only target dimension: use two copies of D = sum(p tensor R_p).
// Right coefficient order is raw (rho0,rho1). Embed into two 54-bit slots.
V coeff(int p,U b){V x{};U b0=b&((1ull<<18)-1),b1=b>>18;for(int i=0;i<3;i++)if(p>>i&1){put(x,18*i,b0);put(x,54+18*i,b1);}return x;}
struct Price{int sumL,i,B,rawrel,prodrel,rankD,Z,upper;bool reachable;};
Price price(const Mark&C,bool direct=true){U I=~0ull;int sumL=0,sumE=0,sumD=0;Big E,Y,D;bool ok=true;for(int p=1;p<8;p++){I&=C.L[p];sumL+=dim(C.L[p]);Bin W(3),RB(36);Big ep,dp,yp;for(U b:localquot(C,p,1)){W.add(ylabel(p,b));RB.add(b);}if(W.rank()!=dim(C.wp[p]))ok=false;for(U b:RB.a)if(b){dp.add(coeff(p,b));putpair(yp,ep,p,b);}assert(yp.rank==2*dp.rank);assert(yp.rank-ep.rank==dim(C.L[p]));sumE+=ep.rank;sumD+=dp.rank;add(E,vecs(ep));add(D,vecs(dp));add(Y,vecs(yp));}
 int i=dim(I),e=sumE-E.rank,j=sumD-D.rank,B=sumL-i,Z=sumL+e-2*j,ub=B+e-3*i;assert(j>=2*i);assert(Y.rank==2*D.rank);assert(Z==Y.rank-E.rank);assert(Z<=ub);assert(B==C.B);
 // Independent target intersection using the two-coordinate D, not raw E.
 if(direct){Big goal;for(int p=0;p<54;p++){V a{},b{};a[p/64]^=1ull<<(p%64);int q=p+54;b[q/64]^=1ull<<(q%64);V ar=red(a,D),br=red(b,D); // pair of residues
  // concatenate 108-bit residues in 216 bits
  V c{};for(int k=0;k<108;k++){if(ar[k/64]>>(k%64)&1)c[k/64]^=1ull<<(k%64);if(br[k/64]>>(k%64)&1){int h=k+108;c[h/64]^=1ull<<(h%64);}}goal.add(c);
 }assert(54-goal.rank==Z);}
 return {sumL,i,B,e,j,D.rank,Z,ub,ok};}
int main(int argc,char**argv){int nr=atoi(argv[1]),r=atoi(argv[2]),u=nr==17?2:1,epsilon=nr==17?3:4,need=r==15?26:23;ifstream f(argv[3]);string l;int j=0,dead=0,unreach=0,ubkill=0;map<vector<int>,int>hist;while(getline(f,l)){auto C=parse(l,r,u,epsilon);j++;auto P=price(C);auto Q=defect(C);assert(P.reachable==Q.reach&&P.Z==Q.B+Q.extra);auto A=affine(C);assert(A.extra==Q.extra);if(!P.reachable){unreach++;continue;}bool kill=P.Z<need;if(kill)dead++;if(P.upper<need)ubkill++;hist[{P.B,P.i,P.rawrel,P.prodrel,P.Z,P.upper}]++;auto M=makeMark(C.T);auto max=defect(M);assert(max.extra>=Q.extra);auto AM=affine(M);assert(AM.extra==max.extra);cout<<j<<" "<<P.B<<' '<<P.i<<' '<<P.rawrel<<' '<<P.prodrel<<' '<<P.Z<<' '<<P.upper<<' '<<kill<<" defect "<<Q.s<<' '<<Q.r0<<' '<<Q.r1<<' '<<Q.rpair<<' '<<Q.k0<<' '<<Q.k1<<' '<<Q.extra<<" maximal "<<max.extra<<" affine "<<A.dimF<<' '<<A.dimA<<' '<<A.dimK<<' '<<A.rank0<<' '<<A.rank1<<' '<<A.rankPair<<' '<<A.extra<<" | "<<l<<'\n';}cerr<<"nr "<<nr<<" r "<<r<<" marks "<<j<<" unreachable "<<unreach<<" exactkill "<<dead<<" upperkill "<<ubkill<<" remain "<<j-unreach-dead<<'\n';for(auto [k,v]:hist){for(int a:k)cerr<<a<<' ';cerr<<": "<<v<<'\n';}return 0;}
