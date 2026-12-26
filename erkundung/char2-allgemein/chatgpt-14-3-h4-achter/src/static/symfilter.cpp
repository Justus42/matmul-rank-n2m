#include <bits/stdc++.h>
using namespace std;
struct B {int b[12]={},r=0;bool add(int x){while(x){int j=31-__builtin_clz(x);if(b[j])x^=b[j];else{b[j]=x;r++;return 1;}}return 0;}};
struct DS {int p[9];DS(){iota(p,p+9,0);}int root(int x){while(p[x]!=x)x=p[x];return x;}bool join(int a,int b){a=root(a);b=root(b);if(a==b)return 0;p[b]=a;return 1;}void word(int x){int i=__builtin_ctz(x);while(x){int j=__builtin_ctz(x);x&=x-1;join(i,j);}}vector<int>groups(int n){int a[9]={};for(int i=0;i<n;i++)a[root(i)]|=1<<i;vector<int>v;for(int x:a)if(x)v.push_back(x);return v;}};
struct C{vector<int>w;DS d;array<int,512>dim{};};
int n=9;int nu[9],dco[512],vals[512];
C code(vector<int>w){C c;c.w=w;for(int x:w)if(x){bool min=1;for(int y:w)if(y&&x!=y&&(x&y)==y)min=0;if(min)c.d.word(x);}for(int s=0;s<(1<<n);s++){int z=0;for(int x:w)if(!(x&~s))z++;c.dim[s]=31-__builtin_clz(z);}return c;}
bool inter(const C&a,const C&b){for(int x:a.w)if(x&&find(b.w.begin(),b.w.end(),x)!=b.w.end())return 1;return 0;}
bool onegroup(int x,DS d){int i=__builtin_ctz(x);while(x){int j=__builtin_ctz(x);x&=x-1;if(d.root(i)!=d.root(j))return false;}return true;}
bool bad2(const C&a,const C&b){for(int x:a.w)if(x&&onegroup(x,b.d))return 1;for(int x:b.w)if(x&&onegroup(x,a.d))return 1;return 0;}
vector<int> cuts;
#include "rawblock.h"
#include "symfilter.h"
long long rbcount[4]={};

