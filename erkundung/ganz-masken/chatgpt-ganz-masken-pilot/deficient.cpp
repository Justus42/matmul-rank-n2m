#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
using U=uint64_t;
struct Solver {
 int n,r,K,rankmask; vector<int> t,p,A,chosen; vector<U> dom;
 vector<U> compat; uint64_t nodes=0,types=0; bool sat=false;
 Solver(vector<int> T,int R):n(T.size()),r(R),K(1<<r),rankmask(K-1),t(T),p(n),A(r),chosen(n),dom(n),compat(4*4*2*K){
  assert(r>=1 && r<=6);
  for(int i=0;i<n;i++)p[i]=i;
 }
 int id(int a,int b,bool same,int x){return ((a*4+b)*2+same)*K+x;}
 bool ck(int a,int b,bool same,int x,int y,const array<int,4>& z){
  for(int k=0;k<4;k++)if(k!=(a^2)&&k!=(b^1))
    if(__builtin_parity((unsigned)(x&y&z[k]))!=(same&&k==a))return false;
  return true;
 }
 bool dfs(int depth,vector<U> ds){
  ++nodes;
  if(depth==n){return true;}
  int a=t[depth];
  int lo=1; if(depth && t[depth-1]==a)lo=chosen[depth-1]; // permute equal layers simultaneously
  for(int x=lo;x<K;x++){
   vector<U> d=ds;bool ok=true;
   for(int j=0;j<n;j++){
    d[j]&=compat[id(a,t[j],depth==j,x)];
    if(!d[j]){ok=false;break;}
   }
   if(!ok)continue;
   chosen[depth]=x;
   if(dfs(depth+1,d)){
     dom=d; // deeper recursive dom needed; do not overwrite
     if(depth==n-1) {
       cout<<"WITNESS A:";for(int z:A)cout<<" "<<z;
       cout<<" B:";for(int z:chosen)cout<<" "<<z;
       cout<<" C:";for(U b:d)cout<<" "<<__builtin_ctzll(b);cout<<"\n";
       array<int,4> z{};for(int k=0;k<4;k++)for(int s=0;s<r;s++)if(A[s]>>k&1)z[k]|=1<<s;
       for(int i=0;i<n;i++)for(int j=0;j<n;j++)assert(ck(t[i],t[j],i==j,chosen[i],__builtin_ctzll(d[j]),z));
     }
     return true;
   }
  }return false;
 }
 void test(){
  ++types;
  array<int,4> z{};for(int k=0;k<4;k++)for(int s=0;s<r;s++)if(A[s]>>k&1)z[k]|=1<<s;
  // Every central color of multiplicity m needs at least m rank-one terms with that coordinate nonzero:
  // exact identity block under the fixed entries (on equal colors).
  for(int a=0;a<4;a++)if(__builtin_popcount((unsigned)z[a])<count(t.begin(),t.end(),a))return;
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int eq=0;eq<2;eq++)for(int x=1;x<K;x++){
    U m=0;for(int y=1;y<K;y++)if(ck(a,b,eq,x,y,z))m|=U(1)<<y;
    compat[id(a,b,eq,x)]=m;
  }
  U all=K==64?~U(1):(U(1)<<K)-2;
  if(dfs(0,vector<U>(n,all)))sat=true;
 }
 void gen(int i,int last){if(sat)return;if(i==r){test();return;}for(int a=last;a<=15 && !sat;a++){A[i]=a;gen(i+1,a);}}
 void run(){gen(0,1);cout<<"types";for(int a=0;a<4;a++)cout<<" "<<count(t.begin(),t.end(),a);cout<<" r="<<r<<" A-multisets="<<types<<" nodes="<<nodes<<" SAT="<<sat<<"\n";}
};
int main(int argc,char**argv){
 if(argc<6)return 2;
 int r=atoi(argv[1]);vector<int> t;for(int a=0;a<4;a++)for(int j=0;j<atoi(argv[a+2]);j++)t.push_back(a);
 assert(!t.empty());Solver s(t,r);s.run();
}
