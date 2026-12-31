#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using U32=uint32_t;using K128=__uint128_t;
int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}
U tensor(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
struct Gauss{U B[45]{};int n=0;bool add(U x){while(x){int i=63-__builtin_clzll(x);if(B[i])x^=B[i];else{B[i]=x;n++;return true;}}return false;}};
struct Tab{vector<U32>S;map<U32,int>ind;vector<array<int,32>> add;vector<vector<int>> join;vector<int> dim;vector<vector<int>> basis;Tab(){
 S={1};ind[1]=0;for(size_t i=0;i<S.size();i++)for(int x=1;x<32;x++){U32 r=spanadd(S[i],x);if(!ind.count(r)){ind[r]=S.size();S.push_back(r);}}assert(S.size()==374);add.resize(S.size());join.assign(S.size(),vector<int>(S.size()));dim.resize(S.size());basis.resize(S.size());for(int i=0;i<(int)S.size();i++){dim[i]=__builtin_ctz(pc(S[i]));U32 w=1;for(int x=1;x<32;x++)if(S[i]>>x&1&&!(w>>x&1)){basis[i].push_back(x);w=spanadd(w,x);}for(int x=0;x<32;x++)add[i][x]=ind.at(spanadd(S[i],x));for(int j=0;j<(int)S.size();j++){U32 w=S[i];for(int x:basis[j])w=spanadd(w,x); // basis[j] may not initialized yet, use bits of group instead
  w=S[i];for(U32 q=S[j];q;q&=q-1)w=spanadd(w,low(q));join[i][j]=ind.at(w);}
 }}static U32 spanadd(U32 b,int x){if(b>>x&1)return b;U32 r=b;for(U32 q=b;q;q&=q-1)r|=U32(1)<<(low(q)^x);return r;}
};
Tab tab;
struct Gen{int c,P,d;array<U,5>v;};using State=array<int,21>;
struct IOpt{int p,q,v;};
int i0,ix,jx,k,n,nh,du,ng,ni,ne,nmu,b[3],g[3];vector<int>C;vector<vector<Gen>> at;
vector<IOpt>I;vector<array<U,45>>EC;vector<array<U,5>>MU;vector<U>S;U32 MP[7];vector<array<U,15>>rights;vector<array<U,15>>Yx,Yy,Ax,Ay;vector<int>Yp,Yq,Ap,Aq,Al;long long indfail=0,localfail=0,symcut=0;U32 Jmask,Emask;vector<vector<int>> gv;bool gauge=true;int tdim[3];array<array<array<U,5>,7>,3> rmue;vector<array<U,15>> block[3][7];
int fixedmode=0; U fixedu=0; int dp_fail=0; U limit=0,nodes=0,leaves=0,pass=0,cap=0;vector<U>visits,okn;
int val(auto const &v,U u){int z=0;for(int j=0;j<(int)v.size();j++)if(pc(v[j]&u)&1)z|=1<<j;return z;}
U val45(array<U,45>const &v,U u){U z=0;for(int j=0;j<45;j++)if(pc(v[j]&u)&1)z|=U(1)<<j;return z;}
bool check(const State&s){int total=0;U32 common=~U32(0);int op=0,pts=0;
 for(int P=0;P<7;P++){int a=s[3*P],b2=s[3*P+1],c=s[3*P+2],z=tab.join[tab.join[a][b2]][c];int o=tab.dim[a]+tab.dim[b2]+tab.dim[c]-tab.dim[z];if(o>k)return false;if(o)pts|=1<<P;op+=o;common&=tab.S[z];}
 int j0=__builtin_ctz(pc(common));if(op+j0>3*k)return false;if(k==1&&pts){Gauss q;for(int P=0;P<7;P++)if(pts>>P&1)q.add(P+1);if(q.n!=pc(pts))return false;}
 for(int c=0;c<3;c++){int dim=0;Gauss q;for(int P=0;P<7;P++){int j=s[3*P+c];dim+=tab.dim[j];if(dim>b[c])return false;for(int v:tab.basis[j])q.add(tensor(P+1,v,5));}if(dim-q.n>g[c]+k)return false;total+=dim;}
 return total<=25;
}

int red(int a,int v){if(v && (a>>(31-__builtin_clz(v)))&1)a^=v;return a;}
U localproj(int P,int mu,U v){U z=0;for(int a=0;a<3;a++)z^=tensor(red(1<<a,P),red((v>>(5*a))&31,mu),5);return z;}
// Exact single-colour, slotwise complement DP. Other colours relaxed.
bool slotdp(const State&s,const Gauss active[3][7],const int mus[3][7],const int slack[3],const vector<IOpt>&allow){
 for(int c=0;c<3;c++){
  int dp[26],nxt[26];fill(dp,dp+26,1000);dp[0]=0;
  for(int P=1;P<=7;P++){
   int minD=tab.dim[s[3*(P-1)+c]],best[6];fill(best,best+6,1000);
   U32 base=tab.S[s[3*(P-1)+c]];int mu=mus[c][P-1];
   for(int h=0;h<(int)tab.S.size();h++){
    U32 M=tab.S[h];if((base&~M)||(M&~MP[P-1]))continue;
    int d=tab.dim[h];if(d>b[c]||d<minD)continue;
    State t=s;t[3*(P-1)+c]=h;
    if(!check(t))continue;
    Gauss Q=active[c][P-1];
    for(auto [p,q,v]:allow){int pp[]={p,q,p^q};int qq[]={q,p,q};if(pp[c]==P&&(M>>v&1))Q.add(localproj(P,mu,tensor(qq[c],v,5)));}
    int loss=2*(d-(mu!=0))-Q.n;assert(loss>=0);
    best[d]=min(best[d],loss);
   }
   fill(nxt,nxt+26,1000);
   for(int i=0;i<=b[c];i++)for(int j=0;j<=5&&i+j<=b[c];j++)nxt[i+j]=min(nxt[i+j],dp[i]+best[j]);
   copy(nxt,nxt+26,dp);
  }
  int best=dp[b[c]];if(k)best=min(best,dp[b[c]-1]);
  if(best>slack[c])return false;
 }
 return true;
}
// A system on affine card parameters; bit 0 is the constant 1.
struct Aff {U B[64]{}; bool ok=true;
 U reduce(U x)const{for(int j=63;j>0;j--)if((x>>j&1)&&B[j])x^=B[j];return x;}
 bool add(U x){if(!ok)return false;x=reduce(x);if(x==1){ok=false;return false;}if(x){int j=63-__builtin_clzll(x);B[j]=x;}return true;}
};

int slackc(int c){int j0=0;for(int j=0;j<2;j++)j0+=!(c==0?Yp[j]:c==1?Yq[j]:Yp[j]^Yq[j]);return 2*b[c]-3*g[c]+3*tdim[c]+j0-17;}
U remG(Gauss const &G,U x){for(int j=44;j>=0;j--)if(x>>j&1)x^=G.B[j];return x;}
template<size_t N> vector<U> coeff(Aff const& L,array<U,N>const& f){vector<U> r(n+1);for(int j=0;j<(int)N;j++){U a=L.reduce(f[j]);for(;a;a&=a-1)r[low(a)]^=U(1)<<j;}return r;}
Gauss wrange(State const&s,Aff const& L,int c){Gauss W;for(int P=1;P<=7;P++)for(int v:tab.basis[s[3*(P-1)+c]])W.add(tensor(P,v,5));
 // Each visible reference (constant after reduction) lies in W-hat.
 for(int j=0;j<2;j++){int P=c==0?Yp[j]:c==1?Yq[j]:Yp[j]^Yq[j];if(!P)continue;array<U,15> f{};for(int h=0;h<15;h++)f[h]=c==0?Yx[j][h]:c==1?Yy[j][h]:Yx[j][h]^Yy[j][h];auto a=coeff(L,f);if(all_of(a.begin()+1,a.end(),[](U v){return !v;}))W.add(a[0]);}
 return W;}
long long crosscut=0,hallcut=0,brcut=0,arccut=0;
int mode=3; int ETA=0, EM=0, SM=0; vector<int> SEED; U32 scalarMask=0;
// Cross-colour output price. Other pure images lost modulo A tensor W-hat.
bool crossprice(State const&s,Aff const&L){
 for(int c=0;c<3;c++){auto W=wrange(s,L,c);Gauss Q;int d=0;
 for(int slot=0;slot<21;slot++)if(slot%3!=c)for(int v:tab.basis[s[slot]]){int P=slot/3+1;++d;Q.add(tensor(P,remG(W,tensor(P,v,5)),15));}
 if(d-Q.n>slackc(c)+3*k)return false;
 }
 return true;
}
int symrank(Aff const&L, vector<array<U,45>>const& E,Gauss const &Q){
 vector<vector<U>> R;Gauss S;
 for(auto&f:E){auto a=coeff(L,f);for(auto&v:a){v=remG(Q,v);S.add(v);}
 for(auto &b:R){int j=n;while(j>=0&&!b[j])j--;if(j<0)continue;int i=63-__builtin_clzll(b[j]);if(a[j]>>i&1)for(int k=0;k<=j;k++)a[k]^=b[k];}
 if(any_of(a.begin(),a.end(),[](U v){return v!=0;}))R.push_back(a);}
 return min(int(R.size()),S.n);
}
vector<Gen> byslot[21];
U bitsval(array<U,5>const &x){U z=0;for(int j=0;j<5;j++)if(x[j]&1)z|=1<<j;return z;}
int forced(Aff const &L,int slot){vector<array<U,5>> g;for(auto f:byslot[slot]){for(auto &v:f.v)v=L.reduce(v);g.push_back(f.v);}int h=0;
 // g <= 6 in the input; all zero-variable combinations are actual forced values.
 assert(g.size()<=12);for(int a=1;a<(1<<g.size());a++){array<U,5>x{};for(int j=0;j<(int)g.size();j++)if(a>>j&1)for(int b=0;b<5;b++)x[b]^=g[j][b];bool cons=true;for(U v:x)if(v>1)cons=false;if(cons)h=tab.add[h][bitsval(x)];}return h;
}
bool contain(Aff &L,int slot,int h){for(int w=1;w<32;w++){bool ann=true;for(int v:tab.basis[h])if(pc(w&v)&1){ann=false;break;}if(!ann)continue;
 for(auto &f:byslot[slot]){U q=0;for(int j=0;j<5;j++)if(w>>j&1)q^=f.v[j];if(!L.add(q))return false;}
}return true;}
int activebound(Aff const &L,int c,int P,int mu,const Gauss &inactive,int &mask,K128 &ker){
 // rank of active vectors over F2 in the space of vector-valued
 // affine expressions, after projection and reduction modulo inactive span.
 // Actual rank increase cannot exceed this symbolic row rank.
 vector<vector<U>> B;vector<int> prow,relations;Gauss unionRank;int ix=0;mask=0;
 for(auto &x:block[c][P-1]){
  vector<U> expr(n+1);for(int i=0;i<15;i++){U a=L.reduce(x[i]);for(;a;a&=a-1)expr[low(a)]^=U(1)<<i;}
  for(U &v:expr){v=localproj(P,mu,v);while(v){int j=63-__builtin_clzll(v);if(inactive.B[j])v^=inactive.B[j];else{ // reduce using all lower pivots as well
       for(int k=j-1;k>=0;k--)if((v>>k&1)&&inactive.B[k])v^=inactive.B[k];break;}}}
  for(U v:expr)unionRank.add(v);if(any_of(expr.begin(),expr.end(),[](U v){return v!=0;}))mask|=1<<ix;ix++;
  int rr=1<<(ix-1);for(int l=0;l<(int)B.size();l++){auto &b=B[l];int j=n;while(j>=0&&!b[j])j--;if(j<0)continue;int i=63-__builtin_clzll(b[j]);if(expr[j]>>i&1){for(int k=0;k<=j;k++)expr[k]^=b[k];rr^=prow[l];}}
  if(any_of(expr.begin(),expr.end(),[](U v){return v!=0;})){B.push_back(expr);prow.push_back(rr);}else relations.push_back(rr);

 }
 ker=1;vector<int> ks{0};for(int r:relations){int len=ks.size();for(int j=0;j<len;j++){int t=ks[j]^r;ks.push_back(t);ker|=K128(1)<<t;}} assert((int)B.size()+(int)relations.size()==ne);return min(int(B.size()),unionRank.n);
}
struct Opt {int h,mu,loss,idef=0,mask=0;K128 ker=0;};
vector<Opt> ropts[21];
array<Opt,21> lockopts;
int rmin[3],roptcount[3];long long rbad=0; 

// Necessary independence of the two colour labels in the actual quotient.
// Only used for 022 residual cards, with K_1=K_2=0.
bool labelprice(Aff const& L,State const& H){
 for(int c=1;c<3;c++){
  Gauss Q;
  for(int P=1;P<=7;P++)for(int v:tab.basis[H[3*(P-1)+c]])Q.add(tensor(P,tensor(P,v,5),15));
  vector<vector<U>> R;
  auto add=[&](vector<U> v){
    for(auto &x:v)x=remG(Q,x);
    for(auto& b:R){int j=n;while(j>=0&&!b[j])j--;if(j<0)continue;int i=63-__builtin_clzll(b[j]);if(v[j]>>i&1)for(int k=0;k<=j;k++)v[k]^=b[k];}
    if(!any_of(v.begin(),v.end(),[](U x){return x!=0;}))return false;
    R.push_back(v);return true;
  };
  for(int P=1;P<=7;P++)for(auto&f:byslot[3*(P-1)+c]){
    array<U,45> a{};for(int u=0;u<3;u++)for(int v=0;v<3;v++)if((P>>u&1)&&(P>>v&1))for(int j=0;j<5;j++)a[15*u+5*v+j]=f.v[j];
    add(coeff(L,a));
  }
  for(int r=0;r<2;r++){
    int P=c==1?Yq[r]:Yp[r]^Yq[r];array<U,45>a{};
    for(int u=0;u<3;u++)if(P>>u&1)for(int v=0;v<15;v++)a[15*u+v]=c==1?Yy[r][v]:Yx[r][v]^Yy[r][v];
    if(!add(coeff(L,a)))return false;
  }
 }
 return true;
}
bool rootopts(const Aff&empty=Aff(),bool all=false){
 for(auto&v:ropts)v.clear();fill(rmin,rmin+3,0);fill(roptcount,roptcount+3,0);
 State root{};for(int j=0;j<21;j++){root[j]=forced(empty,j);if(lockopts[j].h>=0){if(tab.S[root[j]]&~tab.S[lockopts[j].h])return false;root[j]=lockopts[j].h;}}

 if(!check(root))return false;if(ETA&&!labelprice(empty,root))return false; if((mode&1)&&!crossprice(root,empty)){++crosscut;return false;}
 if(k==0){
 Gauss Q;for(int j=0;j<21;j++)for(int x:tab.basis[root[j]])Q.add(tensor(j/3+1,tensor(j/3+1,x,5),15));int br=Q.n;
 for(auto [p,q,v]:I){State t=root;int a=3*(p-1),bb=3*(q-1)+1,cc=3*((p^q)-1)+2;t[a]=tab.add[t[a]][v];t[bb]=tab.add[t[bb]][v];t[cc]=tab.add[t[cc]][v];
 if((lockopts[a].h>=0&&t[a]!=root[a])||(lockopts[bb].h>=0&&t[bb]!=root[bb])||(lockopts[cc].h>=0&&t[cc]!=root[cc]))continue;
 if(check(t))Q.add(tensor(q,tensor(p,v,5),15));}
 if(Q.n-br<17-ne)return false;
 }
 for(int c=0;c<3;c++){
  int j0=0;for(int j=0;j<2;j++){int P=c==0?Yp[j]:c==1?Yq[j]:Yp[j]^Yq[j];j0+=!P;}
  int slack=2*b[c]-3*g[c]+3*tdim[c]+j0-17;assert(slack>=0);
  int dp[26],nxt[26];fill(dp,dp+26,1000);dp[0]=0;
  for(int P=1;P<=7;P++){
   int slot=3*(P-1)+c;int best[6];fill(best,best+6,1000);bool almu=any_of(rmue[c][P-1].begin(),rmue[c][P-1].end(),[](U v){return v!=0;});
   for(int h=0;h<(int)tab.S.size();h++){
    U32 M=tab.S[h];if(ETA && bool(M&scalarMask)!=bool(EM>>slot&1))continue;if((M&~MP[P-1])||(tab.S[root[slot]]&~M)||tab.dim[h]>b[c])continue;
    if(lockopts[slot].h>=0&&lockopts[slot].h!=h)continue;Aff L=empty;if(!contain(L,slot,h))continue;
    for(U32 z=almu?M:1;z;z&=z-1){int mu=low(z);if(almu&&!k&&!mu)continue;if(lockopts[slot].h>=0&&lockopts[slot].mu!=mu)continue;
     Aff H=L;for(int i=0;i<5;i++)H.add(rmue[c][P-1][i]^((mu>>i)&1));if(!H.ok)continue;
     State s;bool same=true;for(int j=0;j<21;j++){s[j]=forced(H,j);if(lockopts[j].h>=0){same&=!(tab.S[s[j]]&~tab.S[lockopts[j].h]);s[j]=lockopts[j].h;}}if(!same)continue;assert((tab.S[s[slot]]&~M)==0);s[slot]=h;if(!check(s)){rbad++;continue;} if((mode&1)&&!crossprice(s,H)){++crosscut;continue;}
     Gauss inactive;for(auto [p,q,v]:I){
       int pp[]={p,q,p^q};int qq[]={q,p,q};if(pp[c]!=P||!(M>>v&1))continue;
       State t=s;t[3*(p-1)]=tab.add[t[3*(p-1)]][v];t[3*(q-1)+1]=tab.add[t[3*(q-1)+1]][v];t[3*((p^q)-1)+2]=tab.add[t[3*((p^q)-1)+2]][v];
       bool same=true;for(int j=0;j<21;j++)if(lockopts[j].h>=0&&t[j]!=s[j])same=false;
       if(same&&check(t))inactive.add(localproj(P,mu,tensor(qq[c],v,5)));
     }
     int mask=0;int idef=2*(tab.dim[h]-(mu!=0))-inactive.n;assert(idef>=0);K128 ker;int loss=max(0,idef-activebound(H,c,P,mu,inactive,mask,ker));
     if(loss<=slack){best[tab.dim[h]]=min(best[tab.dim[h]],loss);ropts[slot].push_back({h,mu,loss,idef,mask,ker});}
    }
   }
   fill(nxt,nxt+26,1000);for(int i=0;i<=b[c];i++)for(int j=0;j<=5&&i+j<=b[c];j++)nxt[i+j]=min(nxt[i+j],dp[i]+best[j]);copy(nxt,nxt+26,dp);
   roptcount[c]+=ropts[slot].size();
  }
  rmin[c]=dp[b[c]];if(k)rmin[c]=min(rmin[c],dp[b[c]-1]);if(rmin[c]>slack)return false;
  // Same active cross has one column over the sum of all point blocks.
  const int sz=1<<ne;vector<vector<int>> cur(b[c]+1,vector<int>(sz,1000));cur[0][0]=0;
  for(int P=1;P<=7;P++){
   // deduplicate options on their two price coordinates, not on model space.
   vector<vector<int>> options(6,vector<int>(sz,1000));for(auto v:ropts[3*(P-1)+c])options[tab.dim[v.h]][v.mask]=min(options[tab.dim[v.h]][v.mask],v.idef);
   auto next=cur;for(auto &a:next)fill(a.begin(),a.end(),1000);
   for(int a=0;a<=b[c];a++)for(int j=0;j<sz;j++)if(cur[a][j]<1000)for(int d=0;d<=5&&a+d<=b[c];d++)for(int m=0;m<sz;m++)if(options[d][m]<1000)next[a+d][j|m]=min(next[a+d][j|m],cur[a][j]+options[d][m]);
   cur.swap(next);
  }
  bool match=false;for(int m=0;m<sz;m++){if(cur[b[c]][m]<=pc(m)+slack)match=true;if(k&&cur[b[c]-1][m]<=pc(m)+slack)match=true;}
  if(!match)return false;
  if(!k&&(mode&64)){
    int vis=0;for(int a=0;a<2;a++)if(!(c==0?Yp[a]:c==1?Yq[a]:Yp[a]^Yq[a]))vis|=1<<a;
    K128 ker=0;for(int m=0;m<sz;m++){int vv=0;for(int j=0;j<ne;j++)if(m>>j&1)vv^=Al[j]&vis;if(!vv)ker|=K128(1)<<m;}
    vector<map<K128,int>> D(b[c]+1);D[0][ker]=0;bool capped=false;
    for(int P=1;P<=7;P++){
      map<pair<int,K128>,int> op;
      for(auto o:ropts[3*(P-1)+c]){auto key=make_pair(tab.dim[o.h],o.ker);auto it=op.find(key);if(it==op.end()||it->second>o.idef)op[key]=o.idef;}
      vector<map<K128,int>> N(b[c]+1);
      for(int a=0;a<=b[c];a++)for(auto [k0,v]:D[a])for(auto [key,w]:op){auto [d,k1]=key;if(a+d>b[c])continue;auto k=k0&k1;auto it=N[a+d].find(k);if(it==N[a+d].end()||it->second>v+w)N[a+d][k]=v+w;}
      D.swap(N);int count=0;for(auto&d:D)count+=d.size();if(count>30000){capped=true;break;}
    }
    if(!capped){bool ok=false;for(auto [k,v]:D[b[c]]){int dim=__builtin_ctz(pc(U(k))+pc(U(k>>64)));if(v+pc(vis)<=ne-dim+slack)ok=true;}if(!ok){++hallcut;return false;}}
    if(!capped&&(mode&128)){
      auto dim=[](K128 k){return __builtin_ctz(pc(U(k))+pc(U(k>>64)));};
      using KM=vector<map<K128,int>>;
      vector<KM> pre(8,KM(b[c]+1)),suf=pre;pre[0][0][ker]=0;suf[7][0][ker]=0;
      auto extend=[&](KM const& D,int P,KM&N){
       map<pair<int,K128>,int> op;
       for(auto o:ropts[3*P+c]){auto key=make_pair(tab.dim[o.h],o.ker);auto it=op.find(key);if(it==op.end()||it->second>o.idef)op[key]=o.idef;}
       for(int a=0;a<=b[c];a++)for(auto [k0,v]:D[a])for(auto [key,w]:op){auto [d,k1]=key;if(a+d>b[c])continue;auto k=k0&k1;auto it=N[a+d].find(k);if(it==N[a+d].end()||it->second>v+w)N[a+d][k]=v+w;}
       int count=0;for(auto&d:N)count+=d.size();return count<=30000;
      };
      bool good=true;for(int P=0;P<7&&good;P++)good=extend(pre[P],P,pre[P+1]);for(int P=6;P>=0&&good;P--)good=extend(suf[P+1],P,suf[P]);
      if(good)for(int P=0;P<7;P++){
       map<tuple<int,K128,int>,bool> cache;vector<Opt> left;
       for(auto o:ropts[3*P+c]){
        int d=tab.dim[o.h];auto key=make_tuple(d,o.ker,o.idef);auto it=cache.find(key);bool ok=false;
        if(it!=cache.end())ok=it->second;
        else{
         for(int a=0;a+d<=b[c]&&!ok;a++)for(auto [k0,v]:pre[P][a]){
          for(auto [k1,w]:suf[P+1][b[c]-a-d])if(v+w+o.idef+pc(vis)<=ne-dim(k0&k1&o.ker)+slack){ok=true;break;}
          if(ok)break;
         }cache[key]=ok;
        }
        if(ok)left.push_back(o);
       }ropts[3*P+c].swap(left);if(ropts[3*P+c].empty()){++hallcut;return false;}
      }
    }

  }
  if(!k&&(mode&32)){
   int vis=0;for(int a=0;a<2;a++)if(!(c==0?Yp[a]:c==1?Yq[a]:Yp[a]^Yq[a]))vis|=1<<a;
   int J=pc(vis);bool ok=false;
   for(int m=0;m<sz;m++){
    Gauss T;for(int j=0;j<ne;j++)if(!(m>>j&1))T.add(Al[j]&vis);
    if(cur[b[c]][m]<=pc(m)+T.n-J+slack)ok=true;
   }
   if(!ok){++hallcut;return false;}
   for(int mask=0;mask<sz;mask++){
    Gauss T;for(int j=0;j<ne;j++)if(!(mask>>j&1))T.add(Al[j]&vis);
    int d0[26],d1[26];fill(d0,d0+26,1000);d0[0]=0;
    for(int P=1;P<=7;P++){int opt[6];fill(opt,opt+6,1000);
      for(auto v:ropts[3*(P-1)+c]){int cost=(v.mask&~mask)?0:v.idef;opt[tab.dim[v.h]]=min(opt[tab.dim[v.h]],cost);}
      fill(d1,d1+26,1000);for(int a=0;a<=b[c];a++)for(int d=0;d<=5&&a+d<=b[c];d++)d1[a+d]=min(d1[a+d],d0[a]+opt[d]);copy(d1,d1+26,d0);
    }
    if(d0[b[c]]>pc(mask)+T.n-J+slack){++hallcut;return false;}
   }
  }
  if(!k&&(mode&2))for(int mask=0;mask<sz-1;mask++){
    int d0[26],d1[26];fill(d0,d0+26,1000);d0[0]=0;
    for(int P=1;P<=7;P++){int opt[6];fill(opt,opt+6,1000);
      for(auto v:ropts[3*(P-1)+c]){int cost=(v.mask&~mask)?0:v.idef;opt[tab.dim[v.h]]=min(opt[tab.dim[v.h]],cost);}
      fill(d1,d1+26,1000);for(int a=0;a<=b[c];a++)for(int d=0;d<=5&&a+d<=b[c];d++)d1[a+d]=min(d1[a+d],d0[a]+opt[d]);copy(d1,d1+26,d0);
    }
    if(d0[b[c]]>pc(mask)+slack){++hallcut;return false;}
  }

 }

 if(ETA && SM){
  vector<int> L0;for(int P=1;P<=7;P++) if(MP[P-1]&scalarMask)L0.push_back(P);assert(L0.size()==3);
  vector<array<int,3>> frame;for(int p:L0)for(int q:L0)if(p!=q)frame.push_back({3*(p-1),3*(q-1)+1,3*((p^q)-1)+2});assert(frame.size()==6);
  for(int round=0;round<3;round++){
   U32 possible[21]{};for(int j=0;j<21;j++)for(auto o:ropts[j])possible[j]|=tab.S[o.h];
   for(int f=0;f<6;f++)if(SM>>f&1){
    for(int a=0;a<3;a++){
      int j=frame[f][a];U32 need=scalarMask;
      for(int d=0;d<3;d++)if(d!=a)need&=possible[frame[f][d]];
      vector<Opt> left;for(auto o:ropts[j])if(tab.S[o.h]&need)left.push_back(o);
      ropts[j].swap(left);if(ropts[j].empty())return false;
    }
   }
  }
 }
 if(!k&&(mode&8)){
  // Exact pointwise triple of subspaces (affine containment only relaxed).
  // Dimension tuple transfer across the seven points.
  bool D[26][26][26]{},E[26][26][26]{};D[0][0][0]=true;
  for(int P=0;P<7;P++){
   bool tup[6][6][6]{};vector<int> opt[3][6];
   for(int c=0;c<3;c++)for(auto o:ropts[3*P+c])opt[c][tab.dim[o.h]].push_back(o.h);
   for(int a=0;a<=5;a++)for(int bb=0;bb+a<=5;bb++)for(int c=0;c+a+bb<=5;c++){
    if(a+bb+c>__builtin_ctz(pc(MP[P])))continue;
    bool ok=false;
    for(int h:opt[0][a]){for(int j:opt[1][bb])if((tab.S[h]&tab.S[j])==1){
      U32 v=tab.S[tab.join[h][j]];for(int l:opt[2][c])if((v&tab.S[l])==1){ok=true;break;}
      if(ok)break;}if(ok)break;}
    tup[a][bb][c]=ok;
   }
   memset(E,0,sizeof(E));for(int a=0;a<=b[0];a++)for(int bb=0;bb<=b[1];bb++)for(int c=0;c<=b[2];c++)if(D[a][bb][c])
   for(int x=0;x<=5&&a+x<=b[0];x++)for(int y=0;y+x<=5&&bb+y<=b[1];y++)for(int z=0;z+x+y<=5&&c+z<=b[2];z++)if(tup[x][y][z])E[a+x][bb+y][c+z]=true;
   memcpy(D,E,sizeof(D));
  }
  if(!D[b[0]][b[1]][b[2]]){++arccut;return false;}
 }
 if(!k&&(mode&512)){
  using Triple=array<int,3>;
  vector<Triple> allowed[7];
  vector<int> opt[7][3][6];
  for(int P=0;P<7;P++){
   for(int c=0;c<3;c++)for(auto o:ropts[3*P+c])opt[P][c][tab.dim[o.h]].push_back(o.h);
   for(int a=0;a<=5;a++)for(int bb=0;bb+a<=5;bb++)for(int cc=0;cc+a+bb<=5;cc++){
    if(a+bb+cc>__builtin_ctz(pc(MP[P])))continue;bool ok=false;
    for(int h:opt[P][0][a]){for(int j:opt[P][1][bb])if((tab.S[h]&tab.S[j])==1){
      U32 v=tab.S[tab.join[h][j]];for(int l:opt[P][2][cc])if((v&tab.S[l])==1){ok=true;break;}
      if(ok)break;}if(ok)break;}
    if(ok)allowed[P].push_back({a,bb,cc});
   }
  }
  set<Triple> pre[8],suf[8];pre[0].insert({0,0,0});suf[7].insert({0,0,0});
  auto go=[&](set<Triple> const &A,vector<Triple>const&B,set<Triple>&C){for(auto x:A)for(auto y:B){Triple z;bool ok=true;for(int c=0;c<3;c++){z[c]=x[c]+y[c];ok&=z[c]<=b[c];}if(ok)C.insert(z);}};
  for(int P=0;P<7;P++)go(pre[P],allowed[P],pre[P+1]);for(int P=6;P>=0;P--)go(suf[P+1],allowed[P],suf[P]);
  Triple target{b[0],b[1],b[2]};if(!pre[7].count(target)){++arccut;return false;}
  for(int P=0;P<7;P++){
    vector<Triple> ts;for(auto y:allowed[P]){bool ok=false;for(auto x:pre[P]){Triple z;for(int c=0;c<3;c++)z[c]=b[c]-x[c]-y[c];if(suf[P+1].count(z)){ok=true;break;}}if(ok)ts.push_back(y);}
    for(int c=0;c<3;c++){
     vector<Opt> left;int j=(c+1)%3,l=(c+2)%3;
     for(auto o:ropts[3*P+c]){
      bool ok=false;for(auto t:ts)if(t[c]==tab.dim[o.h]){
       for(int a:opt[P][j][t[j]])if((tab.S[a]&tab.S[o.h])==1){
        U32 v=tab.S[tab.join[a][o.h]];for(int d:opt[P][l][t[l]])if((v&tab.S[d])==1){ok=true;break;}
        if(ok)break;}if(ok)break;}
      if(ok)left.push_back(o);
     }ropts[3*P+c].swap(left);if(ropts[3*P+c].empty()){++arccut;return false;}
    }
  }
 }
 if(!k&&(mode&16)){
 // Rank arc consistency, with option support and exact local directness
 // for the option's own point. Only necessary upper spans, no new search.
 for(int rounds=0;rounds<3;rounds++){
  U32 possible[21]{};for(int j=0;j<21;j++)for(auto o:ropts[j])possible[j]|=tab.S[o.h];
  Gauss A;for(auto&f:EC)for(U v:coeff(empty,f))A.add(v);
  bool changed=false;
  for(int j=0;j<21;j++){
   int P=j/3+1,c=j%3;
   Gauss base=A;
   for(int l=0;l<21;l++)if(l/3!=j/3){for(U32 q=possible[l];q;q&=q-1)base.add(tensor(l/3+1,tensor(l/3+1,low(q),5),15));}
   // All inactive frames not incident to this Fano point in ANY colour.
   vector<IOpt> affected;
   for(auto [p,q,v]:I){
    int pp[]={p,q,p^q};if(!(possible[3*(p-1)]>>v&1)||!(possible[3*(q-1)+1]>>v&1)||!(possible[3*((p^q)-1)+2]>>v&1))continue;
    if(pp[0]==P||pp[1]==P||pp[2]==P)affected.push_back({p,q,v});
    else base.add(tensor(q,tensor(p,v,5),15));}
   vector<Opt> survive;
   for(auto o:ropts[j]){
    U32 used=tab.S[o.h];Gauss Q=base;U32 allowed[3]={};allowed[c]=used;
    bool ok=true;for(int d=0;d<3;d++)if(d!=c){
      for(auto w:ropts[3*(P-1)+d])if((tab.S[w.h]&used)==1)allowed[d]|=tab.S[w.h];
      if(!allowed[d]){ok=false;break;}}
    if(!ok){changed=true;continue;}
    for(int d=0;d<3;d++)for(U32 q=allowed[d];q;q&=q-1)Q.add(tensor(P,tensor(P,low(q),5),15));
    for(auto [p,q,v]:affected){int pp[]={p,q,p^q};int d=pp[0]==P?0:pp[1]==P?1:2;if(allowed[d]>>v&1)Q.add(tensor(q,tensor(p,v,5),15));}
    if(Q.n==3*du)survive.push_back(o);else changed=true;
   }
   ropts[j].swap(survive);if(ropts[j].empty()){++brcut;return false;}
  }
  for(int c=0;c<3;c++){
   int d=1;for(int P=0;P<7;P++){int nd=0;for(auto o:ropts[3*P+c])nd|=d<<tab.dim[o.h];d=nd;}
   if(!(d>>b[c]&1)){++brcut;return false;}
  }
  if(!changed)break;
 }
 }
 if(mode&4){
  U32 possible[21]{};Gauss Bf,Pot;
  for(int j=0;j<21;j++){
   for(auto &o:ropts[j])possible[j]|=tab.S[o.h];
   const int P=j/3+1;
   for(int v:tab.basis[root[j]])Bf.add(tensor(P,tensor(P,v,5),15));
  }
  if(k==0&&symrank(empty,EC,Bf)<ne){if(all_of(lockopts.begin(),lockopts.end(),[](Opt a){return a.h<0;}))cout<<"ACTFAIL "<<Bf.n<<" "<<symrank(empty,EC,Bf)<<" "<<ne<<endl;++brcut;return false;}
  for(int j=0;j<21;j++){int P=j/3+1;for(U32 q=possible[j];q;q&=q-1)Pot.add(tensor(P,tensor(P,low(q),5),15));}
  for(auto [p,q,v]:I)if((possible[3*(p-1)]>>v&1)&&(possible[3*(q-1)+1]>>v&1)&&(possible[3*((p^q)-1)+2]>>v&1))Pot.add(tensor(q,tensor(p,v,5),15));
  if(Pot.n+symrank(empty,EC,Pot)<3*du){if(all_of(lockopts.begin(),lockopts.end(),[](Opt a){return a.h<0;})){Gauss X=Pot;for(auto&f:EC)for(U v:coeff(empty,f))X.add(v);cout<<"POT "<<Pot.n<<" ALLCOEFF "<<X.n<<" MASKS";for(auto m:possible)cout<<" "<<m;cout<<" NORMALS";for(int j=0;j<45;j++)if(!X.B[j]){U q=U(1)<<j;for(int k=0;k<45;k++)if(X.B[k]&&(pc(q&X.B[k])&1))q^=U(1)<<k;cout<<" "<<q;}cout<<endl;}if(all_of(lockopts.begin(),lockopts.end(),[](Opt a){return a.h<0;}))cout<<"POTFAIL "<<Pot.n<<" "<<symrank(empty,EC,Pot)<<" "<<3*du<<endl;++brcut;return false;}
 }
 return true;
}
vector<array<int,32>> aut;
void makeaut(){
 // All maps on C fixing a greedily chosen complement to J, and fixing eps_1,eps_2.
 vector<int> jb,cb;Gauss q;
 for(int x=1;x<32;x++)if((Jmask>>x&1)&&q.add(x))jb.push_back(x);
 for(int x:{1,2,4,8,16})if(q.add(x))cb.push_back(x);
 vector<int>B=jb;B.insert(B.end(),cb.begin(),cb.end());assert(B.size()==5);
 array<int,32>coord{};for(int a=0;a<32;a++){int x=0;for(int j=0;j<5;j++)if(a>>j&1)x^=B[j];coord[x]=a;}
 vector<int>X;
 auto rec=[&](auto &self)->void{
  if(X.size()==jb.size()){
   vector<int>Y=X;Y.insert(Y.end(),cb.begin(),cb.end());array<int,32>A{};for(int x=0;x<32;x++){int z=0;for(int j=0;j<5;j++)if(coord[x]>>j&1)z^=Y[j];A[x]=z;}
   if(A[1]!=1||A[2]!=2)return;for(int v:SEED)if(A[v]!=v)return;
   for(int P=0;P<7;P++)for(int x=0;x<32;x++)assert(((MP[P]>>x)&1)==((MP[P]>>A[x])&1));
   aut.push_back(A);return;
  }
  for(int x=1;x<32;x++)if(Jmask>>x&1){Gauss g;for(int y:X)g.add(y);if(g.add(x)){X.push_back(x);self(self);X.pop_back();}}
 };rec(rec);assert(!aut.empty());
}
U32 mapmask(const array<int,32>&A,U32 mask){U32 z=0;while(mask){z|=U32(1)<<A[low(mask)];mask&=mask-1;}return z;}
long long orbitcut=0;
long long tnodes=0,tdead=0,tcap=0;int tmaxnodes=100,tmaxdepth=3;
bool final_at(U u){
 assert(k==0);Gauss B[3],W[3],pure;
 for(int c=0;c<3;c++){
  int d=0;
  for(int P=1;P<=7;P++){
   auto h=lockopts[3*(P-1)+c].h;assert(h>=0);d+=tab.dim[h];
   for(int v:tab.basis[h]){U w=tensor(P,v,5);W[c].add(w);U x=tensor(P,w,15);B[c].add(x);pure.add(x);}
  }
  if(d!=b[c]||B[c].n!=d||W[c].n!=d-g[c])return false;
 }
 if(pure.n!=25)return false;
 auto reduce=[](Gauss const &Q,U v){for(int j=44;j>=0;j--)if(Q.B[j]&&(v>>j&1))v^=Q.B[j];return v;};
 for(int c=0;c<3;c++)for(int P=1;P<=7;P++){
  int h=lockopts[3*(P-1)+c].h;
  for(U32 mask=MP[P-1];mask;mask&=mask-1){int v=low(mask);if((reduce(B[c],tensor(P,tensor(P,v,5),15))==0)!=bool(tab.S[h]>>v&1))return false;}
 }
 auto right=[&](int c,U x,U y){return c==0?x:c==1?y:x^y;};
 for(int j=0;j<ne;j++){
   U x=val(Ax[j],u),y=val(Ay[j],u);if(!x||!y||x==y)return false;
   int P[]={Ap[j],Aq[j],Ap[j]^Aq[j]};
   for(int c=0;c<3;c++){U v=tensor(P[c],right(c,x,y),15);for(int a=0;a<2;a++)if(Al[j]>>a&1){int Q[]={Yp[a],Yq[a],Yp[a]^Yq[a]};v^=tensor(Q[c],right(c,val(Yx[a],u),val(Yy[a],u)),15);}if(reduce(B[c],v))return false;}
 }
 Gauss Q=pure;for(auto&e:EC)if(!Q.add(val45(e,u)))return false;
 vector<int>chosen;
 for(int j=0;j<ni;j++){auto[p,q,v]=I[j];int PP[]={p,q,p^q};bool ok=true;for(int c=0;c<3;c++)if(!(tab.S[lockopts[3*(PP[c]-1)+c].h]>>v&1))ok=false;
 if(ok&&Q.add(tensor(q,tensor(p,v,5),15)))chosen.push_back(j);}
 if(Q.n!=3*du)return false;
 assert((int)chosen.size()==17-ne);
 cout<<"COMPLETE assignment="<<u<<" groups";for(auto v:lockopts)cout<<" "<<tab.S[v.h];cout<<" inactives";for(int j:chosen)cout<<" "<<j;cout<<endl;return true;
}

long long leaftries=0,exactleaves=0;
bool witnessfound=false;
int affineleaf(Aff const& L){
 vector<int> free;for(int j=1;j<=n;j++)if(!L.B[j])free.push_back(j);
 if(free.size()>15){++tcap;return 1;}
 ++exactleaves;for(int a=0;a<(1<<free.size());a++){U u=1;for(int i=0;i<(int)free.size();i++)if(a>>i&1)u|=U(1)<<free[i];for(int j=1;j<=n;j++)if(L.B[j]&&(pc(L.B[j]&u)&1))u|=U(1)<<j;
  for(int j=1;j<=n;j++)assert(!(pc(L.B[j]&u)&1));
  ++leaftries;if(final_at(u)){witnessfound=true;return 1;}
 }return 0;
}
int tree(Aff const &L,int depth){
 ++tnodes;if(tnodes>tmaxnodes){++tcap;return 1;}
 if(!rootopts(L)){++tdead;return 0;}
 int choose=-1;double best=1e30;
 for(int j=0;j<21;j++)if(lockopts[j].h<0){
   double score=ropts[j].size();
   // Prefer fixing a slot with an explicitly variable forced coefficient.
   int variables=0;for(auto &f:byslot[j])for(auto x:f.v)if(L.reduce(x)>1)variables++;
   if(ETA&&mode&2048)score/=1.0+0.15*variables;
   if(score<best){best=score;choose=j;}
 }
 if(choose<0&&(mode&256))return affineleaf(L);if(depth==tmaxdepth||choose<0){if(tmaxdepth==0){for(int j=0;j<21;j++){cout<<"OPT "<<j;for(auto o:ropts[j])cout<<" "<<tab.S[o.h];cout<<endl;}}++tcap;return 1;}
 auto opts=ropts[choose];bool open=false;vector<int> stab;
 for(int i=0;i<(int)aut.size();i++){auto &A=aut[i];bool ok=true;for(int j=0;j<21;j++)if(lockopts[j].h>=0){ok&=mapmask(A,tab.S[lockopts[j].h])==tab.S[lockopts[j].h]&&A[lockopts[j].mu]==lockopts[j].mu;if(!ok)break;}if(ok)stab.push_back(i);}
 set<pair<int,int>>seen;
 for(auto v:opts){if(seen.count({v.h,v.mu})){++orbitcut;continue;}for(int i:stab){auto&A=aut[i];seen.insert({tab.ind.at(mapmask(A,tab.S[v.h])),A[v.mu]});}
 Aff K=L;assert(contain(K,choose,v.h));for(int i=0;i<5;i++)assert(K.add(rmue[choose%3][choose/3][i]^((v.mu>>i)&1)));lockopts[choose]=v;
 int z=tree(K,depth+1);lockopts[choose]={-1,0,0};open|=z;if(tnodes>tmaxnodes||witnessfound)break;}
 return open;
}
bool leaf(const State&s,U u){++leaves;int z=0;for(auto a:MU)z+=val(a,u)==0;if(z>k)return false;
 if(k==0)for(auto &a:rights)if(!val(a,u))return false;
 // Relax all individually compatible inactives and all individually compatible pure additions.
 Gauss R,B0;int bmissing=25;
 for(int P=0;P<7;P++)for(int c=0;c<3;c++){int h=s[3*P+c];bmissing-=tab.dim[h];for(int v:tab.basis[h]){U x=tensor(P+1,tensor(P+1,v,5),15);B0.add(x);R.add(x);}}
 
 for(auto &e:EC)R.add(val45(e,u));
 int ov=0;U32 common=~U32(0);for(int P=0;P<7;P++){int a=s[3*P],b2=s[3*P+1],c=s[3*P+2],z=tab.join[tab.join[a][b2]][c];ov+=tab.dim[a]+tab.dim[b2]+tab.dim[c]-tab.dim[z];common&=tab.S[z];}
 int amin=ov+__builtin_ctz(pc(common));
 if(R.n-B0.n<ne-3*k+amin){++indfail;return false;}
 // Per-colour active classes: same cross vectors, corrected by the visible reference;
 // invisible local reference labels are retained as two additional coordinates.
 for(int c=0;c<3;c++){
  Gauss BB; // only 45 rows supported by Gauss; use separate temporary for 47 below
  struct G47{U B[47]{};int n=0;void add(U x){while(x){int i=63-__builtin_clzll(x);if(B[i])x^=B[i];else{B[i]=x;n++;break;}}}} L;
  for(int P=0;P<7;P++)for(int v:tab.basis[s[3*P+c]])L.add(tensor(P+1,tensor(P+1,v,5),15));
  int br=L.n;
  auto crossval=[&](int p,int q,int x,int y){return c==0?tensor(q,x,15):c==1?tensor(p,y,15):tensor(q,x^y,15);};
  for(int j=0;j<ne;j++){U v=crossval(Ap[j],Aq[j],val(Ax[j],u),val(Ay[j],u));for(int a=0;a<2;a++)if(Al[j]>>a&1){int P=c==0?Yp[a]:c==1?Yq[a]:Yp[a]^Yq[a];if(P)v^=crossval(Yp[a],Yq[a],val(Yx[a],u),val(Yy[a],u));else v^=U(1)<<(45+a);}L.add(v);}
  if(L.n-br<ne-3*k){++indfail;return false;}
 }


 Gauss local[3][7];int mus[3][7]={},need[3][7]={},slack[3]={};int totalNeed[3]={};
 for(int c=0;c<3;c++){
  int j0=0;for(int j=0;j<2;j++){int P=c==0?Yp[j]:c==1?Yq[j]:Yp[j]^Yq[j];j0+=!P;}
  slack[c]=2*b[c]-3*g[c]+3*tdim[c]+j0-17;assert(slack[c]>=0);
  for(int P=1;P<=7;P++){int mu=val(rmue[c][P-1],u);mus[c][P-1]=mu;
   for(auto&a:block[c][P-1])local[c][P-1].add(localproj(P,mu,val(a,u)));
   int f=tab.dim[s[3*(P-1)+c]]-(mu!=0);assert(f>=0);
   need[c][P-1]=2*f;totalNeed[c]+=max(0,2*f-local[c][P-1].n);
  }
  if(totalNeed[c]>17-ne+slack[c]){++localfail;return false;}
 }
 Gauss actlocal[3][7];for(int c=0;c<3;c++)for(int P=0;P<7;P++)actlocal[c][P]=local[c][P];vector<IOpt> allow;
 for(auto [p,q,v]:I){State a=s;a[3*(p-1)]=tab.add[a[3*(p-1)]][v];a[3*(q-1)+1]=tab.add[a[3*(q-1)+1]][v];a[3*((p^q)-1)+2]=tab.add[a[3*((p^q)-1)+2]][v];if(check(a)){allow.push_back({p,q,v});R.add(tensor(q,tensor(p,v,5),15));int PP[]={p,q,p^q};int pp[]={q,p,q};for(int c=0;c<3;c++){int P=PP[c];local[c][P-1].add(localproj(P,mus[c][P-1],tensor(pp[c],v,5)));}}}
 for(int c=0;c<3;c++){int loss=0;for(int P=0;P<7;P++)loss+=max(0,need[c][P]-local[c][P].n);if(loss>slack[c]){++localfail;return false;}}
 if(R.n+bmissing<3*du)return false;
 for(int P=0;P<7;P++)for(int c=0;c<3;c++)for(U32 v=MP[P]&~tab.S[s[3*P+c]];v;v&=v-1){int x=low(v);State a=s;a[3*P+c]=tab.add[a[3*P+c]][x];if(check(a))R.add(tensor(P+1,tensor(P+1,x,5),15));}
 if(R.n<3*du)return false;if(!slotdp(s,actlocal,mus,slack,allow)){++dp_fail;return false;}++pass;cout<<"WIT assignment="<<u<<" missing="<<bmissing<<" rank="<<R.n<<" groups";for(auto h:s)cout<<" "<<tab.S[h];cout<<endl;return true;
}
bool dfs(const State&s,U u,int h,int bit,U32 gs){++nodes;++visits[h];if(limit&&nodes>=limit){cap=1;return true;}State z=s;for(auto&f:at[h]){int idx=(f.P-1)*3+f.c;z[idx]=tab.add[z[idx]][val(f.v,u)];}if(!check(z))return false;++okn[h];if(h==nh)return leaf(z,u);
 int next=C[h];U32 rem=Jmask&~gs;int rep=rem?low(rem):-1;for(int a=0;a<(1<<next);a++){int v=gv[h][a];if(gauge&&!(gs>>v&1)&&v!=rep){++symcut;continue;}if(dfs(z,u|(U(a)<<(bit+1)),h+1,bit+next,Tab::spanadd(gs,v)))return true;}return false;}
int main(int argc,char**argv){if(argc>1)limit=stoull(argv[1]);if(argc>5)mode=stoi(argv[5]);if(argc>8){for(int j=9;j<argc;j++)SEED.push_back(stoi(argv[j]));ETA=stoi(argv[6]);EM=stoi(argv[7]);SM=stoi(argv[8]);for(int v=1;v<32;v++)if(pc(v&ETA)&1)scalarMask|=U32(1)<<v;}if(argc>2){if(string(argv[2])=="tree"){fixedmode=3;tmaxnodes=stoi(argv[3]);tmaxdepth=stoi(argv[4]);}else if(string(argv[2])=="root"){fixedmode=2;}else if(string(argv[2])=="fixed"){fixedmode=1;fixedu=stoull(argv[3]);}else gauge=false;}cin>>i0>>ix>>jx>>k>>n>>nh>>du>>ng>>ni>>ne>>nmu;for(auto&v:b)cin>>v;for(auto&v:g)cin>>v;
 C.resize(nh);for(auto&v:C)cin>>v;for(auto&v:MP){U u;cin>>u;v=u;}
 vector<int> ends{0};for(int c:C)ends.push_back(ends.back()+c);assert(ends.back()==n);at.resize(nh+1);for(int a=0;a<ng;a++){Gen f;cin>>f.c>>f.P>>f.d;for(auto&x:f.v)cin>>x;int h=lower_bound(ends.begin(),ends.end(),f.d)-ends.begin();at[h].push_back(f);byslot[3*(f.P-1)+f.c].push_back(f);}

 if(!SEED.empty()){
   vector<int> L0;for(int P=1;P<=7;P++) if(MP[P-1]&scalarMask)L0.push_back(P);assert(L0.size()==3);
   int f=0,si=0;for(int p:L0)for(int q:L0)if(p!=q){
     if(SM>>f&1){
       int v=SEED.at(si++);assert(pc(v&ETA)&1);int pts[]={p,q,p^q};
       for(int c=0;c<3;c++){Gen z;z.c=c;z.P=pts[c];z.d=0;for(int j=0;j<5;j++)z.v[j]=v>>j&1;byslot[3*(z.P-1)+c].push_back(z);}
     }
     f++;
   }assert(si==(int)SEED.size());
 }
 MU.resize(nmu);for(auto&a:MU)for(auto&v:a)cin>>v;I.resize(ni);for(auto &[p,q,v]:I)cin>>p>>q>>v;EC.resize(ne);for(auto&a:EC)for(auto&v:a)cin>>v;int nb;cin>>nb;S.resize(nb);for(auto&v:S)cin>>v;
 for(int h=0;h<2+ne;h++){int p,q,l;cin>>p>>q;if(h>=2)cin>>l;array<U,15>x,y,z;for(auto&v:x)cin>>v;for(auto&v:y)cin>>v;for(int j=0;j<15;j++)z[j]=x[j]^y[j];if(h>=2){rights.push_back(x);rights.push_back(y);rights.push_back(z);Ax.push_back(x);Ay.push_back(y);Ap.push_back(p);Aq.push_back(q);Al.push_back(l);}else{Yx.push_back(x);Yy.push_back(y);Yp.push_back(p);Yq.push_back(q);}}
 for(auto&x:tdim)cin>>x;for(int c=0;c<3;c++){for(int P=0;P<7;P++)for(auto&v:rmue[c][P])cin>>v;for(int j=0;j<ne;j++)for(int P=0;P<7;P++){array<U,15>v;for(auto&x:v)cin>>x;block[c][P].push_back(v);}}U j,e;cin>>j>>e;Jmask=j;Emask=e;gv.resize(nh);for(int h=0;h<nh;h++){gv[h].resize(1<<C[h]);for(auto&v:gv[h])cin>>v;}assert(cin.good());visits.assign(nh+1,0);okn=visits;State s{};for(auto &v:lockopts)v={-1,0,0};if(fixedmode==3){makeaut();int v=tree(Aff(),0);cout<<"TREE "<<i0<<" "<<ix<<" "<<jx<<" k="<<k<<" pass="<<v<<" nodes="<<tnodes<<" dead="<<tdead<<" cap="<<tcap<<" orbitcuts="<<orbitcut<<" aut="<<aut.size()<<" cross="<<crosscut<<" hall="<<hallcut<<" br="<<brcut<<" joint="<<arccut<<" exactleaves="<<exactleaves<<" points="<<leaftries<<endl;return 0;}else if(fixedmode==2){bool ok=rootopts();cout<<"ROOT "<<i0<<" "<<ix<<" "<<jx<<" k="<<k<<" pass="<<ok<<" min";for(int v:rmin)cout<<" "<<v;cout<<" opts";for(int v:roptcount)cout<<" "<<v;cout<<" counts";for(auto &v:ropts)cout<<" "<<v.size();cout<<" bad="<<rbad<<endl;return 0;}else if(fixedmode){for(auto &a:at)for(auto &f:a){int idx=3*(f.P-1)+f.c;s[idx]=tab.add[s[idx]][val(f.v,fixedu)];}assert(check(s));leaf(s,fixedu);}else dfs(s,1,0,0,Emask);cout<<"CASE "<<i0<<" "<<ix<<" "<<jx<<" k="<<k<<" nodes="<<nodes<<" leaves="<<leaves<<" pass="<<pass<<" cap="<<cap<<" dp_fail="<<dp_fail<<" indfail="<<indfail<<" localfail="<<localfail<<" symcut="<<symcut<<" levels";for(int j=0;j<=nh;j++)cout<<" "<<visits[j]<<":"<<okn[j];cout<<endl;
}
