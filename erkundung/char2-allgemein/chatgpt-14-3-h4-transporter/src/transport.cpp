#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int bit(U x){return 63-__builtin_clzll(x);}int par(U x){return __builtin_parityll(x);}
struct B{array<U,48>a{};int n=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=a[j];return x;}bool add(U x){while(x){int i=bit(x);if(a[i])x^=a[i];else{a[i]=x;n++;return true;}}return false;}vector<U> rows()const{vector<U>v;for(int i=47;i>=0;i--)if(a[i])v.push_back(a[i]);return v;}};
U tn(int p,U v,int w){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z|=v<<(i*w);return z;}
int part(int x,bool tw){int z=0;for(int i=0;i<3;i++)z|=((x>>(5*i+(tw?0:2)))&(tw?3:7))<<((tw?2:3)*i);return z;}
int norm(int p,int q){for(int f=1;f<8;f++)if(!par(f&p)&&!par(f&q))return f;abort();}
struct State{array<array<B,7>,3>P;array<array<array<int,4>,7>,3>L;B R,N;State(){for(auto&c:L)for(auto&p:c){p.fill(-1);p[0]=0;}}};
struct Key{int id,p,q,t0,t1,x,y,z;};
#include "fit.hpp"
struct Pat{int g,t,s,lo,hi;array<int,21> sg{};int b()const{return 23-hi;}int j()const{return b()-t;}};
struct Search{
 int id,k,nact,cap=0,beta[3],w[3],rb[3][7][4];vector<Key> keys;vector<B> W;vector<Pat> pats;long long nodes=0;map<string,long long>fail;bool badD=false;vector<Fit> fits;B fixedU;vector<pair<int,array<array<int,3>,7>>> br;map<vector<U>,bool> fitcache;
 void insert(State&S,int c,int p,int t,int v){auto&L=S.L[c][p-1];auto&P=S.P[c][p-1];if(!t){P.add(v);return;}if(L[t]>=0){P.add(v^L[t]);return;}for(int u=1;u<4;u++)if(L[u]>=0){L[u^t]=L[u]^v;break;}L[t]=v;}
 int defect(const State&S,const Pat*P=nullptr){B R,D;for(int c=0;c<3;c++)for(int p=1;p<8;p++){if(P&&P->sg[c*7+p-1])continue;for(U x:S.P[c][p-1].rows()){int v=(x>>(5*__builtin_ctz((unsigned)p)))&31;assert(tn(p,v,5)==(x&32767));R.add(x);int code=c+1;U d=((code&1)?v:0)|((code&2)?v<<5:0);D.add(x|(d<<16));}}return D.n-R.n;}
 // Full labelled transporter constraints modulo D(J). One vector RHS in D tensor N.
 B trans(const State&S){
  B L,err;array<U,48>pay{};
  auto eq=[&](U x,U y){while(x){int i=bit(x);if(L.a[i]){x^=L.a[i];y^=pay[i];}else{L.a[i]=x;pay[i]=y;break;}}if(!x)err.add(y);};
  auto row=[&](int c,int p,int t,U x){
   for(int j=0;j<3;j++){
    U z=(p>>j&1)?x:0;
    if((t&1)&&j==0)z^=1ull<<(16+2*c);
    if((t&2)&&j==1)z^=1ull<<(17+2*c);
    U nu=(p>>j&1)?((x>>(5*j))&31):0;
    U d=((c+1)&1?nu:0)|((c+1)&2?nu<<5:0);
    eq(z,d);
   }
  };
  for(int c=0;c<3;c++)for(int p=1;p<8;p++){for(U x:S.P[c][p-1].rows())row(c,p,0,x);for(int t=1;t<4;t++)if(S.L[c][p-1][t]>=0)row(c,p,t,S.L[c][p-1][t]);}
  return err;
 }
 struct DG{B b;array<int,48>lab{};bool add(U x,int t){while(x){int i=bit(x);if(b.a[i]){x^=b.a[i];t^=lab[i];}else{b.a[i]=x;lab[i]=t;b.n++;return true;}}return t==0;}int label(U x)const{int t=0;while(x){int i=bit(x);if(!b.a[i])return -1;x^=b.a[i];t^=lab[i];}return t;}};
 bool classpoint(const State&S,bool full=false){
  DG D[3];set<U>cand;
  for(int c=0;c<3;c++)for(int p=1;p<8;p++){
   for(U x:S.P[c][p-1].rows()){if(!D[c].add(tn(p,x,16),0))return false;cand.insert(x);}
   for(int t=1;t<4;t++)if(S.L[c][p-1][t]>=0){U x=S.L[c][p-1][t];if(!D[c].add(tn(p,x,16),t))return false;cand.insert(x);}
  }
  auto test=[&](U x){if(!x)return true;int n=0;B L;for(int c=0;c<3;c++){B T;for(int p=1;p<8;p++){int t=D[c].label(tn(p,x,16));if(t>=0){T.add(p);L.add(t);}}n+=T.n;}return n-L.n<=1;};
  for(U v:cand)if(!test(v))return false;
  if(full){vector<U>V{0};for(U v:S.R.rows()){int n=V.size();for(int i=0;i<n;i++)V.push_back(V[i]^v);}for(U v:V)if(!test(v))return false;}
  return true;
 }
 bool okpat(const State&S,const Pat&P,int dd){
   if(!badD&&dd>9-P.g)return false;
   if(P.s<0)return true; if(P.j()>13)return false; for(int c=0;c<3;c++)for(int p=0;p<7;p++)if(!P.sg[7*c+p])for(U x:S.P[c][p].rows())if(par(x&3072))return false;
   if(!badD&&defect(S,&P)>P.t-P.g)return false;
   for(int c=0;c<3;c++){int n=0,sc=0,inc=0;for(int p=0;p<7;p++){int s=P.sg[7*c+p];sc+=s;n+=S.P[c][p].n;if(!s)inc+=S.P[c][p].n;}
    if(inc>beta[c]-sc||n>beta[c])return false;}
   return true;
 }
 bool valid(const State&S,vector<int>&poss,bool count=true){
  B T;int all=0;
  for(int c=0;c<3;c++){int pd=0;B R,A;for(int p=1;p<8;p++)for(U x:S.P[c][p-1].rows()){pd++;R.add(x);A.add(x);T.add(tn(p,x,16));}
   all+=pd;
   if(pd>beta[c]||R.n>w[c]||pd-R.n>beta[c]-w[c]){if(count)fail["local"]++;return false;}
   for(int p=0;p<7;p++)for(int t=1;t<4;t++)if(S.L[c][p][t]>=0){int x=S.L[c][p][t],y=rb[c][p][t];if(y<0){if(count)fail["native"]++;return false;}R.add(x);A.add(x|(U(y)<<16));}
   if(A.n>R.n){if(count)fail["native"]++;return false;}
  }
  if(all!=T.n){if(count)fail["pure"]++;return false;}
  {vector<const B*> bb;for(auto&c:S.P)for(auto&p:c)if(p.n)bb.push_back(&p);for(size_t i=0;i<bb.size();i++)for(size_t j=0;j<i;j++){B z=*bb[i];for(U x:bb[j]->rows())z.add(x);if(z.n<bb[i]->n+bb[j]->n){if(count)fail["f1"]++;return false;}}}
  B RI;for(U x:S.R.rows())RI.add(x&32767);for(U x:RI.rows())if(fixedU.red(x))return false;if(S.R.n>14||RI.n>13){if(count)fail["width"]++;return false;}
  B con,lo;array<int,9>pay{};for(U x:RI.rows()){int u=part(x,false),v=part(x,true);while(u){int i=bit(u);if(con.a[i]){u^=con.a[i];v^=pay[i];}else{con.a[i]=u;pay[i]=v;break;}}if(!u)lo.add(v);}
  if(lo.n>5-k){if(count)fail["twist"]++;return false;}
  for(auto b:W){int n=lo.n;for(U x:lo.rows())b.add(x);if(b.n-n<1+k){if(count)fail["twist"]++;return false;}}
  auto kk=RI.rows();auto it=fitcache.find(kk);bool vf;if(it!=fitcache.end())vf=it->second;else{vf=false;for(auto&F:fits)if(fitR(RI,F)){vf=true;break;}if(fitcache.size()<100000)fitcache[kk]=vf;}if(!vf){if(count)fail["KMfit"]++;return false;}
  if(!classpoint(S)){if(count)fail["classpoint"]++;return false;}int dd=defect(S);B et=trans(S);if(!badD&&all_of(poss.begin(),poss.end(),[&](int i){return et.n>9-pats[i].g;})){if(count)fail["trans"]++;return false;}vector<int>pp;for(int i:poss)if((badD||et.n<=9-pats[i].g)&&okpat(S,pats[i],dd))pp.push_back(i);poss.swap(pp);if(poss.empty()){if(count)fail["Dslot"]++;return false;}return true;
 }
 State active(const State&S,const Key&v,int nu,int xx,int yy){State T=S;int p[3]={v.p,v.q,v.p^v.q},t[3]={v.t0,v.t1,v.t0^v.t1};int x[3]={int(tn(p[0],nu,5))^v.x,int(tn(p[1],nu,5))^v.y,int(tn(p[2],nu,5))^v.z};x[0]|=xx<<15;x[1]|=yy<<15;x[2]|=(xx^yy)<<15;for(int c=0;c<3;c++){insert(T,c,p[c],t[c],x[c]);T.R.add(x[c]);}T.N.add(tn(norm(p[0],p[1]),nu,5));return T;}
 // maximal inactives, on each same allowed slot pattern. no choice claimed.
 bool inactive(const State&S,const vector<int>&pp){
  array<array<B,7>,3>Pupper;B R,CT,N=S.N;B pt;for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(U x:S.P[c][p-1].rows())pt.add(tn(p,x,16));CT=pt;int kap=17-nact;vector<tuple<int,int,int,int,int,vector<int>>> cand;
  for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int nu=(k>=2?0:1);nu<32;nu++){
   for(int xx=0;xx<2;xx++)for(int yy=0;yy<2;yy++){int z0[3]={xx,yy,xx^yy};State T=S;int l[3]={p,q,p^q};for(int c=0;c<3;c++){int x=tn(l[c],nu,5)|(z0[c]<<15);T.P[c][l[c]-1].add(x);T.R.add(x);}
   auto z=pp;if(valid(T,z,false))cand.emplace_back(p,q,nu,xx,yy,move(z));}
  }
  for(int j:pp){auto P=pats[j];for(auto&c:Pupper)for(auto&b:c)b=B{};R=B{};CT=pt;N=S.N;
   for(auto &[p,q,nu,xx,yy,z]:cand)if(find(z.begin(),z.end(),j)!=z.end()){int l[3]={p,q,p^q},z0[3]={xx,yy,xx^yy};for(int c=0;c<3;c++){U x=tn(l[c],nu,5)|(z0[c]<<15);Pupper[c][l[c]-1].add(x);R.add(x);}CT.add(tn(q,tn(p,nu,5)|(xx<<15),16));N.add(tn(norm(p,q),nu,5));}
   int b=0;bool ok=true;
   for(int c=0;c<3;c++){int bc=0,sc=0;for(int p=0;p<7;p++){int d=Pupper[c][p].n;bc+=d;sc+=P.sg[7*c+p];B tmp=Pupper[c][p];for(U x:S.P[c][p].rows())tmp.add(x);if(P.s>=0&&tmp.n-d>P.sg[7*c+p])ok=false;}
    b+=bc;if(P.s>=0&&bc<beta[c]-sc)ok=false;}
   if(b<P.b()||R.n<P.j()||CT.n-pt.n<kap)ok=false;
   // only k=0 uses previously established normal rank
   if(!k&&N.n<15)ok=false;
   for(U x:S.R.rows())for(int p:{1,2,4}){int y=0;for(int a=0;a<3;a++)if((1<<a)!=p)y^=tn(norm(p,1<<a),(x>>(5*a))&31,5);if(N.red(y))ok=false;}
   // if full dimension, all U observed. For smaller R the annihilator of N forces U into a fixed kernel.
   if(N.n<15){B RR;auto fN=annih(N,15);for(int f:fN)for(int p:{1,2,4}){int v=0;for(int a=0;a<3;a++)if((1<<a)!=p)v|=con(norm(p,1<<a),f,5)<<(5*a);RR.add(v);}if(RR.n>1+k)ok=false;}
   if(ok)return true;
  }
  fail["inactupper"]++;return false;
 }

