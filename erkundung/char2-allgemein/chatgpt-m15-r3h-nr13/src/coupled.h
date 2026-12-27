#include "core.h"
V red(V x,const Big&B){V r{};for(int w=3;w>=0;--w)while(x[w]){int i=63-__builtin_clzll(x[w]);if(B.a[64*w+i][w])x=x^B.a[64*w+i];else{U b=1ull<<i;x[w]^=b;r[w]^=b;}}return r;}
bool zero(V x){return !(x[0]|x[1]|x[2]|x[3]);}
int lead(V x){for(int i=3;i>=0;i--)if(x[i])return 64*i+63-__builtin_clzll(x[i]);return -1;}
void put(V &x,int k,U b){int q=k/64,r=k%64;x[q]^=b<<r;if(r>46)x[q+1]^=b>>(64-r);}
V eps(int a,U b){V x{};U b0=b&((1ull<<18)-1),b1=b>>18;for(int i=0;i<3;i++){if(a>>i&1){put(x,18*i,b0);put(x,54+18*i,b1);}if(a>>(i+3)&1){put(x,54+18*i,b0);put(x,108+18*i,b1);}}return x;}
int sigxi(V f){return int(f[3]&127);}
struct Case{int B,l,W,gap;vector<int>S;vector<U>T;};
