#include<bits/stdc++.h>
using namespace std;
using P=unsigned __int128;
using ull=unsigned long long;
bool in(P x,P* B){
 while(x){ull w=x>>64;int k=w?127-__builtin_clzll(w):63-__builtin_clzll((ull)x);if(!B[k])return false;x^=B[k];}return true;
}
bool add(P x,P* B){
 while(x){ull w=x>>64;int k=w?127-__builtin_clzll(w):63-__builtin_clzll((ull)x);if(!B[k]){B[k]=x;return true;}x^=B[k];}return false;
}
int dot(P x,P y){P z=x&y;return __builtin_parityll((ull)z^ (ull)(z>>64));}
P num(){ull a,b;cin>>a>>b;return (P(a)<<64)|P(b);}
int main(int argc,char**argv){
 int id,g,t,n,Max=argc>1?stoi(argv[1]):1000000;uint64_t tests=0,pass=0;
 while(cin>>id>>g>>t>>n&&id<Max){
  vector<P>T(t),H(n);for(auto& x:T)x=num();for(auto& x:H)x=num();
  vector<vector<P>> G(g);for(auto& L:G){int z;cin>>z;L.resize(z);for(auto& x:L)x=num();}
  // all pairs of distinct fixed annihilator basis vectors, then an extra deterministic random sample of all annihilators.
  vector<array<P,3>> ZZ;
  for(int z=0;z<n;z++)for(int w=0;w<z;w++)for(int a=0;a<w;a++)ZZ.push_back({H[z],H[w],H[a]});
  mt19937 gen(20261220+id);
  for(int k=0;k<200;k++){P x=0,y=0,a=0;for(int j=0;j<n;j++){auto z=gen()%8;if(z&1)x^=H[j];if(z&2)y^=H[j];if(z&4)a^=H[j];}if(x&&y&&a&&x!=y&&x!=a&&y!=a&&(x^y^a))ZZ.push_back({x,y,a});}
  int best=99,passH=0;
  for(auto [z,w,a]:ZZ){
   P J[67]={};int dim=0;
   for(auto &L:G){
    P W[8]={};
    for(P v:L){
     int k=dot(z,v)+2*dot(w,v)+4*dot(a,v);
     while(k&&W[31-__builtin_clz(k)]){v^=W[31-__builtin_clz(k)];k=dot(z,v)+2*dot(w,v)+4*dot(a,v);}
     if(k)W[31-__builtin_clz(k)]=v;
     else dim+=add(v,J);
    }
   }
   P Temp[67];copy(J,J+67,Temp);int miss=0;for(P t:T)miss+=add(t,Temp);best=min(best,miss);
   ++tests;
   if(!miss){cout<<"HIT "<<id<<" "<<dim<<" "<<(ull)(z>>64)<<" "<<(ull)z<<" "<<(ull)(w>>64)<<" "<<(ull)w<<" "<<(ull)(a>>64)<<" "<<(ull)a<<endl;return 0;}
  }
  cout<<id<<" "<<ZZ.size()<<" "<<best<<endl;
 }
 cerr<<"tests "<<tests<<" no hit"<<endl;
}
