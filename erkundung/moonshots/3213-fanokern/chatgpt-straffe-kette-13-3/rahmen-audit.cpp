#include <array>
#include <vector>
#include <map>
#include <cstdio>
#include <cassert>
#include <algorithm>
using namespace std;
using P=array<int,3>;
struct Row{P s;int cost;};
int dim(int v){return (v==7)?2:bool(v);}
int joined(int v){return __builtin_popcount(v)>1?7:v;}
int main(){
 vector<P> L, Perm;P p={0,1,2};
 do{Perm.push_back(p);}while(next_permutation(p.begin(),p.end()));
 for(int i=1;i<=7;i++)for(int j=i+1;j<=7;j++)if((i^j)>j)L.push_back({i-1,j-1,(i^j)-1});
 vector<Row> types;
 for(int a:{0,1,2,4,7})for(int b:{0,1,2,4,7})for(int c:{0,1,2,4,7})if(joined(a|b|c)==7)types.push_back({{a,b,c},dim(a)+dim(b)+dim(c)});
 int K=types.size();assert(K==103);
 vector<int> ot(K*K*K),ct(K*K*K);
 for(int i=0;i<K;i++)for(int j=0;j<K;j++)for(int k=0;k<K;k++){
  int s=0,c=0;for(auto a:Perm){int x=types[i].s[a[0]]&types[j].s[a[1]]&types[k].s[a[2]];s|=x;c+=dim(x);}
  int id=(i*K+j)*K+k;
  ot[id]=s==0?7:joined(s)==7?0:s;ct[id]=c;
 }
 // No GL3, colour or relation symmetry reductions. All labelled budgets and types.
 array<int,7> X{};array<map<int,long long>,18> result;
 auto dfs=[&](auto&&self,int i,int S,int om,int cap)->void{
  if(S+2*(7-i)>17)return;
  if(i==7){result[S][cap]++;return;}
  for(int j=0;j<K;j++){
   int s=S+types[j].cost;
   if(s+2*(6-i)>17)continue;
   X[i]=j;
   int o=om,c=cap;bool ok=true;
   for(auto l:L)if(l[2]==i){
    int id=(X[l[0]]*K+X[l[1]])*K+X[l[2]];
    if(o&ot[id]){ok=false;break;}o|=ot[id];c+=ct[id];
   }
   if(ok)self(self,i+1,s,o,c);
  }
 };
 dfs(dfs,0,0,0,0);
 for(int s=14;s<=17;s++){
  printf("S=%d:",s);for(auto [k,v]:result[s]){assert(k<s-3);printf(" M=%d n=%lld",k,v);}puts("");
 }
}
