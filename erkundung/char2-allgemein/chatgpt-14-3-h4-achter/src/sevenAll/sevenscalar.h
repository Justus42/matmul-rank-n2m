#include <bits/stdc++.h>
namespace Scalar { using namespace std; using U=uint64_t;using V=__uint128_t;
int bit(V x){return x>>64?64+63-__builtin_clzll((U)(x>>64)):63-__builtin_clzll((U)x);}
struct B{array<V,72>b{};int r=0;V red(V x)const{for(int j=71;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(V x){while(x){int j=bit(x);if(b[j])x^=b[j];else{b[j]=x;r++;return 1;}}return 0;}};
struct Eq {array<V,80>b{};array<int,80>rhs{};bool add(V x,int y){while(x){int j=bit(x);if(!b[j]){b[j]=x;rhs[j]=y;return 1;}x^=b[j];y^=rhs[j];}return !y;}V lift(V x,int h)const {for(int j=0;j<80;j++)if(b[j]&&((__builtin_parityll((U)(b[j]&x))^__builtin_parityll((U)((b[j]&x)>>64)))^(h?rhs[j]:0)))x^=V(1)<<j;return x;}};
int tn(int p,int x){int z=0;for(int j=0;j<3;j++)if(p>>j&1)z|=x<<(6*j);return z;}
V prod(int p,int q,int x,int y){return V(tn(p,x))|(V(tn(p,y))<<18)|(V(tn(q,x))<<36)|(V(tn(q,y))<<54);}
void pure(B&R,int c,int p,int x){if(c==0){R.add(prod(p,0,x,x));R.add(prod(p,p,x,0));}if(c==1){R.add(prod(0,p,x,x));R.add(prod(p,p,0,x));}if(c==2){R.add(prod(p,0,0,x));R.add(prod(0,p,x,0));}}
struct Graph{int id,e;array<int,6>nat;array<array<int,6>,10>keys;vector<array<int,5>>rows;vector<int>dem;};vector<Graph>G;
struct Lin {int b=0;vector<pair<int,int>>v;}; // affine vector (constant, global bit->vector)
Lin addlin(Lin a,Lin b){a.b^=b.b;a.v.insert(a.v.end(),b.v.begin(),b.v.end());return a;}
Lin tensor(int p,Lin a){a.b=tn(p,a.b);for(auto&[i,x]:a.v)x=tn(p,x);return a;}
bool eqv(Eq&e,const B&Q,const Lin&a){U mask=Q.red(a.b);vector<pair<int,int>>V0;for(auto [i,x]:a.v){int z=Q.red(x);if(z){V0.emplace_back(i,z);mask|=z;}}while(mask){int j=__builtin_ctzll(mask);mask&=mask-1;V v=0;for(auto [i,x]:V0)if(x>>j&1)v^=V(1)<<i;if(!e.add(v,(Q.red(a.b)>>j)&1))return false;}return true;}
int eval(const Lin&a,V x){int z=a.b;for(auto [i,v]:a.v)if(x>>i&1)z^=v;return z;}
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
 array<Lin,10>X,Y;
 for(int i=0;i<10;i++){auto k=g.keys[i];int p=k[0],q=k[1],t[3]={k[2],k[3],k[2]^k[3]},P[3]={p,q,p^q};int off=18+5*i;
 X[i].b=((g.e>>(6+2*i))&1)*32^(h*k[4]);Y[i].b=((g.e>>(7+2*i))&1)*32^(h*k[5]);
 X[i].v={{off,p},{off+1,8},{off+2,16}};Y[i].v={{off,q},{off+3,8},{off+4,16}};
 if(!eqv(eq,W,X[i])||!eqv(eq,W,Y[i]))return 0;
 Lin L[3]={X[i],Y[i],addlin(X[i],Y[i])};
 for(int c=0;c<3;c++){Lin a=tensor(P[c],L[c]);if(t[c]&1)a=addlin(a,tensor(1,nat[c]));if(t[c]&2)a=addlin(a,tensor(2,nat[3+c]));if(!eqv(eq,C[c],a))return 0;}
 }
 V z=eq.lift(0,1);vector<V>K;for(int j=0;j<68;j++)if(!eq.b[j])K.push_back(eq.lift(V(1)<<j,0));
 auto make=[&](V x){vector<V>v;for(int j=0;j<2;j++){int p=1<<j,a=eval(nat[3*j],x),b=eval(nat[3*j+1],x),c=eval(nat[3*j+2],x);v.push_back(prod(0,p,b^c,b));v.push_back(prod(p,0,a,a^c));v.push_back(prod(p,p,a,b));}for(int i=0;i<10;i++)v.push_back(prod(g.keys[i][0],g.keys[i][1],eval(X[i],x),eval(Y[i],x)));return v;};
 auto A=make(z);B R=Base;for(V x:A)R.add(x);for(V k:K){auto B=make(z^k);for(int i=0;i<(int)B.size();i++)R.add(A[i]^B[i]);}
 for(V w:W.b)if(w)for(int p:{1,2,4}){V t=V(tn(p,(int)w));if(R.red((t<<18)|(t<<36)))return 1;}
 if(K.size()>12)return 4;vector<V>opts{z};for(V k:K){int n=opts.size();for(int i=0;i<n;i++)opts.push_back(opts[i]^k);}
 for(V x:opts){B T=Base;for(V v:make(x))T.add(v);if(T.r<5*W.r)continue;bool ok=1;for(V w:W.b)if(w)for(int p:{1,2,4}){V t=V(tn(p,(int)w));if(T.red((t<<18)|(t<<36)))ok=0;}if(ok)return 3;}return 2;
}


Graph g;int Pnt[42][3];long long tested=0,pos=0,large=0;map<tuple<U,int,int,int>,bool> cache;
void init(){ifstream in("seven-scalar.in");in>>g.id>>g.e;for(int&x:g.nat)in>>x;for(auto&x:g.keys)for(int&v:x)in>>v;int n;in>>n;for(int i=0;i<n;i++){int c;in>>c;for(int j=0;j<7;j++){array<int,5>v{c};for(int k=1;k<5;k++)in>>v[k];g.rows.push_back(v);}}int i=0;for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){Pnt[i][0]=p;Pnt[i][1]=q;Pnt[i++][2]=p^q;}}
bool passes(U oris,int sp,int eta,int h){auto key=make_tuple(oris,sp,eta,h);auto it=cache.find(key);if(it!=cache.end())return it->second;tested++;
 B W0;array<B,3>C0;B Base0;set<pair<int,int>>groups;
 for(int i=0;i<42;i++)if(oris>>i&1){int p=Pnt[i][0],q=Pnt[i][1],x=p|8,y=q|16;W0.add(x);W0.add(y);Base0.add(prod(p,q,x,y));groups.insert({0,p});groups.insert({1,q});groups.insert({2,p^q});}
 B er;for(V w:W0.b)if(w)er.add(w&7);if(er.r!=3)return cache[key]=false;
 for(auto[c,p]:groups){int x=p|((c+1)<<3);pure(Base0,c,p,x);C0[c].add(tn(p,x));}
 // first slot at p=4, eta=1; second at sp, eta=0 or 1
 for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int t=0;t<4;t++){
  int x=32|(4*a),y=(eta?32:0)|(sp*b)|(t<<3);
  B W=W0;W.add(x);if(W.red(y))continue;
  auto C=C0;auto Base=Base0;C[2].add(tn(4,x));pure(Base,2,4,x);C[2].add(tn(sp,y));pure(Base,2,sp,y);
  int st=status(g,W,C,Base,x,h);if(st>=3){pos++;large+=st==4;return cache[key]=true;}
 }
 return cache[key]=false;
}
}
