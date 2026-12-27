#pragma once
#include "coupled.h"
using VV=vector<V>;
#ifdef __PCLMUL__
#include <wmmintrin.h>
#endif
U mul64(U a,U b){
#ifdef __PCLMUL__
 __m128i A=_mm_set_epi64x(0,a),B=_mm_set_epi64x(0,b),C=_mm_clmulepi64_si128(A,B,0);U lo=(U)_mm_cvtsi128_si64(C),hi=(U)_mm_cvtsi128_si64(_mm_srli_si128(C,8));
 // x^64 = x^4+x^3+x+1. reduce high by multiplying 27; overflow <=4 bits
 __uint128_t v=(__uint128_t)hi^((__uint128_t)hi<<1)^((__uint128_t)hi<<3)^((__uint128_t)hi<<4);
 U h=(U)(v>>64);return lo^(U)v^h^(h<<1)^(h<<3)^(h<<4);
#else
 U out=0;while(b){if(b&1)out^=a;b>>=1;bool h=a>>63;a<<=1;if(h)a^=27;}return out;
#endif
}
U inv64(U x){assert(x);U y=x;for(int i=1;i<63;i++)y=mul64(mul64(y,y),x);return mul64(y,y);}
int rank64(vector<vector<U>> rows,int n){
 vector<vector<U>> B(n);int r=0;for(auto v:rows)for(int j=0;j<n;j++)if(v[j]){if(B[j].empty()){U inv=inv64(v[j]);for(int k=j;k<n;k++)v[k]=mul64(v[k],inv);B[j]=v;r++;break;}U c=v[j];for(int k=j;k<n;k++)v[k]^=mul64(c,B[j][k]);}return r;
}
using FV=vector<U>;
struct FSpan {vector<FV>B;int rank=0;FSpan(int n=54):B(n){}; FV reduce(FV v)const{for(size_t j=0;j<v.size();j++)if(v[j]&&!B[j].empty()){U c=v[j];for(size_t k=j;k<v.size();k++)v[k]^=mul64(c,B[j][k]);}return v;}
 void add(FV v){for(size_t j=0;j<v.size();j++)if(v[j]){if(B[j].empty()){U inv=inv64(v[j]);for(size_t k=j;k<v.size();k++)v[k]=mul64(v[k],inv);B[j]=v;rank++;return;}U c=v[j];for(size_t k=j;k<v.size();k++)v[k]^=mul64(c,B[j][k]);}}
};
FV evpath(int p,U b){FV v(54);for(int j=0;j<18;j++){U w=(b>>j&1)^((b>>(18+j)&1)<<1);for(int i=0;i<3;i++)if(p>>i&1)v[i*18+j]=w;}return v;}