#include "exactpart.hpp"
#include "transport.hpp"
 int dfs(State&S,vector<int>rem,vector<int>pp,bool joint){
   if(++nodes>cap&&joint)return 2;
   if(rem.empty()){if(!classpoint(S,true)){fail["classpoint"]++;return 0;}if(!inactive(S,pp))return 0;return transporter(S,pp);}
   B consts;consts.add(3);for(U x:S.R.rows())for(int i=0;i<3;i++){int v=(x>>(5*i))&31;consts.add(v^par(v&3));}
   vector<int>choices;int newv=-1;for(int nu=0;nu<32;nu++)if(!par(nu&3)){if(!consts.red(nu)){choices.push_back(nu);choices.push_back(nu^1);}else if(newv<0){newv=nu;choices.push_back(nu);choices.push_back(nu^1);}}
   int best=-1;vector<pair<State,vector<int>>> opt;
   for(int i:rem){
    vector<pair<State,vector<int>>> O;
    for(int nu:choices){auto v=keys[i];B RI;for(U x:S.R.rows())RI.add(x&32767);int x=tn(v.p,nu,5)^v.x,y=tn(v.q,nu,5)^v.y;bool nx=RI.add(x),ny=RI.add(y);for(int xx=0;xx<(nx?1:2);xx++)for(int yy=0;yy<(ny?1:2);yy++){auto T=active(S,v,nu,xx,yy);auto Q=pp;if(valid(T,Q))O.emplace_back(move(T),move(Q));}}
    if(O.empty()){fail["noactive"]++;return 0;}
    if(best==-1||O.size()<opt.size()){best=i;opt=move(O);}
   }
   if(!joint)return 1;
   rem.erase(find(rem.begin(),rem.end(),best));
   for(auto&[T,Q]:opt){int ans=dfs(T,rem,Q,true);if(ans)return ans;}
   return 0;
 }
 int graph(State&S,int z,vector<int>pp,vector<int>rem){
   if(++nodes>cap)return 2;
   if(z==(int)br.size())return dfs(S,rem,pp,true);
   auto [c,row]=br[z];
   for(int a=0;a<16;a++){
    State T=S;B RI;for(U x:S.R.rows())RI.add(x&32767);bool ok=true;
    for(auto pv:row){int p=pv[0],x=pv[1],t=pv[2],kk=par(a&(p|8));if(RI.add(x)&&kk){ok=false;break;}int y=x|(kk<<15);insert(T,c,p,t,y);T.R.add(y);}
    if(!ok)continue;auto Q=pp;if(!valid(T,Q))continue;int ans=graph(T,z+1,Q,rem);if(ans)return ans;
   }return 0;
 }
 int run(State&S,int cap0){cap=cap0;fits=makefits(k,keys);if(fits.empty()){fail["UC"]++;return 0;}vector<int>pp(pats.size());iota(pp.begin(),pp.end(),0);if(!valid(S,pp))return 0;vector<int>rem(nact);iota(rem.begin(),rem.end(),0);return graph(S,0,pp,rem);}

};
int main(int argc,char**argv){ios::sync_with_stdio(false);cin.tie(nullptr);int id,cap=argc>1?atoi(argv[1]):0;bool falseD=argc>2;while(cin>>id){Search s;s.id=id;s.badD=falseD;cin>>s.k>>s.nact;for(int &x:s.beta)cin>>x;for(int &x:s.w)cin>>x;for(int i=0;i<13;i++){int v;cin>>v;s.fixedU.add(v);}for(auto&c:s.rb)for(auto&p:c)for(int&x:p)cin>>x;int nf;cin>>nf;for(int j=0;j<nf;j++){B z;int m,x;cin>>m;while(m--){cin>>x;z.add(x);}s.W.push_back(z);}State T;int m;cin>>m;while(m--){int c;cin>>c;array<array<int,3>,7> row;for(auto&pv:row)for(int &v:pv)cin>>v;s.br.emplace_back(c,row);}for(int j=0;j<s.nact;j++){Key v;cin>>v.id>>v.p>>v.q>>v.t0>>v.t1>>v.x>>v.y>>v.z;s.keys.push_back(v);}cin>>m;while(m--){Pat P;cin>>P.g>>P.t>>P.s;if(P.s<0){cin>>P.lo>>P.hi;}else{P.lo=P.hi=P.s;for(int j=0;j<P.s;j++){int a;cin>>a;P.sg[a]++;}}s.pats.push_back(P);}
 int r=s.run(T,cap);cout<<id<<" "<<(r==0?"OUT":r==1?"PASS":"LIMIT")<<" "<<s.nodes;for(auto [k,v]:s.fail)cout<<" "<<k<<"="<<v;cout<<"\n";cout.flush();}}
