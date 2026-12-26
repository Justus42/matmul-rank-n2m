#include <bits/stdc++.h>
using namespace std;
struct SmallB {int b[12]={},r=0;bool add(int x){while(x){int j=31-__builtin_clz(x);if(b[j])x^=b[j];else{b[j]=x;r++;return 1;}}return 0;}};
struct DS {int p[9];DS(){iota(p,p+9,0);}int root(int x){while(p[x]!=x)x=p[x];return x;}bool join(int a,int b){a=root(a);b=root(b);if(a==b)return 0;p[b]=a;return 1;}void word(int x){int i=__builtin_ctz(x);while(x){int j=__builtin_ctz(x);x&=x-1;join(i,j);}}vector<int>groups(int n){int a[9]={};for(int i=0;i<n;i++)a[root(i)]|=1<<i;vector<int>v;for(int x:a)if(x)v.push_back(x);return v;}};
struct C{vector<int>w;DS d;array<int,512>dim{};};
int n=9;int nu[9],dco[512],vals[512];
C code(vector<int>w){C c;c.w=w;for(int x:w)if(x){bool min=1;for(int y:w)if(y&&x!=y&&(x&y)==y)min=0;if(min)c.d.word(x);}for(int s=0;s<(1<<n);s++){int z=0;for(int x:w)if(!(x&~s))z++;c.dim[s]=31-__builtin_clz(z);}return c;}
bool inter(const C&a,const C&b){for(int x:a.w)if(x&&find(b.w.begin(),b.w.end(),x)!=b.w.end())return 1;return 0;}
bool onegroup(int x,DS d){int i=__builtin_ctz(x);while(x){int j=__builtin_ctz(x);x&=x-1;if(d.root(i)!=d.root(j))return false;}return true;}
bool bad2(const C&a,const C&b){for(int x:a.w)if(x&&onegroup(x,b.d))return 1;for(int x:b.w)if(x&&onegroup(x,a.d))return 1;return 0;}

using U=uint64_t;using Mask=array<U,16>;
Mask AND(Mask x,const Mask&y){for(int i=0;i<16;i++)x[i]&=y[i];return x;}
bool nonempty(const Mask&x){for(U a:x)if(a)return 1;return 0;}
vector<array<int,5>>shapes;
#include "scalar.h"
#include "rawlift.h"
#include "search.h"
struct Prof {int id,n,j,g,t,b[3],w[3],beta[3],count;};
int main(int argc,char**argv){
 int low=atoi(argv[1]),high=atoi(argv[2]),r0=atoi(argv[3]),r1=atoi(argv[4]);nodecap=atoll(argv[5]);bool old=argc>6;
 ifstream ss("symshapes.txt");array<int,5>v;while(ss>>v[0]>>v[1]>>v[2]>>v[3]>>v[4]){assert(v[0]==(int)shapes.size());shapes.push_back(v);}
 initNew();initModels();for(int f=1;f<16;f++)for(int j=0;j<256;j++){int d=__builtin_parity(f&(j&15))|(__builtin_parity(f&(j>>4))<<1);allowedDef[f][d][j/64]|=1ull<<(j%64);}
 map<int,Prof>Ps;ifstream ff("smallprofiles.txt");Prof P;while(ff>>P.id>>P.n>>P.j>>P.g>>P.t){for(int&x:P.b)ff>>x;for(int&x:P.w)ff>>x;for(int&x:P.beta)ff>>x;ff>>P.count;Ps[P.id]=P;}
 ifstream f("reps.txt"),fa("rep-autos.txt");int id,p,g,id1,k;
 while(f>>id>>p>>g){P=Ps[p];n=P.n;for(int i=0;i<n;i++)f>>nu[i];C C0[3];for(int i=0;i<3;i++){f>>k;vector<int>w(k);for(int&x:w)f>>x;C0[i]=code(w);}Mask M;for(U&x:M)f>>x;
 fa>>id1>>k;assert(id==id1);autos.resize(k);for(auto&pi:autos){pi.resize(n);for(int&x:pi)fa>>x;}if(id<r0||id>=r1||p<low||p>high)continue;
 for(int s=0;s<(1<<n);s++){int x=0;SmallB b;for(int j=0;j<n;j++)if(s>>j&1){x^=nu[j];b.add(nu[j]);}dco[s]=b.r;vals[s]=x;}
 DS D[3]={C0[0].d,C0[1].d,C0[2].d};bool ch=true;while(ch){ch=false;for(int i=0;i<n;i++)for(int j=0;j<i;j++){bool x[3];for(int a=0;a<3;a++)x[a]=D[a].root(i)==D[a].root(j);if(x[0]+x[1]+x[2]>=2)for(int a=0;a<3;a++)ch|=D[a].join(i,j);}}
 solve2(D,p,g,M,C0[0],C0[1],C0[2],P.j,P.t,P.b,old);
 cout<<id;for(U x:found)cout<<" "<<x;cout<<" "<<(limit<=0)<<"\n";cout.flush();if(nonempty(found))cerr<<"remaining "<<id<<" cap "<<(limit<=0)<<"\n";
 }
 cerr<<"rows "<<steps<<" visits "<<visits<<" leaves "<<leaves<<" terminal "<<terminal<<" scalar "<<tested<<" positive "<<positive<<" large "<<large<<" scalar-kill "<<scalarKill<<" symmetry "<<symkill<<" E "<<killE<<" K "<<killK<<" G "<<killG<<" S "<<killS<<" rawleaves "<<rawleaves<<" rawtrials "<<rawtrials<<" rawlocal "<<rawlocal<<" rawsys "<<rawsys<<"\n";
}
