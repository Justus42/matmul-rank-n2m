#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
#include <set>
#include <bit>
using namespace std;
constexpr int N=482, W=13, D=784;
using A6=array<int,6>;
struct X{uint64_t an[W],bn[W];};
struct R{uint64_t a[4]{},b[4]{};A6 l;int s;};
const int ord[9]={102,103,104,230,231,356,357,480,481};
const int P[3][7]={{0,1,2,5,6,7,8},{0,1,2,3,4,7,8},{0,1,2,3,4,5,6}};
const int L[3][2][7]={{{1,0,2,2,1,0,0},{0,1,2,0,0,2,1}},{{1,2,0,1,1,0,0},{0,1,2,0,0,2,1}},{{1,2,0,1,1,0,0},{1,0,2,0,0,2,1}}};
int code(A6 v){int x=0,sc=0,p=1;for(int z:v)if(z){sc=z;break;}for(int z:v){x+=(z*sc%3)*p;p*=3;}return x;}
A6 dec(int x){A6 v;for(int &z:v){z=x%3;x/=3;}return v;}
void add(X &s,const X &t,int sign,int start){for(int i=start;i<W;i++){auto a=s.an[i],b=s.bn[i],c=sign?t.bn[i]:t.an[i],d=sign?t.an[i]:t.bn[i];s.an[i]=(a&~(c|d))|(c&~(a|b))|(b&d);s.bn[i]=(b&~(c|d))|(d&~(a|b))|(a&c);}}
int rk(vector<array<int,9>> a,int w){int r=0;for(int j=0;j<w&&r<(int)a.size();j++){int i=r;while(i<(int)a.size()&&!a[i][j])i++;if(i==(int)a.size())continue;swap(a[r],a[i]);for(int k=r+1;k<(int)a.size();k++){int c=a[k][j]*a[r][j]%3;if(c)for(int z=j;z<w;z++)a[k][z]=(a[k][z]+6-c*a[r][z])%3;}r++;}return r;}
int main(int argc,char**argv){
 ifstream in(argv[1]);vector<R> rows(N);for(int i=0;i<N;i++){string a,b;in>>a>>b;auto &r=rows[i];if(a.size()!=6||b.size()!=196)return 3;for(int j=0;j<6;j++)r.l[j]=a[j]-'0';for(int j=0;j<196;j++){if(b[j]=='1')r.a[j/64]|=1ull<<(j%64);if(b[j]=='2')r.b[j/64]|=1ull<<(j%64);}r.s=-1;for(int j=0;j<9;j++)if(ord[j]==i)r.s=j;}
 stable_sort(rows.begin(),rows.end(),[](auto &a,auto &b){int x=0,y=0;for(int i=0;i<4;i++){x+=popcount(a.a[i]|a.b[i]);y+=popcount(b.a[i]|b.b[i]);}return x<y;});
 vector<int> pts;for(int i=1;i<729;i++)if(code(dec(i))==i)pts.push_back(i);set<array<int,4>> lines;
 for(int i=0;i<(int)pts.size();i++)for(int j=i+1;j<(int)pts.size();j++){auto a=dec(pts[i]),b=dec(pts[j]);A6 c,d;for(int k=0;k<6;k++){c[k]=(a[k]+b[k])%3;d[k]=(a[k]+2*b[k])%3;}array<int,4> ln={pts[i],pts[j],code(c),code(d)};sort(ln.begin(),ln.end());lines.insert(ln);}
 cerr<<"lines "<<lines.size()<<endl;
 int count=0,good[3]={};array<array<uint64_t,10>,3> hist{};
 for(auto ln:lines){
   A6 a=dec(ln[0]),b=dec(ln[1]);int ia=0;while(!a[ia])ia++;
   int sc=b[ia]*a[ia]%3;for(int j=0;j<6;j++)b[j]=(b[j]+6-sc*a[j])%3;
   int ib=0;while(!b[ib])ib++;
   int free[4],lnum=0;for(int j=0;j<6;j++)if(j!=ia&&j!=ib)free[lnum++]=j;
   X piv[D];bool have[D]={};vector<array<int,9>> ker;ker.reserve(80);
   for(auto &r:rows){
    int u=r.l[ia]*a[ia]%3,v=(r.l[ib]+6-u*a[ib])*b[ib]%3;
    X x{};for(int l=0;l<4;l++){int d=(r.l[free[l]]+12-u*a[free[l]]-v*b[free[l]])%3;if(!d)continue;int j=l*196/64,s=l*196%64;for(int h=0;h<4;h++){uint64_t z=(d==1?r.a:r.b)[h],t=(d==1?r.b:r.a)[h];x.an[j+h]|=z<<s;x.bn[j+h]|=t<<s;if(s&&j+h+1<W){x.an[j+h+1]|=z>>(64-s);x.bn[j+h+1]|=t>>(64-s);}}}
    if(r.s>=0)x.an[12]|=1ull<<(16+r.s);
    bool indep=false;
    for(int w=0;w<W;w++){uint64_t sum=(x.an[w]|x.bn[w])&(w==12?65535ull:~0ull);while(sum){int o=countr_zero(sum),j=w*64+o;if(!have[j]){piv[j]=x;have[j]=true;indep=true;break;}
      add(x,piv[j],bool((x.an[w]^piv[j].an[w])&(1ull<<o))==false,w);
      sum=(x.an[w]|x.bn[w])&(w==12?65535ull:~0ull);}
     if(indep)break;}
    if(!indep&&((x.an[12]|x.bn[12])>>16)){array<int,9> row;for(int j=0;j<9;j++)row[j]=int(x.an[12]>>(16+j)&1)+2*int(x.bn[12]>>(16+j)&1);ker.push_back(row);}
   }
   for(int t=0;t<3;t++){vector<array<int,9>> J,K;
    for(auto g:ker){array<int,9> z{},c{};for(int j=0;j<7;j++){z[j]=g[P[t][j]];for(int l=0;l<2;l++)c[l]=(c[l]+z[j]*L[t][l][j])%3;}J.push_back(z);K.push_back(c);}
    int r=rk(J,7)-rk(K,2);hist[t][r]++;
    if(r){good[t]++;cout<<t<<" "<<r;for(int z:ln)cout<<" "<<z;cout<<"\n";}
   }
   if((++count)%1000==0)cerr<<"progress "<<count<<" "<<good[0]<<" "<<good[1]<<" "<<good[2]<<endl;
 }
 for(int t=0;t<3;t++){cerr<<"case "<<t;for(auto z:hist[t])cerr<<" "<<z;cerr<<endl;}
}
