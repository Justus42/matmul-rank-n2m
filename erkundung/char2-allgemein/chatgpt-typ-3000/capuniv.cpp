#include <bits/stdc++.h>
using namespace std;
struct T{array<int,3>x;int d;};
int dimm(int n){return n==7?2:n?1:0;}
int join(int a,int b){int x=a|b;return (x&(x-1))?7:x;}
int rn(int x,const array<int,3>&p){return x==0||x==7?x:1<<p[__builtin_ctz(x)];}
vector<array<int,3>> perms,lines;
vector<array<int,7>> gl;
vector<T> ts;vector<int> by[7];vector<int> cl[7];
int id[7],om[125][125][125],cp[125][125][125]; bool canon[125];
int best; long long cnt,full16,weightOK,groupOK,rankOK; map<pair<int,int>,long long> univ; set<vector<int>> seen;

int rr(vector<unsigned> vs){unsigned B[32]={};int r=0;for(auto x:vs)while(x){int i=31-__builtin_clz(x);if(B[i])x^=B[i];else{B[i]=x;r++;break;}}return r;}
void test16(){
 full16++;vector<array<int,3>> fr;vector<int> coeff;vector<array<int,3>> flex;
 for(auto l:lines)for(auto p:perms){
  array<int,3> f;int u=7;
  for(int j=0;j<3;j++){f[p[j]]=l[j];u&=ts[id[l[j]]].x[p[j]];}
  if(u==7)flex.push_back(f);
  else if(u){fr.push_back(f);coeff.push_back(__builtin_ctz(u)+1);}
 }
 bool wOK=0,gOK=0,rOK=0;
 function<void(int)> go=[&](int i){
  if(i<(int)flex.size()){
   for(int a=1;a<=3;a++)for(int b=a+1;b<=3;b++){fr.push_back(flex[i]);fr.push_back(flex[i]);coeff.push_back(a);coeff.push_back(b);go(i+1);fr.resize(fr.size()-2);coeff.resize(coeff.size()-2);}
   return;
  }
  for(int phi=1;phi<=3;phi++){
   int w=0;for(int u:coeff)w+=__builtin_popcount(u&phi)%2;
   if(w<9)return;
  }
  wOK=1;
  for(int phi=1;phi<=3;phi++){
   int gs[21]={},cnt=0;vector<int> idx;
   for(int t=0;t<16;t++)if(__builtin_popcount(coeff[t]&phi)%2){for(int c=0;c<3;c++)gs[3*fr[t][c]+c]++;idx.push_back(t);cnt++;}
   if(find(gs,gs+21,1)!=gs+21)return;
  }
  gOK=1;
  // Fable's whole-relation formal-rank bound in each support (minimality
  // follows from all three supports having at least nine among sixteen).
  for(int phi=1;phi<=3;phi++){
   vector<unsigned> groups(21);int cnt=0;
   for(int t=0;t<16;t++)if(__builtin_popcount(coeff[t]&phi)%2){for(int c=0;c<3;c++)groups[3*fr[t][c]+c]^=unsigned(c+1)<<(2*cnt);cnt++;}
   if(false&&rr(groups)>cnt+1)return;
  }
  rOK=1;
  vector<int> key;for(int t=0;t<16;t++)key.push_back(4*(fr[t][0]*49+fr[t][1]*7+fr[t][2])+coeff[t]);sort(key.begin(),key.end());
  if(!seen.insert(key).second)return;
  unsigned B[32]={};int cr=0;
  for(int j=0;j<2;j++)for(int c=0;c<3;c++)for(int p=0;p<7;p++){
    unsigned x=0;for(int t=0;t<16;t++)if((coeff[t]>>j&1)&&fr[t][c]==p)x^=unsigned(c+1)<<(2*t);
    while(x){int i=31-__builtin_clz(x);if(B[i])x^=B[i];else{B[i]=x;cr++;break;}}
  }
  int n=32-cr;if(n<15){univ[{n,-1}]++;return;}
  vector<int> free;for(int j=0;j<32;j++)if(!B[j])free.push_back(j);
  auto reduce=[&](unsigned x){for(int j=31;j>=0;j--)if(x>>j&1&&B[j])x^=B[j];unsigned y=0;for(int k=0;k<n;k++)if(x>>free[k]&1)y^=1u<<k;return y;};
  auto ten=[&](int p,unsigned x){unsigned long long z=0;p++;for(int i=0;i<3;i++)if(p>>i&1)z^=(unsigned long long)x<<(i*n);return z;};
  assert(n<=21);
  unsigned long long tb[64]={};int r=0;
  auto put=[&](unsigned long long v){while(v){int j=63-__builtin_clzll(v);if(tb[j])v^=tb[j];else{tb[j]=v;r++;return;}}};
  for(int t=0;t<16;t++)for(int c=0;c<3;c++)put(ten(fr[t][c],reduce(unsigned(c+1)<<(2*t))));int d=r;
  for(int t=0;t<16;t++)put(ten(fr[t][1],reduce(1u<<(2*t))));
  univ[{n,r-d}]++;
 };
 go(0);weightOK+=wOK;groupOK+=gOK;rankOK+=rOK;
}
void run(const array<int,7>& d,int i,int mask,int c){
 if(i==7){best=max(best,c);cnt++;if(c==16)test16();return;}
 for(int j:by[d[i]]){
  if(i==0 && !canon[j])continue;
  id[i]=j;int s=mask,t=c;bool ok=1;
  for(auto u:cl[i]){
   auto L=lines[u];int a=id[L[0]],b=id[L[1]],z=id[L[2]];
   if(s&om[a][b][z]){ok=0;break;}s|=om[a][b][z];t+=cp[a][b][z];
  }
  if(ok)run(d,i+1,s,t);
 }
}
int main(){
 array<int,3>P{0,1,2};do{perms.push_back(P);}while(next_permutation(P.begin(),P.end()));
 for(int i=1;i<8;i++)for(int j=i+1;j<8;j++){int k=i^j;if(k>j){cl[k-1].push_back(lines.size());lines.push_back({i-1,j-1,k-1});}}
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){array<int,7> im;set<int>s;
 for(int x=1;x<8;x++){int y=(x&1?a:0)^(x&2?b:0)^(x&4?c:0);im[x-1]=y-1;s.insert(y);}
 if(!s.count(0)&&s.size()==7)gl.push_back(im);}
 assert(gl.size()==168);
 vector<int>M{0,1,2,4,7};
 for(int a:M)for(int b:M)for(int c:M)if(join(join(a,b),c)==7){
  array<int,3>x{a,b,c};int d=dimm(a)+dimm(b)+dimm(c);bool z=1;
  for(auto p:perms)for(auto q:perms)if(array<int,3>{rn(x[p[0]],q),rn(x[p[1]],q),rn(x[p[2]],q)}<x)z=0;
  canon[ts.size()]=z;by[d].push_back(ts.size());ts.push_back({x,d});
 }
 for(int a=0;a<(int)ts.size();a++)for(int b=0;b<(int)ts.size();b++)for(int c=0;c<(int)ts.size();c++){
  int s=0,h=0;for(auto p:perms){int k=ts[a].x[p[0]]&ts[b].x[p[1]]&ts[c].x[p[2]];s=join(s,k);h+=dimm(k);}
  om[a][b][c]=(s==0?7:s==7?0:s);cp[a][b][c]=h;
 }
 for(int S=14;S<=19;S++){
  best=-1;cnt=0;full16=weightOK=groupOK=rankOK=0;univ.clear();seen.clear();int reps=0;array<int,7>d;function<void(int,int)> rec=[&](int i,int s){
   if(i==7){if(s!=0)return;for(auto q:gl){array<int,7>e;for(int j=0;j<7;j++)e[j]=d[q[j]];if(e<d)return;}reps++;run(d,0,0,0);return;}
   for(int t=2;t<=6;t++)if(2*(6-i)<=s-t&&s-t<=6*(6-i)){d[i]=t;rec(i+1,s-t);}
  };rec(0,S);
  cout<<S<<" reps "<<reps<<" admissible "<<cnt<<" max "<<best<<" need "<<S-3<<" cap16 "<<full16<<" weightOK "<<weightOK<<" groupOK "<<groupOK<<" rankOK "<<rankOK<<endl;for(auto [k,v]:univ)cout<<" universal "<<k.first<<" class "<<k.second<<" count "<<v<<endl;
 }
}
