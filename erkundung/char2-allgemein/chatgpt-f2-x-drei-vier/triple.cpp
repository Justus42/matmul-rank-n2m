#include <array>
#include <vector>
#include <set>
#include <map>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
using P=array<int,7>;
struct B{array<int,12>b{};int r=0;void add(int x){while(x){int i=31-__builtin_clz((unsigned)x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}void merge(const B&v){for(auto x:v.b)add(x);}};
int tn(int p,int x){int z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=x<<(4*i);return z;}
int norm(int p,int q){int a=0;for(int r=1;r<8;r++)if(!__builtin_parity((unsigned)(p&r))&&!__builtin_parity((unsigned)(q&r)))a=r;assert(a);return a;}
vector<int> masks3,masks4;int dim[65536];vector<array<int,8>> G;int glM[168][256];set<P>seen;long long np=0,nrep=0,nodesb=0,nodesa=0,bcand=0;int hits=0;bool printed=false, hitrep=false;
struct O{int t,d,c;B b;};
array<int,7> chosen{},third{};int F[7];P curL;
// compute local options from pairs of matching other vertices
vector<O> choices(const array<int,7>&M,const array<int,7>&N,int r,int deficit,bool reverse){vector<O> o;for(int t:masks4){B b;for(int p=1;p<8;p++)if(p!=r){int mm=M[p-1]&t;if(reverse)mm&=N[(p^r)-1];for(int x=1;x<16;x++)if(mm>>x&1)b.add(tn(norm(p,r),x));}int d=2*dim[t]-b.r;if(d<=deficit&&(t==1||b.r>0))o.push_back({t,d,dim[t],b});}sort(o.begin(),o.end(),[](auto&x,auto&y){return x.b.r>y.b.r;});return o;}
bool reca(int r,int d,int cost,B U,const array<vector<O>,7>&o){nodesa++;if(d>4||cost>8||U.r+2*(8-cost)<12)return false;if(U.r==12){if(!printed){printed=true;cout<<"WIT L";for(int a:curL)cout<<" "<<a;cout<<" B";for(int a:chosen)cout<<" "<<a;cout<<" A";for(int a:third)cout<<" "<<a;cout<<"\n";}return true;}if(r==7)return false;for(auto&v:o[r]){B w=U;w.merge(v.b);third[r]=v.t;for(int i=r+1;i<7;i++)third[i]=1;if(reca(r+1,d+v.d,cost+v.c,w,o))return true;}return false;}
bool testb(){bcand++;array<vector<O>,7>o;array<int,7>M,N;copy(F,F+7,M.begin());N=chosen;for(int r=1;r<8;r++)o[r-1]=choices(M,N,r,4,true);third.fill(1);return reca(0,0,0,B{},o);}
bool recb(int r,int d,int cost,B U,const array<vector<O>,7>&o){nodesb++;if(d>2||cost>7||U.r+2*(7-cost)<12)return false;if(r==7){if(U.r==12)return testb();return false;}for(auto&v:o[r]){B w=U;w.merge(v.b);chosen[r]=v.t;if(recb(r+1,d+v.d,cost+v.c,w,o))return true;}return false;}
void test(P L){np++;if(seen.count(L))return;nrep++;for(int i=0;i<168;i++)for(auto g:G){P a{};for(int p=1;p<8;p++)a[g[p]-1]=glM[i][L[p-1]];seen.insert(a);}curL=L;fill(F,F+7,0);for(int p=0;p<7;p++)for(int x=0;x<16;x++)if(L[p]>>(x>>1)&1)F[p]|=1<<x;
 B whole;for(int p=1;p<8;p++)for(int n=1;n<8;n++)if(!__builtin_parity((unsigned)(p&n)))for(int x=1;x<16;x++)if(F[p-1]>>x&1)whole.add(tn(n,x));if(whole.r<12)return;
 array<int,7>M,N{};copy(F,F+7,M.begin());array<vector<O>,7>o;for(int r=1;r<8;r++)o[r-1]=choices(M,N,r,2,false);chosen.fill(1);hits+=recb(0,0,0,B{},o);
}
void enumP(P&a,int i,int d){if(i==7){if(!d)test(a);return;}for(auto x:masks3)if(dim[x]<=d){a[i]=x;enumP(a,i+1,d-dim[x]);}}
int main(){for(int m=1;m<65536;m+=2){bool ok=true;for(int a=0;a<16;a++)if(m>>a&1)for(int b=0;b<16;b++)if((m>>b&1)&&!(m>>(a^b)&1))ok=false;if(ok){masks4.push_back(m);dim[m]=__builtin_ctz((unsigned)__builtin_popcount((unsigned)m));if(m<256)masks3.push_back(m);}}assert(masks3.size()==16&&masks4.size()==67);for(int x=1;x<8;x++)for(int y=1;y<8;y++)for(int z=1;z<8;z++)if(x!=y&&z!=x&&z!=y&&z!=(x^y)){array<int,8>g{};for(int a=1;a<8;a++)g[a]=((a&1)?x:0)^((a&2)?y:0)^((a&4)?z:0);G.push_back(g);}assert(G.size()==168);for(int i=0;i<168;i++)for(int m:masks3){int v=0;for(int a=0;a<8;a++)if(m>>a&1)v|=1<<G[i][a];glM[i][m]=v;}P a{};enumP(a,0,5);cout<<"triple "<<np<<" reps "<<nrep<<" covered "<<seen.size()<<" hits "<<hits<<" bcand "<<bcand<<" nodes "<<nodesb<<" "<<nodesa<<"\n";assert(np==seen.size());}
