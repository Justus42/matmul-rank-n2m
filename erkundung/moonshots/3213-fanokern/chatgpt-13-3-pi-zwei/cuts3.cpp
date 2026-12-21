#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct E{array<U,40>b{};int r=0;
 U red(U x)const{for(int j=39;j>=0;--j)if((x>>j&1)&&b[j])x^=b[j];return x;}
 void add(U x){for(;x;){int j=63-__builtin_clzll(x);if(b[j])x^=b[j];else{b[j]=x;++r;return;}}}
};
U ten(int p,int x){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z|=U(x)<<(3*i);return z;}
U pf(int p,int q,int x,int y){return ten(p,x)|(ten(q,y)<<9)|(ten(p^q,x^y)<<18);}
U si(int p,int q,int x,int y){return ten(p,x)|(ten(p,y)<<9)|(ten(q,x)<<18)|(ten(q,y)<<27);}
using C=array<int,4>; // full RREF, nonzero rows then zero padding
C canon(const vector<U>&V){
 E B; for(auto v:V) B.add(v);
 C a{}; for(int j=0,k=0;j<9;j++)if(B.b[j]){
    U x=B.b[j];for(int i=j-1;i>=0;i--)if((x>>i&1)&&B.b[i])x^=B.b[i];
    a[k++]=x;
 }return a;
}
int tx(int v,int i,int j,int right){
 if(!right)return v^(((v>>(3*j))&7)<<(3*i));
 int y=0;for(int k=0;k<3;k++){
  int x=v>>(3*k)&7;y|=(x^((x>>j&1)<<i))<<(3*k);
 }return y;
}
vector<C> orbit_reps(int s){
 vector<int>P;for(int a=1;a<8;++a)for(int b=1;b<8;++b)P.push_back(ten(a,b));
 vector<C> out;
 set<C>D;vector<U> v;
 auto rec=[&](auto&&self,int lo)->void{
  if(int(v.size())<s){for(int i=lo;i<int(P.size());++i){v.push_back(P[i]);self(self,i+1);v.pop_back();}return;}
  auto c=canon(v);if(!c[s-1]||!D.insert(c).second)return;
  out.push_back(c);vector<C> q={c};
  for(size_t k=0;k<q.size();k++){
   const C T=q[k];
   for(int r:{0,1})for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j){
     vector<U>x;for(int k=0;k<s;k++)x.push_back(tx(T[k],i,j,r));
     C u=canon(x);if(D.insert(u).second)q.push_back(u);
   }
  }
 };rec(rec,0);return out;
}
vector<C> allspaces(int s){
 if(!s)return {C{}};
 vector<int>P;for(int a=1;a<8;++a)for(int b=1;b<8;++b)P.push_back(ten(a,b));
 set<C>D;
 if(s==1)for(int a:P)D.insert(C{a,0,0,0});
 else if(s==2){for(int a:P)for(int b:P)if(a<b)D.insert(canon({(U)a,(U)b}));}
 else abort();
 return vector<C>(D.begin(),D.end());
}
struct D{uint64_t ls=0;vector<U>T;};
U mask=0; uint64_t pre=0,full=0,bspaces=0; map<int,U> hist;
void test(C a,C b,C c){
 E B;
 for(U x:a)B.add(x);for(U x:b)B.add(x<<9);for(U x:c)B.add(x<<18);
 assert(B.r==4);
 for(int r=1;r<8;r++){ E w;for(unsigned c=0;c<3;c++)for(int i:{1,2,4})w.add(B.red(ten(i,r)<<(9*c)));if(w.r<8)return;}
 // f'_1 <=1 here: width-3 projected product span has rank 15 and
 // cutting to width 2 leaves rank >=11, losing 3+f'_1.
 ++bspaces; E I;
 unordered_map<U,D>M;M.reserve(8000);
 for(int l=1;l<64;l++){
  int a=l&7,b=l>>3;
  for(int x=0;x<8;x++)for(int y=0;y<8;y++)if(x||y){
   U u=B.red(pf(a,b,x,y)),t=si(a,b,x,y);
   if(u){D &d=M[u];d.ls|=U(1)<<l;d.T.push_back(t);}else I.add(t);
  }
 }
 vector<U>Z;for(auto &[u,d]:M)Z.push_back(u);
 vector<U> heavy;for(U u:Z)if(__builtin_popcountll(M[u].ls)>=3)heavy.push_back(u);
 for(U u:heavy)for(U v:Z){
  if(v==u)continue;
  U w=u^v;
  auto it=M.find(w);
  U z=M[u].ls,t=M[v].ls,h=it==M.end()?0:it->second.ls;
  if((__builtin_popcountll(t)>=3&&v<u)||(__builtin_popcountll(h)>=3&&w<u))continue;
  if(it!=M.end()&&w<v)continue;
  if(__builtin_popcountll(z)+__builtin_popcountll(t)+__builtin_popcountll(h)<8)continue;
  if(__builtin_popcountll(z&mask)+__builtin_popcountll(t&mask)+__builtin_popcountll(h&mask)<5)continue;
  ++pre;
  E S=I;for(U v:M[u].T)S.add(v);for(U v:M[v].T)S.add(v);
  if(it!=M.end())for(U v:it->second.T)S.add(v);
  assert(S.r<=15);
  ++hist[S.r];if(S.r==15)++full;
 }
}
int main(){
 for(int l=1;l<64;l++)if((l&7)&&(l>>3)&&((l&7)!=(l>>3)))mask|=U(1)<<l;
 for(auto tt:vector<array<int,3>>{{4,0,0},{3,1,0},{2,2,0},{2,1,1}}){
  auto L=orbit_reps(tt[0]),M=allspaces(tt[1]),N=allspaces(tt[2]);
  bspaces=pre=full=0;hist.clear();
  for(auto a:L)for(auto b:M)for(auto c:N){
    if(tt[1]==tt[2]&&b>c)continue;
    test(a,b,c);
  }
  cout<<tt[0]<<tt[1]<<tt[2]<<" rep="<<L.size()<<" B="<<bspaces<<" paar="<<pre<<" voll="<<full<<" Rang:";
  for(auto [r,c]:hist)cout<<" "<<r<<":"<<c;cout<<endl;
 }
}
