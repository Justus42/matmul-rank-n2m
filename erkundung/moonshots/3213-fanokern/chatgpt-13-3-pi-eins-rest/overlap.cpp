#include <bits/stdc++.h>
using namespace std;
using P=pair<int,int>;
int rankv(vector<int> a){int p[64]={},r=0;for(int x:a){while(x){int h=31-__builtin_clz(x);if(p[h])x^=p[h];else{p[h]=x;++r;break;}}}return r;}
bool consistent(const vector<int>&R,int n){
 int p[32]={};int mask=(1<<n)-1;
 for(int x:R){while(x&mask){int h=31-__builtin_clz(x&mask);if(!p[h]){p[h]=x;break;}x^=p[h];}
 if(x==(1<<n))return false;}
 return true;
}
using T=vector<pair<int,vector<int>>>;
int m,n;vector<int> Q; bool emit=false;
vector<vector<int>> O[8][4];
int special;
long long nr=0,ns=0,nstrong=0;T r;
void test(){
 vector<int> all;for(auto&[t,V]:r)for(int x:V)all.push_back(x);
 if(rankv(all)<3+m)return;
 ++nr;
 vector<int> row;
 const int nc=m*n;
 for(auto&[t,V]:r){
  int fst=-1;
  for(int j=0;j<n;++j)if(t!=Q[j]){
   if(fst<0){fst=j;continue;}
   for(int v:V){int h=v>>3,a=v&7; row.push_back((h<<(m*fst))^(h<<(m*j))^(__builtin_parity(a&(Q[fst]^Q[j]))<<nc));}
  }
 }
 if(!consistent(row,nc))return;
 ++ns;
 if(emit){cout<<"DATA";for(auto&[t,V]:r){cout<<" "<<t<<":";for(int v:V)cout<<v<<",";}cout<<"\n";}
 if(ns<=1){cout<<"Beispiel m="<<m<<" n="<<n<<":";for(auto&[t,V]:r){cout<<" P"<<t<<":";for(int v:V)cout<<" "<<v;}cout<<"\n";}
}
void gen(int T0,int d,uint64_t used){
 if(T0==8){if(!d)test();return;}
 if(d>(8-T0)*m+(special>=T0))return;
 gen(T0+1,d,used);
 for(int dim=1;dim<=min(m+(T0==special),d);++dim)for(auto&V:O[T0][dim]){
  uint64_t h=used;bool ok=true;
  for(int v:V){
   if(h>>v&1){ok=false;break;}
   if(!ok)break;
  }
  if(!ok)continue;
  for(int v:V){
   uint64_t b=h;
   while(b){int i=__builtin_ctzll(b);b&=b-1;h|=1ULL<<(i^v);}
  }
  r.emplace_back(T0,V);gen(T0+1,d-dim,h);r.pop_back();
 }
}
int main(int argc,char**argv){
 m=atoi(argv[1]);n=atoi(argv[2]);emit=argc>3;assert(m==3);assert(n==5||n==6);
 for(int q=2;q<8;++q)if(n==6||q!=2)Q.push_back(q);
 special=n==5?3:0;
 for(int T0=1;T0<8;++T0){
  vector<int> A;
  for(int v=8;v<(1<<(m+3));++v)if(!__builtin_parity((v&7)&T0)&&!__builtin_parity((v>>3)&T0)){A.push_back(v);O[T0][1].push_back({v});}
  vector<int>b;
  for(int j=1;j<8;++j)if(!__builtin_parity(j&T0))b.push_back(j);
  assert(b.size()==3);
  for(int x:A)if(x>>3==b[0])for(int y:A)if(y>>3==b[1])O[T0][2].push_back({x,y,x^y});
  if(T0==special){
   for(int z=1;z<8;++z){
    if(__builtin_parity(z&T0))continue;
    O[T0][1].push_back({z});
    for(int x:A)if((x^z)>x)O[T0][2].push_back({z,x,x^z});
    if(m==2)for(int x:A)if(x>>3==1&&(x^z)>x)for(int y:A)if(y>>3==2&&(y^z)>y)
      O[T0][3].push_back({z,x,y,z^x,z^y,x^y,z^x^y});
   }
  }
 }
 gen(1,3+m,1);
 cout<<"m "<<m<<" n "<<n<<" direct "<<nr<<" consistent "<<ns<<"\n";
}
