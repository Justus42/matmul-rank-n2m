#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct S {
 array<U,64>b{};int d=0;
 bool add(U x){while(x){int h=63-__builtin_clzll(x);if(b[h])x^=b[h];else{b[h]=x;++d;return 1;}}return 0;}
 U rem(U x)const{for(int j=63;j>=0;--j)if(x>>j&1)x^=b[j];return x;}
 vector<U> vec()const{vector<U> v;for(int j=0;j<64;++j)if(b[j])v.push_back(rem(b[j]^(U(1)<<j))^(U(1)<<j));return v;}
};
static inline U T(int a,U x,int q){U z=0;for(int i=0;i<3;i++)if(a>>i&1)z|=x<<(i*q);return z;}
U path(int A,int x,int y,int q){int a=A&7,b=A>>3;return T(a,x,q)|(T(b,y,q)<<(3*q))|(T(a^b,x^y,q)<<(6*q));}
vector<U> ker(const vector<U>&V){
 U v[64]={},b[64]={};vector<U> out;
 for(int i=0;i<int(V.size());i++){
  U x=V[i],u=1ULL<<i;
  while(x){int h=63-__builtin_clzll(x);if(v[h]){x^=v[h];u^=b[h];}else{v[h]=x;b[h]=u;break;}}
  if(!x)out.push_back(u);
 }
 return out;
}
vector<U> meet(const vector<U>&a,const vector<U>&b){
 vector<U> v=a,r;v.insert(v.end(),b.begin(),b.end());
 for(U x:ker(v)){U y=0;for(int i=0;i<int(a.size());++i)if(x>>i&1)y^=a[i];assert(y);r.push_back(y);}
 return r;
}
int pr(const S&V,const vector<vector<U>>&raw,int q){
 S B;
 for(int a=1;a<64;++a){
  vector<U> v;for(U x:raw[a])v.push_back(V.rem(x));
  for(U y:ker(v))B.add(T(a&7,y,2*q)|(T(a>>3,y,2*q)<<(6*q)));
 }
 return B.d;
}
using Pattern=vector<int>;
vector<Pattern> shapes(int mode,int k){
 if(mode==1){
  Pattern out{1}; // Y shape: c=0 fixed point 1, d=1 null
  for(int q=2;q<8;++q)if(k==9||q!=2)out.push_back(1|(q<<3));
  assert(int(out.size())==16-k);
  return {out};
 }
 // Color order: inactive 7 first, active 8 and 9 second and third.
 vector<array<int,8>> G;
 for(int i=1;i<8;i++)for(int j=1;j<8;j++)if(j!=i)for(int l=1;l<8;l++)if(l!=i&&l!=j&&l!=(i^j))
 G.push_back({0,i,j,i^j,l,l^i,l^j,l^i^j});
 set<Pattern> out;
 for(int a=1;a<8;++a)for(int b=a+1;b<8;++b)
 for(int c=1;c<8;++c)for(int d=c+1;d<8;++d)for(int e=d+1;e<8;++e){
  if(!(a==c||a==d||a==e||b==c||b==d||b==e))continue;
  Pattern low(6,64);
  for(auto M:G){
   Pattern L;
   for(int P:{a,b})for(int Q:{c,d,e})L.push_back(M[P^Q]|(M[P]<<3));
   sort(L.begin(),L.end());low=min(low,L);
  }
  out.insert(low);
 }
 return vector<Pattern>(out.begin(),out.end());
}
int main(int argc,char**argv){
 assert(argc>=7);
 int q=atoi(argv[1]), mode=atoi(argv[2]), k=atoi(argv[3]),target=q==1?6:q==2?11:15;
 int rb[3]={atoi(argv[4]),atoi(argv[5]),atoi(argv[6])}, tot=rb[0]+rb[1]+rb[2];
 assert(tot==target-3*q-1);
 auto pats=shapes(mode,k);
 vector<vector<U>> raw(64);
 for(int a=1;a<64;++a)for(int j=0;j<2*q;++j)raw[a].push_back(path(a,j<q?1<<j:0,j>=q?1<<(j-q):0,q));
 vector<array<int,8>> G;
 if(q==1)G.push_back({0,1});
 if(q==2)for(int a=1;a<4;a++)for(int b=1;b<4;b++)if(a!=b)G.push_back({0,a,b,a^b});
 if(q==3)for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)for(int c=1;c<8;c++)if(c!=a&&c!=b&&c!=(a^b))G.push_back({0,a,b,a^b,c,a^c,b^c,a^b^c});
 auto unpack=[&](U x,int d){vector<U> v;for(int i=0;i<d;++i){v.push_back(x&((1<<(3*q))-1));x>>=3*q;}return v;};
 auto pack=[&](const S&R){U k=0;int i=0;for(U x:R.vec())k|=x<<(i++*3*q);return k;};
 int mx=max({rb[0],rb[1],rb[2]});
 vector<vector<U>> Q(mx+1);
 Q[0]={0};vector<U> pure;
 for(int p=1;p<8;++p)for(int x=1;x<(1<<q);++x)pure.push_back(T(p,x,q));
 for(int d=1;d<=mx;++d){
  unordered_set<U> seen;
  for(U w:Q[d-1]){
   S R;for(U u:unpack(w,d-1))R.add(u);
   for(U x:pure){auto B=R;if(B.add(x))seen.insert(pack(B));}
  }
  Q[d]=vector<U>(seen.begin(),seen.end());sort(Q[d].begin(),Q[d].end());
 }
 // Normalize the most expensive component under GL(right), which fixes all left forms.
 int c=int(max_element(rb,rb+3)-rb);
 vector<U> reps;
 for(U u:Q[rb[c]]){
  auto R=unpack(u,rb[c]);bool ok=true;
  for(auto g:G){
   S H;for(U x:R){U y=0;for(int j=0;j<3;++j)y|=U(g[(x>>(q*j))&((1<<q)-1)])<<(q*j);H.add(y);}
   if(pack(H)<u){ok=false;break;}
  }
  if(ok)reps.push_back(u);
 }
 auto pool=[&](int i)->const vector<U>&{return i==c?reps:Q[rb[i]];};
 long long nB=0,nW=0,nGood=0;
 for(U u:pool(0))for(U v:pool(1))for(U w:pool(2)){
  ++nB;S B;
  for(auto [h,p]:vector<pair<int,U>>{{0,u},{1,v},{2,w}})
   for(U z:unpack(p,rb[h]))B.add(z<<(h*3*q));
  unordered_set<U> N;
  for(auto&P:pats){
   vector<U>I;bool first=true;
   // Early low image dimensions pay; no heuristic deletion.
   vector<vector<U>> J;
   for(int a:P){S R;for(U z:raw[a])R.add(B.rem(z));J.push_back(R.vec());}
   sort(J.begin(),J.end(),[](auto&x,auto&y){return x.size()<y.size();});
   for(auto&R:J){if(first){I=R;first=false;}else I=meet(I,R);if(I.empty())break;}
   vector<U>M{0};for(U z:I){int m=M.size();for(int i=0;i<m;i++)M.push_back(M[i]^z);}
   N.insert(M.begin()+1,M.end());
  }
  nW+=N.size();
  for(U x:N){auto V=B;assert(V.add(x));if(pr(V,raw,q)==target)++nGood;}
 }
 cout<<q<<" "<<mode<<" "<<k<<" "<<rb[0]<<" "<<rb[1]<<" "<<rb[2]<<" patterns "<<pats.size()<<" B "<<nB<<" w "<<nW<<" voll "<<nGood<<" pool";
 for(auto&v:Q)cout<<" "<<v.size();
 cout<<endl;
}
