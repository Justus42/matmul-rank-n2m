#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <set>
#include <vector>
#include <map>
using namespace std;
struct B { array<int,18> a{}; int r=0; bool add(int x){while(x){int h=31-__builtin_clz((unsigned)x);if(a[h])x^=a[h];else{a[h]=x;++r;return true;}}return false;} int red(int x) const {for(int h=17;h>=0;--h)if((x>>h&1)&&a[h])x^=a[h];return x;} };
int ten(int p,int v){int x=0;for(int a=0;a<3;++a)if(p>>a&1)x|=v<<(3*a);return x;}
struct Edge{int a,b,p;};
long long tested=0,rankpass=0,common=0,cover6=0,cover7=0;
bool dfs(const vector<Edge>& e,int i,B a,B b,int p,int &best){
 if(a.r==6){best=max(best,__builtin_popcount((unsigned)(p&14)));return best==3;}
 if((int)e.size()-i<6-a.r)return false;
 for(int k=i;k<(int)e.size();++k){B A=a,Bb=b;if(A.add(e[k].a)&&Bb.add(e[k].b))if(dfs(e,k+1,A,Bb,p|(1<<e[k].p),best))return true;}return false;
}
int main(){
 vector<array<int,3>> allocations;for(int a=1;a<=7;++a)for(int b=a;b<=7;++b)for(int c=b;c<=7;++c)allocations.push_back({a,b,c});
 // canonical enumeration of all subspaces by extending a sorted set of elements at each dimension.
 set<vector<int>> spaces{{0}};
 vector<vector<int>> W;
 for(int d=1;d<=4;++d){set<vector<int>> next;for(auto &S:spaces)for(int x=1;x<64;++x)if(!binary_search(S.begin(),S.end(),x)){auto T=S;for(int y:S)T.push_back(y^x);sort(T.begin(),T.end());next.insert(T);}spaces.swap(next);if(d>=3)for(auto &S:spaces){B X,Y;for(int x:S){X.add(x&7);Y.add(x>>3);}if(X.r==3&&Y.r==3)W.push_back(S);}}
 printf("allocations %zu, simultaneous-surjective subspaces %zu\n",allocations.size(),W.size());
 for(auto A:allocations)for(auto C:allocations){
  int point[2][8]{}; B E[2];
  for(int z=0;z<2;++z){auto f=z?C:A;for(int i=0;i<3;++i)E[z].add(ten(f[i],1<<i));for(int x=1;x<8;++x){int p=0;for(int i=0;i<3;++i)if(x>>i&1){if(!p)p=f[i];else if(p!=f[i]){p=-1;break;}}point[z][x]=p;}}
  for(auto &S:W){
   ++tested;vector<Edge> e;B a,b;
   for(int x:S){int u=x&7,v=x>>3;if(!u||!v)continue;int Q=point[0][u],R=point[1][v];if(Q<1||R<1||Q==R)continue;
     int alpha=E[0].red(ten(R,u)),beta=E[1].red(ten(Q,v));if(!alpha||!beta)continue;
     e.push_back({alpha,beta,Q^R});a.add(alpha);b.add(beta);
   }
   if(a.r!=6||b.r!=6)continue;++rankpass;
   int best=-1;dfs(e,0,B{},B{},0,best);if(best<0)continue;++common;
   // At most one of the seven extra terms can be outside the chosen six.
   if(best>=1)++cover6;if(best>=2)++cover7;
  }
 }
 printf("tested %lld, both ranks six %lld, common basis %lld, missing-point cover >=2 %lld, >=3 %lld\n",tested,rankpass,common,cover6,cover7);
}
