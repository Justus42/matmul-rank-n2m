#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cstdint>
#include <string>
#include <map>
using namespace std; using Q=uint64_t;
int bit(Q x){return 63-__builtin_clzll(x);} int par(Q x){return __builtin_parityll(x);}
struct B{array<Q,48> a{};int n=0; Q red(Q x)const{while(x){int i=bit(x);if(!a[i])break;x^=a[i];}return x;} Q rem(Q x)const{for(int i=47;i>=0;i--)if((x>>i&1)&&a[i])x^=a[i];return x;} bool add(Q x){x=red(x);if(!x)return false;a[bit(x)]=x;n++;return true;} vector<Q> rows()const{vector<Q>z;for(int i=47;i>=0;i--)if(a[i])z.push_back(a[i]);return z;} };
// tensor p (three bits) with v of width w
Q tn(int p,Q v,int w){Q x=0;for(int i=0;i<3;i++)if(p>>i&1)x|=v<<(i*w);return x;}
int norm(int p,int q){for(int f=1;f<8;f++)if(!par(f&p)&&!par(f&q))return f;return 0;}
int part(int x,bool twist){int z=0;for(int i=0;i<3;i++)z|=((x>>(5*i+(twist?0:2)))&(twist?3:7))<<((twist?2:3)*i);return z;}
struct State{array<array<B,7>,3>P;array<array<array<int,4>,7>,3>L;B R,N;State(){for(auto &c:L)for(auto&p:c){p.fill(-1);p[0]=0;}}};
struct Key{int id,p,q,t0,t1,x,y,z,n;};
struct Cand{int p,q,nu,x,y,z,n;Q cr;};
struct Search{
 int beta[3],w[3],rb[3][7][4],nact,cap,id;vector<Key> keys;vector<B> W;vector<Cand>C;long long nodes=0;int depth=0;map<string,long long>fail;vector<pair<int,int>>active;vector<array<int,3>>inact;State witness; bool has=false;
 void insert(State&S,int c,int p,int t,int v){auto &D=S.L[c][p-1];auto &B0=S.P[c][p-1];if(!t){B0.add(v);return;}if(D[t]>=0){B0.add(v^D[t]);return;}for(int u=1;u<4;u++)if(D[u]>=0){D[u^t]=D[u]^v;break;}D[t]=v;}
 B pureT(const State&S){B x;for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(Q v:S.P[c][p-1].rows())x.add(tn(p,v,15));return x;}
 int valid(const State&S){B T;for(int c=0;c<3;c++){int pd=0;B R,A;for(int p=1;p<8;p++)for(Q x:S.P[c][p-1].rows()){pd++;R.add(x);A.add(x);if(!T.add(tn(p,x,15)))return 1;}if(pd>beta[c]||R.n>w[c]||pd-R.n>beta[c]-w[c])return 2;for(int p=0;p<7;p++)for(int t=1;t<4;t++)if(S.L[c][p][t]>=0){int x=S.L[c][p][t],y=rb[c][p][t];if(y<0)return 3;R.add(x);A.add(x|Q(y)<<15);}if(A.n>R.n)return 3;}
 if(S.R.n>14)return 4;B con,low;array<int,10>pay{};for(Q x:S.R.rows()){int u=part(x,false),v=part(x,true);while(u){int i=bit(u);if(con.a[i]){u^=con.a[i];v^=pay[i];}else{con.a[i]=u;pay[i]=v;break;}}if(!u)low.add(v);}if(low.n>5)return 5;for(const B &b:W){bool yes=false;for(Q x:b.rows())if(low.red(x)){yes=true;break;}if(!yes)return 5;}return 0;}
 void reason(int r){static const char*names[]={"ok","pure","local","quotient","right","defect"};fail[names[r]]++;}
 bool up(const State&S,const Cand&v,State&T){T=S;int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.z};for(int c=0;c<3;c++){T.P[c][p[c]-1].add(x[c]);T.R.add(x[c]);}int r=valid(T);return !r;}
 int go(State&S,const vector<int>&avail,vector<Q>cr,int rem){if(++nodes>cap)return 2;B PT=pureT(S),C0=PT;for(Q x:cr)if(!C0.add(x)){fail["K4"]++;return 0;}if(!normalbudget(S,0))return 0;if(!rem){if(S.N.n<15){fail["normalfinal"]++;return 0;}witness=S;has=true;return 1;}if((int)avail.size()<rem){fail["inactiveupper"]++;return 0;}B N=S.N,Cc=C0;for(int i:avail){N.add(C[i].n);Cc.add(C[i].cr);}if(N.n<15||Cc.n<C0.n+rem){fail["inactiveupper"]++;return 0;}
 for(size_t j=0;j<avail.size();j++){auto v=C[avail[j]];if(!C0.red(v.cr))continue;State T;if(!up(S,v,T))continue;auto nc=cr;nc.push_back(v.cr);B CC=pureT(T);bool ok=true;for(Q x:nc)if(!CC.add(x)){ok=false;break;}if(!ok){fail["K4"]++;continue;}T.N.add(v.n);if(T.N.n+rem-1<15)continue;vector<int>aa;for(size_t z=j+1;z<avail.size();z++){int i=avail[z];State U;if(CC.red(C[i].cr)&&up(T,C[i],U))aa.push_back(i);}inact.push_back({v.p,v.q,v.nu});int r=go(T,aa,nc,rem-1);if(r)return r;inact.pop_back();}return 0;}
 bool normalbudget(const State&S,int rem){for(int c=0;c<3;c++){B T=S.N;int pd=0;for(int p=1;p<8;p++)for(Q x:S.P[c][p-1].rows()){pd++;int i=__builtin_ctz((unsigned)p);Q nu=(x>>(5*i))&31;for(int n=1;n<8;n++)if(!par(n&p))T.add(tn(n,nu,5));}if(T.n+2*(beta[c]-pd)+rem<15){fail["normalbudget"]++;return false;}}return true;}
 int inactive(State&S){vector<int>av;int pd[3]={};for(int c=0;c<3;c++)for(auto&B0:S.P[c])pd[c]+=B0.n;for(size_t j=0;j<C.size();j++){auto v=C[j];int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.z};bool ok=true;for(int c=0;c<3;c++)if(pd[c]==beta[c]&&S.P[c][p[c]-1].red(x[c]))ok=false;if(!ok)continue;State U;if(up(S,v,U))av.push_back(j);}return go(S,av,{},17-nact);}
 int dfs(State&S,vector<int>rem){if(++nodes>cap)return 2;depth=max(depth,(int)active.size());if(S.N.n+(int)rem.size()<nact-2){fail["normal"]++;return 0;}if(!normalbudget(S,rem.size()))return 0;if(rem.empty())return inactive(S);
 int best=-1,score=-1000000;for(int j:rem){auto v=keys[j];int p[3]={v.p,v.q,v.p^v.q},t[3]={v.t0,v.t1,v.t0^v.t1};int c0=0,c1=0;for(int c=0;c<3;c++){if(S.L[c][p[c]-1][t[c]]>=0)c0++;c1+=S.P[c][p[c]-1].n;}int sc=10000*c0+100*c1-v.id;if(sc>score){score=sc;best=j;}}Key v=keys[best];rem.erase(find(rem.begin(),rem.end(),best));B cs;for(Q x:S.R.rows())for(int i=0;i<3;i++)cs.add((x>>(5*i+2))&7);vector<int>ch;for(int z=0;z<8;z++)if(!cs.red(z))for(int t=0;t<4;t++)ch.push_back(z*4+t);if(cs.n<3)for(int z=1;z<8;z++)if(cs.red(z)){ch.push_back(z*4);break;}
 for(int nu:ch){State T=S;T.N.add(tn(v.n,nu,5));if(T.N.n+(int)rem.size()<nact-2){fail["normal"]++;continue;}int p[3]={v.p,v.q,v.p^v.q},t[3]={v.t0,v.t1,v.t0^v.t1};int x[3]={int(tn(p[0],nu,5))^v.x,int(tn(p[1],nu,5))^v.y,int(tn(p[2],nu,5))^v.z};for(int c=0;c<3;c++){insert(T,c,p[c],t[c],x[c]);T.R.add(x[c]);}int why=valid(T);if(why){reason(why);continue;}active.push_back({v.id,nu});int r=dfs(T,rem);if(r)return r;active.pop_back();}return 0;}
 int run(State&S){for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int nu=1;nu<32;nu++){int x=tn(p,nu,5),y=tn(q,nu,5);C.push_back({p,q,nu,x,y,x^y,int(tn(norm(p,q),nu,5)),tn(p,y,15)});}int r=valid(S);if(r){reason(r);return 0;}vector<int>rem;for(int j=0;j<nact;j++)rem.push_back(j);return dfs(S,rem);}
};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int id;while(cin>>id){Search s;s.id=id;cin>>s.cap>>s.nact;for(int &x:s.beta)cin>>x;for(int &x:s.w)cin>>x;for(auto&c:s.rb)for(auto&p:c)for(int&x:p)cin>>x;int nf;cin>>nf;for(int j=0;j<nf;j++){B z;int m,x;cin>>m;while(m--){cin>>x;z.add(x);}s.W.push_back(z);}State T;int m;cin>>m;while(m--){int c,p,t,v;cin>>c>>p>>t>>v;s.insert(T,c,p,t,v);T.R.add(v);}for(int j=0;j<s.nact;j++){Key v;cin>>v.id>>v.p>>v.q>>v.t0>>v.t1>>v.x>>v.y>>v.z;v.n=norm(v.p,v.q);s.keys.push_back(v);}int r=s.run(T);cout<<id<<" "<<(r==0?"OUT":r==1?"PASS":"LIMIT")<<" "<<s.nodes<<" "<<s.depth;for(auto [k,v]:s.fail)cout<<" "<<k<<"="<<v;cout<<"\n";if(r==1){cout<<"active";for(auto [j,nu]:s.active)cout<<" "<<j<<":"<<nu;cout<<" inactive";for(auto v:s.inact)cout<<" "<<v[0]<<":"<<v[1]<<":"<<v[2];cout<<"\n";}cout.flush();}}