vector<V> vecs(const Big&B){VV v;for(auto x:B.a)if(!zero(x))v.push_back(x);return v;}
void add(Big&b,const VV&v){for(auto x:v)b.add(x);}
U emb(int p,U eta){U x=0;for(int i=0;i<3;i++)if(p>>i&1)x|=eta<<(6*i);return x;}
int dim(U mask){return __builtin_ctzll(__builtin_popcountll(mask));}
vector<U> maskbasis(U mask){Bin b(6);vector<U>v;for(int x=1;x<64;x++)if(mask>>x&1){int r=b.rank();b.add(x);if(b.rank()>r)v.push_back(x);}return v;}
vector<U> elems(vector<U> bs){vector<U> v{0};for(U b:bs){int n=v.size();for(int i=0;i<n;i++)v.push_back(v[i]^b);}return v;}
U space(vector<U> bs){U m=0;for(U x:elems(bs))m|=1ull<<x;return m;}
vector<U> subspaces(U whole,int deficiency){set<U> S{1};int d=dim(whole)-deficiency;for(int j=0;j<d;j++){set<U>N;for(U s:S)for(int x=1;x<64;x++)if((whole>>x&1)&&!(s>>x&1)){U t=s;for(int i=0;i<64;i++)if(s>>i&1)t|=1ull<<(i^x);N.insert(t);}S=move(N);}return {S.begin(),S.end()};}
struct Cut {array<U,8> L;array<int,8> extra;};
struct Local {VV Y,E;vector<FV> paths;vector<U> reps;int ei,wi;};
struct Cand{V P,E;int xi;};
// Exact two-dimensional sign hull; returns a positive necessary test, not factors.
struct Tester{vector<Cand> OM;VV goals;vector<int>S;long long tests=0;
 bool operator()(const Big&Y,const Big&EY,int u){tests++;map<V,VV> groups;Big base=Y;for(auto c:OM){V v=red(c.E,EY);v[3]^=c.xi;if(zero(v))base.add(c.P);else groups[v].push_back(c.P);}Big goal;for(V g:goals)goal.add(red(g,base));VV gv=vecs(goal);vector<V> keys;vector<VV> G;map<V,int> idx;
 for(auto &[v,ps]:groups){Big B;for(V p:ps){p=red(p,base);p[3]^=1ull<<24;B.add(p);}idx[v]=keys.size();keys.push_back(v);G.push_back(vecs(B));}
 auto ck=[&](int i,int j,int k){if(G[i].size()+(j>=0?G[j].size():0)+(k>=0?G[k].size():0)<gv.size())return false;vector<int> s{sigxi(keys[i])};if(j>=0)s.push_back(sigxi(keys[j]));if(subspace(s)!=S)return false;Big B;int ids[3]={i,j,k};for(int c=0;c<3;c++)if(ids[c]>=0)for(V v:G[ids[c]]){bool bit=v[3]>>24&1;v[3]&=~(1ull<<24);if(bit)v[3]^=U(c+1)<<24;B.add(v);}for(auto v:gv)if(!B.has(v))return false;return true;};
 for(int i=0;i<(int)keys.size();i++)if(sigxi(keys[i])){if(ck(i,-1,-1))return true;if(u==2)for(int j=0;j<(int)keys.size();j++)if(i!=j){if(sigxi(keys[j])&&j<i)continue;V v=keys[i]^keys[j];int k=idx.count(v)?idx[v]:-1;if(ck(i,j,k))return true;}}return false;}
};
struct Mark {int B,r,u,eps;vector<U>T;vector<int>S;array<U,8>wp{},L{};array<vector<U>,8> right;};
Mark parse(string line,int r,int u,int epsilon){Mark C{};C.r=r;C.u=u;C.eps=epsilon;istringstream is(line);string tag,sep,wd;int l,W,gap,k,xx;is>>tag>>C.B>>l>>W>>gap>>k;assert(tag=="PASS");C.S.resize(k);for(int&x:C.S)is>>x;is>>sep;assert(sep=="|");C.T.resize(18-r);for(U&t:C.T)is>>t;is>>wd>>xx>>wd>>xx>>wd>>xx>>wd;assert(wd=="wp");for(int p=1;p<8;p++){is>>C.wp[p];Bin L(6);for(U t:C.T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);}C.L[p]=space(L.ker());C.right[p]=local(p,C.T);}return C;}
// all shifted right vectors in the local coefficient quotient by the pure cut.
vector<U> localquot(const Mark&C,int p,U mask){Bin B(36);for(U x:maskbasis(mask)){B.add(emb(p,x));B.add(emb(p,x)<<18);}auto rem=[&](U x){for(int i=35;i>=0;i--)if(B.a[i]&&(x>>i&1))x^=B.a[i];return x;};set<U> q;for(U b:elems(C.right[p]))if(C.wp[p]>>ylabel(p,b)&1)q.insert(rem(b));return {q.begin(),q.end()};}
void putpair(Big&Y,Big&E,int p,U b){for(int c=1;c<=3;c++){int a=(c&1?p:0)|(c&2?p<<3:0);Y.add(prod(a,b));E.add(eps(a,b));}}
// In saturated local configurations, choose a linear polynomial section of w modulo the pure cut.
// This also applies at ordinary p, w=0. At an unsaturated point relax all allowed polys.
vector<Local> options(const Mark&C,int p,U mask,int e,bool full,const FSpan &others,int global){
 int w=dim(C.wp[p]);Big Y,E;vector<FV> basepaths;for(U lab:maskbasis(mask)){U x=emb(p,lab);putpair(Y,E,p,x);putpair(Y,E,p,x<<18);basepaths.push_back(evpath(p,x));}auto mk=[&](Big&YY,Big&EE,vector<U> vreps)->vector<Local>{auto paths=basepaths;for(U b:vreps)paths.push_back(evpath(p,b));FSpan loc,all=others;for(auto v:paths){loc.add(v);all.add(v);}if(loc.rank!=dim(mask)+e||all.rank<global)return {};return {{vecs(YY),vecs(EE),paths,vreps,e,w}};};if(e==0)return mk(Y,E,{});
 vector<U> q=localquot(C,p,mask);vector<Local> out;
 if(full){for(U b:q)putpair(Y,E,p,b);return mk(Y,E,q);}
 // Quotient of the common polynomial right space by L'_p tensored with P_1.
 // Each exceptional block has ONE representative modulo that space, including triples.
 // Therefore an e-dimensional subspace of the quotient contains all of them.
 Bin QB(36);vector<U> qb;for(U b:q){int d=QB.rank();QB.add(b);if(QB.rank()>d)qb.push_back(b);}int d=qb.size();assert(d<=7);if(e>d)return {}; // actual generic independence requires e independent
 auto lv=elems(qb);set<vector<U>> subs;vector<U> cur;
 auto rec=[&](auto&&self,int start,int left)->void{if(!left){Bin H(d);for(U v:cur)H.add(v);if(H.rank()!=e)return;for(int i=0;i<d;i++)if(H.a[i])for(int j=0;j<i;j++)if(H.a[j]&&(H.a[i]>>j&1))H.a[i]^=H.a[j];if(!subs.insert(H.a).second)return;
  Bin W(3);Big YY=Y,EE=E;vector<U> reps;for(U v:H.a)if(v){U b=lv[v];W.add(ylabel(p,b));putpair(YY,EE,p,b);reps.push_back(b);}if(W.rank()!=w)return;auto z=mk(YY,EE,reps);out.insert(out.end(),z.begin(),z.end());return;}
  for(int x=start;x<(1<<d);x++){cur.push_back(x);self(self,x+1,left-1);cur.pop_back();}};rec(rec,1,e);return out;
}
