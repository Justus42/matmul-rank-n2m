#include "core.h"
#ifdef __PCLMUL__
#include <wmmintrin.h>
#endif
U mul64(U a,U b){
#ifdef __PCLMUL__
 __m128i A=_mm_set_epi64x(0,a),B=_mm_set_epi64x(0,b),C=_mm_clmulepi64_si128(A,B,0);U lo=(U)_mm_cvtsi128_si64(C),hi=(U)_mm_cvtsi128_si64(_mm_srli_si128(C,8));
 // x^64 = x^4+x^3+x+1. reduce high by multiplying 27; overflow <=4 bits
 __uint128_t v=(__uint128_t)hi^((__uint128_t)hi<<1)^((__uint128_t)hi<<3)^((__uint128_t)hi<<4);
 U h=(U)(v>>64);return lo^(U)v^h^(h<<1)^(h<<3)^(h<<4);
#else
 U out=0;while(b){if(b&1)out^=a;b>>=1;bool h=a>>63;a<<=1;if(h)a^=27;}return out;
#endif
}
U inv64(U x){assert(x);U y=x;for(int i=1;i<63;i++)y=mul64(mul64(y,y),x);return mul64(y,y);}
int rank64(vector<vector<U>> rows,int n){
 vector<vector<U>> B(n);int r=0;for(auto v:rows)for(int j=0;j<n;j++)if(v[j]){if(B[j].empty()){U inv=inv64(v[j]);for(int k=j;k<n;k++)v[k]=mul64(v[k],inv);B[j]=v;r++;break;}U c=v[j];for(int k=j;k<n;k++)v[k]^=mul64(c,B[j][k]);}return r;
}
int main(int argc,char**argv){
 int r=atoi(argv[1]),u=atoi(argv[2]),d=18-r,dO=atoi(argv[3]);ifstream f(argv[4]);string line;map<pair<vector<U>,array<unsigned,8>>,pair<int,int>> cache;int num=0,pass=0;map<pair<int,int>,int>hist;
 while(getline(f,line)){if(line.empty())continue;istringstream is(line);string tag,sep;int B,l,W,gap,k;is>>tag>>B>>l>>W>>gap>>k;if(tag!="PASS"){cout<<line<<" YR CAP\n";continue;}for(int i=0,x;i<k;i++)is>>x;is>>sep;vector<U>T(d);for(U&t:T)is>>t;string wd;int xx;is>>wd>>xx>>wd>>xx>>wd>>xx>>wd;assert(wd=="wp");array<unsigned,8> wp{};for(int p=1;p<8;p++)is>>wp[p];auto key=make_pair(T,wp);
 if(!cache.count(key)){
  vector<vector<U>> all;int sum=0;
  for(int p=1;p<8;p++){auto bs=local(p,T);array<U,3> fb{};vector<vector<U>> loc;
   auto rem=[&](int w){int z=w;for(int i=0;i<8;i++)if(wp[p]>>i&1)z=min(z,i^w);return z;};
   for(U x:bs){int z=rem(ylabel(p,x));while(z){int j=31-__builtin_clz(z);if(fb[j]){x^=fb[j];z^=rem(ylabel(p,fb[j]));}else{fb[j]=x;break;}}if(z)continue;vector<U> v(18),w(54);
    for(int j=0;j<18;j++){v[j]=(x>>j&1)^((x>>(j+18)&1)<<1);for(int i=0;i<3;i++)if(p>>i&1)w[i*18+j]=v[j];}loc.push_back(v);all.push_back(w);
   }sum+=rank64(loc,18);
  }
  cache[key]={rank64(all,54),sum};
 }auto [rank,sum]=cache[key];num++;hist[{rank,sum}]++;
 // rank exact at primitive indeterminate of degree64: every minor of the
 // original polynomial matrix has degree <=54. Projection loses <=3 globally
 // and <=7 in sum of local right-path dimensions.
 if(rank+(r==14?2:0)<29-u||sum+(r==14?3:0)<31-u-dO)continue;
 pass++;cout<<line<<" YR "<<rank<<' '<<sum<<"\n";
 }
 cerr<<"Y rank "<<r<<' '<<u<<" dOmega "<<dO<<" rows "<<num<<" distinct "<<cache.size()<<" pass "<<pass<<" hist";for(auto [k,v]:hist)cerr<<' '<<k.first<<','<<k.second<<':'<<v;cerr<<"\n";
}
