#ifndef AFFINE_H
#define AFFINE_H
// The affine model of the balanced defect: 12 unknowns M (9) and b (3).
// a = dim T <= 4 in tested cases. The theorem itself has no such restriction.
int evalT(const vector<U>&T,int p,int label){int out=0;for(int j=0;j<(int)T.size();j++){U x=0;for(int i=0;i<3;i++)if(p>>i&1)x^=(T[j]>>(6*i))&63;if(__builtin_parityll(x&(1ull<<label)))out|=1<<j;}return out;}
int az(U v,int p){int z=(v>>9)&7;for(int i=0;i<3;i++)if(p>>i&1)z^=(v>>(3*i))&7;return z;}
struct AffPrice{int dimF,dimA,dimK,rank0,rank1,rankPair,extra;};
AffPrice affine(const Mark&C){int a=C.T.size();assert(a<=7);int n=7*a;assert(n<=54);Bin diag(n);vector<Bin> image(8,Bin(a));for(int g=0;g<6;g++){U v=0;for(int p=1;p<8;p++){int x=evalT(C.T,p,g);v|=U(x)<<(a*(p-1));image[p].add(x);}diag.add(v);}int dimA=0;
 // affine-reflexive hull A(T) in 4*a coordinates (not needed for the exact price)
 Bin ref(4*a);for(int p=1;p<8;p++)for(U cov:image[p].ker()){U row=cov<<(3*a);for(int i=0;i<3;i++)if(p>>i&1)row|=cov<<(i*a);ref.add(row);}dimA=4*a-ref.rank();
 Bin eq(12);vector<pair<int,int>> checks;for(int p=1;p<8;p++){
  Bin W(3);for(int w=1;w<8;w++)if(C.wp[p]>>w&1)W.add(w);for(U cov:W.ker()){U row=0;for(int j=0;j<12;j++)if(__builtin_parityll(cov&cross(p,az(1ull<<j,p))))row|=1ull<<j;eq.add(row);}
  for(U cov:image[p].ker())for(int g:{4,5}){U row=0;for(int j=0;j<12;j++)if(__builtin_parityll(cov&evalT(C.T,az(1ull<<j,p),g)))row|=1ull<<j;eq.add(row);}
 }
 auto K=eq.ker();vector<U>M0,M1;Bin R0(54),R1(54);Big pair;for(U v:K){U x=0,y=0;for(int p=1;p<8;p++){int z=az(v,p);x|=U(evalT(C.T,z,5))<<(a*(p-1));y|=U(evalT(C.T,z,4))<<(a*(p-1));}for(int j=n-1;j>=0;j--)if(diag.a[j]){if(x>>j&1)x^=diag.a[j];if(y>>j&1)y^=diag.a[j];}M0.push_back(x);M1.push_back(y);R0.add(x);R1.add(y);V z{};z[0]=x|(y<<n);if(n>32)z[1]=y>>(64-n);pair.add(z);}
 auto A=imageOnKernel(M0,M1),B=imageOnKernel(M1,M0);Bin S=A;for(U x:B.a)S.add(x);int e=A.rank()+B.rank()-S.rank();assert(e>=0);return {diag.rank(),dimA,(int)K.size(),R0.rank(),R1.rank(),pair.rank,e};}
#endif
