#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using U=uint64_t;
struct E{U h;std::array<U,3>x;};
E operator^(E a,E b){return {a.h^b.h,{a.x[0]^b.x[0],a.x[1]^b.x[1],a.x[2]^b.x[2]}};}
int top(U x){return 63-__builtin_clzll(x);}
int fullrank(const std::array<E,9>&a,const std::array<E,9>&b){
 std::array<std::array<U,3>,192> p{};int r=0;
 for(auto t:{&a,&b}) for(auto v:*t){auto x=v.x;
   for(int k=2;k>=0;k--) while(x[k]){
    auto& z=p[64*k+top(x[k])];
    if(!z[k]){z=x;++r;goto next;}
    for(int i=0;i<=k;i++)x[i]^=z[i];
   }next:;
 }
 return r;
}
int main(int argc,char**argv){
 bool lines=argc>1&&argv[1][0]=='-';
 for(int i=1+lines;i<argc;i++){
  FILE*f=fopen(argv[i],"rb");if(!f)abort();
  std::array<E,9> a[16];if(fread(a,sizeof(E),144,f)!=144)abort();fclose(f);
  std::vector<std::array<E,9>> s(65536);
  for(unsigned v=1;v<65536;v++){auto l=v&-v;auto j=__builtin_ctz(l);for(int k=0;k<9;k++)s[v][k]=s[v^l][k]^a[j][k];}
  if(lines){
    std::array<unsigned,13> H{};std::array<E,9> zero{};
    for(unsigned v=1;v<65536;v++)H[12-fullrank(s[v],zero)]++;
    printf("%s",argv[i]);for(int d=0;d<13;d++)if(H[d])printf(" d=%d count=%u",d,H[d]);puts("");continue;
  }
  std::array<U,24> hits{};U ct=0,exact=0;unsigned wa=0,wb=0;int minr=19;
  // Unique reduced bases: high pivot A, lower pivot B; A's bit at pivot B is zero.
  for(unsigned v=1;v<65536;v++){
    if(fullrank(s[v],{})!=8)continue;
    U p[64]={};int base=0;
    for(auto e:s[v]) for(U x=e.h;x;){int j=top(x);if(p[j])x^=p[j];else{p[j]=x;base++;break;}}
    const unsigned pivot=1u<<top(v);
    for(unsigned w=1;w<65536;w++)if(!(w&pivot)){
      ++ct;int k=0,undo[9];
      for(auto e:s[w]){
       for(U x=e.h;x;){int j=top(x);if(p[j])x^=p[j];else{p[j]=x;undo[k++]=j;break;}}
       if(base+k>=15)break;
      }
      if(base+k<15){++exact;const auto r=fullrank(s[v],s[w]);if(r<15){hits[24-r]++;if(r<minr){wa=v;wb=w;minr=r;}}}
      while(k)p[undo[--k]]=0;
    }
  }
  printf("%s planes=%llu exact-fallback=%llu",argv[i],(unsigned long long)ct,(unsigned long long)exact);
  for(int d=10;d<24;d++)if(hits[d])printf(" d=%d count=%llu",d,(unsigned long long)hits[d]);
  printf(" witness=(%u,%u)\n",wa,wb);fflush(stdout);
 }
}
