#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Basis { U b[45]{}; int r=0; bool add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return 1;}}return 0;} };
int wedge(int a,int b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
int keil(int p,int v){return wedge(p,v&7)|(wedge(p,v>>3)<<3);}
int eps(int c,int v){return c==0?v:c==1?v<<3:v^(v<<3);}
int vec(int p,int a){int r=0;for(int j=0;j<5;j++)if(a>>j&1)r^=p<<(3*j);return r;}
U ten(int p,int x){U r=0;for(int j=0;j<3;j++)if(p>>j&1)r^=U(x)<<(15*j);return r;}
int norm(int p,int x){int r=0;for(int j=0;j<5;j++)r^=wedge(p,(x>>(3*j))&7)<<(3*j);return r;}
struct Key{int p,q,k;vector<pair<int,int>> vv;};
struct Model{int id,P,s,t[3],ds[3],B[3],minD;vector<Key>K;vector<int>M[3];};
struct Shape {vector<int>Z,ids;};
int main(int argc,char**argv){
 vector<Model>mods;ifstream mi(argv[1]);int id;
 while(mi>>id){Model m;m.id=id;mi>>m.P>>m.s>>m.t[0]>>m.t[1];m.t[2]=m.t[0]^m.t[1];for(int&v:m.ds)mi>>v;for(int&v:m.B)mi>>v;int n;mi>>m.minD>>n;while(n--){Key k;mi>>k.p>>k.q>>k.k;int aa[3]={k.k&1,k.k>>1&1,(k.k&1)^(k.k>>1&1)},b=k.k>>2;
 int g[3];for(int c=0;c<3;c++)g[c]=eps(c,(aa[c]?m.s:0)^(b?m.t[c]:0));
 for(int v=0;v<64;v++)if(keil(k.p,v)==g[0])for(int w=0;w<64;w++)if(keil(k.q,w)==g[1]&&keil(k.p^k.q,v^w)==g[2])k.vv.emplace_back(v,w);
 m.K.push_back(k);}
 for(int c=0;c<3;c++){mi>>n;while(n--){int v;mi>>v;m.M[c].push_back(v);}}mods.push_back(m);}
 vector<Shape>sh;ifstream si(argv[2]);int d;while(si>>d){Shape S;S.Z.resize(d);for(int&v:S.Z)si>>v;int n;si>>n;S.ids.resize(n);for(int&v:S.ids)si>>v;sh.push_back(S);}
 // Optional single dimension for independent reference runs.
 int only=argc>3?atoi(argv[3]):0;
 struct Stats{uint64_t total=0,key=0,in=0,ip=0,ic=0,ds=0,full=0,nu=0,mat=0;int bestJ=0,bestIP=0,bestIC=0;};
 vector<array<Stats,5>> st(mods.size());
 // Report one normalized image per model/size/budget (not a simultaneous Brent witness).

 for(int si=0;si<(int)sh.size();si++){
  auto &S=sh[si];int d=S.Z.size(),n=9+d,ker=13-n;if(only&&only!=d)continue;
  auto red=[&](int v){for(int i=d-1;i>=0;i--){int z=S.Z[i];int k=31-__builtin_clz(unsigned(z));if(v>>k&1)v^=z;}return v;};
  int R[64];for(int i=0;i<64;i++)R[i]=red(i);
  vector<int>lift;for(int v=1;v<64;v<<=1)if(R[v]==v)lift.push_back(v);
  auto pack=[&](int a,int b,int c){return a^(b<<6)^(c<<12);};
  Basis gauge;gauge.add(pack(R[1],R[2],R[4]));gauge.add(pack(R[8],R[16],R[32]));
  vector<int>mapsBasis;for(int j=0;j<3;j++)for(int v:lift)if(gauge.add(v<<(6*j)))mapsBasis.push_back(v<<(6*j));
  int kdim=mapsBasis.size(),N=1<<kdim;
  vector<int>maps(N);vector<array<int,8>>F(N);
  // Coset evaluation and allowed aligned point sets for all quotient maps.
  vector<array<int,4>>gmask(N);
  for(int m=0;m<N;m++){int x=0;for(int i=0;i<kdim;i++)if(m>>i&1)x^=mapsBasis[i];maps[m]=x;
   for(int p=1;p<8;p++)F[m][p]=((p&1)?(x&63):0)^((p&2)?((x>>6)&63):0)^((p&4)?(x>>12):0);
   for(int b=0;b<4;b++)for(int p=1;p<8;p++)if(R[vec(p,b)]==F[m][p])gmask[m][b]|=1<<p;
  }
  // For a key, quotient feasibility depends only on one vector in the subspace of
  // three normalized coefficient maps. Check all nonzero keys, as every key is
  // realizable by a linear combination at its fixed left matrix at equality.
  struct Pre{int id;vector<vector<unsigned char>>ok;};
  vector<Pre>pr;
  for(int id:S.ids){Pre a{id,{}};for(auto&K:mods[id].K){vector<unsigned char>ok(N);for(int v=0;v<N;v++)for(auto [x,y]:K.vv)if(R[x]==F[v][K.p]&&R[y]==F[v][K.q]){ok[v]=1;break;}a.ok.push_back(move(ok));}pr.push_back(move(a));}
  auto test=[&](int a,int b,int c){
   int v[8]={0,a,b,a^b,c,a^c,b^c,a^b^c};
   vector<int>cs;
   for(int h=0;h<(int)pr.size();h++){auto &q=pr[h];auto &ss=st[q.id][d];ss.total++;bool ok=true;for(auto &kk:q.ok){bool one=false;for(int x:v)one|=kk[x];if(!one){ok=false;break;}}if(ok){ss.key++;cs.push_back(q.id);}}
   if(cs.empty())return;
   Basis IN,IP,IC,NI;
   for(int alpha=0;alpha<8;alpha++)for(int delta=0;delta<4;delta++){
    int h=alpha|(delta<<3);if(!h)continue;int mask=gmask[v[alpha]][delta];if(__builtin_popcount(unsigned(mask))<3)continue;
    int pts[7],nn=0;for(int p=1;p<8;p++)if(mask>>p&1){pts[nn++]=p;int x=vec(p,h);IN.add(x);IP.add(ten(p,x));IC.add(ten(p,x));}
    for(int i=0;i<nn;i++)for(int j=i+1;j<nn;j++){int p=pts[i],q=pts[j];IC.add(ten(q,vec(p,h)));NI.add(norm(q,vec(p,h)));}
   }
   for(int id:cs){auto&ss=st[id][d];ss.bestJ=max(ss.bestJ,IN.r+ker);ss.bestIP=max(ss.bestIP,IP.r+3*ker);ss.bestIC=max(ss.bestIC,IC.r+3*ker);}
   if(IN.r+ker<12)return;
   for(int id:cs)st[id][d].in++;
   if(IP.r+3*ker<21)return;
   for(int id:cs)st[id][d].ip++;
   if(IC.r+3*ker<30)return;
   for(int id:cs)st[id][d].ic++;
   // Build explicit joint image of X: basis of constant A^3, plus Z; raw
   // lift of each map is chosen in quotient representative coordinates.
   Basis fullNorm;for(int alpha=0;alpha<8;alpha++)for(int p=1;p<8;p++){
    int x=vec(p,alpha)|(F[v[alpha]][p]<<9);
    for(int q=1;q<8;q++)fullNorm.add(norm(q,x));
   }for(int z:S.Z)for(int q=1;q<8;q++)fullNorm.add(norm(q,z<<9));
   for(int id:cs){auto&m=mods[id];auto&ss=st[id][d];Basis Ds=IP, Out=IC, norms=NI;
    // Pure aligned right images, and all natural label representatives at
    // every point allowed by the local mask. No independence is assumed here.
    for(int cc=0;cc<3;cc++)for(int l=0;l<(int)m.M[cc].size();l++)
     for(int p=1;p<8;p++)if(m.M[cc][l]>>p&1){
      int g=eps(cc,((l&1)?m.s:0)^((l&2)?m.t[cc]:0));
      for(int alpha=0;alpha<8;alpha++)for(int w=0;w<64;w++)if(R[w]==F[v[alpha]][p]&&keil(p,w)==g)Ds.add(ten(p,vec(p,alpha)|(w<<9)));
     }
    if(Ds.r<m.minD-3*ker)continue;ss.ds++;
    for(auto x:Ds.b)Out.add(x);
    for(int kk=0;kk<(int)m.K.size();kk++){auto&K=m.K[kk];for(int alpha=0;alpha<8;alpha++)for(auto [x,y]:K.vv)if(R[x]==F[v[alpha]][K.p]&&R[y]==F[v[alpha]][K.q]){
     int rr=vec(K.p,alpha)|(x<<9);
     Out.add(ten(K.q,rr));
     // subtract a1 package correction, which has known moving raw wedge in color0.
     // b*cross of the actual extra Omega can be removed by one fixed shear.
     int nx=norm(K.q,rr)^((K.k&2)?(m.s<<9):0);
     nx|=(K.k>>2)<<15;
     norms.add(nx);
    }}
    if(Out.r<3*n)continue;ss.full++;
    if(norms.r<fullNorm.r+1)continue;ss.nu++;
    ss.mat++;
    {cout<<"witness "<<id<<" "<<d<<" "<<IN.r+ker<<" "<<IP.r+3*ker<<" "<<IC.r+3*ker<<" Z";for(int z:S.Z)cout<<" "<<z;cout<<" maps "<<maps[a]<<" "<<maps[b]<<" "<<maps[c]<<" D "<<Ds.r<<" norm "<<norms.r<<" "<<fullNorm.r<<"\n";cout.flush();}
   }
  };
  // RREF basis of every subspace of the normalized map space of dim <=3.
  test(0,0,0);
  for(int r=1;r<=3;r++){
   for(int piv=1;piv<N;piv++)if(__builtin_popcount(unsigned(piv))==r){
    int pp[3]{},ii=0;for(int i=0;i<kdim;i++)if(piv>>i&1)pp[ii++]=i;
    vector<pair<int,int>>free;
    for(int i=0;i<r;i++)for(int j=0;j<pp[i];j++)if(!(piv>>j&1))free.emplace_back(i,j);
    int vs[3]={};for(int i=0;i<r;i++)vs[i]=1<<pp[i];
    for(unsigned t=0;t<(1u<<free.size());t++){
     if(t){int f=__builtin_ctz(t);vs[free[f].first]^=1<<free[f].second;}
     test(vs[0],vs[1],vs[2]);
    }
   }
  }
  if(si%100==0)cerr<<"shape "<<si<<" / "<<sh.size()<<" d "<<d<<" k "<<kdim<<endl;
 }
 for(int id=0;id<(int)mods.size();id++)for(int d=2;d<=4;d++)if(st[id][d].total){auto&s=st[id][d];cout<<"model "<<id<<" d "<<d<<" total "<<s.total<<" key "<<s.key<<" in "<<s.in<<" ip "<<s.ip<<" ic "<<s.ic<<" Ds "<<s.ds<<" full "<<s.full<<" norm "<<s.nu<<" pass "<<s.mat<<" best "<<s.bestJ<<","<<s.bestIP<<","<<s.bestIC<<"\n";}
}
