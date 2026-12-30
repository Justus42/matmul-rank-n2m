#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using U32=uint32_t;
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
vector<Gen> byslot[21];
U bitsval(array<U,5>const &x){U z=0;for(int j=0;j<5;j++)if(x[j]&1)z|=1<<j;return z;}
int forced(Aff const &L,int slot){vector<array<U,5>> g;for(auto f:byslot[slot]){for(auto &v:f.v)v=L.reduce(v);g.push_back(f.v);}int h=0;
 // g <= 6 in the input; all zero-variable combinations are actual forced values.
 assert(g.size()<=12);for(int a=1;a<(1<<g.size());a++){array<U,5>x{};for(int j=0;j<(int)g.size();j++)if(a>>j&1)for(int b=0;b<5;b++)x[b]^=g[j][b];bool cons=true;for(U v:x)if(v>1)cons=false;if(cons)h=tab.add[h][bitsval(x)];}return h;
}
bool contain(Aff &L,int slot,int h){for(int w=1;w<32;w++){bool ann=true;for(int v:tab.basis[h])if(pc(w&v)&1){ann=false;break;}if(!ann)continue;
 for(auto &f:byslot[slot]){U q=0;for(int j=0;j<5;j++)if(w>>j&1)q^=f.v[j];if(!L.add(q))return false;}
}return true;}
int activebound(Aff const &L,int c,int P,int mu,const Gauss &inactive,int &mask){
 // rank of active vectors over F2 in the space of vector-valued
 // affine expressions, after projection and reduction modulo inactive span.
 // Actual rank increase cannot exceed this symbolic row rank.
 vector<vector<U>> B;Gauss unionRank;int ix=0;mask=0;
 for(auto &x:block[c][P-1]){
  vector<U> expr(n+1);for(int i=0;i<15;i++){U a=L.reduce(x[i]);for(;a;a&=a-1)expr[low(a)]^=U(1)<<i;}
  for(U &v:expr){v=localproj(P,mu,v);while(v){int j=63-__builtin_clzll(v);if(inactive.B[j])v^=inactive.B[j];else{ // reduce using all lower pivots as well
       for(int k=j-1;k>=0;k--)if((v>>k&1)&&inactive.B[k])v^=inactive.B[k];break;}}}
  for(U v:expr)unionRank.add(v);if(any_of(expr.begin(),expr.end(),[](U v){return v!=0;}))mask|=1<<ix;ix++;
  for(auto &b:B){int j=n;while(j>=0&&!b[j])j--;if(j<0)continue;int i=63-__builtin_clzll(b[j]);if(expr[j]>>i&1)for(int k=0;k<=j;k++)expr[k]^=b[k];}
  if(any_of(expr.begin(),expr.end(),[](U v){return v!=0;}))B.push_back(expr);
 }
 return min(int(B.size()),unionRank.n);
}
struct Opt {int h,mu,loss,idef=0,mask=0;};
vector<Opt> ropts[21];
array<Opt,21> lockopts;
int rmin[3],roptcount[3];long long rbad=0; 
bool rootopts(const Aff&empty=Aff(),bool all=false){
 for(auto&v:ropts)v.clear();fill(rmin,rmin+3,0);fill(roptcount,roptcount+3,0);
 State root{};for(int j=0;j<21;j++){root[j]=forced(empty,j);if(lockopts[j].h>=0){if(tab.S[root[j]]&~tab.S[lockopts[j].h])return false;root[j]=lockopts[j].h;}}

 if(!check(root))return false;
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
    U32 M=tab.S[h];if((M&~MP[P-1])||(tab.S[root[slot]]&~M)||tab.dim[h]>b[c])continue;
    if(lockopts[slot].h>=0&&lockopts[slot].h!=h)continue;Aff L=empty;if(!contain(L,slot,h))continue;
    for(U32 z=almu?M:1;z;z&=z-1){int mu=low(z);if(almu&&!k&&!mu)continue;if(lockopts[slot].h>=0&&lockopts[slot].mu!=mu)continue;
     Aff H=L;for(int i=0;i<5;i++)H.add(rmue[c][P-1][i]^((mu>>i)&1));if(!H.ok)continue;
     State s;bool same=true;for(int j=0;j<21;j++){s[j]=forced(H,j);if(lockopts[j].h>=0){same&=!(tab.S[s[j]]&~tab.S[lockopts[j].h]);s[j]=lockopts[j].h;}}if(!same)continue;assert((tab.S[s[slot]]&~M)==0);s[slot]=h;if(!check(s)){rbad++;continue;}
     Gauss inactive;for(auto [p,q,v]:I){
       int pp[]={p,q,p^q};int qq[]={q,p,q};if(pp[c]!=P||!(M>>v&1))continue;
       State t=s;t[3*(p-1)]=tab.add[t[3*(p-1)]][v];t[3*(q-1)+1]=tab.add[t[3*(q-1)+1]][v];t[3*((p^q)-1)+2]=tab.add[t[3*((p^q)-1)+2]][v];
       bool same=true;for(int j=0;j<21;j++)if(lockopts[j].h>=0&&t[j]!=s[j])same=false;
       if(same&&check(t))inactive.add(localproj(P,mu,tensor(qq[c],v,5)));
     }
     int mask=0;int idef=2*(tab.dim[h]-(mu!=0))-inactive.n;assert(idef>=0);int loss=max(0,idef-activebound(H,c,P,mu,inactive,mask));
     if(loss<=slack){best[tab.dim[h]]=min(best[tab.dim[h]],loss);ropts[slot].push_back({h,mu,loss,idef,mask});}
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
   if(A[1]!=1||A[2]!=2)return;
   for(int P=0;P<7;P++)for(int x=0;x<32;x++)assert(((MP[P]>>x)&1)==((MP[P]>>A[x])&1));
   aut.push_back(A);return;
  }
  for(int x=1;x<32;x++)if(Jmask>>x&1){Gauss g;for(int y:X)g.add(y);if(g.add(x)){X.push_back(x);self(self);X.pop_back();}}
 };rec(rec);assert(!aut.empty());
}
U32 mapmask(const array<int,32>&A,U32 mask){U32 z=0;while(mask){z|=U32(1)<<A[low(mask)];mask&=mask-1;}return z;}
long long orbitcut=0;
long long tnodes=0,tdead=0,tcap=0;int tmaxnodes=100,tmaxdepth=3;
int tree(Aff const &L,int depth){
 ++tnodes;if(tnodes>tmaxnodes){++tcap;return 1;}
 if(!rootopts(L)){++tdead;return 0;}
 int choose=-1;for(int j=0;j<21;j++)if(lockopts[j].h<0&&(choose<0||ropts[j].size()<ropts[choose].size()))choose=j;
 if(depth==tmaxdepth||choose<0){++tcap;return 1;}
 auto opts=ropts[choose];bool open=false;vector<int> stab;
 for(int i=0;i<(int)aut.size();i++){auto &A=aut[i];bool ok=true;for(int j=0;j<21;j++)if(lockopts[j].h>=0){ok&=mapmask(A,tab.S[lockopts[j].h])==tab.S[lockopts[j].h]&&A[lockopts[j].mu]==lockopts[j].mu;if(!ok)break;}if(ok)stab.push_back(i);}
 set<pair<int,int>>seen;
 for(auto v:opts){if(seen.count({v.h,v.mu})){++orbitcut;continue;}for(int i:stab){auto&A=aut[i];seen.insert({tab.ind.at(mapmask(A,tab.S[v.h])),A[v.mu]});}
 Aff K=L;assert(contain(K,choose,v.h));for(int i=0;i<5;i++)assert(K.add(rmue[choose%3][choose/3][i]^((v.mu>>i)&1)));lockopts[choose]=v;
 int z=tree(K,depth+1);lockopts[choose]={-1,0,0};open|=z;if(tnodes>tmaxnodes)break;}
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
int main(int argc,char**argv){if(argc>1)limit=stoull(argv[1]);if(argc>2){if(string(argv[2])=="tree"){fixedmode=3;tmaxnodes=stoi(argv[3]);tmaxdepth=stoi(argv[4]);}else if(string(argv[2])=="root"){fixedmode=2;}else if(string(argv[2])=="fixed"){fixedmode=1;fixedu=stoull(argv[3]);}else gauge=false;}cin>>i0>>ix>>jx>>k>>n>>nh>>du>>ng>>ni>>ne>>nmu;for(auto&v:b)cin>>v;for(auto&v:g)cin>>v;
 C.resize(nh);for(auto&v:C)cin>>v;for(auto&v:MP){U u;cin>>u;v=u;}
 vector<int> ends{0};for(int c:C)ends.push_back(ends.back()+c);assert(ends.back()==n);at.resize(nh+1);for(int a=0;a<ng;a++){Gen f;cin>>f.c>>f.P>>f.d;for(auto&x:f.v)cin>>x;int h=lower_bound(ends.begin(),ends.end(),f.d)-ends.begin();at[h].push_back(f);byslot[3*(f.P-1)+f.c].push_back(f);}
 MU.resize(nmu);for(auto&a:MU)for(auto&v:a)cin>>v;I.resize(ni);for(auto &[p,q,v]:I)cin>>p>>q>>v;EC.resize(ne);for(auto&a:EC)for(auto&v:a)cin>>v;int nb;cin>>nb;S.resize(nb);for(auto&v:S)cin>>v;
 for(int h=0;h<2+ne;h++){int p,q,l;cin>>p>>q;if(h>=2)cin>>l;array<U,15>x,y,z;for(auto&v:x)cin>>v;for(auto&v:y)cin>>v;for(int j=0;j<15;j++)z[j]=x[j]^y[j];if(h>=2){rights.push_back(x);rights.push_back(y);rights.push_back(z);Ax.push_back(x);Ay.push_back(y);Ap.push_back(p);Aq.push_back(q);Al.push_back(l);}else{Yx.push_back(x);Yy.push_back(y);Yp.push_back(p);Yq.push_back(q);}}
 for(auto&x:tdim)cin>>x;for(int c=0;c<3;c++){for(int P=0;P<7;P++)for(auto&v:rmue[c][P])cin>>v;for(int j=0;j<ne;j++)for(int P=0;P<7;P++){array<U,15>v;for(auto&x:v)cin>>x;block[c][P].push_back(v);}}U j,e;cin>>j>>e;Jmask=j;Emask=e;gv.resize(nh);for(int h=0;h<nh;h++){gv[h].resize(1<<C[h]);for(auto&v:gv[h])cin>>v;}assert(cin.good());visits.assign(nh+1,0);okn=visits;State s{};for(auto &v:lockopts)v={-1,0,0};if(fixedmode==3){makeaut();int v=tree(Aff(),0);cout<<"TREE "<<i0<<" "<<ix<<" "<<jx<<" k="<<k<<" pass="<<v<<" nodes="<<tnodes<<" dead="<<tdead<<" cap="<<tcap<<" orbitcuts="<<orbitcut<<" aut="<<aut.size()<<endl;return 0;}else if(fixedmode==2){bool ok=rootopts();cout<<"ROOT "<<i0<<" "<<ix<<" "<<jx<<" k="<<k<<" pass="<<ok<<" min";for(int v:rmin)cout<<" "<<v;cout<<" opts";for(int v:roptcount)cout<<" "<<v;cout<<" counts";for(auto &v:ropts)cout<<" "<<v.size();cout<<" bad="<<rbad<<endl;return 0;}else if(fixedmode){for(auto &a:at)for(auto &f:a){int idx=3*(f.P-1)+f.c;s[idx]=tab.add[s[idx]][val(f.v,fixedu)];}assert(check(s));leaf(s,fixedu);}else dfs(s,1,0,0,Emask);cout<<"CASE "<<i0<<" "<<ix<<" "<<jx<<" k="<<k<<" nodes="<<nodes<<" leaves="<<leaves<<" pass="<<pass<<" cap="<<cap<<" dp_fail="<<dp_fail<<" indfail="<<indfail<<" localfail="<<localfail<<" symcut="<<symcut<<" levels";for(int j=0;j<=nh;j++)cout<<" "<<visits[j]<<":"<<okn[j];cout<<endl;
}
