using U=uint64_t;
using Mask=array<U,16>;
Mask AND(Mask x,const Mask&y){for(int i=0;i<16;i++)x[i]&=y[i];return x;}
bool nonempty(const Mask&x){for(U a:x)if(a)return 1;return 0;}
vector<pair<int,Mask>> forced[2][5];map<int,Mask>cache[2][5];Mask profile[15];
vector<array<int,5>> shapes;
long long counts[1024]={},choices[15]={},codes[15]={};
void initSym(){
 ifstream f("symimage.out");int h,s,m;while(f>>h>>s>>m){Mask M;for(auto &x:M)f>>x;forced[h][s].push_back({m,M});}
 ifstream f2("symshapes.txt");array<int,5>v;while(f2>>v[0]>>v[1]>>v[2]>>v[3]>>v[4]){assert(v[0]==(int)shapes.size());shapes.push_back(v);profile[v[4]][v[0]/64]|=1ull<<(v[0]%64);}
}
Mask allowed(int h,int s,int m){
 auto&C=cache[h][s];auto it=C.find(m);if(it!=C.end())return it->second;
 Mask M{};for(auto &[x,v]:forced[h][s])if((x&m)==m)for(int j=0;j<16;j++)M[j]|=v[j];return C[m]=M;
}
#include "symnew.h"
Mask symtest(DS D[3],int id,const C&a,const C&b,const C&c,int j,int t,const int*bb){
 bool valid=false;Mask total{};int rankstatus=-1;
 for(int g=1;g<16;g++){Mask M=profile[id];
  for(int f=1;f<16&&nonempty(M);f++){
   vector<int>S;for(int i=0;i<n;i++)if(__builtin_parity(f&nu[i]))S.push_back(i);if(S.size()>4)continue;
   assert(!S.empty());int m=0,z=0;
   for(int i=0;i<(int)S.size();i++)for(int j=i+1;j<(int)S.size();j++,z++)for(int c=0;c<3;c++)if(D[c].root(S[i])==D[c].root(S[j]))m|=1<<(3*z+c);
   M=AND(M,allowed(__builtin_parity(f&g),S.size(),m));
  }
  if(nonempty(M)){if(rankstatus<0)rankstatus=rankTest(D,id,a,b,c,j,t,bb);solveStatic(id,g,M,a,b,c,rankstatus);if(id==9){static ofstream out("sym9reg.txt");out<<g;for(int i=0;i<n;i++)out<<" "<<nu[i];for(U x:M)out<<" "<<x;out<<"\n";}valid=true;choices[id]++;for(int i=0;i<16;i++){total[i]|=M[i];U x=M[i];while(x){int j=__builtin_ctzll(x);x&=x-1;counts[64*i+j]++;}}}
 }
 if(valid)codes[id]++;
 return total;
}
