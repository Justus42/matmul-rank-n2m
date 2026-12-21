#include<bits/stdc++.h>
using namespace std;
struct Data{int c[3];int l;};
vector<Data>A;
int ix[11],n;long long all,normed,pointpass,supportpass;
map<array<int,3>,long long> h;
vector<array<int,42>> G;
void check(){
 ++all;
 int nn[3][8]={},mm[3][8]={},groups[3]={};
 for(int i=0;i<n;++i)for(int j=0;j<3;++j){
  int p=A[ix[i]].c[j];
  if(!nn[j][p]++)++groups[j];mm[j][p]|=1<<A[ix[i]].l;
 }
 for(int j=0;j<2;++j)for(int p=1;p<8;++p)if(nn[j][p]&&__builtin_popcount(mm[j][p])<2)return;
 if(groups[0]>4||groups[1]>3)return;
 ++pointpass;
 int forced=0,joint=0;
 for(int p=1;p<8;++p)if(nn[2][p]){if(__builtin_popcount(mm[2][p])==1)++forced;else ++joint;}
 if(groups[2]<3||forced>3||groups[2]>5)return;
 ++supportpass;
 for(auto&M:G){
  int Z[11];for(int i=0;i<n;++i)Z[i]=M[ix[i]];
  sort(Z,Z+n);if(lexicographical_compare(Z,Z+n,ix,ix+n))return;
 }
 ++normed;++h[{groups[0],groups[1],groups[2]}];
}
void dfs(int i,int beg){if(i==n){check();return;}for(int j=beg;j<42;++j){ix[i]=j;dfs(i+1,j);}}
int main(int argc,char**argv){ int d0=atoi(argv[1]),d1=atoi(argv[2]);
 int L[7][3]={{1,2,3},{1,4,5},{1,6,7},{2,4,6},{2,5,7},{3,4,7},{3,5,6}};
 int M[8][8]{};
 for(int i=0;i<7;++i){array<int,3>p{L[i][0],L[i][1],L[i][2]};do{M[p[0]][p[1]]=A.size();A.push_back({{p[0],p[1],p[2]},i});}while(next_permutation(p.begin(),p.end()));}
 for(int a=1;a<8;++a)for(int b=1;b<8;++b)if(b!=a)for(int c=1;c<8;++c)if(c!=a&&c!=b&&c!=(a^b)){
  int U[8]={0,a,b,a^b,c,a^c,b^c,a^b^c};array<int,42> R;
  for(int j=0;j<42;++j)R[j]=M[U[A[j].c[0]]][U[A[j].c[1]]];G.push_back(R);
 }
 set<vector<int>> seen;
 for(int R=1;R<128;++R)if(__builtin_popcount(R)<=d0)
 for(int S=1;S<128;++S)if(__builtin_popcount(S)<=d1){
  vector<int> E;
  for(int t=0;t<42;++t)if((R>>(A[t].c[0]-1)&1)&&(S>>(A[t].c[1]-1)&1))E.push_back(t);
  for(int z=0;z<(1<<E.size());++z){
   int n=__builtin_popcount(z);if(n<1||n>10)continue;
   vector<int> J;int l[3][8]={};
   for(int i=0;i<int(E.size());++i)if(z>>i&1){
    J.push_back(E[i]);auto f=A[E[i]];
    for(int c=0;c<3;++c)l[c][f.c[c]]|=1<<f.l;
   }
   bool ok=true;
   for(int c=0;c<2;++c)for(int p=1;p<8;++p)
    if((l[c][p]&&__builtin_popcount(l[c][p])<2)||bool(l[c][p])!=bool(((c==0?R:S)>>(p-1))&1))ok=false;
   if(!ok)continue;
   int forced=0,all=0;
   for(int p=1;p<8;++p)if(l[2][p]){++all;forced+=__builtin_popcount(l[2][p])==1;}
   if(all<3||all>5||forced>3)continue;
   auto canonical=J;
   for(auto&M:G){vector<int>K;for(int x:J)K.push_back(M[x]);sort(K.begin(),K.end());canonical=min(canonical,K);}
   seen.insert(canonical);
  }
 }
 for(const auto&A:seen){cout<<A.size();for(int x:A)cout<<" "<<x;cout<<"\n";}
}
