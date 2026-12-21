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
int fr[11],qpc[21],frF[42][3],L[7][3]={{1,2,3},{1,4,5},{1,6,7},{2,4,6},{2,5,7},{3,4,7},{3,5,6}};
vector<pair<int,vector<vector<int>>>> O;
vector<pair<int,vector<int>>> sel;
ofstream out;
int rrk[3]={6,7,11};
vector<pair<int,int>> changes;
vector<int> key(int i,int j){
 vector<int> K;
 for(auto&[c,R]:sel){
  S<11> A;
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
 S<22> H;
 for(auto&[c,R]:sel)for(int r:R)H.add(c==0?r:c==1?r<<11:r^(r<<11));
 if(H.n!=9)return;
 int E[22],l=0;
 for(int i=0;i<22;++i)if(!H.p[i])++l;
 assert(l==13);
 for(int i=0;i<22;++i){
  U w=H.rem(U(1)<<i);int x=0,l=0;
  for(int j=0;j<22;++j)if(!H.p[j]){x|=int(w>>j&1)<<l;++l;}
  E[i]=x;
 }
 S<117>B;S<39>B0;S<39>Tc[3];S<13> W[3],Wout[8];
 for(int i=0;i<11;++i){
  int x[3]={E[i],E[i+11],E[i]^E[i+11]};
  for(int c=0;c<3;++c){
   int p=frF[fr[i]][c];U v=t(p,x[c]);
   B.add(v<<(39*c));Tc[c].add(v);B0.add(v);W[c].add(x[c]);
   for(int h=1;h<8;++h)if(__builtin_parity(h&p))Wout[h].add(x[c]);
  }
 }
 if(B0.n!=24||Tc[0].n!=rrk[0]||Tc[1].n!=rrk[1]||Tc[2].n!=rrk[2])return;
 for(int i=0;i<11;++i)B0.add(t(frF[fr[i]][0],E[i+11]));
 if(B0.n!=35)return;
 ++ncross;
 for(int h=1;h<8;++h)if(Wout[h].n<12)return;
 ++nwin;
 int D[3];
 for(int c=0;c<3;++c){
  auto T=B0;
  for(U w:W[c].vec())for(int p:{1,2,4})T.add(t(p,int(w)));
  D[c]=39-T.n;
 }
 if(D[0]>3||D[1]>1||D[2]>1||(D[1]&&D[2]))return;
 ++ndef;
 unordered_set<U,Hash> passes;
 auto trans=[&](U w){
   for(int i=0;i<3;++i)if(W[0].rem(w>>(13*i)&8191))return true;
   return false;
 };
 auto meet=[&](const vector<U>&V,const vector<U>&W){
   auto Z=V;Z.insert(Z.end(),W.begin(),W.end());
   vector<U>I; for(U r:ker(Z))I.push_back(xorv(V,r&((U(1)<<V.size())-1)));
   return I;
 };
 for(int P=1;P<8;++P){
  vector<U> A[8];for(int q=0;q<8;++q)A[q]=cols(B,P,q);
  vector<int> Q;for(int q=1;q<8;++q)if(q!=P)Q.push_back(q);
  function<void(const vector<U>&,int,int)> search=[&](const vector<U>&V,int i,int k){
   if(none_of(V.begin(),V.end(),trans))return;
   if(!k){
     ++ncos;
     vector<U>I={0};for(U v:V){int n=I.size();for(int j=0;j<n;++j)I.push_back(I[j]^v);}
     for(U w:I)if(trans(w))passes.insert(w);
     return;
   }
   for(int j=i;j+k<=6;++j){auto M=meet(V,A[Q[j]]);search(M,j+1,k-1);}
  };
  if(!D[1]&&!D[2])for(int j=0;j<=1;++j)search(A[Q[j]],j+1,4);
  if(!D[2])search(A[0],0,4);
  if(!D[1])search(A[P],0,4);
 }
 if(!passes.empty()){
  nactive+=passes.size();
  for(int x:fr)out<<x<<" ";for(int x:qpc)out<<x<<" ";
  // preserve chosen local relation spaces so the Python checker need not repeat them.
  out<<"| ";for(auto&[c,V]:sel){out<<c<<":";for(int x:V)out<<x<<",";out<<" ";}
  out<<"\n";
 }
}
void recurse(int i){if(i==int(O.size())){seed();return;}
 for(auto&V:O[i].second){sel.emplace_back(O[i].first,V);recurse(i+1);sel.pop_back();}
}
void rr(vector<vector<int>>&D,const vector<int>&I,int d){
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
    D.push_back(R);return;
   }
   for(int z:E[i]){V.push_back(z);run(i+1);V.pop_back();}
  };
  run(0);
 }
}
int main(int argc,char**argv){
 assert(argc==2||argc==5);out.open(argv[1]);
 if(argc==5)for(int c=0;c<3;++c)rrk[c]=atoi(argv[c+2]);
 int i=0;for(auto&l:L){array<int,3>a={l[0],l[1],l[2]};do{copy(a.begin(),a.end(),frF[i++]);}while(next_permutation(a.begin(),a.end()));}
 string line;
 while(getline(cin,line)){
  istringstream in(line);
  for(int &i:fr)if(!(in>>i)||i<0||i>=42)throw runtime_error("invalid frame row");
  for(int &i:qpc)if(!(in>>i)||i<0||i>11)throw runtime_error("invalid relation row");
  string extra;if(in>>extra)throw runtime_error("extra values");
  int qs=0;for(int z:qpc)qs+=z;if(qs!=9)throw runtime_error("dimension sum");
  for(int c=0;c<3;++c)if(accumulate(qpc+7*c,qpc+7*(c+1),0)!=11-rrk[c])throw runtime_error("color budget");
  ++nrows;O.clear();changes.clear();
  for(int i=0;i<11;++i)for(int j=0;j<11;++j)if(i!=j&&fr[i]==fr[j])changes.emplace_back(i,j);
  for(int c=0;c<3;++c)for(int p=1;p<8;++p){
   int d=qpc[7*c+p-1];if(!d)continue;
   vector<int>I;for(int i=0;i<11;++i)if(frF[fr[i]][c]==p)I.push_back(i);
   O.emplace_back(c,vector<vector<int>>{});rr(O.back().second,I,d);
  }
  recurse(0);
  if(nrows%10000==0)cerr<<"Fortschritt "<<nrows<<" / "<<nkern<<" / "<<nactive<<"\n";
 }
 cout<<"Budgets "<<nrows<<", Lokalkerne "<<nkern<<", Eichfilter "<<ncanon<<", direkt und elf Kreuze "<<ncross<<", Querfenster "<<nwin<<", exakte Querdefizite "<<ndef<<", transverse Schnittblaetter "<<ncos<<", aktiv "<<nactive<<"\n";
}
