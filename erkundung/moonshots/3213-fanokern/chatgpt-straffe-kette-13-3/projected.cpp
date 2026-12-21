#include <array>
#include <vector>
#include <set>
#include <map>
#include <iostream>
#include <unordered_map>
#include <cstdint>
#include <cassert>
#include <algorithm>
using namespace std;
using U=uint64_t;
struct Space{
 array<U,64> b{}; int d=0;
 U red(U x)const{for(int j=63; j>=0;j--)if(b[j] && ((x>>j)&1))x^=b[j]; return x;}
 bool add(U x){ while(x){int j=63-__builtin_clzll(x);if(!b[j]){b[j]=x;d++;return true;}x^=b[j];}return false;}
 vector<U> vec()const{vector<U> v; for(int j=0;j<64;j++)if(b[j])v.push_back(red(b[j]^(U(1)<<j))^(U(1)<<j));return v;}
};
U T(int p,U x,int q){U t=0; for(int i=0;p;i++,p>>=1)if(p&1)t^=x<<(q*i);return t;}
U Z(int a,int b,int x,int y,int q){return T(a,x,q)^(T(b,y,q)<<(3*q))^(T(a^b,x^y,q)<<(6*q));}
vector<U> ker(const vector<U>&v){ array<U,64> x{},w{};vector<U> ans;for(unsigned i=0;i<v.size();i++){U s=v[i],t=U(1)<<i;while(s){int j=63-__builtin_clzll(s);if(!x[j]){x[j]=s;w[j]=t;break;}s^=x[j];t^=w[j];}if(!s)ans.push_back(t);}return ans;}
vector<U> both(const vector<U>&a,const vector<U>&b){
 vector<U> y=a;y.insert(y.end(),b.begin(),b.end());
 vector<U> l;for(U s:ker(y)){U v=0;for(unsigned i=0;i<a.size();i++)if((s>>i)&1)v^=a[i];l.push_back(v);}
 for(U x:l)assert(x);return l;
}
vector<U> all(const vector<U>&v){vector<U>a{0};for(U z:v){int n=a.size();for(int i=0;i<n;i++)a.push_back(a[i]^z);}return a;}
using A4=array<int,4>; // a,b, right color 0, right color 1
int rkprod(const Space& V,const vector<vector<U>>& raw,int q){
 Space Q;for(int a=1;a<64;a++){vector<U> p;for(auto u:raw[a])p.push_back(V.red(u));for(auto y:ker(p))Q.add(T(a,y,2*q));}return Q.d;
}
array<U,8> analyse(const Space&B,int q,const vector<vector<U>>&raw,int target,int needed=4){
 vector<vector<U>> ims(64);
 for(int a=1;a<64;a++){Space I;for(U u:raw[a])I.add(B.red(u));ims[a]=I.vec();}
 unordered_map<U,int> freq;
 for(int a=1;a<64;a++)for(int b=a+1;b<64;b++)
  for(U w:all(both(ims[a],ims[b])))if(w)freq[w]++;
 array<U,8> C{};C[0]=freq.size();
 for(auto [w,f]:freq)if(f>=needed*(needed-1)/2){
  C[1]++;
  int active=0,om=0;array<int,3> Ys{};
  for(int a=1;a<64;a++){Space I;for(U u:ims[a])I.add(u);if(!I.red(w)){active++;int i=a%8,j=a/8;if(i&&j&&i!=j)om++;else Ys[i==0?0:j==0?1:2]++;}}
  assert(active>=needed);
  bool ok=om>=needed || (om>=needed-1 && active>om) || (om>=needed-2 && *max_element(Ys.begin(),Ys.end())>=2);
  if(ok)C[6]++;
  if(q==4 && !ok)continue;
  Space V=B;assert(V.add(w));
  if(rkprod(V,raw,q)==target){
   C[2]++; if(ok)C[7]++;
   if(*max_element(Ys.begin(),Ys.end())>=2)C[5]++;
   C[3]=max(C[3],U(active));C[4]=max(C[4],U(om));
  }
 }
 return C;
}
int main(int argc,char **argv){
 bool onepure=argc>1 && string(argv[1])=="extra"; int q=onepure?4:argc>1?atoi(argv[1]):3;assert(q==3 || q==4);
 vector<vector<U>> raw(64);
 Space unit;for(int e=0;e<3*q;e++)unit.add(U(1)<<e);
 for(int a=1;a<64;a++){for(int i=0;i<q;i++)raw[a].push_back(Z(a%8,a/8,0,1<<i,q));for(int i=0;i<q;i++)raw[a].push_back(Z(a%8,a/8,1<<i,0,q));}
 assert(rkprod(unit,raw,q)==6*q);
 vector<A4> options;for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)for(int x=0;x<(1<<q);x++)for(int y=0;y<(1<<q);y++)if(x||y)options.push_back({a,b,x,y});
 set<vector<U>> seen; set<vector<U>> pre;
 array<U,8> C{}; U selected=0;
 auto gen=[&](vector<A4> terms){
  Space R;array<Space,3> c;
  for(auto [a,b,x,y]:terms){R.add(x);R.add(y);c[0].add(T(a,x,q));c[1].add(T(b,y,q));c[2].add(T(a^b,x^y,q));}
  if(R.d!=q)return;
  auto ds=array<int,3>{c[0].d,c[1].d,c[2].d};
  auto sorted=ds;sort(sorted.begin(),sorted.end());
  if(q==3 && sorted!=array<int,3>{1,2,2})return;
  if(q==4 && sorted!=array<int,3>{2,2,3} && sorted!=array<int,3>{1,3,3})return;
  Space B;
  for(int z=0;z<3;z++)for(U x:c[z].vec())B.add(x<<(3*q*z));
  assert(B.d==2*q-1);
  selected++;if(!seen.insert(B.vec()).second)return;
  auto t=analyse(B,q,raw,5*q);
  for(int i=0;i<3;i++)C[i]+=t[i];for(int i=3;i<5;i++)C[i]=max(C[i],t[i]); C[5]+=t[5];C[6]+=t[6];C[7]+=t[7];
 };
 if(onepure){
  for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
    array<U,3> color{T(1,1,4),T(2,2,4),T(3,3,4)};
    array<U,3> other{T(a,4,4),T(b,8,4),T(a^b,12,4)};
    Space core;
    for(int c=0;c<3;c++){core.add(color[c]<<(12*c));core.add(other[c]<<(12*c));}
    for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(int y=1;y<16;y++){
      Space B=core;if(!B.add(T(p,y,4)<<(12*c)))continue;selected++;
      if(!seen.insert(B.vec()).second)continue;
      auto t=analyse(B,4,raw,20,5);for(int i=0;i<8;i++)C[i]+=t[i];
    }
  }
 }else if(q==3){
  // First occupied frame: left GL3; right GL_q puts an ordered rank-one
  // pair into one of three forms and a rank-two pair into (1,2).
  for(auto [x,y]:vector<array<int,2>>{{0,1},{1,0},{1,1},{1,2}})
   for(auto t:options)gen({{1,2,x,y},t});
 }else{
  vector<array<int,3>> perms;
  array<int,3> p{0,1,2};do{perms.push_back(p);}while(next_permutation(p.begin(),p.end()));
  auto canon=[&](array<array<int,3>,3> F){
   array<int,6> ans{8,8,8,8,8,8};
   for(auto a:perms)for(auto b:perms){
    array<int,8> M{}; int dim=0;
    array<int,6> key{};int j=0;
    for(int u:a)for(int v:{b[0],b[1]}){
     int x=F[u][v];if(!M[x]){
      for(int y=1;y<8;y++)if(M[y])M[x^y]=M[y]^(1<<dim);
      M[x]=1<<dim++;
     }
     key[j++]=M[x];
    }
    ans=min(ans,key);
   }
   return ans;
  };
  set<array<int,6>> Left;
  for(auto a:options)if(a[2]==1 && a[3]==2)for(auto b:options)if(b[2]==1 && b[3]==2)
   Left.insert(canon({array<int,3>{1,2,3},array<int,3>{a[0],a[1],a[0]^a[1]},array<int,3>{b[0],b[1],b[0]^b[1]}}));
  vector<array<int,6>> Right;
  array<int,6> R{};
  auto rec=[&](auto&&self,int i,int d)->void{
   if(i==6){if(d==4)Right.push_back(R);return;}
   int top=d<4?(1<<d):(1<<d)-1;
   for(int x=1;x<=top;x++){if(i%2 && x==R[i-1])continue; R[i]=x; self(self,i+1,d+(x==(1<<d)));}
  }; rec(rec,0,0);
  cout<<"left orbits="<<Left.size()<<" right reps="<<Right.size()<<endl;
  for(auto l:Left)for(auto r:Right)gen({{l[0],l[1],r[0],r[1]},{l[2],l[3],r[2],r[3]},{l[4],l[5],r[4],r[5]}});
 }
 cout<<"q="<<q<<" selected="<<selected<<" unique B="<<seen.size()<<" sum pair w="<<C[0]<<" sum active threshold="<<C[1]<<" full span="<<C[2]<<" max active="<<C[3]<<" max active omega="<<C[4]<<" two Y same null="<<C[5]<<" pre mix="<<C[6]<<" passed mix="<<C[7]<<endl;
}
