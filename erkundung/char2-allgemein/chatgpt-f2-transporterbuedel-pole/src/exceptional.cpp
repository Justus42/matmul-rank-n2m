#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
int mul(int a,int b){int x=0;for(;b;a<<=1,b>>=1)if(b&1)x^=a;return x;}
pair<int,int> divp(int a,int b){int q=0;assert(b);while(a&&31-__builtin_clz((unsigned)a)>=31-__builtin_clz((unsigned)b)){int d=__builtin_clz((unsigned)b)-__builtin_clz((unsigned)a);a^=b<<d;q^=1<<d;}return {q,a};}
int gcdp(int a,int b){while(b){int r=divp(a,b).second;a=b;b=r;}return a;}
bool binroots(int a){if(!a)return false;for(int b:{2,3})while(!divp(a,b).second)a=divp(a,b).first;return a==1;}
int det3(array<array<int,3>,3>A){int s=0;for(int i=0;i<3;i++)s^=mul(A[0][i],mul(A[1][(i+1)%3],A[2][(i+2)%3])^mul(A[1][(i+2)%3],A[2][(i+1)%3]));return s;}
int parity(int a){return __builtin_parity((unsigned)a);}
int rk(vector<int> a){array<int,32>b{};int r=0;for(int v:a)while(v){int k=31-__builtin_clz((unsigned)v);if(b[k])v^=b[k];else{b[k]=v;r++;break;}}return r;}
struct Rel{bool ok=false;array<array<int,6>,3> m{};};
const vector<int> T={16513,24614,22848,131072};
Rel relation(array<int,3>A) {
 array<array<int,3>,4> M{};
 for(int t=0;t<4;t++)for(int i=0;i<3;i++)for(int d=0;d<3;d++)M[t][i]^=parity(A[d]&((T[t]>>(6*i))&63))<<d;
 array<int,4> co{};
 for(int t=0;t<4;t++){array<array<int,3>,3> N{};int k=0;for(int j=0;j<4;j++)if(j!=t)N[k++]=M[j];co[t]=det3(N);}
 int g=0;for(int x:co)g=gcdp(g,x);
 if(!binroots(g))return {};
 for(int &x:co)x=divp(x,g).first;
 Rel R;
 for(int i=0;i<3;i++)for(int j=0;j<6;j++)for(int t=0;t<4;t++)if(T[t]>>(6*i+j)&1)R.m[i][j]^=co[t];
 int dd=0;
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int k=j+1;k<6;k++){array<array<int,3>,3>N{};for(int z=0;z<3;z++)N[z]={R.m[z][i],R.m[z][j],R.m[z][k]};dd=gcdp(dd,det3(N));}
 if(!binroots(dd))return {};
 R.ok=true;return R;
}
bool constfree(int a,int b,int c,int d){ // row polys a+zb,c+zd
 if(!a||!c||a==c||!b||!d||b==d)return false;
 int n=rk({a,c,b,d});if(n==4)return true;if(n!=3)return false;
 for(int u=1;u<4;u++)for(int v=1;v<4;v++){int x=(u&1?a:0)^(u&2?c:0),y=(v&1?b:0)^(v&2?d:0);if(x==y)return u!=v;}
 abort();
}
int dotpoly(const array<int,6>&r,int a,int b){int x=0;for(int j=0;j<6;j++)x^=mul(r[j],((a>>j)&1)|(((b>>j)&1)<<1));return x;}
int degree(Rel R,int b0,int b1,int den) {
 // relation row in W labels, adjusted e7 by beta/den (sign char2)
 int g=0,m=0;vector<int> vs;
 for(int i=0;i<3;i++){
  for(int j=0;j<6;j++)vs.push_back(mul(R.m[i][j],den));
  vs.push_back(dotpoly(R.m[i],b0,b1));
 }
 for(int v:vs)g=gcdp(g,v);
 for(int v:vs){int x=divp(v,g).first;if(x)m=max(m,31-__builtin_clz((unsigned)x));}
 return m;
}
int main(int argc,char**argv){
 ofstream out(argv[1]);long long al1=0,al2=0,n1=0,n2=0;
 map<pair<int,int>,long long> counts;
 // e7 rank1: alpha=a+zb, beta=c+zd (degree1), e7 beta=1
 for(int a=1;a<64;a++)for(int b=1;b<64;b++)if(a!=b){
  if(!((a|b)&32))continue;
  Rel R=relation({a,b,0});if(!R.ok)continue;al1++;
  // solve condition on row p0 of R by precomputing polynomial dot on each word
  int D0[64]{};for(int c=0;c<64;c++)D0[c]=dotpoly(R.m[2],c,0);
  for(int c=0;c<64;c++)for(int d=0;d<64;d++)if((D0[c]^(D0[d]<<1))==0 && constfree(a,b,c|64,d)){
    // normalize n2 by adding n1, which preserves e7.
    if(pair(c,d)>pair(c^a,d^b))continue;
    int dg=degree(R,c,d,1);counts[{1,dg}]++;n1++;
    out<<a<<' '<<b<<' '<<(c|64)<<' '<<d<<' '<<dg<<'\n';
  }
 }
 // e7 rank2: e7 z0 in n1, z1 in n2; alpha=n2+z*n1
 for(int a=1;a<64;a++)for(int b=0;b<64;b++)for(int c=1;c<64;c++){
  // alpha primitive, degree2 and nonconstant
  if(!((a|b|c)&32))continue;
  int g=0;for(int j=0;j<6;j++)g=gcdp(g,((a>>j)&1)|(((b>>j)&1)<<1)|(((c>>j)&1)<<2));
  if(g!=1)continue;
  Rel R=relation({a,b,c});if(!R.ok)continue;al2++;
  int v=dotpoly(R.m[2],0,c);
  for(int d=0;d<64;d++)if((dotpoly(R.m[2],d,0)^v)==0 && constfree(d|64,c,a,(b^d)|64)){
    int dg=degree(R,d,c,1);counts[{2,dg}]++;n2++;
    out<<(d|64)<<' '<<c<<' '<<a<<' '<<((b^d)|64)<<' '<<dg<<'\n';
  }
 }
 cout<<"alpha "<<al1<<' '<<al2<<" marks "<<n1<<' '<<n2<<'\n';
 for(auto [k,v]:counts)cout<<k.first<<' '<<k.second<<' '<<v<<'\n';
}
