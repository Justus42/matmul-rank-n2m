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
uint64_t frameLimit=0;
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

void inspect(const array<S<10>,3>& R){
 S<20> H;
 for(int c=0;c<3;c++)for(U r:R[c].vec())H.add(c==0?r:c==1?r<<10:r^(r<<10));
 if(H.n!=7)return;
 int E[20];
 for(int i=0;i<20;i++){U u=H.rem(U(1)<<i);int x=0,b=0;for(int j=0;j<20;j++)if(!H.p[j])x|=int(u>>j&1)<<b++;E[i]=x;}
 S<13> Ul[3][8],W[3],Wout[8];S<39> Tc[3],B0;S<117> B;
 for(int i=0;i<10;i++){
  int x[3]={E[i],E[i+10],E[i]^E[i+10]};
  if(!x[0]||!x[1]||!x[2])return;
  for(int c=0;c<3;c++){
   int P=frF[fr[i]][c];Ul[c][P].add(x[c]);W[c].add(x[c]);
   U q=t(P,x[c]);Tc[c].add(q);B0.add(q);B.add(q<<(39*c));
   for(int f=1;f<8;f++)if(__builtin_parity(f&P))Wout[f].add(x[c]);
  }
 }
 if(B0.n!=23||Tc[0].n!=6||Tc[1].n!=8||Tc[2].n!=9||W[0].n!=6||W[1].n!=8||W[2].n!=9)return;
 for(int f=1;f<8;f++)if(Wout[f].n<11)return;
 for(int i=0;i<10;i++)B0.add(t(frF[fr[i]][0],E[i+10]));
 if(B0.n!=33)return;
 ++C.raw;
 vector<int> F[3][8];for(int c=0;c<3;c++)for(int P=1;P<8;P++)F[c][P]=all(Ul[c][P]);
 S<13> mods[8][8];
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
  auto& M=mods[a][b]; M=Ul[0][a^b];
  for(U x:Ul[1][a].vec())M.add(x);
  for(U x:Ul[2][b].vec())M.add(x);
 }
 for(int T=1;T<8;T++)if(Ul[1][T].n)for(int S=1;S<8;S++)if(T!=S&&Ul[2][S].n){
  for(int R=1;R<8;R++)if(R!=T&&R!=S)
  for(int v:F[1][T])if(v)
  for(int k:F[2][S])if(k){
   bool ok=true;
   for(int a:{R,R^T})for(int b:{R,R^S})
    if(a!=b&&mods[a][b].rem(v^k))ok=false;
   if(!ok)continue;
   ++C.grid;
   for(int P=1;P<8;P++)if(P!=T&&P!=S&&P!=(T^S)&&P!=R&&P!=(R^T)&&P!=(R^S)){
    vector<pair<const ::S<13>*,int>> eq;
    for(int a:{R,R^T})if(a!=P)eq.push_back({&mods[a][P^a],v});
    for(int b:{R,R^S})if(b!=P)eq.push_back({&mods[P^b][b],k});
    assert(eq.size()>=2);
    sort(eq.begin(),eq.end(),[](auto a,auto b){return a.first->n<b.first->n;});
    for(int z:all(*eq[0].first)){
     int x=z^eq[0].second;
     if(!W[0].rem(x))continue;
     bool good=true;for(auto [L,r]:eq)if(L->rem(x^r)){good=false;break;}
     if(!good)continue;
     // Keep one x per pure P-block coset (changes no defect plane).
     if(Ul[0][P].rem(x)!=U(x))continue;
     ++C.active;
     auto V=B;
     assert(V.add((t(R,v)<<39)|t(P,x)));
     assert(V.add((t(R,k)<<78)|t(P,x)));
     BS156 span;
     vector<array<int,4>> fact;
     for(int p=0;p<8;p++)for(int q=0;q<8;q++)if(p||q){
      vector<U> A;for(int i=0;i<26;i++)A.push_back(V.rem(path(p,q,i<13?1<<i:0,i>=13?1<<(i-13):0)));
      for(U r:ker(A)){
       P156 M;for(int i=0;i<3;i++){if(p>>i&1)M.a|=r<<(26*i);if(q>>i&1)M.b|=r<<(26*i);}
       if(span.add(M))fact.push_back({p,q,int(r&8191),int(r>>13)});
      }
     }
     if(span.n==64){
      ++C.full;
      struct Row{P156 z={};uint64_t c=0;};
      Row rows[156];
      auto hi=[](P156 z){return z.b?78+high(z.b):high(z.a);};
      for(int i=0;i<64;i++){
       auto [a,b,x,y]=fact[i];P156 z;
       uint64_t c=uint64_t(1)<<i;
       for(int j=0;j<3;j++){
        if(a>>j&1)z.a|=U(x|(y<<13))<<(26*j);
        if(b>>j&1)z.b|=U(x|(y<<13))<<(26*j);
       }
       while(z.a||z.b){int h=hi(z);auto q=rows[h];if(!q.c){rows[h]={z,c};break;}z.a^=q.z.a;z.b^=q.z.b;c^=q.c;}
       assert(z.a||z.b);
      }
      uint64_t wr[64]={};
      for(int p0=0;p0<3;p0++)for(int j=0;j<13;j++){
       P156 z{U(1)<<(26*p0+13+j),U(1)<<(26*p0+j)};
       uint64_t c=0;
       while(z.a||z.b){auto q=rows[hi(z)];assert(q.c);z.a^=q.z.a;z.b^=q.z.b;c^=q.c;}
       for(int i=0;i<64;i++)if(c>>i&1)wr[i]|=uint64_t(1)<<(13*p0+j);
      }
      out<<"hit\n";
      for(int i=0;i<64;i++){for(int z:fact[i])out<<z<<" ";out<<wr[i]<<"\n";}
     }
    }
   }
  }
 }
}
void kernels(){
 array<S<10>,3> R;
 auto go=[&](auto&& self,int k)->void{
  if(k==int(O.size())){
   ++C.kernels;
   S<10> J;
   for(int c=0;c<3;c++)for(U u:R[c].vec())J.add(u);
   if(J.n>6)return;
   S<30> er;
   for(int j=0;j<10;j++)for(int c=0;c<2;c++){
    int x=int(J.rem(U(1)<<j)),p=frF[fr[j]][c];U v=0;
    for(int h=0;h<3;h++)if(p>>h&1)v|=U(x)<<(10*h);
    er.add(v);
   }
   if(er.n<11)return;
   ++C.pre15;
   if(gauges(R)){++C.lifts;inspect(R);}return;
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
  int ccap[3][8]{},rbase[3]={4,2,1};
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
  dims(dims,0,4);
}
void iterate(int i,int l,int rem,int beg){
 if(frameLimit && C.frames>=frameLimit)return;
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
  cerr<<"START "<<idload<<"  ";for(int x:load)cerr<<x;cerr<<"\n"; C={};iterate(0,0,load[0],0);
  cout<<idload<<" ";for(int x:load)cout<<x;
  cout<<" frames "<<C.frames<<" budgets "<<C.budget<<" pre15 "<<C.pre15<<" grid "<<C.grid<<" kernels "<<C.kernels<<" raw "<<C.raw<<" lifts "<<C.lifts<<" geometry "<<C.geometry<<" active "<<C.active<<" full "<<C.full<<endl;
  return;
 }
 for(int i=0;i<=n;++i){load[j]=i;loads(j+1,n-i);}
}
int main(int argc,char**argv){
 assert(argc==3||argc==5||argc==6||argc==7);
 assert(string(argv[1])=="direct");out.open(argv[2]);assert(out);
 if(argc>=5){startLoad=atoi(argv[3]);endLoad=atoi(argv[4]);}
 if(argc==6)frameLimit=stoull(argv[5]);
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
 loads(0,10);
 cout<<"load orbits total "<<idload<<endl;
}

