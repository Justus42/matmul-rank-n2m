#ifndef DEFECT_H
#define DEFECT_H
// Assumes core.h/coupled.h and Mark, emb, maskbasis, elems, space from cuts.cpp.
U reduce54(U x,const Bin&B){for(int i=53;i>=0;i--)if(B.a[i]&&(x>>i&1))x^=B.a[i];return x;}
U ptensor(int p,U x){U y=0;for(int i=0;i<3;i++)if(p>>i&1)y^=x<<(18*i);return y;}
U wmask(const vector<U>&bs,int p){vector<int> s;for(U b:bs)s.push_back(ylabel(p,b));U m=0;for(int w:subspace(s))m|=1ull<<w;return m;}
Mark makeMark(vector<U>T){Mark C{};C.T=T;C.r=18-T.size();U I=~0ull;int sum=0;for(int p=1;p<8;p++){Bin L(6);for(U t:T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);}C.L[p]=space(L.ker());C.right[p]=local(p,T);C.wp[p]=wmask(C.right[p],p);I&=C.L[p];sum+=dim(C.L[p]);}C.B=sum-dim(I);return C;}
struct Defect{int B,s,r0,r1,rpair,k0,k1,extra;bool reach;};
// Compute M_0(ker M_1) via simultaneous elimination of paired columns.
Bin imageOnKernel(const vector<U>& A,const vector<U>& B){array<U,54> f{},g{};Bin O(54);for(size_t i=0;i<A.size();i++){U a=A[i],b=B[i];while(b){int k=63-__builtin_clzll(b);if(f[k]){b^=f[k];a^=g[k];}else{f[k]=b;g[k]=a;break;}}if(!b)O.add(a);}return O;}
Defect defect(const Mark&C){Bin P(54);for(int p=1;p<8;p++)for(U lab:maskbasis(C.L[p]))P.add(ptensor(p,emb(p,lab)));assert(P.rank()==C.B);vector<U>M0,M1;bool reach=true;for(int p=1;p<8;p++){
 // take all allowed right polynomials; eliminate their w values and retain lift basis
 array<U,3> f{};for(U b:elems(C.right[p]))if(C.wp[p]>>ylabel(p,b)&1){int w=ylabel(p,b);while(w){int k=31-__builtin_clz(w);if(f[k]){b^=f[k];w^=ylabel(p,f[k]);}else{f[k]=b;break;}}if(!w){assert(!reduce54(ptensor(p,b&((1ull<<18)-1)),P));assert(!reduce54(ptensor(p,b>>18),P));}}
 int n=0;for(U b:f)if(b){n++;M0.push_back(reduce54(ptensor(p,b&((1ull<<18)-1)),P));M1.push_back(reduce54(ptensor(p,b>>18),P));}if(n!=dim(C.wp[p]))reach=false;
 }
 auto A=imageOnKernel(M0,M1),B=imageOnKernel(M1,M0);Bin U0=A,R0(54),R1(54);for(U b:B.a)U0.add(b);Big J;for(size_t j=0;j<M0.size();j++){R0.add(M0[j]);R1.add(M1[j]);V x{};for(int k=0;k<54;k++){if(M0[j]>>k&1)x[k/64]^=1ull<<(k%64);if(M1[j]>>k&1){int i=k+54;x[i/64]^=1ull<<(i%64);}}J.add(x);}int extra=A.rank()+B.rank()-U0.rank();assert(extra>=0&&2*extra<=J.rank);
 return {P.rank(),(int)M0.size(),R0.rank(),R1.rank(),J.rank,A.rank(),B.rank(),extra,reach};}
#endif
