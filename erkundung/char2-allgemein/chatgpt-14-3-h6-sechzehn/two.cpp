#include <bits/stdc++.h>
using namespace std;
// Exact saturation problem in coefficient dimension 2.
using V=array<int,7>;
int dim(int m){return m==7?2:m?1:0;}
int normp[8][8],sqr[8];
int ten(int n,int a){int r=0;for(int i=0;i<6;i++)if(n>>i&1)r|=a<<(2*i);return r;}
struct Rank{int b[12]{},r=0;int red(int x)const{for(int i=11;i>=0;i--)if(x>>i&1)x^=b[i];return x;}void add(int x){for(int i=11;i>=0;i--)if(x>>i&1){if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}};
// red must preserve unsupported pivot bits, handled by x ^= 0.
vector<V> all; int masks[]={0,1,2,4,7};
void gen(V &v,int i,int d){if(i==7){if(!d)all.push_back(v);return;}for(int x:masks)if(dim(x)<=d){v[i]=x;gen(v,i+1,d-dim(x));}}
int enc(const V&v){int z=0;for(int i=0;i<7;i++)z|=v[i]<<(3*i);return z;}
vector<array<int,8>> gl(int d){vector<array<int,8>> out;for(int a=1;a<(1<<d);a++)for(int b=1;b<(1<<d);b++)if(b!=a)for(int c=0;c<(1<<d);c++){if(d==2&&c)continue;if(d==3&&(!c||c==a||c==b||c==(a^b)))continue;array<int,8> f{};for(int i=1;i<(1<<d);i++)f[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0);out.push_back(f);}return out;}
int actmask(int x,const array<int,8>&g){int y=0;for(int a=1;a<=3;a++)if(x>>(a-1)&1)y|=1<<(g[a]-1);return y;}
long long examined=0,good=0,split=0,bad=0;
array<long long,4> hist{};
bool check(const V&X,const V&Y,const V&Z,bool force=true){
 Rank U,N;int O=0;Rank local[3][7];
 for(int c=0;c<3;c++){auto &v=c==0?X:c==1?Y:Z;for(int p=1;p<=7;p++)for(int a=1;a<=3;a++)if(v[p-1]>>(a-1)&1)U.add(ten(sqr[p],a));}
 if(U.r!=12)return false;
 for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q){int r=p^q,m=X[p-1]&Y[q-1]&Z[r-1],n=normp[p][q];O+=dim(m);for(int a=1;a<=3;a++)if(m>>(a-1)&1){int u=ten(n,a);N.add(u);local[0][p-1].add(u);local[1][q-1].add(u);local[2][r-1].add(u);}}
 if(N.r!=6||O!=8)return false;
 for(int c=0;c<3;c++){auto &v=c==0?X:c==1?Y:Z;for(int i=0;i<7;i++)if(local[c][i].r!=2*dim(v[i]))return false;}
 return true;
}
void third(const V &X,const V &Y,const V &Max,V &Z,int i,int d){
 if(i<7){for(int m:masks)if((m&Max[i])==m&&dim(m)<=d){Z[i]=m;third(X,Y,Max,Z,i+1,d-dim(m));}return;}
 if(d)return;
 examined++;
 if(!check(X,Y,Z))return;
 good++;int count[4]{};
 for(int a=1;a<=3;a++)for(auto *v:{&X,&Y,(const V*)&Z})for(int m:*v)if(m>>(a-1)&1)count[a]++;
 int n=0;for(int a=1;a<=3;a++)n+=count[a]==6;hist[n]++;
 if(n>=2)split++;else{bad++;if(bad<=2){cerr<<"nonsplit";for(auto *v:{&X,&Y,(const V*)&Z}){cerr<<" [";for(int m:*v)cerr<<m<<",";cerr<<"]";}cerr<<"\n";}}
}
int main(){
 for(int p=1;p<=7;p++){int i=0;for(int j=0;j<3;j++)for(int k=j;k<3;k++,i++)if((p>>j&1)&&(p>>k&1))sqr[p]|=1<<i;
 for(int q=1;q<=7;q++)if(p!=q)for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)&&!__builtin_parity(n&q))normp[p][q]=n;}
 V v{};gen(v,0,4);cout<<"one colour "<<all.size()<<"\n";
 auto G=gl(3),H=gl(2);assert(G.size()==168&&H.size()==6);set<int> seen;vector<V> reps;
 for(const auto &x:all)if(!seen.count(enc(x))){reps.push_back(x);for(auto &g:G)for(auto &h:H){V y{};for(int p=1;p<=7;p++)y[g[p]-1]=actmask(x[p-1],h);seen.insert(enc(y));}}
 cout<<"orbits "<<reps.size()<<" covered "<<seen.size()<<"\n";assert(seen.size()==all.size());
 long long pairs=0,pass=0;
 for(const auto&x:reps)for(const auto&y:all){
  pairs++;V Max{};Rank r[7];
  for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q)for(int a=1;a<=3;a++)if((x[p-1]&y[q-1])>>(a-1)&1)r[(p^q)-1].add(ten(normp[p][q],a));
  int d=0;for(int p=1;p<=7;p++){for(int a=1;a<=3;a++){bool ok=1;for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)&&r[p-1].red(ten(n,a)))ok=0;if(ok)Max[p-1]|=1<<(a-1);}d+=dim(Max[p-1]);}
  if(d<4)continue;pass++;V z{};third(x,y,Max,z,0,4);
 }
 cout<<"two-colour pairs "<<pairs<<" third max pass "<<pass<<" triples tested "<<examined<<"\n";
 cout<<"saturated "<<good<<" split "<<split<<" non-split "<<bad<<" multiplicity6";
 for(int i=0;i<=3;i++)cout<<" "<<i<<":"<<hist[i];cout<<"\n";
 // positive independent scalar cycles, same cycle twice, six occupied slots full
 V a{},b{},c{};for(int p:{1,7})a[p-1]=7;for(int p:{2,4})b[p-1]=7;for(int p:{3,5})c[p-1]=7;
 assert(check(a,b,c)); c[2]=1;assert(!check(a,b,c));
 cout<<"positive double-cycle and falsified missing dimension detected\n";
 
 assert(good>0&&bad==0&&split==good);return 0;
}
