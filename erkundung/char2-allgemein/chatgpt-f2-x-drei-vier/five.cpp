#include <array>
#include <vector>
#include <set>
#include <map>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
using P=array<int,7>;
struct B{array<int,9>b{};int r=0;void add(int x){while(x){int i=31-__builtin_clz((unsigned)x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}void merge(const B&v){for(auto x:v.b)add(x);}};
int tn(int p,int x){int z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=x<<(3*i);return z;}
int norm(int p,int q){int a=0;for(int r=1;r<8;r++)if(!__builtin_parity((unsigned)(p&r))&&!__builtin_parity((unsigned)(q&r)))a=r;assert(a);return a;}
vector<int> masks;int dim[256];vector<array<int,8>> G;int glM[168][256];set<P>seen;long long np=0,nrep=0;int maxr[3]={};bool witness[3]={};
struct O{int t,d,c;B b;};
void rec(P&L,int r,int d,int cost,B U,const array<vector<O>,7>&o,int slack,int limit){if(d>slack||cost>limit)return;if(r==7){maxr[slack]=max(maxr[slack],U.r);if(U.r==9&&!witness[slack]){witness[slack]=true;cout<<"WIT slack "<<slack<<" cost "<<cost<<" L";for(int a:L)cout<<" "<<a;cout<<"\n";}return;}if(witness[slack])return;for(auto&v:o[r]){B w=U;w.merge(v.b);rec(L,r+1,d+v.d,cost+v.c,w,o,slack,limit);}}
void test(P L){np++;if(seen.count(L))return;nrep++;for(int i=0;i<168;i++)for(auto g:G){P a{};for(int p=1;p<8;p++)a[g[p]-1]=glM[i][L[p-1]];seen.insert(a);}array<vector<O>,7>o;for(int r=1;r<8;r++)for(int t:masks){B b;for(int p=1;p<8;p++)if(p!=r){int mm=L[p-1]&t;for(int x=1;x<8;x++)if(mm>>x&1)b.add(tn(norm(p,r),x));}int d=2*dim[t]-b.r;if(d<=2)o[r-1].push_back({t,d,dim[t],b});}
 rec(L,0,0,0,B{},o,0,16);rec(L,0,0,0,B{},o,1,7);rec(L,0,0,0,B{},o,2,7);
}
void enumP(P&a,int i,int d){if(i==7){if(!d)test(a);return;}for(auto x:masks)if(dim[x]<=d){a[i]=x;enumP(a,i+1,d-dim[x]);}}
int main(){for(int m=1;m<256;m+=2){bool ok=true;for(int a=0;a<8;a++)if(m>>a&1)for(int b=0;b<8;b++)if((m>>b&1)&&!(m>>(a^b)&1))ok=false;if(ok){masks.push_back(m);dim[m]=__builtin_ctz((unsigned)__builtin_popcount((unsigned)m));}}assert(masks.size()==16);for(int x=1;x<8;x++)for(int y=1;y<8;y++)for(int z=1;z<8;z++)if(x!=y&&z!=x&&z!=y&&z!=(x^y)){array<int,8>g{};for(int a=1;a<8;a++)g[a]=((a&1)?x:0)^((a&2)?y:0)^((a&4)?z:0);G.push_back(g);}assert(G.size()==168);for(int i=0;i<168;i++)for(int m:masks){int v=0;for(int a=0;a<8;a++)if(m>>a&1)v|=1<<G[i][a];glM[i][m]=v;}P a{};enumP(a,0,5);cout<<"five "<<np<<" reps "<<nrep<<" covered "<<seen.size()<<" max "<<maxr[0]<<" "<<maxr[1]<<" "<<maxr[2]<<"\n";assert(np==seen.size());}
