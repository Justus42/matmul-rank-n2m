#include <bits/stdc++.h>
using namespace std;
struct Basis{array<uint64_t,40> b{};int r=0;void add(uint64_t x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}};
int w(int a,int b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
int keil(int p,int v){return w(p,v&7)|(w(p,v>>3)<<3);}
uint64_t ten(int p,int x,int n){uint64_t r=0;for(int j=0;j<3;j++)if(p>>j&1)r^=uint64_t(x)<<(n*j);return r;}
int rbase(int p,int alpha){int x=0;for(int j=0;j<3;j++)if(alpha>>j&1)x^=p<<(3*j);return x;}
int eps(int c,int v){return (c==0?v:c==1?v<<3:v^(v<<3));}
int main(int argc,char**argv){
 ifstream in(argv[1]); int s,t,d;
 int caseid=0; map<int,set<int>> KM; {ifstream kin(argv[2]);int id,n;while(kin>>id>>n){for(int i=0,k;i<n;i++){kin>>k;KM[id].insert(k);}}}
 while(in>>s>>t>>d){
  caseid++;
  vector<int>Z(d);for(int&v:Z)in>>v;
  int ni;in>>ni;vector<int>ids(ni);for(int&v:ids)in>>v;
  int n=9+d,needD=27-3*(13-n);
  vector<int> zs(1<<d);
  for(int x=0;x<(1<<d);x++)for(int j=0;j<d;j++)if(x>>j&1)zs[x]^=Z[j];
  int qc=6-d;
  vector<int> lift{0}; auto reduce=[&](int v){int x=v;for(int j=d-1;j>=0;j--){int k=31-__builtin_clz(unsigned(Z[j]));if(x>>k&1)x^=Z[j];}return x;};
  for(int i=1;i<64;i++){int v=reduce(i);if(v==i)lift.push_back(v);}
  assert(lift.size()==(1u<<qc));
  auto pack=[&](int a,int b,int c){return a^(b<<6)^(c<<12);};
  int m0=pack(reduce(1),reduce(2),reduce(4)),m1=pack(reduce(8),reduce(16),reduce(32));
  vector<array<int,8>> maps;
  for(int a:lift)for(int b:lift)for(int c:lift){
   int v=pack(a,b,c);
   if(v!=min({v,v^m0,v^m1,v^m0^m1}))continue;
   array<int,8> r{};for(int P=1;P<8;P++)r[P]=((P&1)?a:0)^((P&2)?b:0)^((P&4)?c:0);
   maps.push_back(r);
  }
  static uint16_t tab[8][64][64];
  memset(tab,0,sizeof(tab));
  for(int P=1;P<8;P++)for(int v=0;v<64;v++)for(int k=0;k<(1<<d);k++)tab[P][v][keil(P,v^zs[k])]|=uint16_t(1u<<k);
  // All allowed label keys, ignoring exact local support. Actual supports only shrink.
  struct Key{int p,q,a,b,c;array<int,3> g;};
  vector<Key>K;
  for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)
   for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++){
    int g0=(a?s:0)^(c?t:0),g1=(b?s:0)^(c?t:0),g2=(a^b)?s:0;
    if(__builtin_parity(unsigned(p&g0))||__builtin_parity(unsigned(q&g1))||__builtin_parity(unsigned((p^q)&g2)))continue;
    K.push_back({p,q,a,b,c,{eps(0,g0),eps(1,g1),eps(2,g2)}});
   }
  long long called=0,passed=0,full=0;
  int maxPure=0,maxD=0,maxJoint=0;map<int,set<array<int,3>>> budgets;
  for(int i=0;i<(int)maps.size();i++)for(int j=i;j<(int)maps.size();j++)for(int k=j;k<(int)maps.size();k++){
   called++;
   int F[8][8]{};
   for(int P=1;P<8;P++)for(int a=0;a<8;a++)F[P][a]=((a&1)?maps[i][P]:0)^((a&2)?maps[j][P]:0)^((a&4)?maps[k][P]:0);
   Basis D;
   auto ep=[&](int P,int g){
    bool exists=false;
    for(int a=0;a<8;a++)for(unsigned ms=tab[P][F[P][a]][g];ms;ms&=ms-1){
     int z=__builtin_ctz(ms);
     D.add(ten(P,rbase(P,a)|(z<<9),n));exists=true;
    }
    return exists;
   };
   for(int P=1;P<8;P++)ep(P,0);
   maxPure=max(maxPure,D.r);
   if(D.r<needD-5)continue;
   bool ok=true;
   for(int c=0;c<3;c++)ok&=ep(1,eps(c,s));
   for(int c=0;c<2;c++)ok&=ep(2,eps(c,t));
   if(!ok)continue;
   maxD=max(maxD,D.r);if(D.r<needD)continue;
   passed++;
   Basis Nfull,NI,IN,IP,IC;
   auto norm=[&](int p,int a,int R,int v){
    uint64_t out=0;
    for(int h=0;h<3;h++)if(a>>h&1)out^=uint64_t(w(p,R))<<(3*h);
    out^=uint64_t(keil(p,v))<<9;return out;
   };
   for(int P=1;P<8;P++)for(int x=0;x<n;x++){
    int a=0,R=0,v=0;
    if(x<9){a=1<<(x/3);R=1<<(x%3);v=F[R][a];}
    else v=zs[1<<(x-9)];
    Nfull.add(norm(P,a,R,v));
   }
   map<int,Basis> KeyNorm;
   for(auto z:K){
    int p=z.p,q=z.q,R=p^q;
    for(int a=0;a<8;a++){
     unsigned M=tab[p][F[p][a]][z.g[0]],N=tab[q][F[q][a]][z.g[1]],L=tab[R][F[R][a]][z.g[2]];
     for(unsigned mm=M;mm;mm&=mm-1){int x=__builtin_ctz(mm);bool good=false;
      for(unsigned nn=N;nn;nn&=nn-1){int y=__builtin_ctz(nn);if(L>>(x^y)&1){good=true;break;}}
      if(good){
       D.add(ten(q,rbase(p,a)|(x<<9),n));
       int key=p+8*q+64*z.a+128*z.b+256*z.c;
       uint64_t value=norm(q,a,p,F[p][a]^zs[x]);
       // raw output after subtracting one-package Y and the extra Y.
       value^=uint64_t((z.b?s:0)^(z.c?t:0))<<9;
       if(!z.a&&!z.b&&!z.c){NI.add(value);int rx=rbase(p,a)|(x<<9);IN.add(rx);IP.add(ten(p,rx,n));IC.add(ten(p,rx,n));IC.add(ten(q,rx,n));}
       else KeyNorm[key].add(value);
      }
     }
    }
   }
   maxJoint=max(maxJoint,D.r);
   if(D.r==3*n){
    full++;
    for(int id:ids){
     Basis NN=NI;
     for(int key:KM[id]){auto it=KeyNorm.find(key);if(it!=KeyNorm.end())for(uint64_t v:it->second.b)NN.add(v);}
     if(NN.r<Nfull.r)continue;
     array<int,3> z={IN.r+13-n,IP.r+3*(13-n),IC.r+3*(13-n)};
     if(budgets[id].insert(z).second)
      cout<<"witness "<<caseid<<" "<<id<<" "<<z[0]<<" "<<z[1]<<" "<<z[2]<<" "<<maps[i][1]<<" "<<maps[i][2]<<" "<<maps[i][4]<<" "<<maps[j][1]<<" "<<maps[j][2]<<" "<<maps[j][4]<<" "<<maps[k][1]<<" "<<maps[k][2]<<" "<<maps[k][4]<<"\n";
    }
   }

  }
  cout<<"case "<<caseid<<" "<<s<<" "<<t<<" "<<d<<" "<<called<<" "<<passed<<" "<<maxPure<<" "<<maxD<<" "<<maxJoint<<" "<<full<<" ids";
  for(int v:ids){cout<<" "<<v<<":";for(auto a:budgets[v])cout<<a[0]<<","<<a[1]<<","<<a[2]<<";";}cout<<"\n"<<flush;
 }
}
