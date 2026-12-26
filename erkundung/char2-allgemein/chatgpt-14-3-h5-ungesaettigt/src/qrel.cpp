#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <functional>
#include <map>
#include <cstdint>
#include <cassert>
using namespace std;using U=__uint128_t;using V=uint64_t;
struct B{array<U,128>b{};int r=0;bool add(U x){while(x){int i= (x>>64)?64+__builtin_ctzll((V)(x>>64)):__builtin_ctzll((V)x); if(!b[i]){b[i]=x;r++;return true;}x^=b[i];}return false;}U red(U x)const{for(int i=0;i<128;i++)if((x>>i&1)&&b[i])x^=b[i];return x;}};
struct BV{array<V,64>b{};int r=0;bool add(V x){while(x){int i=__builtin_ctzll(x);if(!b[i]){b[i]=x;r++;return true;}x^=b[i];}return false;}V red(V x)const{while(x){int i=__builtin_ctzll(x);if(!b[i])return x;x^=b[i];}return 0;}};
V ten(int p,V x,int d){V z=0;for(int j=0;j<3;j++)if(p>>j&1)z|=x<<(j*d);return z;}
V prod(int p,int q,V x,V y,int d){return ten(p,x,d)|(ten(p,y,d)<<(3*d))|(ten(q,x,d)<<(6*d))|(ten(q,y,d)<<(9*d));}
vector<V> pairprod(int c,int p,int v,int d){if(c==0)return {prod(p,0,v,v,d),prod(p,p,v,0,d)};if(c==1)return {prod(0,p,v,v,d),prod(p,p,0,v,d)};return {prod(p,0,0,v,d),prod(0,p,v,0,d)};}
struct Key{int p,q,a;};struct Row{int id,P,Q,d,lim,sur;array<int,3>ext;vector<Key>keys;};
vector<V> terms(const Row& R,U z){int d=R.d;V mask=(1<<d)-1;auto get=[&](int i){return (V)(z>>(i*d))&mask;};V r0=get(0),r1=get(1),r2=get(2),s0=get(3),s1=get(4);vector<V>T={prod(0,R.P,r1^r2,r1,d),prod(R.P,0,r0,r0^r2,d),prod(R.P,R.P,r0,r1,d),prod(R.Q,R.Q,s0,s1,d)};for(int j=0;j<(int)R.keys.size();j++)T.push_back(prod(R.keys[j].p,R.keys[j].q,get(5+2*j),get(6+2*j),d));return T;}
int par(U x){return __builtin_parityll((V)x)^__builtin_parityll((V)(x>>64));}
map<string,long long>ct;long long MAXENUM=32768;bool pass=false,lim=false;vector<int>Wpoint;int Wrel;U Wsol;
void check(const Row& R,vector<int> C,vector<int> P,vector<int> X,int rel){int d=R.d,nv=(5+2*R.keys.size())*d;array<BV,3>bc{};BV pairs;vector<V>target;for(int p:{1,2,4})for(int i=0;i<d;i++){V t=ten(p,1<<i,d);target.push_back((t<<(3*d))|(t<<(6*d)));}for(int i=0;i<(int)C.size();i++){bc[C[i]].add(ten(P[i],X[i],d));for(V v:pairprod(C[i],P[i],X[i],d))pairs.add(v);}
 B eq;V mask=(1<<d)-1;
 // quotient equation contributions: for each variable coordinate, residual modulo pure B_c.
 // BV.red stops at first nonpivot; for quotient need full reduction, use explicit remainder.
 auto rem=[&](int c,V v){for(int i=0;i<3*d;i++)if((v>>i&1)&&bc[c].b[i])v^=bc[c].b[i];return v;};
 for(int j=0;j<(int)R.keys.size();j++){auto K=R.keys[j];int ps[3]={K.p,K.q,K.p^K.q};int a=K.a;int lab[3]={(a&1)^((a>>2)*2),((a>>1)&1)^((a>>2)*2),(a&1)^((a>>1)&1)};
  for(int c=0;c<3;c++){array<U,12>rs{};auto put=[&](int var,int p){for(int i=0;i<d;i++){V v=rem(c,ten(p,1<<i,d));while(v){int l=__builtin_ctzll(v);rs[l]^=U(1)<<(var*d+i);v&=v-1;}}};
   if(c!=1)put(5+2*j,ps[c]);if(c!=0)put(6+2*j,ps[c]);if(lab[c]&1)put(c,R.P);if(lab[c]&2){assert(c<2);put(3+c,R.Q);}for(U row:rs)if(row)eq.add(row);
  }}
 vector<U>ker;for(int j=0;j<nv;j++)if(!eq.b[j]){U z=U(1)<<j;for(int i=nv-1;i>=0;i--)if(eq.b[i]&&par(eq.b[i]&z))z^=U(1)<<i;ker.push_back(z);}assert((int)ker.size()==nv-eq.r);
 BV upper=pairs;for(U z:ker)for(V t:terms(R,z))upper.add(t);for(V t:target)if(upper.red(t)){ct["upper-out"]++;return;}
 ct["upper-pass"]++;
 if(ker.size()>20){lim=true;ct["kernel-limit"]++;return;}long long count=1LL<<ker.size();if(count>MAXENUM){lim=true;ct["kernel-limit"]++;return;}
 vector<vector<V>> tt;for(U z:ker)tt.push_back(terms(R,z));vector<V>ts(4+R.keys.size());U state=0;for(long long j=0;j<count;j++){if(j){int i=__builtin_ctzll(j);for(int t=0;t<(int)ts.size();t++)ts[t]^=tt[i][t];state^=ker[i];}BV H=pairs;for(V t:ts)H.add(t);ct["brent-tested"]++;if(H.r>R.lim)continue;bool ok=true;for(V t:target)if(H.red(t)){ok=false;break;}if(ok){pass=true;Wpoint=P;Wrel=rel;Wsol=state;return;}}
 ct["full-out"]++;
}
int main(){Row R;while(cin>>R.id>>R.P>>R.Q>>R.d>>R.lim>>R.sur>>R.ext[0]>>R.ext[1]>>R.ext[2]){int n;cin>>n;R.keys.resize(n);for(auto&k:R.keys)cin>>k.p>>k.q>>k.a;ct.clear();pass=lim=false;vector<int>C;for(int c=0;c<3;c++)for(int j=0;j<R.ext[c];j++)C.push_back(c);int s=C.size();assert(s==R.d+1&&R.d<=4);for(int rel=1;rel<(1<<s)&&!pass;rel++){if(R.sur>=0){bool ok=true;for(int i=0;i<s;i++)if((rel>>i&1)&&C[i]!=R.sur)ok=false;if(!ok)continue;}int pivot=__builtin_ctz(rel);vector<int>X(s);int z=0;for(int i=0;i<s;i++)if(i!=pivot)X[i]=1<<z++;for(int i=0;i<s;i++)if(i!=pivot&&(rel>>i&1))X[pivot]^=X[i];vector<int>P(s);function<void(int)>rec=[&](int j){if(pass)return;if(j==s){ct["orientation"]++;check(R,C,P,X,rel);return;}int low=1;if(j&&C[j]==C[j-1]&&((rel>>j&1)==(rel>>(j-1)&1)))low=P[j-1];for(int p=low;p<8&&!pass;p++){P[j]=p;rec(j+1);}};rec(0);}
 cout<<R.id<<" "<<(pass?"pass":lim?"limit":"out");for(auto&[s,v]:ct)cout<<" "<<s<<"="<<v;if(pass){cout<<" witness="<<Wrel<<":";for(int p:Wpoint)cout<<p;cout<<":"<<(V)(Wsol>>64)<<":"<<(V)Wsol;}cout<<"\n"<<flush;}}
