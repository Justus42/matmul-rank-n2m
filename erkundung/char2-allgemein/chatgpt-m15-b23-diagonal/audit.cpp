#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <tuple>
using namespace std;
using U=uint64_t;
struct B {
  array<U,3> w{};
  B& operator^=(const B& b){for(int i=0;i<3;i++)w[i]^=b.w[i];return *this;}
  bool zero()const{return !(w[0]|w[1]|w[2]);}
  int top()const{for(int i=2;i>=0;i--)if(w[i])return 64*i+63-__builtin_clzll(w[i]);return -1;}
  void set(int i){w[i/64]|=1ULL<<(i%64);}
};
struct Space {
  array<B,144> d{};
  bool add(B x){while(!x.zero()){int j=x.top();if(d[j].zero()){d[j]=x;return true;}x^=d[j];}return false;}
  B rem(B x)const{for(int j=143;j>=0;j--)if((x.w[j/64]>>(j%64)&1)&&!d[j].zero())x^=d[j];return x;}
};
int mul(int x,int y){int a=0;while(y){if(y&1)a^=x;x<<=1;y>>=1;}return a;}
int cp(int a,int i){return (a>>i&1)|((a>>(3+i)&1)<<1);}
bool r2(int a){return (a&7)&&(a>>3)&&((a&7)!=(a>>3));}
B mon(int a,U b,int n){B v;for(int i=0;i<6;i++)if(a>>i&1){U t=b;while(t){int j=__builtin_ctzll(t);v.set(2*n*i+j);t&=t-1;}}return v;}
B alt(int i,int r,int n){B v=mon(1<<i,U(r)<<n,n);v^=mon(1<<(i+3),r,n);return v;}
int cross(int a,int s,int i){return mul(cp(a,(i+1)%3),cp(s,(i+2)%3))^mul(cp(a,(i+2)%3),cp(s,(i+1)%3));}
using Pair=array<int,2>;
Pair px(Pair a,Pair b){return {a[0]^b[0],a[1]^b[1]};}
int enc(Pair a){return a[0]|(a[1]<<3);}
Pair dec(int a){return {a&7,a>>3};}
vector<Pair> options(bool quad){vector<Pair> v;for(int p=0;p<(quad?8:4);p++)for(int q=0;q<4;q++)v.push_back({p,q});return v;}
vector<Pair> representatives(bool quad,const array<Pair,3>& d,int i,bool reduce){
  auto all=options(quad);if(!reduce)return all;
  // independently take numerically least element of every coset under the two shear generators
  vector<int> shifts={0};
  for(int j=0;j<3;j++)if(i!=j){int k=shifts.size();for(int l=0;l<k;l++)shifts.push_back(shifts[l]^enc(d[j]));}
  set<int> out;for(Pair a:all){int k=enc(a);for(int s:shifts)k=min(k,enc(a)^s);out.insert(k);}
  vector<Pair> v;for(int x:out)v.push_back(dec(x));return v;
}
struct Lin {
  U d[40]={};int len;
  Lin(int n):len(n){}
  void add(U x){while(x){int k=63-__builtin_clzll(x);if(d[k])x^=d[k];else{d[k]=x;return;}}}
  vector<U> ker()const{vector<U> o;for(int j=0;j<len;j++)if(!d[j]){U s=1ULL<<j;for(int k=j+1;k<len;k++)if(d[k]&&__builtin_parityll(s&d[k]))s|=1ULL<<k;o.push_back(s);}return o;}
};
struct System {
 int n,nb,nvar;
 // each map has 3*3 rows for three polynomial components and degrees 0,1,2
 vector<array<U,9>> rows;
 // coefficient of T variables indexed by scalar pair and component
 U tail[8][4][3][3]{};
 U tr[2]{};
};
System makeSys(int a,int h,bool q,bool diagonly=false){
 int l=diagonly?1:(h==8?4:3),n=3*l;
 System S{};S.n=n;S.nb=2*n;S.nvar=2*n;
 bool omega=r2(a);
 int L=omega?(q?1:2):(q?0:1),R=omega?2:1;
 S.nvar+=3*(L+R);
 int kap=0;for(int i=0;i<3&&!kap;i++)kap=cp(a,i);
 // map G rho for each independent right-variable unit, G on D or H
 S.rows.resize(diagonly?3:3+l);
 for(int j=0;j<2*n;j++){
  int lab=j%n/3,outer=j%3,inner=j/n;
  int b=1<<(outer+3*inner);
  if(!diagonly&&lab<3&&outer==lab)S.tr[inner]|=1ULL<<j;
  for(int g=0;g<(int)S.rows.size();g++){
   int s=g<3?(((diagonly||((h>>lab)&1))&&outer==g)?b:0):(lab==g-3?b:0);
   for(int i=0;i<3;i++){int v=cross(a,s,i);for(int k=0;k<3;k++)if(v>>k&1)S.rows[g][3*i+k]|=1ULL<<j;}
  }
 }
 for(int p=0;p<(q?8:4);p++)for(int v=0;v<4;v++)for(int i=0;i<3;i++){
  for(int j=0;j<L;j++){
   int b=omega?(1<<j):kap,z=mul(p,b);
   for(int k=0;k<3;k++)if(z>>k&1)S.tail[p][v][i][k]|=1ULL<<(2*n+i*L+j);
  }
  for(int j=0;j<R;j++){
   int b=omega?(1<<j):kap,z=mul(v,b);
   for(int k=0;k<3;k++)if(z>>k&1)S.tail[p][v][i][k]|=1ULL<<(2*n+3*L+i*R+j);
  }
 }
 return S;
}
int missing(const array<Pair,3>& d,const vector<Pair>& C,const vector<System>& systems,int h,int mutant=0,bool diagonly=false,B* witness=nullptr){
 (void)h;int n=systems[1].n;Space Z;
 for(int a=1;a<64;a++){
  auto &S=systems[a];Lin eq(S.nvar);
  if(mutant!=1){eq.add(S.tr[0]);eq.add(S.tr[1]);}
  for(int g=0;g<(int)S.rows.size();g++){
   Pair v=g<3?d[g]:C[g-3];if(mutant==2&&g>=3)continue;
   for(int i=0;i<3;i++)for(int k=0;k<3;k++)eq.add(S.rows[g][3*i+k]^S.tail[v[0]][v[1]][i][k]);
  }
  for(U v:eq.ker()){U b=v&((1ULL<<S.nb)-1);if(b)Z.add(mon(a,b,n));}
 }
 // right trace-null basis: trace row with pivot last diagonal 8; target alt for every such basis vector.
 Space missing;int miss=0;for(int i=0;i<3;i++)for(int k=0;k<n;k++)if(diagonly||k!=8){
   int r=1<<k;if(!diagonly&&(k==0||k==4))r|=1<<8;
   B t=alt(i,r,n),rem=Z.rem(t);
   if(witness&&witness->zero()&&!rem.zero()){
     int j=rem.top();
     for(int k=0;k<12*n;k++){
       B e;e.set(k);B v=Z.rem(e);if(v.w[j/64]>>(j%64)&1)witness->set(k);
     }
     assert(!witness->zero());
   }
   if(missing.add(rem))miss++;
 }
 return miss;
}
int main(int argc,char**argv){
 bool only8=argc>=2&&string(argv[1])=="unreduced";
 bool unred=only8||(argc>=2&&string(argv[1])=="raw");
 bool diagonly=argc>=2&&string(argv[1])=="D";
 bool probe=argc>=2&&string(argv[1])=="probe";
 bool cert=argc>=2&&string(argv[1])=="cert";
 int id,u,q;array<Pair,3>d;
 while(cin>>id>>u>>q>>d[0][0]>>d[1][0]>>d[2][0]>>d[0][1]>>d[1][1]>>d[2][1]){
  if(diagonly){
   vector<System> S(64);for(int a=1;a<64;a++)S[a]=makeSys(a,1,q,true);
   int gap=missing(d,{},S,1,0,true);
   cout<<"id "<<id<<" D gap "<<gap<<endl;
   continue;
  }
  for(int h:{8,3,5,6,7}){
   if(only8&&h!=8)continue;
   vector<System> S(64);for(int a=1;a<64;a++)S[a]=makeSys(a,h,q);
   map<int,int> hist;int allowed=0;
   auto f=[&](vector<Pair> C){
     B w;int gap=missing(d,C,S,h,0,false,cert?&w:nullptr);hist[gap]++;allowed++;
     if(cert){assert(gap>0&&!w.zero());cout<<"cert "<<id<<" "<<h;for(Pair a:C)cout<<" "<<a[0]<<" "<<a[1];cout<<" "<<w.w[0]<<" "<<w.w[1]<<" "<<w.w[2]<<"\n";}
   };
   Pair hd=px(px(d[0],d[1]),d[2]);
   if(h==8){
    auto A=representatives(q,d,0,!unred),Bv=representatives(q,d,1,!unred),Cv=representatives(q,d,2,!unred);
    for(auto a:A)for(auto b:Bv)for(auto c:Cv)f({a,b,c,hd});
   }else{
    auto A=options(q);int k=__builtin_ctz(h);vector<int> jj;for(int i=0;i<3;i++)if(i!=k)jj.push_back(i);
    for(auto a:A)for(auto b:A){vector<Pair>C(3);C[jj[0]]=a;C[jj[1]]=b;C[k]=hd;for(int j:jj)if(h>>j&1)C[k]=px(C[k],C[j]);f(C);}
   }
   cout<<"id "<<id<<" h "<<h<<" cases "<<allowed<<" gap";for(auto [k,v]:hist)cout<<" "<<k<<":"<<v;cout<<endl;
   if(hist.count(0))return 1;
   if(probe&&h==8&&!q&&!unred){
    vector<Pair>C={{0,0},{0,0},{0,0},hd};
    int strict=missing(d,C,S,h),drop=missing(d,C,S,h,2);
    cout<<"counterprobe drop common H constraints: "<<strict<<" -> "<<drop<<endl;
    if(strict<=0||drop!=0)return 2;
    // The D-sum relation is exact, not optional. An altered entry is rejected.
    auto valid=[&](const vector<Pair>& w){return w[3]==px(px(d[0],d[1]),d[2]);};
    assert(valid(C));C[3][0]^=1;assert(!valid(C));
    cout<<"counterprobe corrupted D-sum rejected"<<endl;
   }
  }
 }
}
