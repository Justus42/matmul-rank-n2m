#include <bits/stdc++.h>
using namespace std;
struct C { vector<int> idx; int lo,hi; };
long long nodes,leaves,cap=1000000,maxleaves=10000;
bool done=true;
vector<C> K;
ofstream sol;
void go(array<int,31>L,array<int,31>U){
 if(nodes>=cap||leaves>=maxleaves){done=false;return;}
 ++nodes;
 bool ch;
 do {
 ch=false;
 for(auto& c:K){
    int a=0,b=0;
    for(int i:c.idx){a+=L[i];b+=U[i];}
    if(a>c.hi||b<c.lo)return;
    for(int i:c.idx){
        int l=max(L[i],c.lo-b+U[i]),u=min(U[i],c.hi-a+L[i]);
        if(l>u)return;
        if(l!=L[i]||u!=U[i]){a+=l-L[i];b+=u-U[i];L[i]=l;U[i]=u;ch=true;}
    }
 }
 }while(ch);
 int j=-1;
 for(int i=0;i<31;i++)if(L[i]!=U[i]&&(j<0||U[i]-L[i]<U[j]-L[j]))j=i;
 if(j<0){
  ++leaves;for(int z:L)sol<<z<<" ";sol<<"\n";return;
 }
 for(int z=L[j];z<=U[j];z++){auto l=L,u=U;l[j]=u[j]=z;go(l,u);if(!done)return;}
}
int main(int argc,char**argv){
 if(argc>2)cap=stoll(argv[2]);
 if(argc>3)maxleaves=stoll(argv[3]);
 ifstream f(argv[1]);sol.open(string(argv[1])+".sol");int target,n;f>>target>>n;
 uint32_t full=(1u<<31)-1,a;
 map<uint32_t,int> lo;
 lo[full]=target;
 for(int i=0,b;i<n;i++){f>>a>>b;lo[a]=max(lo[a],b);}
 vector<uint32_t> ms;
 for(auto [m,b]:lo)ms.push_back(m),ms.push_back(full^m);
 sort(ms.begin(),ms.end());ms.erase(unique(ms.begin(),ms.end()),ms.end());
 for(auto m:ms){C c;for(int j=0;j<31;j++)if(m>>j&1)c.idx.push_back(j);c.lo=lo[m];c.hi=target-lo[full^m];K.push_back(c);}
 array<int,31>L={},U;U.fill(target);
 go(L,U);
 cout<<argv[1]<<" nodes "<<nodes<<" leaves "<<leaves<<" complete "<<done<<endl;
}
