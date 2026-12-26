#include <bits/stdc++.h>
using namespace std; using U=uint64_t;using V=__uint128_t;
int bit(V x){return x>>64?64+63-__builtin_clzll((U)(x>>64)):63-__builtin_clzll((U)x);}
struct B{array<V,72>b{};int r=0;V red(V x)const{for(int j=71;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(V x){while(x){int j=bit(x);if(b[j])x^=b[j];else{b[j]=x;r++;return 1;}}return 0;}};
struct Eq {array<U,64>b{};array<int,64>rhs{};bool add(U x,int y){while(x){int j=63-__builtin_clzll(x);if(!b[j]){b[j]=x;rhs[j]=y;return 1;}x^=b[j];y^=rhs[j];}return !y;}U lift(U x,int h)const {for(int j=0;j<64;j++)if(b[j]&&(__builtin_parityll(b[j]&x)^(h?rhs[j]:0)))x^=1ull<<j;return x;}};
int tn(int p,int x){int z=0;for(int j=0;j<3;j++)if(p>>j&1)z|=x<<(6*j);return z;}
V prod(int p,int q,int x,int y){return V(tn(p,x))|(V(tn(p,y))<<18)|(V(tn(q,x))<<36)|(V(tn(q,y))<<54);}
void pure(B&R,int c,int p,int x){if(c==0){R.add(prod(p,0,x,x));R.add(prod(p,p,x,0));}if(c==1){R.add(prod(0,p,x,x));R.add(prod(p,p,0,x));}if(c==2){R.add(prod(p,0,0,x));R.add(prod(0,p,x,0));}}
struct Graph{int id,e;array<int,6>nat;array<array<int,6>,9>keys;vector<array<int,5>>rows;vector<int>dem;};vector<Graph>G;
struct Lin {int b=0;vector<pair<int,int>>v;}; // affine vector (constant, global bit->vector)
Lin addlin(Lin a,Lin b){a.b^=b.b;a.v.insert(a.v.end(),b.v.begin(),b.v.end());return a;}
Lin tensor(int p,Lin a){a.b=tn(p,a.b);for(auto&[i,x]:a.v)x=tn(p,x);return a;}
bool eqv(Eq&e,const B&Q,const Lin&a){U mask=Q.red(a.b);vector<pair<int,int>>V0;for(auto [i,x]:a.v){int z=Q.red(x);if(z){V0.emplace_back(i,z);mask|=z;}}while(mask){int j=__builtin_ctzll(mask);mask&=mask-1;U v=0;for(auto [i,x]:V0)if(x>>j&1)v^=1ull<<i;if(!e.add(v,(Q.red(a.b)>>j)&1))return false;}return true;}
int eval(const Lin&a,U x){int z=a.b;for(auto [i,v]:a.v)if(x>>i&1)z^=v;return z;}
int status(const Graph&g,const B&W,const array<B,3>&C,const B&Base,int slot,int h){
 Eq eq;Lin nat[6];for(int c=0;c<6;c++){nat[c].b=((g.e>>c)&1)*32^(h*g.nat[c]);nat[c].v={{3*c,c<3?1:2},{3*c+1,8},{3*c+2,16}};if(!eqv(eq,W,nat[c]))return 0;}
 array<B,3> CE;
 for(int c=0;c<3;c++)for(V w:C[c].b)if(w)CE[c].add(w&tn(7,39));
 for(auto v:g.rows){
  int c=v[0],p=v[1],x=v[2]*h+(v[3]?32:0),t=v[4];assert(!v[3]||v[3]==4);
  Lin a; a.b=tn(p,x);
  if(t&1)a=addlin(a,tensor(1,nat[c]));
  if(t&2)a=addlin(a,tensor(2,nat[3+c]));
  a.b&=tn(7,39);for(auto &[i,z]:a.v)z&=tn(7,39);
  if(!eqv(eq,CE[c],a))return 0;
 }
 array<Lin,9>X,Y;
 for(int i=0;i<9;i++){auto k=g.keys[i];int p=k[0],q=k[1],t[3]={k[2],k[3],k[2]^k[3]},P[3]={p,q,p^q};int off=18+5*i;
 X[i].b=((g.e>>(6+2*i))&1)*32^(h*k[4]);Y[i].b=((g.e>>(7+2*i))&1)*32^(h*k[5]);
 X[i].v={{off,p},{off+1,8},{off+2,16}};Y[i].v={{off,q},{off+3,8},{off+4,16}};
 if(!eqv(eq,W,X[i])||!eqv(eq,W,Y[i]))return 0;
 Lin L[3]={X[i],Y[i],addlin(X[i],Y[i])};
 for(int c=0;c<3;c++){Lin a=tensor(P[c],L[c]);if(t[c]&1)a=addlin(a,tensor(1,nat[c]));if(t[c]&2)a=addlin(a,tensor(2,nat[3+c]));if(!eqv(eq,C[c],a))return 0;}
 }
 U z=eq.lift(0,1);vector<U>K;for(int j=0;j<63;j++)if(!eq.b[j])K.push_back(eq.lift(1ull<<j,0));
 auto make=[&](U x){vector<V>v;for(int j=0;j<2;j++){int p=1<<j,a=eval(nat[3*j],x),b=eval(nat[3*j+1],x),c=eval(nat[3*j+2],x);v.push_back(prod(0,p,b^c,b));v.push_back(prod(p,0,a,a^c));v.push_back(prod(p,p,a,b));}for(int i=0;i<9;i++)v.push_back(prod(g.keys[i][0],g.keys[i][1],eval(X[i],x),eval(Y[i],x)));return v;};
 auto A=make(z);B R=Base;for(V x:A)R.add(x);for(U k:K){auto B=make(z^k);for(int i=0;i<(int)B.size();i++)R.add(A[i]^B[i]);}
 for(V w:W.b)if(w)for(int p:{1,2,4}){V t=V(tn(p,(int)w));if(R.red((t<<18)|(t<<36)))return 1;}
 vector<U>opts{z};for(U k:K){int n=opts.size();for(int i=0;i<n;i++)opts.push_back(opts[i]^k);}
 for(U x:opts){B T=Base;for(V v:make(x))T.add(v);if(T.r<5*W.r)continue;bool ok=1;for(V w:W.b)if(w)for(int p:{1,2,4}){V t=V(tn(p,(int)w));if(T.red((t<<18)|(t<<36)))ok=0;}if(ok)return 3;}return 2;
}

long long counts[4][16][4]={}; vector<pair<int,int>>all;
vector<vector<int>> sl;vector<int> em;
long long N=0;map<pair<int,int>,U>dummy;
void test(vector<int>&sel){
 B W0;array<B,3>C0;B Base0;set<pair<int,int>> groups;
 for(int j:sel){auto[p,q]=all[j];int x=p|8,y=q|16;W0.add(x);W0.add(y);Base0.add(prod(p,q,x,y));groups.insert({0,p});groups.insert({1,q});groups.insert({2,p^q});}
 B er;for(V w:W0.b)if(w)er.add(w&7);if(er.r!=3)return;
 N++;
 for(auto [c,p]:groups){int x=p|((c+1)<<3);pure(Base0,c,p,x);C0[c].add(tn(p,x));}
 for(int j=0;j<4;j++)for(int k=0;k<(int)sl.size();k++){
  U hit=0;int slot0=sl[k][0],slot1=sl[k][1],w=em[k],first=__builtin_ctz(w),other=1-first;
  int p[2]={slot0%7+1,slot1%7+1},c[2]={slot0/7,slot1/7};
  // Every pure gamma request at a group with no slot must be visible.
  int req=0;
  for(auto v:G[j].rows)if(v[4]==0&&v[2]==v[1]){req|=1<<(7*v[0]+v[1]-1);}
  // also linear combinations, prepared exact generalized gamma requirements in input.
  for(int z:G[j].dem)req|=1<<z;
  int allowed=0;for(auto [c0,p0]:groups)allowed|=1<<(7*c0+p0-1);allowed|=1<<slot0|1<<slot1;
  if(req&~allowed){counts[j][k][0]++;continue;}
  bool ok=false;
  for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int tr=0;tr<4;tr++){
   int u[2]={a,b}; int x[2];x[first]=32|(p[first]*u[first]);x[other]=((w>>other&1)*32)|(p[other]*u[other])|(tr<<3);
   B W=W0;W.add(x[first]);if(W.red(x[other]))continue;
   auto C=C0;B Base=Base0;for(int t=0;t<2;t++){C[c[t]].add(tn(p[t],x[t]));pure(Base,c[t],p[t],x[t]);}
   int st=status(G[j],W,C,Base,x[first],1);if(st==3){ok=true;break;}
  }
  counts[j][k][ok?3:1]++;
  if(ok){cout<<j<<" "<<k<<" ";for(int z:sel)cout<<z<<" ";cout<<"\n";}
 }
}
int main(){int id,e;while(cin>>id>>e){Graph g;g.id=id;g.e=e;for(int &x:g.nat)cin>>x;for(auto&x:g.keys)for(int&v:x)cin>>v;int n;cin>>n;for(int i=0;i<n;i++){int c;cin>>c;for(int j=0;j<7;j++){array<int,5>v{c};for(int k=1;k<5;k++)cin>>v[k];g.rows.push_back(v);}}G.push_back(g);}
 // exact requests from BR. Includes the generated demands, all in color2.
 for(auto &g:G)for(int c=0;c<3;c++)for(int p=1;p<8;p++){
  set<tuple<int,int,int>>S{{0,0,0}};for(auto v:g.rows)if(v[0]==c&&v[1]==p){auto Q=S;for(auto[a,b,d]:Q)S.insert({a^v[2],b^v[3],d^v[4]});}
  if(S.count({p,0,0}))g.dem.push_back(7*c+p-1);
 }
 // all actual eta and slot patterns for asym row i=9
 ifstream in("asym-slots.txt");int a,b,w;while(in>>a>>b>>w){sl.push_back({a,b});em.push_back(w);}
 assert(G.size()==4&&sl.size()<=16);
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)all.push_back({p,q});
 vector<int>v;function<void(int,int)>rec=[&](int i,int r){if(!r){test(v);return;}for(int j=i;j<42;j++){v.push_back(j);rec(j+1,r-1);v.pop_back();}};for(int s=2;s<=4;s++)rec(0,s);
 cerr<<"models "<<N<<"\n";for(int j=0;j<4;j++)for(int k=0;k<(int)sl.size();k++){cerr<<G[j].id<<" "<<k;for(int z:counts[j][k])cerr<<" "<<z;cerr<<"\n";}
}
