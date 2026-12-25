#include <array>
#include <vector>
#include <map>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
struct Basis {
 array<int,9> v{}; int n=0;
 void add(int x){while(x){int j=31-__builtin_clz((unsigned)x);if(v[j])x^=v[j];else{v[j]=x;n++;break;}}}
 bool has(int x) const {while(x){int j=31-__builtin_clz((unsigned)x);if(!v[j])return false;x^=v[j];}return true;}
};
int tn(int p,int a){int x=0;for(int j=0;j<3;j++)if(p>>j&1)x^=a<<(3*j);return x;}
int wedge(int p,int q){int x=0,k=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++,k++)if(((p>>i&1)&(q>>j&1))^((p>>j&1)&(q>>i&1)))x|=1<<k;return x;}
vector<int> ss[4];int dim[256];int norm[8][8][8];
using Model=array<int,8>;
long long total=0,indep=0;map<pair<int,int>,long long> hist;
Model witness{};bool got=false;
int pop(int x){return __builtin_popcount((unsigned)x);}
bool ok(int m){if(!(m&1))return false;for(int a=0;a<8;a++)if(m>>a&1)for(int b=0;b<8;b++)if((m>>b&1)&&!(m>>(a^b)&1))return false;return true;}
Basis supported(const Model&a,const Model&b,int r){Basis H;for(int p=1;p<8;p++)if(p!=r)for(int c=1;c<8;c++)if((a[p]&b[r])>>c&1)H.add(norm[p][r][c]);return H;}
int saturate(const Basis&H,int r,int m){int z=1;for(int a=1;a<8;a++)if(m>>a&1){bool y=true;for(int b:{1,2,4})if(!H.has(norm[b][r][a]))y=false;if(y)z|=1<<a;}assert(ok(z));return z;}
int sz(const Model&m){int d=0;for(int p=1;p<8;p++)d+=dim[m[p]];return d;}
int allnormal(const Model&L,const Model&T){Basis B;for(int p=1;p<8;p++)for(int r=1;r<8;r++)if(p!=r)for(int a=1;a<8;a++)if((L[p]&T[r])>>a&1)B.add(norm[p][r][a]);return B.n;}
pair<int,int> closure(Model L,bool mutate=false){
 Model T;T.fill(255);
 // Always compute T from L; mutation omits the reverse compatibility test.
 for(int i=0;;i++){
  Model l=L,t=T;
  for(int r=1;r<8;r++)T[r]=saturate(supported(L,T,r),r,T[r]);
  if(mutate){Basis G;for(int r=1;r<8;r++)for(int a=1;a<8;a++)if(T[r]>>a&1)for(int p:{1,2,4})G.add(norm[p][r][a]);return {sz(L),G.n};}
  for(int p=1;p<8;p++)L[p]=saturate(supported(T,L,p),p,L[p]);
  if(l==L && t==T)break;
  assert(i<35);
 }
 return {sz(L),allnormal(L,T)};
}
void rec(int p,int d,Model&L){
 if(p==8){
  if(d)return;
  total++;
  Basis J;for(int q=1;q<8;q++)for(int a=1;a<8;a++)if(L[q]>>a&1)J.add(tn(q,a));
  if(J.n==5)indep++;
  auto res=closure(L);
  hist[res]++;
  if(res==make_pair(5,9)){witness=L;got=true;}
  return;
 }
 for(int j=0;j<=min(d,3);j++)for(int m:ss[j]){L[p]=m;rec(p+1,d-j,L);}
}
int main(int argc,char**argv){
 for(int m=0;m<256;m++)if(ok(m)){dim[m]=31-__builtin_clz((unsigned)pop(m));ss[dim[m]].push_back(m);}
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)for(int a=0;a<8;a++)norm[p][q][a]=tn(wedge(p,q),a);
 for(int j=0;j<=3;j++)cout<<"subspaces "<<j<<": "<<ss[j].size()<<"\n";
 Model L{};L.fill(1);
 rec(1,5,L);
 cout<<"all tuples "<<total<<" independent "<<indep<<"\n";
 for(auto [r,c]:hist)cout<<"closure "<<r.first<<" normal "<<r.second<<" count "<<c<<"\n";
 if(got){cout<<"survivor";for(int p=1;p<8;p++)cout<<" "<<witness[p];cout<<"\n";return 1;}
 // counterprobe 1: the one-sided relaxation has a rank-nine witness.
 Model X{};X.fill(1);
 for(auto [p,a]:vector<pair<int,int>>{{3,2},{2,3},{4,7},{5,5},{7,4}})X[p]|=1<<a;
 auto m=closure(X,true);
 cout<<"one-sided witness "<<m.first<<" "<<m.second<<"\n";
 assert(m==make_pair(5,9));
 // counterprobe 2: six independent point directions CAN satisfy both saturations and full normal.
 Model Y{};Y.fill(1);
 Y[1]=Y[2]=3;Y[3]=Y[4]=5;Y[5]=Y[6]=17;
 Basis J;for(int p=1;p<8;p++)for(int a=1;a<8;a++)if(Y[p]>>a&1)J.add(tn(p,a));
 auto z=closure(Y);
 cout<<"six-direction witness J="<<J.n<<" closure "<<z.first<<" "<<z.second<<"\n";
 assert(J.n==6 && z==make_pair(6,9));
 if(argc>1){ // deliberately false claim that one-sided filter excludes the witness
  if(m==make_pair(5,9)){cerr<<"FALSE CONDITION DETECTED\n";return 7;}
  return 0;
 }
 cout<<"no five-direction jointly saturated normal-rank-nine tuple\n";
}