struct Prof {int id,n,j,g,t,b[3],w[3],beta[3],count;};
int test(const C&a,const C&b,const C&c,const Prof&P){
 const C*C0[3]={&a,&b,&c};
 // Pair intersections map injectively into the remaining single-colour kernel.
 for(int i=0;i<3;i++)for(int j=0;j<i;j++){int z=0;for(int x:C0[i]->w)if(find(C0[j]->w.begin(),C0[j]->w.end(),x)!=C0[j]->w.end())z++;if(z>(1<<(P.beta[3-i-j]-P.w[3-i-j])))return 1;}
 for(int x:a.w)if(x&&find(b.w.begin(),b.w.end(),x)!=b.w.end()&&find(c.w.begin(),c.w.end(),x)!=c.w.end())return 1;
 if(bad2(a,b)||bad2(a,c)||bad2(b,c))return 2;
 DS D[3]={a.d,b.d,c.d};bool ch=true;while(ch){ch=false;for(int i=0;i<n;i++)for(int j=0;j<i;j++){bool x[3];for(int k=0;k<3;k++)x[k]=D[k].root(i)==D[k].root(j);if(x[0]+x[1]+x[2]>=2)for(int k=0;k<3;k++)ch|=D[k].join(i,j);}}
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)for(int x:C0[i]->w)if(x&&onegroup(x,D[j]))return 3;
 int extra=0;for(int k=0;k<3;k++)for(int s:D[k].groups(n)){int z=__builtin_popcount(s)-dco[s]-C0[k]->dim[s];assert(z>=0);extra+=z;}if(extra>1)return 4;
 vector<int> supp;for(int x:a.w)for(int y:b.w)for(int z:c.w)supp.push_back((x^z)|(y^z));
 auto dim=[&](int s){int z=0;for(int t:supp)if(!(t&~s))z++;return 31-__builtin_clz(z);};
 for(int s:cuts){int j=2*__builtin_popcount(s)-dim(s)-(P.t-n);if(j>3*dco[s]+1)return 5;}
 bool seen[512]={};vector<int>Q{0};seen[0]=1;for(int t:supp){int m=Q.size();for(int k=0;k<m;k++){int s=Q[k]|t;if(!seen[s]){seen[s]=1;Q.push_back(s);}}}
 for(int s:Q)if(s){int u=__builtin_popcount(s),ell=dim(s),j=2*u-ell,bc=3*u-a.dim[s]-b.dim[s]-c.dim[s];if(j<=11&&bc>2*j-1)return 6;}
 int rb=rawblock(a,b,c,D,true);rbcount[rb]++;if(rb)return 7+rb;if(P.id!=10&&!nonempty(symtest(D,P.id,a,b,c,P.j,P.t,P.b)))return 11;
 return 0;
}
int main(int argc,char**argv){int low=atoi(argv[1]),high=atoi(argv[2]);{ofstream f("sym9reg.txt");}initSym();initNew();ifstream f("smallprofiles.txt");vector<Prof>Ps;Prof P;while(f>>P.id>>P.n>>P.j>>P.g>>P.t){for(int&x:P.b)f>>x;for(int&x:P.w)f>>x;for(int&x:P.beta)f>>x;f>>P.count;if(P.id!=10&&P.id>=low&&P.id<=high)Ps.push_back(P);}
 long long all[20][12]={};int survived[20]={},total[20]={};int N,idx=0;
 while(cin>>N){for(int i=0;i<N;i++)cin>>nu[i];if(N==9)continue;n=N;vector<int>K{0};for(int s=1;s<(1<<n);s++){int x=0;B b;for(int j=0;j<n;j++)if(s>>j&1){x^=nu[j];b.add(nu[j]);}dco[s]=b.r;vals[s]=x;if(!x)K.push_back(s);}assert(K.size()==(1u<<(n-4)));
 vector<vector<C>>Ck(n-3); // enumerate all subspaces by incremental span, dedup
 set<vector<int>> seen;vector<vector<int>> Q{{0}};seen.insert({0});for(size_t i=0;i<Q.size();i++){auto a=Q[i];int d=31-__builtin_clz((int)a.size());Ck[d].push_back(code(a));if(d==n-4)continue;for(int x:K)if(!binary_search(a.begin(),a.end(),x)){auto v=a;for(int y:a)v.push_back(x^y);sort(v.begin(),v.end());if(seen.insert(v).second)Q.push_back(v);}}
 cuts.clear();for(int s=1;s<(1<<n);s++){if(dco[s]==4)continue;bool maximal=true;B b;for(int j=0;j<n;j++)if(s>>j&1)b.add(nu[j]);for(int j=0;j<n;j++)if(!(s>>j&1)){auto t=b;if(!t.add(nu[j]))maximal=false;}if(maximal)cuts.push_back(s);}
 for(auto &P:Ps)if(P.n==n){total[P.id]++;bool ok=true;for(int s:cuts){int d=dco[s];if(2*(n-__builtin_popcount(s))<P.j-1-3*d||__builtin_popcount(s)>3*d)ok=false;}if(!ok){all[P.id][7]++;continue;}
 long long ct[12]={};vector<int>first;
 for(auto&a:Ck[n-P.b[0]])for(auto&b:Ck[n-P.b[1]])for(auto&c:Ck[n-P.b[2]]){int r=test(a,b,c,P);ct[r]++;if(!r&&first.empty()){first=a.w;first.push_back(-1);first.insert(first.end(),b.w.begin(),b.w.end());first.push_back(-1);first.insert(first.end(),c.w.begin(),c.w.end());}}
 if(ct[0])survived[P.id]++;for(int i=0;i<12;i++)all[P.id][i]+=ct[i];cerr<<P.id<<" "<<idx;for(int i=0;i<12;i++)cerr<<" "<<ct[i];if(!first.empty()){cerr<<" model";for(int x:first)cerr<<" "<<x;}cerr<<"\n";
 }
 idx++;
 }
 cerr<<"STATIC norank "<<norank<<" rankcap "<<rankcap<<" rankyes "<<rankyes<<" staticzero "<<staticzero<<" incidence "<<staticmasks<<"\n";cerr<<"NEW steps "<<steps<<" visits "<<visits<<" leaves "<<leaves<<" cap "<<cap<<" terminal "<<terminal<<" E "<<killE<<" K "<<killK<<" Q "<<killQ<<" G "<<killG<<" S "<<killS<<"\n";ofstream F("symcounts.txt");for(auto v:shapes)F<<v[0]<<" "<<counts[v[0]]<<"\n";for(auto&P:Ps){cerr<<"profile "<<P.id<<" codes "<<codes[P.id]<<" gammas "<<choices[P.id]<<"\n";}for(auto&P:Ps){cerr<<P.id<<" n="<<P.n<<" "<<total[P.id]<<" patterns pass "<<survived[P.id];for(int i=0;i<12;i++)cerr<<" "<<all[P.id][i];cerr<<"\n";}
}
