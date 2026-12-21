#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t;
int high(U v) {auto a=(uint64_t)(v>>64), b=(uint64_t)v; return a?127-__builtin_clzll(a):63-__builtin_clzll(b);}
template<int N> struct S {
 array<U,N> p{}; U m=0; int n=0;
 U rem(U x) const {U z=m;while(z){int i=high(z);z^=U(1)<<i;if(x>>i&1)x^=p[i];}return x;}
 bool add(U x){while(x){int i=high(x);if(p[i])x^=p[i];else{p[i]=x;m|=U(1)<<i;++n;return 1;}}return 0;}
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
void seed(){
 ++nkern;
 if(!changes.empty()){const auto K=key(-1,-1);for(auto [i,j]:changes)if(key(i,j)<K)return;}
 ++ncanon;
 S<10> RR[3];
 for(auto&[c,R]:sel)for(int r:R)RR[c].add(r);
 vector<U> RR0=RR[0].vec(), J=RR0;
 for(U r:RR[1].vec())J.push_back(r);
 auto G=ker(J);
 if(G.size()!=1)return;
 int gam=xorv(RR0,G[0]&((1<<RR0.size())-1));
 assert(!marked_mask||gam==marked_mask);
 S<20> H;
 for(auto&[c,R]:sel)for(int r:R)H.add(c==0?r:c==1?r<<10:r^(r<<10));
 if(H.n!=7)return;
 int E[20],l=0;
 for(int i=0;i<20;++i)if(!H.p[i])++l;
 assert(l==13);
 for(int i=0;i<20;++i){
  U w=H.rem(U(1)<<i);int x=0,l=0;
  for(int j=0;j<20;++j)if(!H.p[j]){x|=int(w>>j&1)<<l;++l;}
  E[i]=x;
 }
 S<39>Tc[3];S<13> W[3],Wout[8],Uloc[3][8];
 int Kterms[8]={};
 for(int i=0;i<10;++i){
  int x[3]={E[i],E[i+10],E[i]^E[i+10]};
  for(int c=0;c<3;++c){
   int p=frF[fr[i]][c];U v=t(p,x[c]);
   Tc[c].add(v);W[c].add(x[c]);Uloc[c][p].add(x[c]);
   if(c==2&&(gam>>i&1))Kterms[p]^=x[c];
   for(int h=1;h<8;++h)if(__builtin_parity(h&p))Wout[h].add(x[c]);
  }
 }
 if(Tc[0].n!=rrk[0]||Tc[1].n!=rrk[1]||Tc[2].n!=9||W[0].n!=rrk[0]||W[1].n!=rrk[1]||W[2].n!=8)return;
 int nk=0;S<13>K;
 for(int u:Kterms)if(u){++nk;K.add(u);}
 if(nk!=3||K.n!=2)return;
 S<39>B0;
 for(auto& R:Tc)for(U x:R.vec())B0.add(x);
 if(B0.n!=23)return;
 for(int i=0;i<10;++i)B0.add(t(frF[fr[i]][0],E[i+10]));
 if(B0.n!=33)return;
 ++ncross;
 for(int h=1;h<8;++h)if(Wout[h].n<11)return;
 ++nwin;
 auto pts=[](const S<13>&V){vector<int>I={0};for(U z:V.vec()){int n=I.size();for(int i=0;i<n;++i)I.push_back(I[i]^int(z));}return I;};
 map<U,map<int,int>> F9;
 for(int p=1;p<8;++p)for(int k:pts(K)){
  U w=Tc[2].rem(t(p,k));if(w)F9[w][p]=k;
 }
 auto full=[&](U w,int J,int y){
  S<117>B;
  for(int c=0;c<3;++c)for(U u:Tc[c].vec())B.add(u<<(39*c));
  assert(B.add(t(J,y)<<(39*extra)));assert(B.n==24);
  auto B1=B0;if(!B1.add(t(J,y)))return;
  for(int c=0;c<3;++c){
   S<39>C;
   for(int d0=0;d0<3;++d0)if(c!=d0){for(U u:Tc[d0].vec())C.add(u);if(d0==extra)C.add(t(J,y));}
   auto Wc=W[c];if(c==extra)Wc.add(y);
   for(U u:Wc.vec())for(int p:{1,2,4})C.add(t(p,int(u)));
   if(C.n!=(c==0?38:39))return;
  }
  ++npaths;
  struct V{U a=0,b=0;};V M[156];int n=0;
  if(!B.add(w))return;
  for(int a=0;a<8;++a)for(int b=0;b<8;++b)if(a||b){
   vector<U> A;for(int i=0;i<26;++i)A.push_back(B.rem(path(a,b,i<13?1<<i:0,i>=13?1<<(i-13):0)));
   for(U r:ker(A)){
    V R;for(int i=0;i<3;++i){if(a>>i&1)R.a|=r<<(26*i);if(b>>i&1)R.b|=r<<(26*i);}
    while(R.a||R.b){int h=R.b?78+high(R.b):high(R.a);if(!M[h].a&&!M[h].b){M[h]=R;++n;break;}R.a^=M[h].a;R.b^=M[h].b;}
   }
  }
  if(n==64){
   ++nfull;
   out<<"64 ";
   for(int c=0;c<3;++c){
    for(U u:Tc[c].vec())out<<uint64_t(u)<<" ";
    if(c==extra)out<<uint64_t(t(J,y))<<" ";
   }
   out<<uint64_t(w>>64)<<" "<<uint64_t(w)<<"\n";
  }
 };
 for(auto&[z9,Q]:F9)if(Q.size()==3)
  for(int T0=1;T0<8;++T0)for(int p=1;p<8;++p)if(p<(p^T0)&& (Q.count(p)||Q.count(p^T0))){
   vector<tuple<int,int,S<13>>> eq;
   for(int P:{p,p^T0})for(auto[q,k]:Q)if(int A=P^q){
    S<13>M;
    for(U u:Uloc[0][A].vec())M.add(u);
    for(U u:Uloc[1][P].vec())M.add(u);
    for(U u:Uloc[2][q].vec())M.add(u);
    eq.emplace_back(extra==0?A:P,k,M);
   }
   int h=0;for(int z=1;z<8;++z)if(!__builtin_parity(z&p)&&!__builtin_parity(z&(p^T0)))h=z;
   assert(h);if(Wout[h].n<12)continue;
   for(int x:pts(Uloc[1][T0]))if(x&&K.rem(x)){
    int J=0;const S<13>*first=nullptr;int base=0;bool ok=true;
    vector<pair<int,const S<13>*>> req;
    for(auto&[u,k,M]:eq)if(M.rem(x^k)){
     if(J&&J!=u){ok=false;break;}J=u;
     if(!first||M.n<first->n){first=&M;base=x^k;}
     req.emplace_back(x^k,&M);
    }
    if(!ok)continue;
    U w=(Tc[1].rem(t(p,x))<<39)|(z9<<78);
    auto test=[&](int R,int y){
     if(!y||!W[extra].rem(y))return;
     if(Wout[h].n==12&&(!__builtin_parity(h&R)||!Wout[h].rem(y)))return;
     for(auto [b,M]:req)if(M->rem(y^b))return;
     full(w,R,y);
    };
    if(first)for(int z:pts(*first))test(J,z^base);
    else for(int R=1;R<8;++R)for(int y=1;y<8192;++y)test(R,y);
   }
   if(extra==1&&Wout[h].n==13){
    const S<13>*first=nullptr;int base=0;
    for(auto&[u,k,M]:eq)if(!first||M.n<first->n){first=&M;base=k;}
    assert(first);
    for(int z:pts(*first)){
     int x=z^base;
     if(!W[1].rem(x)||!K.rem(x))continue;
     bool ok=true;for(auto&[u,k,M]:eq)if(M.rem(x^k))ok=false;
     if(ok)full((Tc[1].rem(t(p,x))<<39)|(z9<<78),T0,x);
    }
   }
  }
}

bool pre01(){
 S<10>D;for(auto&[c,R]:sel)if(c<2)for(int r:R)D.add(r);
 if(D.n!=4)return false;
 S<39> E;
 for(int i=0;i<10;++i){
  U q=D.rem(1<<i);
  E.add(t(frF[fr[i]][0],q));
  E.add(t(frF[fr[i]][1],q));
 }
 if(E.n!=15)return false;
 for(int y=1;y<1024;++y)if(D.rem(y)==U(y)){
  auto T=E;for(int p:{1,2,4})T.add(t(p,y));
  if(T.n==18)return true;
 }
 return false;
}

bool pre012(){
 S<10>R[3];
 for(auto&[c,V]:sel)for(int r:V)R[c].add(r);
 auto G=R[0];for(U u:R[2].vec())G.add(u);if(G.n!=11-rrk[0])return false;
 G=R[1];for(U u:R[2].vec())G.add(u);if(G.n!=11-rrk[1])return false;
 int n=0;
 for(int p=1;p<8;++p){
  int H=0;for(int i=0;i<10;++i)if((marked_mask>>i&1)&&frF[fr[i]][2]==p)H|=1<<i;
  if(R[2].rem(H))++n;
 }
 return n==3;
}
void recurse(int i){
 if(i==int(O.size())||O[i].first==2){++nkern;if(pre01())++ncanon;return;}
 for(auto&V:O[i].second){sel.emplace_back(O[i].first,V);recurse(i+1);sel.pop_back();}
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
void work(){
  ++fullframes;
  int Ld[7]={};vector<int> I[3][8];int grp[3][8][7]={};
  for(int i=0;i<10;++i){
   int l=fr[i]/6;++Ld[l];
   for(int c=0;c<3;++c){int p=frF[fr[i]][c];I[c][p].push_back(i);++grp[c][p][l];}
  }
  int ell=count_if(Ld,Ld+7,[](int z){return z;});if(ell<4)return;
  int ccap[3][8]{},req[3][8]{},lam[8]{},rbase[3]={10-rrk[0],10-rrk[1],10-rrk[2]};
  for(int c=0;c<3;++c){
   int tot=0;
   for(int p=1;p<8;++p){
    int n=I[c][p].size(),L=*max_element(grp[c][p],grp[c][p]+7);
    int d=min(n/2,n-L);ccap[c][p]=d;tot+=d;
    if(c<2){for(int i:I[c][p])if(marked_mask>>i&1)req[c][p]|=1<<i;}
    else for(int i:I[c][p])if(marked_mask>>i&1)lam[p]|=1<<i;
   }
   if(tot<rbase[c])return;
  }
  int cap[22]{};
  for(int i=20;i>=0;--i)cap[i]=ccap[i/7][i%7+1]+(i%7<6?cap[i+1]:0);
  changes.clear();for(int i=0;i<10;++i)if(!(marked_mask>>i&1))for(int j=0;j<10;++j)if(i!=j&&fr[i]==fr[j])changes.emplace_back(i,j);
  auto test=[&](){
   for(int l=0;l<7;++l)if(Ld[l]){
    int R=0;for(int c=0;c<3;++c)for(int p=1;p<8;++p)R+=min(qpc[7*c+p-1],grp[c][p][l]);
    if(R<2*Ld[l]-2)return;
   }
   int forced=0;for(int p=1;p<8;++p)if(lam[p]){
    int L=fr[__builtin_ctz(lam[p])]/6;bool one=true;
    for(int z=lam[p];z;z&=z-1)if(fr[__builtin_ctz(z)]/6!=L)one=false;
    if(one||!qpc[14+p-1])++forced;
   }
   if(forced>3)return;
   O.clear();
   for(int c=0;c<3;++c)for(int p=1;p<8;++p){
    int d=qpc[7*c+p-1];if(!d)continue;
    O.emplace_back(c,vector<vector<int>>{});rr(O.back().second,I[c][p],d,req[c][p]);
    if(O.back().second.empty())return;
   }
   ++nrows;recurse(0);
  };
  auto dims=[&](auto&&self,int i,int left)->void{
   if(i==21){assert(left==0);test();return;}
   int c=i/7,p=i%7+1;
   int lo=max(int(req[c][p]!=0),left-(i%7<6?cap[i+1]:0));
   for(int d=lo;d<=min(left,ccap[c][p]);++d){
    qpc[i]=d;self(self,i+1,i%7==6?(c<2?rbase[c+1]:0):left-d);
   }
  };
  dims(dims,0,4);
}
void add_unmarked(int i,int beg){
 if(i==10){work();return;}
 for(int j=beg;j<42;++j){fr[i]=j;add_unmarked(i+1,j);}
}
int main(int argc,char**argv){
 assert(argc>=3&&argc<=5);out.open(argv[1]);rrk[2]=atoi(argv[2]);assert(rrk[2]==8||rrk[2]==9);
 int i=0;for(auto&l:L){array<int,3>a={l[0],l[1],l[2]};do{copy(a.begin(),a.end(),frF[i++]);}while(next_permutation(a.begin(),a.end()));}
 int n;int id=0;
 while(cin>>n){
  ++id;marked_mask=(1<<n)-1;
  for(int i=0;i<n;++i)cin>>fr[i];
  if(argc>=4&&id<atoi(argv[3]))continue;
  if(argc>=5&&id>atoi(argv[4]))break;
  fullframes=nrows=nkern=ncanon=ncross=nwin=ndef=ncos=nactive=npaths=nfull=0;
  add_unmarked(n,0);
  cout<<"Gamma "<<id<<" "<<n<<" Rahmen "<<fullframes<<" Budgets "<<nrows<<" Kerne "<<nkern<<" Eichfilter "<<ncanon<<" Kreuze "<<ncross<<" Querfenster "<<nwin<<" aktiv "<<npaths<<" voll "<<nfull<<endl;
 }
}
