#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct S{U p[64]={},mask=0;int n=0;U rem(U x)const{for(U z=mask;z;){int k=63-__builtin_clzll(z);z^=1ULL<<k;if(x>>k&1)x^=p[k];}return x;}
 bool add(U x){while(x){int k=63-__builtin_clzll(x);if(!p[k]){p[k]=x;mask|=1ULL<<k;++n;return 1;}x^=p[k];}return 0;}
};
U t(int a,U x){U z=0;for(int j=0;j<3;++j)if(a>>j&1)z|=x<<(6*j);return z;}
vector<U> ker(const vector<U>&V){
 U p[64]={},q[64]={};vector<U> K;
 for(int i=0;i<int(V.size());++i){U x=V[i],r=1ULL<<i;
  while(x){int h=63-__builtin_clzll(x);if(p[h]){x^=p[h];r^=q[h];}else{p[h]=x;q[h]=r;break;}}
  if(!x)K.push_back(r);
 }
 return K;
}
struct Lf{int F[2],al[6],ds[5][3];};
Lf Z;
int rc;
vector<pair<int,int>> frames;
vector<vector<vector<int>>> relopts[8];
vector<int> indices[8],choice[8],ranks[8];
long long ndesc=0,nframes=0,nright=0,nind=0,nsat=0;
long long ndelta[3]={};
void verify(){
 S H;
 for(int p=1;p<8;++p)for(int r:choice[p])H.add(r);
 assert(H.n==9-rc);
 int all[9],d=0;
 for(int i=0;i<9;++i)if(!H.p[i])++d;
 assert(d==rc);
 for(int i=0;i<9;++i){
  U z=H.rem(1ULL<<i);int x=0,l=0;
  for(int j=0;j<9;++j)if(!H.p[j]){x|=int(z>>j&1)<<l;++l;}
  all[i]=x;
 }
 S Bc,Ee;
 for(int i=0;i<9;++i){Bc.add(t(frames[i].first,all[i]));Ee.add(t(frames[i].second,all[i]));}
 ++nright;
 if(Bc.n!=rc||Ee.n!=9)return;
 for(int J=1;J<=(rc==5?7:1);++J){
  auto C=Bc;
  if(rc==5)C.add(t(J,1<<5));
  auto B=C;
  for(U x:Ee.p)if(x)B.add(x);
  if(B.n!=15)continue;
  ++nind;
  vector<U> UP;
  for(int i:indices[1]){U x=all[i];if(find(UP.begin(),UP.end(),x)==UP.end())UP.push_back(x);}
  if(rc==5&&J==1)UP.push_back(1<<5);
  // 9 nonpivot bits in the quotient by Ee, packed six times (54 bits).
  int nn[18];int cn=0;for(int i=0;i<18;++i)if(!Ee.p[i])nn[cn++]=i;assert(cn==9);
  auto pack=[&](U x){U z=0;for(int i=0;i<9;++i)z|=(x>>nn[i]&1)<<i;return z;};
  auto ex=[&](int a,U x){return pack(Ee.rem(t(a,x)));};
  int nu[18],dn=0;for(int i=0;i<18;++i)if(!B.p[i])nu[dn++]=i;assert(dn==3);
  auto lam=[&](int l,int a,U x){U u=B.rem(t(a,x)),m=0;for(int i=0;i<3;++i)m|=(u>>nu[i]&1)<<i;return __builtin_parityll(m&l);};
  for(int l=1;l<8;++l){
   S M;for(int i=0;i<6;++i){
    U u=1ULL<<i,w=0,z=0;
    for(int q=2;q<8;++q){w|=ex(1^q,u)<<(9*(q-2));z|=ex(1,u)<<(9*(q-2));}
    if(lam(l,1,u)){w|=1ULL<<56;z|=1ULL<<56;}
    M.add(w);M.add(z);
    for(int c=0;c<2;++c){
     U V=0;for(int q=2;q<8;++q)if(Z.al[q-2]>>c&1)V|=ex(Z.F[c],u)<<(9*(q-2));
     if(lam(l,Z.F[c],u))V|=1ULL<<(54+c);
     M.add(V);
    }
   }
   for(int q=2;q<8;++q)for(U x:UP)M.add(ex(1^q,x)<<(9*(q-2)));
   if(!M.rem(1ULL<<56)){++nsat;if(nsat<3){cout<<"Hilfszeuge F "<<Z.F[0]<<" "<<Z.F[1]<<" lambda "<<l<<" frames";for(auto [a,b]:frames)cout<<" "<<a<<":"<<b;cout<<"\n";}}
  }
 }
}
void rightstep(int p,int left);
void rb(int p,int left,int d){
 auto&I=indices[p];int n=I.size();
 // Enumerate all (n-d) relation subspaces, pivot at the most significant bit.
 int r=n-d;
 for(int piv=0;piv<(1<<n);++piv)if(__builtin_popcount(piv)==r){
  vector<vector<int>> E;
  for(int i=0;i<n;++i)if(piv>>i&1){
   E.emplace_back();
   for(int f=0;f<(1<<i);++f)if(!(f&piv))E.back().push_back(f|(1<<i));
  }
  vector<int> V;
  auto go=[&](auto&&self,int i)->void{
   if(i==r){
    int L[8]={};
    for(int j=0;j<n;++j){int a=frames[I[j]].first,b=frames[I[j]].second;L[min(b,a^b)]|=1<<j;}
    for(int j=1;j<(1<<r);++j){
     int x=0;for(int q=0;q<r;++q)if(j>>q&1)x^=V[q];
     for(int y:L)if(!(x&~y))return;
    }
    choice[p].clear();for(int x:V){int z=0;for(int j=0;j<n;++j)if(x>>j&1)z|=1<<I[j];choice[p].push_back(z);}
    rightstep(p+1,left-d);
    return;
   }
   for(int z:E[i]){V.push_back(z);self(self,i+1);V.pop_back();}
  };
  go(go,0);
 }
}
void rightstep(int p,int left){
 if(p==8){if(!left)verify();return;}
 int rem=0,mi=0;
 for(int t=p+1;t<8;++t){rem+=indices[t].size();mi+=(indices[t].size()+1)/2;}
 int n=indices[p].size();
 for(int d=max((n+1)/2,left-rem);d<=min(n,left-mi);++d)rb(p,left,d);
}
void step(int t0){
 if(t0==5){
  ++nframes;
  for(auto&v:indices)v.clear();
  for(int i=0;i<9;++i)indices[frames[i].first].push_back(i);
  rightstep(1,rc);return;
 }
 auto [T,d,m]=Z.ds[t0];
 if(d==1){for(int e=1;e<8;++e)if(m>>e&1){frames.emplace_back(e^T,e);step(t0+1);frames.pop_back();}}
 else{
  // f has rank two on this two-dimensional block: the three pure kernel
  // generators have the three different left points modulo T.
  vector<int>E;for(int e=1;e<8;++e)if(e<(e^T))E.push_back(e);
  assert(E.size()==3);
  for(int h=0;h<8;++h){
   for(int j=0;j<3;++j){int e=E[j]^(h>>j&1?T:0);frames.emplace_back(e^T,e);}
   step(t0+1);frames.resize(frames.size()-3);
  }
 }
}
int main(int argc,char**argv){
 rc=atoi(argv[1]);assert(rc==5||rc==6);
 while(cin>>Z.F[0]>>Z.F[1]){
  for(int &a:Z.al)cin>>a;
  for(auto&R:Z.ds)for(int&x:R)cin>>x;
  ++ndesc;step(0);
 }
 cout<<"Kernfarbe "<<rc<<" Beschreibungen "<<ndesc<<" Fano-Lasten "<<nframes<<" Rechte "<<nright<<" Quotient "<<nind<<" lineare Tests mit Loesung "<<nsat<<"\n";
}
