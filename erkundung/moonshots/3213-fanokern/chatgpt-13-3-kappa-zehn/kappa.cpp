#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t;
int high(U v) {auto a=(uint64_t)(v>>64), b=(uint64_t)v; return a?127-__builtin_clzll(a):63-__builtin_clzll(b);}
template<int N> struct S {
 array<U,N> p{}; U m=0; int n=0;
 U rem(U x) const {U z=m;while(z){int i=high(z);z^=U(1)<<i;if(x>>i&1)x^=p[i];}return x;}
 bool add(U x){while(x){int i=high(x);assert(i<N);if(p[i])x^=p[i];else{p[i]=x;m|=U(1)<<i;++n;return 1;}}return 0;}
 vector<U> vec()const{vector<U> r;for(U x:p)if(x)r.push_back(x);return r;}
};
U xorv(const vector<U>&Z,U x){U a=0;while(x){int i=high(x);x^=U(1)<<i;a^=Z.at(i);}return a;}
vector<U> ker(const vector<U>&Z){
 U p[128]={},q[128]={};vector<U> K;
 for(int i=0;i<int(Z.size());++i){
  U x=Z[i],r=U(1)<<i;
  while(x){int h=high(x);if(!p[h]){p[h]=x;q[h]=r;break;}x^=p[h];r^=q[h];}
  if(!x)K.push_back(r);
 }
 return K;
}
U t(int p,int x){U z=0;for(int i=0;i<3;++i)if(p>>i&1)z|=U(x)<<(13*i);return z;}
U path(int p,int q,int x,int y){return t(p,x)|(t(q,y)<<39)|(t(p^q,x^y)<<78);}
vector<U> cols(const S<117>&B,int p,int q){
 vector<U> Z;for(int i=0;i<26;++i)Z.push_back(B.rem(path(p,q,i<13?1<<i:0,i>=13?1<<(i-13):0)));
 S<117> T;for(U x:Z)T.add(x);return T.vec();
}
struct Hash { size_t operator()(U x)const{return uint64_t(x)^(uint64_t(x>>64)*0x9e3779b97f4a7c15ULL);} };
long long nrows=0,nkern=0,ncanon=0,ncross=0,nwin=0,ndef=0,ncos=0,nactive=0;
int fr[10],qpc[21],frF[42][3],L[7][3]={{1,2,3},{1,4,5},{1,6,7},{2,4,6},{2,5,7},{3,4,7},{3,5,6}};
vector<pair<int,vector<vector<int>>>> O;
vector<pair<int,vector<int>>> sel;
ofstream out;
int rrk[3]={7,8,8};
int extra=0;
long long npaths=0,nfull=0;
vector<pair<int,int>> changes;
int marked_mask=0;
int nf=0;
long long fullframes=0;
vector<int> key(int i,int j){
 vector<int> K;
 for(auto&[c,R]:sel){
  S<10> A;
  for(int x:R){if(i>=0&&(x>>i&1))x^=1<<j;A.add(x);}
  auto T=A;
  for(int p=0;p<11;++p)if(A.p[p])
   for(int q=p+1;q<11;++q)if(T.p[q]>>p&1)T.p[q]^=T.p[p];
  for(U v:T.p)if(v)K.push_back(int(v));
 }
 return K;
}
void rr(vector<vector<int>>&D,const vector<int>&I,int d,int forced){
 int n=I.size(); vector<int> lm(7);for(int i=0;i<n;++i)lm[fr[I[i]]/6]|=1<<i;
 for(int pv=0;pv<(1<<n);++pv)if(__builtin_popcount(pv)==d){
  vector<vector<int>> E;
  for(int i=0;i<n;++i)if(pv>>i&1){
   E.emplace_back();
   for(int f=0;f<(1<<i);++f)if(!(f&pv))E.back().push_back(f|(1<<i));
  }
  vector<int> V;
  function<void(int)> run=[&](int i){
   if(i==d){
    for(int u=1;u<(1<<d);++u){
     int x=0;for(int j=0;j<d;++j)if(u>>j&1)x^=V[j];
     for(int l:lm)if((x&~l)==0)return;
    }
    vector<int> R;
    for(int x:V){int r=0;for(int j=0;j<n;++j)if(x>>j&1)r|=1<<I[j];R.push_back(r);}
    if(forced){S<10>S0;for(int u:R)S0.add(u);if(S0.rem(forced))return;}
    D.push_back(R);return;
   }
   for(int z:E[i]){V.push_back(z);run(i+1);V.pop_back();}
  };
  run(0);
 }
}
struct Counts {uint64_t frames=0,budget=0,pre15=0,grid=0,kernels=0,raw=0,lifts=0,geometry=0,active=0,full=0;} C;
int fr2id[8][8], job=0, jobs=1;
int startLoad=0,endLoad=10000;
vector<array<int,7>> gLine;
vector<array<int,42>> gFrame;
vector<int> stab;
int load[7], idload=0;
template<int N> vector<int> all(const S<N>&V){
 vector<int> I{0};
 for(auto z:V.vec()){int n=I.size();for(int i=0;i<n;++i)I.push_back(I[i]^int(z));}
 return I;
}
struct P156 { U a=0,b=0; };
struct BS156 {
 P156 M[156]{};int n=0;
 bool add(P156 R){
  while(R.a||R.b){int h=R.b?78+high(R.b):high(R.a);if(!M[h].a&&!M[h].b){M[h]=R;++n;return true;}R.a^=M[h].a;R.b^=M[h].b;}return false;
 }
};
void examine(int* E,int addp,int addx,const vector<int>& ks){
 ++C.lifts;
 S<117>B;S<39>B0,Tc[3];S<13> W[3],Wout[8],Ul[3][8];
 auto put=[&](int c,int p,int x){
   if(!x)return;
   U u=t(p,x);Tc[c].add(u);W[c].add(x);Ul[c][p].add(x);
   for(int h=1;h<8;++h)if(__builtin_parity(h&p))Wout[h].add(x);
 };
 for(int i=0;i<10;++i){
  int x[3]={E[i],E[i+10],E[i]^E[i+10]};
  if(!x[0]||!x[1]||!x[2])return; // verified below in report: zero in a binary Omega with independent cross impossible.
  for(int c=0;c<3;++c)put(c,frF[fr[i]][c],x[c]);
 }
 if(addp)put(2,addp,addx);
 if(Tc[0].n!=7||Tc[1].n!=8||Tc[2].n!=9||W[0].n!=7||W[1].n!=8||W[2].n!=8)return;
 for(int h=1;h<8;++h)if(Wout[h].n<12)return;
 for(int c=0;c<3;++c)for(U z:Tc[c].vec()){B.add(z<<(39*c));B0.add(z);}
 if(B0.n!=24)return;
 for(int c=0;c<3;++c){
  auto S1=B0;
  for(auto z:W[c].vec())for(int p:{1,2,4})S1.add(t(p,int(z)));
  if(S1.n!=(c==0?38:39))return;
 }
 for(int i=0;i<10;++i) B0.add(t(frF[fr[i]][0],E[i+10]));
 if(B0.n!=34)return;
 ++C.geometry;
 map<U,map<int,int>> F9;
 for(int q=1;q<8;++q)for(int k:ks){
  U z=Tc[2].rem(t(q,k));if(z)F9[z][q]=k;
 }
 for(auto&[z,Qs]:F9)if(Qs.size()==3){
  for(int T0=1;T0<8;++T0)if(Ul[1][T0].n)
  for(int p=1;p<8;++p)if(p<(p^T0)&&(Qs.count(p)||Qs.count(p^T0))){
   int h=0;for(int z=1;z<8;++z)if(!__builtin_parity(z&p)&&!__builtin_parity(z&(p^T0)))h=z;
   assert(h);if(Wout[h].n!=13)continue;
   vector<pair<int,S<13>>> eqs;
   for(int P:{p,p^T0})for(auto[q,k]:Qs)if(int A=P^q){
    auto M=Ul[0][A];
    for(U u:Ul[1][P].vec())M.add(u);
    for(U u:Ul[2][q].vec())M.add(u);
    eqs.emplace_back(k,M);
   }
   for(int x:all(Ul[1][T0]))if(x&&W[2].rem(x)){
    bool ok=true;for(auto&[k,M]:eqs)if(M.rem(x^k)){ok=false;break;}if(!ok)continue;
    U w=(Tc[1].rem(t(p,x))<<39)|(z<<78);
    auto V=B;assert(V.add(w));++C.active;
    BS156 m;
    vector<array<int,4>> factors;
    for(int a=0;a<8;++a)for(int b=0;b<8;++b)if(a||b){
     vector<U> A;for(int i=0;i<26;++i)A.push_back(V.rem(path(a,b,i<13?1<<i:0,i>=13?1<<(i-13):0)));
     for(U r:ker(A)){
      P156 R;for(int i=0;i<3;++i){if(a>>i&1)R.a|=r<<(26*i);if(b>>i&1)R.b|=r<<(26*i);}
      if(m.add(R))factors.push_back({a,b,int(r&8191),int(r>>13)});
     }
    }
    out<<"span "<<m.n<<" load "<<idload<<" r9 "<<rrk[2]<<"\n";
    if(m.n==64){
     ++C.full;
     out<<"hit "<<rrk[2]<<" load "<<idload<<"\n";
     for(auto f:factors){for(int z:f)out<<z<<" ";out<<"\n";}
     out.flush();
    }
   }
  }
 }
}
// Fano rectangle templates in 2D, independently of the right lift.
struct Pattern{int T,p,h;array<int,3> q,k;};
vector<Pattern> patterns[8][8][8];
void init_patterns(){
 for(int a=1;a<8;++a)for(int b=1;b<8;++b)if(b!=a)
  for(int c=1;c<8;++c)if(c!=a&&c!=b){
   S<39>B;B.add(t(a,1));B.add(t(b,2));B.add(t(c,3));
   map<U,map<int,int>> D;
   for(int q=1;q<8;++q)for(int k=1;k<4;++k){U z=B.rem(t(q,k));if(z)D[z][q]=k;}
   for(auto &[z,M]:D)if(M.size()==3){
    array<int,3> Q,K;int i=0;for(auto [q,k]:M){Q[i]=q;K[i++]=k;}
    for(int p=1;p<8;++p)for(int q=p+1;q<8;++q)if(M.count(p)||M.count(q)){
     int h=0;for(int z=1;z<8;++z)if(!__builtin_parity(z&p)&&!__builtin_parity(z&q))h=z;
     patterns[a][b][c].push_back({p^q,p,h,Q,K});
    }
   }
  }
}
// The formal right-space lift.
U rawt(int p,int x){ U z=0; for(int i=0;i<3;++i)if(p>>i&1)z|=U(x)<<(14*i);return z;}
void construct(const array<S<10>,3>&R){
 S<20> H;
 for(int c=0;c<3;++c)for(U r:R[c].vec())H.add(c==0?r:c==1?r<<10:r^(r<<10));
 assert(H.n==15-rrk[2]);
 int E[20];
 for(int i=0;i<20;++i){
   U u=H.rem(U(1)<<i);int x=0, b=0;
   for(int j=0;j<20;++j)if(!H.p[j]){x|=int(u>>j&1)<<b;++b;}
   E[i]=x;
 }
 S<14> rawW[3][8];S<14> wo[8];S<42> base;
 for(int i=0;i<10;++i){
  int x[3]={E[i],E[i+10],E[i]^E[i+10]};
  if(!x[0]||!x[1]||!x[2])return;
  for(int c=0;c<3;++c){
   int p=frF[fr[i]][c];rawW[c][p].add(x[c]);base.add(rawt(p,x[c]));
   for(int h=1;h<8;++h)if(__builtin_parity(h&p))wo[h].add(x[c]);
  }
 }
 for(int h=1;h<8;++h)if(wo[h].n<(rrk[2]==8?11:12))return;
 if(base.n!=7+8+rrk[2])return;
 for(int i=0;i<10;++i)base.add(rawt(frF[fr[i]][0],E[i+10]));
 if(base.n!=25+rrk[2])return;
 // Raw Neuner right point blocks must be genuinely direct.
 S<14> W;
 for(int q=1;q<8;++q)for(U u:rawW[2][q].vec())W.add(u);
 if(W.n!=rrk[2])return;
 ++C.raw;
 vector<int> Points[8], X8[8];
 for(int p=1;p<8;++p){
  Points[p]=all(rawW[2][p]);X8[p]=all(rawW[1][p]);
 }
 S<14> mix[8][8];
 for(int P=1;P<8;++P)for(int q=1;q<8;++q)if(P!=q){
  auto& M=mix[P][q];M=rawW[0][P^q];
  for(U u:rawW[1][P].vec())M.add(u);
  for(U u:rawW[2][q].vec())M.add(u);
 }
 auto possible=[&](int a,int b,int c,int i,int j,int k,int rel){
  int y[4]={0,i,j,i^j};
  for(const auto& pat:patterns[a][b][c]){
   if(X8[pat.T].size()<2)continue;
   if(rrk[2]==8){
    if(wo[pat.h].n!=13&&!(wo[pat.h].n==12&&__builtin_parity(pat.h&c)&&wo[pat.h].rem(k)))continue;
   }else if(wo[pat.h].n!=14&&!(wo[pat.h].n==13&&wo[pat.h].rem(rel)))continue;
   int rq[6]{},val[6]{},n=0;
   const S<14>* mods[6]{};
   for(int P:{pat.p,pat.p^pat.T})for(int h=0;h<3;++h){
    int q=pat.q[h];if(P==q)continue;
    auto& M=mix[P][q];
    mods[n]=&M;val[n]=int(M.rem(y[pat.k[h]]));
    rq[n]=rrk[2]==9?int(M.rem(rel)):(q==c?int(M.rem(k)):0);
    ++n;
   }
   for(int x:X8[pat.T])if(x&&W.rem(x)){
    bool ok=true;
    for(int h=0;h<n;++h){
     int r=int(mods[h]->rem(x))^val[h];if(r&&r!=rq[h]){ok=false;break;}
    }
    if(ok)return true;
   }
  }return false;
 };
 for(int a=1;a<8;++a)for(int b=a+1;b<8;++b)for(int c=b+1;c<8;++c){
   if(rrk[2]==9){
    for(int i:Points[a])if(i)for(int j:Points[b])if(j)for(int k:Points[c])if(k){
     int r=i^j^k;assert(r);
     bool ok=true;for(int h=1;h<8;++h)if(wo[h].n==12&&!wo[h].rem(r))ok=false;
     if(!ok||!possible(a,b,c,i,j,k,r))continue;
     int l=high(r);auto quo=[&](int x){
      if(x>>l&1)x^=r;
      return (x&((1<<l)-1))|((x>>(l+1))<<l);
     };
     int D[20];for(int v=0;v<20;++v)D[v]=quo(E[v]);
     examine(D,0,0,{quo(i),quo(j),quo(k)});
    }
   }
 }
 if(rrk[2]==8)for(int a=1;a<8;++a)for(int b=a+1;b<8;++b)
  for(int i:Points[a])if(i)for(int j:Points[b])if(j)
   for(int c=1;c<8;++c)if(c!=a&&c!=b){
    int y=i^j;
    bool ok=true;for(int h=1;h<8;++h)
     if(wo[h].n==11&&(!__builtin_parity(h&c)||!wo[h].rem(y)))ok=false;
    if(ok&&possible(a,b,c,i,j,y,0))examine(E,c,y,{i,j,y});
   }
}
bool gauges(const array<S<10>,3>& R){
 vector<int> full;
 for(int h=0;h<3;++h){
  auto S0=R[h];for(int i=0;i<10;++i)if(S0.p[i])for(int j=i+1;j<10;++j)if(S0.p[j]>>i&1)S0.p[j]^=S0.p[i];
  for(U u:S0.vec())full.push_back(u);
 }
 const int moves[3]={0,1,2}; // loop below includes transvections and swaps.
 for(int i=0;i<10;++i)for(int j=0;j<10;++j)if(i!=j&&fr[i]==fr[j]){
  int k=0;
  bool larger=false;
  for(int h=0;h<3&&!larger;++h){
   S<10> S0;for(U u:R[h].vec()){if(u>>i&1)u^=U(1)<<j;S0.add(u);}
   for(int p=0;p<10;++p)if(S0.p[p])for(int q=p+1;q<10;++q)if(S0.p[q]>>p&1)S0.p[q]^=S0.p[p];
   for(U u:S0.vec()){
    if(int(u)<full[k])return false;
    if(int(u)>full[k]){larger=true;break;}
    ++k;
   }
  }
 }
 return true;
}
inline uint32_t shiftxor(uint32_t s,int x){
 if(x&1)s=((s&0x55555555u)<<1)|((s&0xaaaaaaaau)>>1);
 if(x&2)s=((s&0x33333333u)<<2)|((s&0xccccccccu)>>2);
 if(x&4)s=((s&0x0f0f0f0fu)<<4)|((s&0xf0f0f0f0u)>>4);
 if(x&8)s=((s&0x00ff00ffu)<<8)|((s&0xff00ff00u)>>8);
 if(x&16)s=(s<<16)|(s>>16);
 return s;
}
inline uint32_t addset(uint32_t s,int x){ return (s>>x&1)?s:(s|shiftxor(s,x));}
bool grid9(const int* Z){
 uint32_t W[2][8];
 for(int c=0;c<2;++c)fill(W[c],W[c]+8,1);
 for(int i=0;i<10;++i)for(int c=0;c<2;++c){
  auto& v=W[c][frF[fr[i]][c]];v=addset(v,Z[i]);
 }
 uint32_t M[8][8]{};
 for(int P=1;P<8;++P)for(int q=1;q<8;++q)if(P!=q){
  uint32_t s=W[0][P^q],z=W[1][P]&~1u;
  while(z){int i=__builtin_ctz(z);z&=z-1;s=addset(s,i);}
  M[P][q]=s;
 }else M[P][q]=~0u;
 for(int P=1;P<8;++P)for(int p=P+1;p<8;++p){
  uint32_t X=W[1][P^p]&~1u;if(!X)continue;
  X&=(M[P][P]&M[p][P])|(M[P][p]&M[p][p]);if(!X)continue;
  uint32_t ge1=0,ge2=0,ge3=0;
  for(int q=1;q<8;++q){
   auto v=M[P][q]&M[p][q];
   ge3|=ge2&v;ge2|=ge1&v;ge1|=v;
  }
  if(X&ge3)return true;
 }
 return false;
}
void kernels(){
 array<S<10>,3> R;
 auto go=[&](auto&& self,int k)->void{
  if(k==int(O.size())||O[k].first==2){
    S<10>D=R[0];for(U r:R[1].vec())D.add(r);
    if(D.n!=5)return;
    int P[15]={},nr=0,Z[10];
    int pack[10]={};int j=0;for(int u=0;u<10;++u)if(!(D.m>>u&1))pack[u]=1<<j++;
    auto add=[&](int x){
     while(x){int h=31-__builtin_clz(x);if(P[h])x^=P[h];else{P[h]=x;++nr;return;}}
    };
    for(int i=0;i<10;++i){
     int q=int(D.rem(1<<i)),z=0;
     while(q){int h=__builtin_ctz(q);q&=q-1;z|=pack[h];}Z[i]=z;
     for(int c=0;c<2;++c){int p=frF[fr[i]][c];add(((p&1)?z:0)|((p&2)?z<<5:0)|((p&4)?z<<10:0));}
    }
    if(nr!=15)return;
    ++C.pre15; if(!grid9(Z))return; ++C.grid;
    auto end=[&](auto&& it,int n)->void{
     if(n==int(O.size())){
      auto v=R[0],w=R[1];for(U x:R[2].vec()){v.add(x);w.add(x);}
      if(v.n!=3+R[2].n||w.n!=2+R[2].n)return;
      ++C.kernels;if(gauges(R))construct(R);return;
     }
     assert(O[n].first==2);auto old=R[2];
     for(const auto&A:O[n].second){for(int z:A)R[2].add(z);it(it,n+1);R[2]=old;}
    };
    end(end,k);return;
  }
  int j=O[k].first;auto old=R[j];
  for(const auto&A:O[k].second){for(int z:A)R[j].add(z);self(self,k+1);R[j]=old;}
 };
 go(go,0);
}
void work(){
  ++C.frames;
  vector<int> I[3][8];int grp[3][8][7]={};
  for(int i=0;i<10;++i){
   int l=fr[i]/6;
   for(int c=0;c<3;++c){int p=frF[fr[i]][c];I[c][p].push_back(i);++grp[c][p][l];}
  }
  int ccap[3][8]{},rbase[3]={3,2,10-rrk[2]};
  for(int c=0;c<3;++c){
   int tot=0;
   for(int p=1;p<8;++p){
    int n=I[c][p].size(),L=*max_element(grp[c][p],grp[c][p]+7);
    int d=min(n/2,n-L);ccap[c][p]=d;tot+=d;
   }
   if(tot<rbase[c])return;
  }
  int hist[42]={};for(int f:fr)++hist[f];
  for(int h:stab){
   const auto& P=gFrame[h];int i=0;
   for(;i<42;++i)if(hist[i]!=hist[P[i]])break;
   if(i<42&&hist[i]<hist[P[i]])return;
  }
  int cap[22]{};
  vector<vector<int>> saved[21][6];
  bool done[21][6]={};
  for(int i=20;i>=0;--i)cap[i]=ccap[i/7][i%7+1]+(i%7<6?cap[i+1]:0);
  auto test=[&](){
   for(int l=0;l<7;++l)if(load[l]){
    int R=0;for(int c=0;c<3;++c)for(int p=1;p<8;++p)R+=min(qpc[7*c+p-1],grp[c][p][l]);
    if(R<2*load[l]-2)return;
   }
   O.clear();
   for(int i=0;i<21;++i){
    int d=qpc[i];if(!d)continue;
    int c=i/7,p=i%7+1;
    if(!done[i][d]){rr(saved[i][d],I[c][p],d,0);done[i][d]=true;}
    if(saved[i][d].empty())return;
    O.emplace_back(c,saved[i][d]);
   }
   ++C.budget;kernels();
  };
  auto dims=[&](auto&&self,int i,int left)->void{
   if(i==21){assert(left==0);test();return;}
   int c=i/7,p=i%7+1;
   int lo=max(0,left-(i%7<6?cap[i+1]:0));
   for(int d=lo;d<=min(left,ccap[c][p]);++d){
    qpc[i]=d;self(self,i+1,i%7==6?(c<2?rbase[c+1]:0):left-d);
   }
  };
  dims(dims,0,3);
}
void iterate(int i,int l,int rem,int beg){
 if(l==7){assert(i==10);work();return;}
 if(!rem){iterate(i,l+1,l<6?load[l+1]:0,0);return;}
 for(int j=beg;j<6;++j){fr[i]=6*l+j;iterate(i+1,l,rem-1,j);}
}
void loads(int j,int n){
 if(j==7){
  if(n)return;
  for(const auto& P:gLine){int k=0;while(k<7&&load[k]==load[P[k]])++k;if(k<7&&load[k]<load[P[k]])return;}
  ++idload;
  if(idload<startLoad||idload>endLoad||idload%jobs!=job)return;
  for(int l:load)if(l>4)return; // each per-line place has 2 coordinates; at most 7 local constraints, plus one flexible constraint, plus 1 residual right coordinate => floor(9/2)=4.
  stab.clear();
  for(int g=0;g<int(gLine.size());++g){
   int i=0;for(;i<7;++i)if(load[i]!=load[gLine[g][i]])break;
   if(i==7)stab.push_back(g);
  }
  C={};iterate(0,0,load[0],0);
  cout<<idload<<" ";for(int x:load)cout<<x;
  cout<<" frames "<<C.frames<<" budgets "<<C.budget<<" pre15 "<<C.pre15<<" grid "<<C.grid<<" kernels "<<C.kernels<<" raw "<<C.raw<<" lifts "<<C.lifts<<" geometry "<<C.geometry<<" active "<<C.active<<" full "<<C.full<<endl;
  return;
 }
 for(int i=0;i<=n;++i){load[j]=i;loads(j+1,n-i);}
}
int main(int argc,char**argv){
 assert(argc==3||argc==5||argc==7);
 rrk[2]=atoi(argv[1]);assert(rrk[2]==8||rrk[2]==9);out.open(argv[2]);assert(out);
 if(argc>=5){startLoad=atoi(argv[3]);endLoad=atoi(argv[4]);}
 if(argc==7){job=atoi(argv[5]);jobs=atoi(argv[6]);}
 int i=0;for(auto&l:L){array<int,3>a={l[0],l[1],l[2]};do{
  fr2id[a[0]][a[1]]=i;copy(a.begin(),a.end(),frF[i++]);
 }while(next_permutation(a.begin(),a.end()));}
 for(int a=1;a<8;++a)for(int b=1;b<8;++b)if(b!=a)for(int c=1;c<8;++c)if(c!=a&&c!=b&&c!=(a^b)){
  int U[8]={0,a,b,a^b,c,a^c,b^c,a^b^c};array<int,42> F;array<int,7> Lm;
  for(int j=0;j<42;++j){F[j]=fr2id[U[frF[j][0]]][U[frF[j][1]]];if(j%6==0)Lm[j/6]=F[j]/6;}
  gFrame.push_back(F);gLine.push_back(Lm);
 }
 assert(gLine.size()==168);
 init_patterns();loads(0,10);
 cout<<"load orbits total "<<idload<<endl;
}
