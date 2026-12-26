#include <bits/stdc++.h>
namespace Scalar { using namespace std; using U=uint64_t;using V=__uint128_t;
int bit(V x){return x>>64?64+63-__builtin_clzll((U)(x>>64)):63-__builtin_clzll((U)x);}
struct B{array<V,84>b{};int r=0;V piv=0;V red(V x)const{V y=x&piv;while(y){int j=bit(y);x^=b[j];y=x&piv;}return x;}bool add(V x){x=red(x);if(!x)return 0;int j=bit(x);b[j]=x;piv|=V(1)<<j;r++;return 1;}};
struct Eq {array<V,112>b{};array<int,112>rhs{};bool add(V x,int y){while(x){int j=bit(x);if(!b[j]){b[j]=x;rhs[j]=y;return 1;}x^=b[j];y^=rhs[j];}return !y;}V lift(V x,int h)const {for(int j=0;j<112;j++)if(b[j]&&((__builtin_parityll((U)(b[j]&x))^__builtin_parityll((U)((b[j]&x)>>64)))^(h?rhs[j]:0)))x^=V(1)<<j;return x;}};
int tn(int p,int x){int z=0;for(int j=0;j<3;j++)if(p>>j&1)z|=x<<(7*j);return z;}
V prod(int p,int q,int x,int y){return V(tn(p,x))|(V(tn(p,y))<<21)|(V(tn(q,x))<<42)|(V(tn(q,y))<<63);}
void pure(B&R,int c,int p,int x){if(c==0){R.add(prod(p,0,x,x));R.add(prod(p,p,x,0));}if(c==1){R.add(prod(0,p,x,x));R.add(prod(p,p,0,x));}if(c==2){R.add(prod(p,0,0,x));R.add(prod(0,p,x,0));}}
struct Graph{int id,e;array<int,6>nat;vector<array<int,6>>keys;vector<array<int,5>>rows;vector<int>dem;};vector<Graph>G;
struct Lin {int b=0;vector<pair<int,int>>v;}; // affine vector (constant, global bit->vector)
Lin addlin(Lin a,Lin b){a.b^=b.b;a.v.insert(a.v.end(),b.v.begin(),b.v.end());return a;}
Lin tensor(int p,Lin a){a.b=tn(p,a.b);for(auto&[i,x]:a.v)x=tn(p,x);return a;}
bool eqv(Eq&e,const B&Q,const Lin&a){U mask=Q.red(a.b);vector<pair<int,int>>V0;for(auto [i,x]:a.v){int z=Q.red(x);if(z){V0.emplace_back(i,z);mask|=z;}}while(mask){int j=__builtin_ctzll(mask);mask&=mask-1;V v=0;for(auto [i,x]:V0)if(x>>j&1)v^=V(1)<<i;if(!e.add(v,(Q.red(a.b)>>j)&1))return false;}return true;}
int eval(const Lin&a,V x){int z=a.b;for(auto [i,v]:a.v)if(x>>i&1)z^=v;return z;}
int status(const Graph&g,const B&W,const array<B,3>&C,const B&Base,int slot,int h,int def=0,int delta=0,const vector<int>&db={}){
 if(Base.r+6+(int)g.keys.size()<5*W.r)return 2;
 Eq eq;int offD=18+5*(int)g.keys.size();auto extra=[&](Lin&a,int i){ if(delta>>i&1)a.b^=64;for(int j=0;j<(int)db.size();j++)if(db[j]>>i&1)a.v.push_back({offD+j,64});};Lin nat[6];for(int c=0;c<6;c++){nat[c].b=((g.e>>c)&1)*32^(h*g.nat[c]);nat[c].v={{3*c,c<3?1:2},{3*c+1,8},{3*c+2,16}};extra(nat[c],c);if(!eqv(eq,W,nat[c]))return 0;}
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
 vector<Lin>X(g.keys.size()),Y(g.keys.size());
 for(int i=0;i<(int)g.keys.size();i++){auto k=g.keys[i];int p=k[0],q=k[1],t[3]={k[2],k[3],k[2]^k[3]},P[3]={p,q,p^q};int off=18+5*i;
 X[i].b=((g.e>>(6+2*i))&1)*32^(h*k[4]);Y[i].b=((g.e>>(7+2*i))&1)*32^(h*k[5]);
 X[i].v={{off,p},{off+1,8},{off+2,16}};Y[i].v={{off,q},{off+3,8},{off+4,16}};
 extra(X[i],6+2*i);extra(Y[i],7+2*i);if(!eqv(eq,W,X[i])||!eqv(eq,W,Y[i]))return 0;
 Lin L[3]={X[i],Y[i],addlin(X[i],Y[i])};
 for(int c=0;c<3;c++){Lin a=tensor(P[c],L[c]);if(t[c]&1)a=addlin(a,tensor(1,nat[c]));if(t[c]&2)a=addlin(a,tensor(2,nat[3+c]));if(!eqv(eq,C[c],a))return 0;}
 }
 V z=eq.lift(0,1);vector<V>K;for(int j=0;j<offD+(int)db.size();j++)if(!eq.b[j])K.push_back(eq.lift(V(1)<<j,0));
 auto make=[&](V x){vector<V>v;for(int j=0;j<2;j++){int p=1<<j,a=eval(nat[3*j],x),b=eval(nat[3*j+1],x),c=eval(nat[3*j+2],x);v.push_back(prod(0,p,b^c,b));v.push_back(prod(p,0,a,a^c));v.push_back(prod(p,p,a,b));}for(int i=0;i<(int)g.keys.size();i++)v.push_back(prod(g.keys[i][0],g.keys[i][1],eval(X[i],x),eval(Y[i],x)));return v;};
 auto A=make(z);B R=Base;for(V x:A)R.add(x);for(V k:K){auto B=make(z^k);for(int i=0;i<(int)B.size();i++)R.add(A[i]^B[i]);}
 for(V w:W.b)if(w)for(int p:{1,2,4}){V t=V(tn(p,(int)w));if(R.red((t<<21)|(t<<42)))return 1;}
 if(K.size()>8)return 4;vector<V>opts{z};for(V k:K){int n=opts.size();for(int i=0;i<n;i++)opts.push_back(opts[i]^k);}
 for(V x:opts){B T=Base;for(V v:make(x))T.add(v);if(T.r<5*W.r)continue;bool ok=1;for(V w:W.b)if(w)for(int p:{1,2,4}){V t=V(tn(p,(int)w));if(T.red((t<<21)|(t<<42)))ok=0;}if(ok)return 3;}return 2;
}



}
