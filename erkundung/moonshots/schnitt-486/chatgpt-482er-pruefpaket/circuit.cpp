#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <set>
#include <vector>
using namespace std;
constexpr int N=482,D=294;
int C[N][D];
uint32_t A[N],B[N],seed=173147;
uint32_t rng(){seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return seed%3;}
inline uint32_t plusA(uint32_t a,uint32_t b,uint32_t c,uint32_t d){return (a&~(c|d))|(c&~(a|b))|(b&d);}
inline uint32_t plusB(uint32_t a,uint32_t b,uint32_t c,uint32_t d){return (b&~(c|d))|(d&~(a|b))|(a&c);}
struct E{uint64_t s;uint32_t t;};
int main(int argc,char**argv){
 ifstream in(argv[1]);for(auto& x:C){string s;in>>s;if(s.size()!=D)return 2;for(int z=0;z<D;z++)x[z]=s[z]-'0';}
 for(int u=0;u<24;u++){int v[D];for(int& x:v)x=rng();for(int i=0;i<N;i++){int s=0;for(int j=0;j<D;j++)s+=C[i][j]*v[j];s%=3;if(s==1)A[i]|=1u<<u;if(s==2)B[i]|=1u<<u;}}
 set<array<int,6>> out; set<array<int,5>> five; set<array<int,4>> quad;
 uint64_t count=0, coll=0, verify=0, zero=0;
 vector<E> V;V.reserve(10500000);
 for(unsigned bucket=0;bucket<8;bucket++){
  V.clear();
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(unsigned e=0;e<2;e++){
   uint32_t u=plusA(A[i],B[i],e?B[j]:A[j],e?A[j]:B[j]),v=plusB(A[i],B[i],e?B[j]:A[j],e?A[j]:B[j]);
   for(int k=j+1;k<N;k++)for(unsigned f=0;f<2;f++){
    uint32_t a=plusA(u,v,f?B[k]:A[k],f?A[k]:B[k]),b=plusB(u,v,f?B[k]:A[k],f?A[k]:B[k]);
    uint32_t ab=a|b;if(!ab){if(!bucket)zero++;continue;}
    if(((a^b)>>12&7)!=bucket)continue;
    bool neg=(b&(ab&-ab))!=0;if(neg)swap(a,b);
    V.push_back({(uint64_t(a)<<24)|b,uint32_t(i|(j<<9)|(k<<18)|(e<<27)|(f<<28)|(uint32_t(neg)<<29))});
   }
  }
  vector<E> pairs;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(unsigned e=0;e<2;e++){
   uint32_t a=plusA(A[i],B[i],e?B[j]:A[j],e?A[j]:B[j]),b=plusB(A[i],B[i],e?B[j]:A[j],e?A[j]:B[j]);
   uint32_t ab=a|b;if(!ab)return 4;
   if(((a^b)>>12&7)!=bucket)continue;
   bool neg=(b&(ab&-ab))!=0;if(neg)swap(a,b);
   pairs.push_back({(uint64_t(a)<<24)|b,uint32_t(i|(j<<9)|(e<<27)|(uint32_t(neg)<<29))});
  }
  sort(pairs.begin(),pairs.end(),[](auto a,auto b){return a.s<b.s;});
  count+=V.size();
  sort(V.begin(),V.end(),[](auto a,auto b){return a.s<b.s;});
  for(size_t p=0;p<V.size();){
   size_t q=p+1;while(q<V.size()&&V[q].s==V[p].s)q++;
   for(size_t l=p;l<q;l++)for(size_t r=l+1;r<q;r++){
    coll++;auto L=V[l].t,R=V[r].t;
    array<int,3> a={int(L&511),int(L>>9&511),int(L>>18&511)},b={int(R&511),int(R>>9&511),int(R>>18&511)};
    bool dis=true;for(int x:a)for(int y:b)if(x==y)dis=false;if(!dis)continue;
    verify++;int e=1+(L>>27&1),f=1+(L>>28&1),g=1+(R>>27&1),h=1+(R>>28&1),s=1+((L^R)>>29&1),k=0;
    for(;k<D;k++)if((C[a[0]][k]+e*C[a[1]][k]+f*C[a[2]][k]-s*(C[b[0]][k]+g*C[b[1]][k]+h*C[b[2]][k]))%3)break;
    if(k==D){array<int,6>x={a[0],a[1],a[2],b[0],b[1],b[2]};sort(x.begin(),x.end());out.insert(x);}
   }
   p=q;
  }
  for(size_t p=0,k0=0;p<pairs.size();p++){
   auto L=pairs[p].t;int i=L&511,j=L>>9&511,e=1+(L>>27&1);
   for(size_t r=p+1;r<pairs.size()&&pairs[r].s==pairs[p].s;r++){
    auto R=pairs[r].t;int x=R&511,y=R>>9&511,g=1+(R>>27&1),s=1+((L^R)>>29&1),z=0;
    if(i==x||i==y||j==x||j==y)continue;
    for(;z<D;z++)if((C[i][z]+e*C[j][z]-s*(C[x][z]+g*C[y][z]))%3)break;
    if(z==D){array<int,4>a={i,j,x,y};sort(a.begin(),a.end());quad.insert(a);}
   }
   while(k0<V.size()&&V[k0].s<pairs[p].s)k0++;
   for(size_t k=k0;k<V.size()&&V[k].s==pairs[p].s;k++){
    auto R=V[k].t;int x=R&511,y=R>>9&511,w=R>>18&511,g=1+(R>>27&1),h=1+(R>>28&1),s=1+((L^R)>>29&1),z=0;
    if(i==x||i==y||i==w||j==x||j==y||j==w)continue;
    for(;z<D;z++)if((C[i][z]+e*C[j][z]-s*(C[x][z]+g*C[y][z]+h*C[w][z]))%3)break;
    if(z==D){array<int,5>a={i,j,x,y,w};sort(a.begin(),a.end());five.insert(a);}
   }
  }
  cerr<<"bucket "<<bucket<<" count "<<V.size()<<" dependencies "<<out.size()<<endl;
 }
 cerr<<"total "<<count<<" zero "<<zero<<" collisions "<<coll<<" exact checks "<<verify<<" dependencies "<<out.size()<<endl;
 if(zero)return 3;
 if(argc>3){ofstream q(argv[2]),f(argv[3]);for(auto& x:quad){for(int i:x)q<<i<<" ";q<<'\n';}for(auto& x:five){for(int i:x)f<<i<<" ";f<<'\n';}}
 for(auto& x:out){for(int i:x)cout<<i<<" ";cout<<'\n';}
}
