#include "base.h"
#include "defect.h"
#include "affine.h"
// encode six linear maps A -> U by their three a-bit column vectors
vector<U> pack(array<array<int,3>,6> F,int a){vector<U>T(a);for(int g=0;g<6;g++)for(int j=0;j<3;j++)for(int k=0;k<a;k++)if(F[g][j]>>k&1)T[k]|=1ull<<(6*j+g);return T;}
void print(vector<U>T,U W){auto C=makeMark(T);for(int p=1;p<8;p++)C.wp[p]&=W;auto A=affine(C);auto D=defect(C);assert(A.extra==D.extra);cout<<"T";for(U t:T)cout<<' '<<t;cout<<" W "<<W<<" B "<<D.B<<" extra "<<D.extra<<" wp";for(int p=1;p<8;p++)cout<<' '<<C.wp[p];cout<<" affine "<<A.dimK<<' '<<A.rank0<<' '<<A.rank1<<' '<<A.rankPair<<'\n';}
int main(){array<array<int,3>,6> F{};F[4]={0,1,0};F[5]={1,0,0};auto T=pack(F,1);print(T,1|(1<<4));auto C=makeMark(T);for(int p=1;p<8;p++)C.wp[p]&=1|(1<<4);assert(defect(C).extra==1); // rank-one right pencil: line counterexample
 // generically invertible T4=I, common plane perpendicular to n=e1
 F={};F[0]={1,0,0};F[1]={0,2,0};F[2]={2,1,0};F[4]={1,2,4};F[5]={2,4,1};T=pack(F,3);print(T,85);C=makeMark(T);for(int p=1;p<8;p++)C.wp[p]&=85;cout<<"constructed plane extra "<<defect(C).extra<<"\n";
 // A known maximal table of full W that fails the tempting general statement even with B*=25 and det != 0.
 T={4192,1088,65536};print(T,255);C=makeMark(T);assert(C.B==25&&defect(C).extra==1);for(int p=1;p<8;p++)C.wp[p]&=85;print(T,85);assert(defect(C).extra==0);
 return 0;}
