#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct B{int b[12]={};int red(int x)const{for(int j=11;j>=0;j--)if(x>>j&1)x^=b[j];return x;}void add(int x){x=red(x);if(x)b[31-__builtin_clz(x)]=x;}};
struct Eq{int b[17]={};bool add(int x){while(x&65535){int j=31-__builtin_clz(x&65535);if(!b[j]){b[j]=x;return 1;}x^=b[j];}return !x;}};
int tn(int p,int x){int z=0;for(int j=0;j<3;j++)if(p>>j&1)z|=x<<(4*j);return z;}
int tr(int x,int h){int z=0,e=0;for(int j=0;j<3;j++){int a=x>>(5*j)&31;assert(a<4);if(h&&(a&2))z|=1<<j;if(__builtin_parity(a))e|=1<<j;}assert(!e||e==4);return z|(e?8:0);}
struct Graph{int id;array<int,6>N;vector<array<int,4>>R;vector<array<int,8>>K;};
vector<Graph>G;
struct Shape{int id,g,sl,em,prof;};vector<Shape>S;
struct Check{bool ok;Eq e;};
Check T[6][2][3][128][2];
Check local(const Graph&g,int h,int c,int mask,int eta){
 B b;for(int p=1;p<8;p++)if(mask>>(p-1)&1)b.add(tn(p,p));if(eta)b.add(tn(4,8));
 int N[6];for(int i=0;i<6;i++)N[i]=tr(g.N[i],h);
 Eq e;auto add=[&](int p,int t,int y,int k){
  int z=tn(p,y),v[16]={};
  if(t&1){z^=tn(1,N[c]);v[c]=tn(1,1);}
  if(t&2){z^=tn(2,N[c+3]);v[c+3]=tn(2,2);}
  if(k>=0)v[6+k]=tn(p,p);
  z=b.red(z);int M=z;for(int j=0;j<16;j++){v[j]=b.red(v[j]);M|=v[j];}
  while(M){int l=__builtin_ctz(M);M&=M-1;int q=((z>>l)&1)<<16;for(int j=0;j<16;j++)if(v[j]>>l&1)q|=1<<j;if(!e.add(q))return false;}return true;
 };
 for(auto v:g.R)if(v[0]==c&&!add(v[1],v[3],tr(v[2],h),-1))return {false,{}};
 for(int k=0;k<(int)g.K.size();k++){auto v=g.K[k];int p[3]={v[1],v[2],v[1]^v[2]},t[3]={v[3],v[4],v[3]^v[4]}; 
  // eta must be established from actual H before scalar projection (only eta bit after tr is correct).
  // E-active common alpha has no effect on phi since alpha is a multiple of eta, not gamma.
  int a=-1;for(int w=0;w<2;w++){bool ok=1;for(int j=0;j<3;j++){
   int x=v[5+j],ee=0;for(int l=0;l<3;l++)if(__builtin_parity(x>>(5*l)&3))ee|=1<<l;
   ee^=w*p[j];if(ee&&ee!=4)ok=0;
  }if(ok){assert(a<0);a=w;}}
  assert(a>=0);
  // the representative tr(y) may have arbitrary eta point before adjustment:
  // computed separately below by corrected input, not tr(v[5+j]) directly.
  int ee=0,x=v[5+c];for(int l=0;l<3;l++)if(__builtin_parity(x>>(5*l)&3))ee|=1<<l;ee^=a*p[c];
  int y0=0;for(int l=0;l<3;l++)if(h&&(x>>(5*l+1)&1))y0|=1<<l;y0|=ee?8:0;
  if(!add(p[c],t[c],y0,k))return {false,{}};
 }
 return {true,e};
}
bool test(const Shape&s,int V0,int h){
 int k=s.sl|V0;Eq e;
 for(int c=0;c<3;c++){auto &v=T[s.g][h][c][(k>>(7*c))&127][s.em>>c&1];if(!v.ok)return 0;for(int x:v.e.b)if(x&&!e.add(x))return 0;}
 return 1;
}
const int LIM=1024, NW=16;
using Mask=array<U,NW>;
void OR(Mask&x,const Mask&y){for(int i=0;i<NW;i++)x[i]|=y[i];}
map<int,Mask> eqpat[2][5];
int Pnt[42][3];
unordered_map<int,array<Mask,2>>cache;
long long N=0;vector<array<long long,2>>ct;
void visit(const vector<int>&sel){
 N++;int V0=0;for(int i:sel)for(int c=0;c<3;c++)V0|=1<<(7*c+Pnt[i][c]-1);
 auto it=cache.find(V0);
 if(it==cache.end()){array<Mask,2>m{};for(int h=0;h<2;h++)for(int i=0;i<(int)S.size();i++)if(test(S[i],V0,h)){m[h][i/64]|=1ull<<(i%64);}it=cache.emplace(V0,m).first;}
 auto &m=it->second;
 return;
 for(int h=0;h<2;h++)for(int s=sel.size();s<=4;s++){
  int x[4];function<void(int,int)> rec=[&](int i,int used){if(i==s){if(used!=(1<<(int)sel.size())-1)return;int v=0,z=0;for(int j=0;j<s;j++)for(int k=j+1;k<s;k++,z++)for(int c=0;c<3;c++)if(Pnt[x[j]][c]==Pnt[x[k]][c])v|=1<<(3*z+c);OR(eqpat[h][s][v],m[h]);return;}for(int k=0;k<(int)sel.size();k++){x[i]=sel[k];rec(i+1,used|(1<<k));}};rec(0,0);
 }
}
int main(){ifstream f("symkeys.txt");int n;
 while(f>>n){assert(n==1);Graph g;f>>g.id;for(int&x:g.N)f>>x;f>>n;for(int j=0;j<n;j++){int c;f>>c;for(int p=1;p<8;p++){int pp,x,t;f>>pp>>x>>t;assert(pp==p);if(x||t)g.R.push_back({c,p,x,t});}}f>>n;g.K.resize(n);for(auto&v:g.K)for(int&x:v)f>>x;G.push_back(g);}
 assert(G.size()==6);ifstream f2("symshapes.txt");Shape s;int gid;while(f2>>s.id>>gid>>s.sl>>s.em>>s.prof){s.g=find_if(G.begin(),G.end(),[&](auto &x){return x.id==gid;})-G.begin();assert(s.g<6);S.push_back(s);}assert(S.size()<=LIM);
 for(int j=0;j<6;j++)for(int h=0;h<2;h++)for(int c=0;c<3;c++)for(int m=0;m<128;m++)for(int e=0;e<2;e++)T[j][h][c][m][e]=local(G[j],h,c,m,e);
 int id=0;for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){Pnt[id][0]=p;Pnt[id][1]=q;Pnt[id++][2]=p^q;}
 vector<int>v;function<void(int,int)>rec=[&](int i,int r){if(!r){visit(v);return;}for(int j=i;j<42;j++){v.push_back(j);rec(j+1,r-1);v.pop_back();}};for(int s=1;s<=4;s++)rec(0,s);
 cerr<<"orientation sets "<<N<<" distinct supports "<<cache.size()<<" shapes "<<S.size()<<"\n";
 vector<int> keys;for(auto&v:cache)keys.push_back(v.first);sort(keys.begin(),keys.end());for(int k:keys){cout<<k;for(auto&m:cache[k])for(U x:m)cout<<" "<<x;cout<<"\n";}
}
