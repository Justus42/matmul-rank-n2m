#include <bits/stdc++.h>
using namespace std;
using P=unsigned;
P mul(P a,P b){assert(a<65536&&b<65536);P z=0;for(;b;a<<=1,b>>=1)if(b&1)z^=a;return z;}
P rem(P a,P b){assert(b);while(a&&__builtin_clz(a)<=__builtin_clz(b))a^=b<<(__builtin_clz(b)-__builtin_clz(a));return a;}
P gcd(P a,P b){while(b){auto c=rem(a,b);a=b;b=c;}return a;}
P divv(P a,P b){P q=0;while(a&&__builtin_clz(a)<=__builtin_clz(b)){auto k=__builtin_clz(b)-__builtin_clz(a);q^=1u<<k;a^=b<<k;}assert(!a);return q;}
using Row=array<P,7>;
struct Basis{
 array<Row,7>D{};vector<int> order;int n;
 explicit Basis(int n):n(n){}
 void reduce(Row&r)const{for(int j:order)if(r[j]){
    auto a=r[j],b=D[j][j];P d=0;
    for(int k=0;k<n;k++){r[k]=mul(b,r[k])^mul(a,D[j][k]);d=gcd(d,r[k]);}
    if(d>1)for(int k=0;k<n;k++)r[k]=divv(r[k],d);
 }}
 bool add(Row r){reduce(r);for(int i=0;i<n;i++)if(r[i]){assert(!D[i][i]);D[i]=r;order.push_back(i);return true;}return false;}
 bool sees(Row r)const{reduce(r);for(auto a:r)if(a)return true;return false;}
};
struct State{int a,b,d,eta,f;};
vector<State> types;
vector<int> seq;
long long trials[8]{},initial[8]{},addone[8]{},addupto[8]{},ndeg[8]{};
int odd(int x){return __builtin_parity(unsigned(x));}
int alpha(State s,int i){return (s.a>>i&1)|((s.b>>i&1)<<1);}
int fv(int j){return (4>>j&1)|((3>>j&1)<<1);}
void run(int n){
 vector<State> S;for(auto ix:seq)S.push_back(types[ix]);
 vector<Row> targets;
 for(int i=0;i<n;i++){Row row{};row[i]=1;targets.push_back(row);}
 int base=0;
 for(int f=0;f<4;f++){
   Row row{};for(int i=0;i<n;i++)if(S[i].f==f){row[i]=1;base|=1<<i;}
   targets.push_back(row);
 }
 ++trials[n];
 Basis B(n);
 for(int j=0;j<3;j++)for(int k=0;k<3;k++){
   Row row{};for(int i=0;i<n;i++){
     auto p=S[i];
     row[i]=((p.eta>>k&1)?alpha(p,j):0)^((p.d>>j&1)?fv(k):0);
   }
   B.add(row);
 }
 for(int j=0;j<3;j++)for(int k=j+1;k<3;k++){
   Row row{};for(int i=0;i<n;i++){
     auto p=S[i];
     row[i]=((p.eta>>k&1)?fv(j):0)^((p.eta>>j&1)?fv(k):0);
   }
   B.add(row);
 }
 auto ok=[&](const Basis&X){for(auto t:targets)if(!X.sees(t))return false;return true;};
 if(!ok(B))return;
 ++initial[n];
 if(n<6)return;
 auto add=[&](Basis&C,int mask){
   for(int j=-1;j<3;j++){Row r{};for(int i=0;i<n;i++)if(mask>>i&1)r[i]=j==-1?1:alpha(S[i],j);C.add(r);}
 };
 bool one=false, last=false;
 for(int a=1;a<1<<n;a++){
   if(a>= (a^base))continue;
   Basis C=B;add(C,a);if(!ok(C))continue;
   one=true;
   if(n==6){last=true;break;}
   for(int b=1;b<1<<n;b++){
     if(b>=min({b^a,b^base,b^a^base}))continue;
     Basis D=C;add(D,b);if(ok(D)){last=true;break;}
   }
   if(last)break;
 }
 if(one)++addone[n];
 if(last){
   ++addupto[n];
   if(addupto[n]<=3){
    cout<<"witness "<<n<<": ";for(int i:seq)cout<<i<<" ";cout<<'\n';
   }
 }
}
void dfs(int n,int lo,int k,int have){
 if(k==n){if(have==15)run(n);return;}
 if(__builtin_popcount(15^have)>n-k)return;
 for(int i=lo;i<int(types.size());i++) {
  seq.push_back(i);auto s=types[i];dfs(n,i,k+1,have|(s.f<4?1<<s.f:0));seq.pop_back();
 }
}
int main(){
 vector<State> A{{1,2,2,1,0},{2,1,1,2,1},{1,3,2,1,2},{2,3,1,2,3}};
 for(auto u:A){types.push_back(u);u.eta^=4;types.push_back(u);}
 for(int a=1;a<=3;a++)for(int b=1;b<=3;b++)if(a!=b)for(int e:{0,4})types.push_back({a,b,0,e,4});
 for(int n:{4,5,6,7}){dfs(n,0,0,0);cout<<"size "<<n<<" trials "<<trials[n]<<" initial "<<initial[n]<<" addone "<<addone[n]<<" addrequired "<<addupto[n]<<endl; assert(addupto[n]==0);if(n<6)assert(initial[n]==0);}
}

