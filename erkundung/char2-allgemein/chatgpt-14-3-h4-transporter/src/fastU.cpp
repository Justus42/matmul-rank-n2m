#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int bit(U x){return 63-__builtin_clzll(x);}
int wed(int p,int q){int a=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;a|=(((p>>j&1)*(q>>k&1))^((p>>k&1)*(q>>j&1)))<<i;}return a;}
U tn(int p,U x,int w){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z|=x<<(i*w);return z;}
int wd(int p,int x){int z=0;for(int j=0;j<3;j++)z^=tn(wed(p,1<<j),(x>>(5*j))&31,5);return z;}
struct B{array<U,48>a{};int n=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=a[j];return x;}bool add(U x){while(x){int i=bit(x);if(a[i])x^=a[i];else{a[i]=x;n++;return true;}}return false;}vector<U> rows()const{vector<U>v;for(int i=47;i>=0;i--)if(a[i])v.push_back(a[i]);return v;}};
struct V{U a[3]{};void ins(U x,int s){int j=s/64,b=s%64;a[j]^=x<<b;if(b&&j<2)a[j+1]^=x>>(64-b);}void xr(const V&b){for(int i=0;i<3;i++)a[i]^=b.a[i];}int pivot()const{for(int j=2;j>=0;j--)if(a[j])return 64*j+bit(a[j]);return -1;}};
struct BB{array<V,180>a{};int n=0;bool add(V x){for(int i;(i=x.pivot())>=0;){if(a[i].pivot()>=0)x.xr(a[i]);else{a[i]=x;n++;return true;}}return false;}bool has(V x)const{for(int i;(i=x.pivot())>=0;){if(a[i].pivot()<0)return false;x.xr(a[i]);}return true;}};
V prod(int p,int q,int x,int y){V v;v.ins(tn(p,x,15),0);v.ins(tn(p,y,15),45);v.ins(tn(q,x,15),90);v.ins(tn(q,y,15),135);return v;}
V tau(int p,int x){V v;v.ins(tn(p,x,15),45);v.ins(tn(p,x,15),90);return v;}
struct Key{int p,q,x,y;};struct Sol{int x;bool ok;vector<int>K;};
Sol solve(const vector<int>&u,int p,int t){B B0;array<int,48>pay{};vector<int>K;for(int x:u){int a=wd(p,x),b=x;while(a){int j=bit(a);if(B0.a[j]){a^=B0.a[j];b^=pay[j];}else{B0.a[j]=a;pay[j]=b;break;}}if(!a)K.push_back(b);}int v=0;while(t){int j=bit(t);if(!B0.a[j])return {0,false,{}};t^=B0.a[j];v^=pay[j];}return {v,true,K};}
string upper(const vector<int>&u,const vector<Key>&S,int C[2][3]){
 B bu;for(int x:u)bu.add(x);
 array<uint32_t,8>P{};B PR,PP,N,IN,NN;
 for(int p=1;p<8;p++)for(int nu=0;nu<32;nu++)if(!bu.red(tn(p,nu,5))){P[p]|=1u<<nu;PR.add(tn(p,nu,5));PP.add(tn(p,tn(p,nu,5),15));}
 if(PR.n<13)return "purewidth";
 if(PP.n<20)return "pureprice";
 for(int x:u)for(int p:{1,2,4})N.add(wd(p,x));
 for(int p=1;p<8;p++)for(int q=p+1;q<8;q++)for(int nu=1;nu<32;nu++)if((P[p]&P[q])>>nu&1)IN.add(tn(wed(p,q),nu,5));
 if(IN.n+(int)S.size()<N.n)return "normalprice";
 NN=IN;vector<vector<int>> VV;
 for(auto k:S){vector<int>v;for(int nu=0;nu<32;nu++)if(!bu.red(tn(k.p,nu,5)^k.x)&&!bu.red(tn(k.q,nu,5)^k.y)){v.push_back(nu);NN.add(tn(wed(k.p,k.q),nu,5));}if(v.empty())return "active";VV.push_back(v);}
 if(NN.n<N.n)return "normalspan";
 BB R;
 for(int p=1;p<8;p++){B v;for(int nu=0;nu<32;nu++)if(P[p]>>nu&1)v.add(nu);for(U n:v.rows()){int x=tn(p,n,5);R.add(prod(p,0,x,x));R.add(prod(p,p,x,0));R.add(prod(0,p,x,x));R.add(prod(p,p,0,x));R.add(prod(p,0,0,x));R.add(prod(0,p,x,0));}}
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){B b;for(int nu=1;nu<32;nu++)if((P[p]&P[q])>>nu&1)b.add(nu);for(U n:b.rows())R.add(prod(p,q,tn(p,n,5),tn(q,n,5)));}
 for(int e=0;e<2;e++){int p=1<<e;Sol f[3];for(int c=0;c<3;c++){f[c]=solve(u,p,C[e][c]);if(!f[c].ok)return "nativeY";}
  for(int c=0;c<3;c++){int i=c==0?1:0,j=c==2?1:2;auto g=[&](int x,int y){if(c==2)return prod(p,p,x,y);if(c==1)return prod(p,0,x,x^y);return prod(0,p,x^y,x);};R.add(g(f[i].x,f[j].x));for(int x:f[i].K)R.add(g(x,0));for(int y:f[j].K)R.add(g(0,y));}}
 for(int i=0;i<(int)S.size();i++){auto k=S[i];for(int nu:VV[i])R.add(prod(k.p,k.q,tn(k.p,nu,5)^k.x,tn(k.q,nu,5)^k.y));}
 for(int p:{1,2,4})for(int x:u)if(!R.has(tau(p,x)))return "Brent";
 return "pass";
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int id,n,m;while(cin>>id>>n>>m){int C[2][3];for(auto&c:C)for(int&x:c)cin>>x;vector<Key>S(n);for(auto&k:S)cin>>k.p>>k.q>>k.x>>k.y;map<string,int>stats;vector<vector<int>>pass;for(int i=0;i<m;i++){vector<int>u(13);for(int&x:u)cin>>x;assert(cin.good());string s=upper(u,S,C);stats[s]++;if(s=="pass")pass.push_back(u);}cout<<id<<" "<<m<<" "<<pass.size();for(auto[k,v]:stats)cout<<" "<<k<<"="<<v;cout<<"\n";for(auto&u:pass){cout<<"U "<<id;for(int x:u)cout<<" "<<x;cout<<"\n";}cout.flush();}}
