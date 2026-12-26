#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct B {array<U,48>b{};int r=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;r++;return 1;}vector<U> rows()const{vector<U>v;for(U x:b)if(x)v.push_back(x);return v;}};
U tn(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
U dp(int p,int v){return tn(p,tn(p,v,5),15);}
struct Eq {array<U,40>b{};array<int,40>rhs{}; bool add(U x,int y){while(x){int j=63-__builtin_clzll(x);if(!b[j]){b[j]=x;rhs[j]=y;return 1;}x^=b[j];y^=rhs[j];}return !y;}};
struct Row{int c,p,x,t;};
struct Graph{vector<int>ids;array<int,6>nat;vector<Row>rows;vector<array<int,8>>keys;int plane;};
struct Perm{array<int,8>L;};vector<Perm> perms;
int eta(int a){return __builtin_parity(a&3);}
U tr(int x,const Perm&L,int gam){U y=0;for(int a=0;a<3;a++){int v=(x>>(5*a))&31;assert(v<4);int nu=(eta(v)?16:0)^((v&2)?gam:0);y^=tn(L.L[1<<a],nu,5);}return y;}

bool checkimg(const Graph&g,const Perm&L,int gam,const array<B,3>&Bcs){
 int P=L.L[1],Q=L.L[2],R=L.L[4];U em=0;for(int j=0;j<9;j++)em|=16ull<<(5*j);U slot=dp(R,16);
 U nat[6];for(int j=0;j<6;j++)nat[j]=tr(g.nat[j],L,gam);
 Eq eq;U C[3][12];for(int c=0;c<3;c++)for(int j=0;j<4;j++){C[c][j]=Bcs[c].red(dp(P,1<<j));C[c][j+4]=Bcs[c].red(dp(Q,1<<j));C[c][j+8]=Bcs[c].red(dp(R,1<<j));}
 auto add=[&](Eq&sys,int c,int p,int t,U z,bool active){
  if(t&1)z^=tn(P,nat[c],15);if(t&2)z^=tn(Q,nat[c+3],15);U e=z&em;int use=0;if(e){if(c!=2||e!=slot)return false;z^=slot;use=1;}z=Bcs[c].red(z);
  U vars[32]={};for(int j=0;j<4;j++){if(t&1)vars[8*c+j]=C[c][j];if(t&2)vars[8*c+4+j]=C[c][4+j];if(use)vars[24+j]=C[c][8+j];if(active)vars[28+j]=Bcs[c].red(dp(p,1<<j));}
  U mask=z;for(U x:vars)mask|=x;
  while(mask){int i=__builtin_ctzll(mask);mask&=mask-1;U a=0;for(int j=0;j<32;j++)if(vars[j]>>i&1)a|=1ull<<j;if(!sys.add(a,(z>>i)&1))return false;}return true;
 };
 for(auto v:g.rows)if(!add(eq,v.c,L.L[v.p],v.t,tn(L.L[v.p],tr(v.x,L,gam),15),false))return false;
 // Inactive and fixed lower relations constrain the same six native values.
 for(auto v:g.keys){int p[3]={L.L[v[1]],L.L[v[2]],L.L[v[1]^v[2]]},t[3]={v[3],v[4],v[3]^v[4]};U y[3]={tr(v[5],L,gam),tr(v[6],L,gam),tr(v[7],L,gam)};
  int alpha=-1;for(int e=0;e<2;e++){bool ok=1;for(int c=0;c<3;c++){U z=y[c]^tn(p[c],16*e,5);if((z&(16|(16<<5)|(16<<10)))&&((z&(16|(16<<5)|(16<<10)))!=tn(R,16,5)))ok=0;}if(ok){assert(alpha<0);alpha=e;}}
  if(alpha<0)return false;Eq sys=eq;
  for(int c=0;c<3;c++)if(!add(sys,c,p[c],t[c],tn(p[c],y[c]^tn(p[c],16*alpha,5),15),true))return false;
  // Eliminate local four active bits, keep all eliminated relations on native/slot bits.
  eq=sys;for(int j=28;j<32;j++){eq.b[j]=0;eq.rhs[j]=0;}
 }
 return true;
}

int raw(U x,int R){
 int z=0,eta=0;for(int a=0;a<3;a++){int v=(x>>(5*a))&31;z|=(v&15)<<(4*a);if(v&16)eta|=1<<a;}assert(!eta||eta==R);return z|((eta?1:0)<<13);
}

using W=__uint128_t;
struct EqW {array<W,90>b{};array<int,90>rhs{}; bool add(W x,int y){while(x){int j=(x>>64)?64+63-__builtin_clzll((U)(x>>64)):63-__builtin_clzll((U)x);if(!b[j]){b[j]=x;rhs[j]=y;return 1;}x^=b[j];y^=rhs[j];}return !y;}
 W lift(W x,bool inhom){for(int j=0;j<90;j++)if(b[j]&&((__builtin_parityll((U)(b[j]&x))^__builtin_parityll((U)((b[j]&x)>>64)))^(inhom?rhs[j]:0)))x^=W(1)<<j;return x;}
};
struct V{array<U,3>x{};bool nonzero()const{return x[0]||x[1]||x[2];}int bit()const{for(int j=2;j>=0;j--)if(x[j])return 64*j+63-__builtin_clzll(x[j]);abort();}void xorv(V a){for(int j=0;j<3;j++)x[j]^=a.x[j];}void put(U v,int off){int j=off/64,b=off%64;x[j]^=v<<b;if(b&&j<2)x[j+1]^=v>>(64-b);}};
struct Rk{array<V,168>b{};int r=0;V red(V x)const{for(int j=167;j>=0;j--)if(x.x[j/64]>>(j%64)&1)x.xorv(b[j]);return x;}bool add(V x){while(x.nonzero()){int j=x.bit();if(b[j].nonzero())x.xorv(b[j]);else{b[j]=x;r++;return 1;}}return 0;}};
V prod(int p,int q,int x,int y){V v;v.put(tn(p,x,14),0);v.put(tn(p,y,14),42);v.put(tn(q,x,14),84);v.put(tn(q,y,14),126);return v;}
void pure(Rk&R,int c,int p,int x){if(c==0){R.add(prod(p,0,x,x));R.add(prod(p,p,x,0));}if(c==1){R.add(prod(0,p,x,x));R.add(prod(p,p,0,x));}if(c==2){R.add(prod(p,0,0,x));R.add(prod(0,p,x,0));}}
vector<V> targets;
vector<V> allproducts;
long long trials=0,rawok=0,upperok=0;
map<int,long long>freerank,upperdef;
bool checkraw(const Graph&g,const Perm&L,int gam,const array<B,3>&Bcs,const Rk&base){
 int P=L.L[1],Q=L.L[2],R=L.L[4];U em=tn(7,1<<13,14),slot=tn(R,1<<13,14);
 U nat[6];for(int j=0;j<6;j++)nat[j]=raw(tr(g.nat[j],L,gam),R);
 EqW eq;U C[3][14];for(int c=0;c<3;c++){for(int j=0;j<4;j++){C[c][j]=Bcs[c].red(tn(P,tn(P,1<<j,4),14));C[c][j+5]=Bcs[c].red(tn(Q,tn(Q,1<<j,4),14));C[c][j+10]=Bcs[c].red(tn(R,tn(R,1<<j,4),14));}C[c][4]=Bcs[c].red(tn(P,4096,14));C[c][9]=Bcs[c].red(tn(Q,4096,14));}
 auto add=[&](int ki,int c,int p,int t,U z){
  if(t&1)z^=tn(P,nat[c],14);if(t&2)z^=tn(Q,nat[c+3],14);U e=z&em;int use=0;if(e){if(c!=2||e!=slot)return false;z^=slot;use=1;}z=Bcs[c].red(z);
  U vars[40]={};for(int j=0;j<5;j++){if(t&1)vars[10*c+j]=C[c][j];if(t&2)vars[10*c+5+j]=C[c][5+j];}for(int j=0;j<4;j++){if(use)vars[30+j]=C[c][10+j];vars[34+j]=Bcs[c].red(tn(p,tn(p,1<<j,4),14));}
  if(c!=1)vars[38]=Bcs[c].red(tn(p,4096,14));if(c!=0)vars[39]=Bcs[c].red(tn(p,4096,14));
  U mask=z;for(U x:vars)mask|=x;while(mask){int i=__builtin_ctzll(mask);mask&=mask-1;W a=0;for(int j=0;j<40;j++)if(vars[j]>>i&1)a|=W(1)<<(j<34?j:j+6*ki);if(!eq.add(a,(z>>i)&1))return false;}return true;
 };
 struct Act{int p,q,x,y;};vector<Act>acts;
 for(auto v:g.keys){int p[3]={L.L[v[1]],L.L[v[2]],L.L[v[1]^v[2]]},t[3]={v[3],v[4],v[3]^v[4]};U y[3]={tr(v[5],L,gam),tr(v[6],L,gam),tr(v[7],L,gam)};
  int alpha=-1;for(int e=0;e<2;e++){bool ok=1;for(int c=0;c<3;c++){U z=y[c]^tn(p[c],16*e,5);if((z&(16|(16<<5)|(16<<10)))&&((z&(16|(16<<5)|(16<<10)))!=tn(R,16,5)))ok=0;}if(ok){assert(alpha<0);alpha=e;}}if(alpha<0)return false;int ki=acts.size();
  for(int c=0;c<3;c++)if(!add(ki,c,p[c],t[c],tn(p[c],raw(y[c]^tn(p[c],16*alpha,5),R),14)))return false;
  acts.push_back({p[0],p[1],raw(y[0]^tn(p[0],16*alpha,5),R),raw(y[1]^tn(p[1],16*alpha,5),R)});
 }
 rawok++;int nvar=34+6*acts.size();W root=eq.lift(0,true);vector<W>K;for(int j=0;j<nvar;j++)if(!eq.b[j])K.push_back(eq.lift(W(1)<<j,false));
 auto make=[&](W w){vector<V> v;int rr[6];for(int c=0;c<3;c++){rr[c]=nat[c]^tn(P,int(w>>(10*c)&15),4)^int(w>>(10*c+4)&1)*4096;rr[3+c]=nat[c+3]^tn(Q,int(w>>(10*c+5)&15),4)^int(w>>(10*c+9)&1)*4096;}
 int slot=(1<<13)^tn(R,int(w>>30&15),4);v.push_back(prod(R,0,0,slot));v.push_back(prod(0,R,slot,0));
 for(int j=0;j<2;j++){int p=j?Q:P,x=rr[j*3],y=rr[j*3+1],z=rr[j*3+2];v.push_back(prod(0,p,y^z,y));v.push_back(prod(p,0,x,x^z));v.push_back(prod(p,p,x,y));}
 for(int i=0;i<(int)acts.size();i++){auto a=acts[i];int d=w>>(34+6*i)&63;int x=a.x^tn(a.p,d&15,4)^((d>>4&1)*4096),y=a.y^tn(a.q,d&15,4)^((d>>5&1)*4096);v.push_back(prod(a.p,a.q,x,y));}return v;};
 Rk R0=base;auto A=make(root);for(V v:A)R0.add(v);
 for(W k:K){auto B=make(root^k);for(int i=0;i<(int)B.size();i++){B[i].xorv(A[i]);R0.add(B[i]);}}
 int bad=0;for(V t:targets)if(R0.red(t).nonzero())bad++;upperdef[bad]++;if(bad)return false;upperok++;freerank[K.size()]++;return true;
}
int main(int argc,char**argv){
 int lim=argc>1?atoi(argv[1]):0;for(int j=0;j<42;j++){V v;v.put(1ull<<j,42);v.put(1ull<<j,84);targets.push_back(v);}for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)for(int c=1;c<8;c++)if(c!=a&&c!=b&&c!=(a^b)){Perm z;for(int j=0;j<8;j++)z.L[j]=((j&1)?a:0)^((j&2)?b:0)^((j&4)?c:0);perms.push_back(z);}
 vector<Graph>G;ifstream in("labkeys.txt");int n;
 while(in>>n){Graph g;g.ids.resize(n);for(int&x:g.ids)in>>x;for(int&x:g.nat)in>>x;in>>n;vector<Row>rs;for(int j=0;j<n;j++){int c;in>>c;for(int p=1;p<8;p++){int pp,x,t;in>>pp>>x>>t;assert(pp==p);if(x||t)g.rows.push_back({c,p,x,t});}}
 // actual pure gamma demand from all linear combos in each color2 point
 int pl=0;for(int p=1;p<8;p++){set<pair<int,int>>S{{0,0}};for(auto v:g.rows)if(v.c==2&&v.p==p){auto A=S;for(auto [x,t]:A)S.insert({x^v.x,t^v.t});}if(S.count({int(tn(p,3,5)),0}))pl|=1<<p;}
 in>>n;g.keys.resize(n);for(auto&v:g.keys)for(int&x:v)in>>x;g.plane=pl;assert(__builtin_popcount(pl)==4);G.push_back(g);}
 int ss;long long cnt[10][10]={},N=0;vector<int>live(G.size());set<array<int,21>>seen;
 while(cin>>ss){vector<int> row{ss};array<B,3>Bcs,Raw;array<set<int>,21>Groups;for(auto&S:Groups)S.insert(0);Rk Base;array<int,21>A{};A.fill(1);
 for(int i=0;i<9;i++){int p,q,n,x,y;cin>>p>>q>>n>>x>>y;row.insert(row.end(),{p,q,n,x,y});for(int c=0;c<3;c++){int z=c==0?p:c==1?q:p^q;int &s=A[7*c+z-1];int old=s;for(int a=0;a<16;a++)if(old>>a&1)s|=1<<(a^n);Bcs[c].add(dp(z,n));int w=c==0?x:c==1?y:x^y;Raw[c].add(tn(z,w,14));auto &S=Groups[7*c+z-1];auto SS=S;for(int v:SS)S.insert(v^w);pure(Base,c,z,w);}}
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int x:Groups[p-1])if(x)for(int y:Groups[7+q-1])if(y&&x!=y&&Groups[14+(p^q)-1].count(x^y)){
 int a=(x>>(4*__builtin_ctz(p)))&15,b=(y>>(4*__builtin_ctz(q)))&15;if(a==b)Base.add(prod(p,q,x,y));}
 assert(Base.r>=53);
 // duplicate pure E spaces cannot change label test
 // (keep all s labels for reporting; no dedup across s in counts)
 int gam=0,pl=0;for(int n=1;n<16;n++){int z=0;for(int p=1;p<8;p++)if(A[14+p-1]>>n&1)z|=1<<p;if(__builtin_popcount(z)>=4){assert(!gam);gam=n;pl=z;}}assert(gam&&__builtin_popcount(pl)==4);
 N++;cnt[ss][0]++;U hit=0;
 for(int j=0;j<(int)G.size();j++)for(auto&L:perms){int z=0;for(int a=1;a<8;a++)if(G[j].plane>>a&1)z|=1<<L.L[a];if(z!=pl)continue; if((G[j].ids[0]==441||G[j].ids[0]==705)&&checkimg(G[j],L,gam,Bcs)&&checkraw(G[j],L,gam,Raw,Base)){hit|=1ull<<j;live[j]++;break;}}
 if(hit){cnt[ss][1]++;cout<<hit;for(int x:row)cout<<" "<<x;cout<<"\n";}if(lim&&N>=lim)break;
 }
 cerr<<"RAW "<<rawok<<" upper "<<upperok<<"\n"; for(auto [b,n]:upperdef)cerr<<"bad "<<b<<" "<<n<<"\n";for(auto [b,n]:freerank)cerr<<"free "<<b<<" "<<n<<"\n";for(int s=6;s<=9;s++)cerr<<s<<" tested "<<cnt[s][0]<<" pass "<<cnt[s][1]<<"\n";
 for(int j=0;j<(int)G.size();j++){cerr<<"graph";for(int i:G[j].ids)cerr<<" "<<i;cerr<<" pass "<<live[j]<<"\n";}
}
