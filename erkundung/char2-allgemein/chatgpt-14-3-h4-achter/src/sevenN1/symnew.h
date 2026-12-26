#include "sevenscalar.h"
struct BB{array<U,48>b{};int r=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;r++;return 1;}};
U ten(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
int pn[42][3],vraw[8][3],o[8],ord[8],gr[3],bmax[3],df,jtarget,prof,gm;
DS*dd;
BB Epr[9],Rpr[9],Ppr[9],Kpr[9];
vector<int>gs[21];int own[65536];
struct Cut{int h,S,last;};vector<Cut> sc;
unordered_map<int,array<Mask,2>> actual;
long long visits=0,killQ=0,killE=0,killK=0,killG=0,killS=0,leaves=0,cap=0,steps=0,terminal=0;
long long limit; long long nodecap=10000;
map<int,int> grreq;int need[1024];Mask reqmask[21];bool gammaok[256]; vector<int> minrep; Mask bothreq;
Mask found,seen;
void initNew(){
 int k=0;for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){pn[k][0]=p;pn[k][1]=q;pn[k++][2]=p^q;}
 ifstream f("actualimage.txt");int m;while(f>>m){auto& a=actual[m];for(auto&v:a)for(U&x:v)f>>x;}
 assert(actual.size()==102025);
 ifstream ff("symkeys.txt");int m0;while(ff>>m0){assert(m0==1);int gid,x;ff>>gid;for(int j=0;j<6;j++)ff>>x;int nr;ff>>nr;vector<pair<int,int>> R[21];for(int j=0;j<nr;j++){int c;ff>>c;for(int p=1;p<8;p++){int pp,x,t;ff>>pp>>x>>t;R[7*c+p-1].push_back({x,t});}}
 int req=0;for(int z=0;z<21;z++){set<pair<int,int>> S{{0,0}};for(auto[x,t]:R[z]){auto T=S;for(auto[y,u]:T)S.insert({x^y,t^u});}if(S.count({int(ten(z%7+1,3,5)),0}))req|=1<<z;}grreq[gid]=req;
 int nk;ff>>nk;for(int j=0;j<8*nk;j++)ff>>x;
 }
 for(auto v:shapes){int k=v[0];need[k]=grreq[v[1]]&~v[2];for(int i=0;i<21;i++)if(need[k]>>i&1)reqmask[i][k/64]|=1ull<<(k%64);if((need[k]&(3<<18))==(3<<18))bothreq[k/64]|=1ull<<(k%64);}

}
bool push(int id,int x){if(own[x]==id||!x)return 1;if(gr[id/7]>=bmax[id/7])return 0;auto&S=gs[id];for(int y:S)if(own[x^y]>=0)return 0;int k=S.size();for(int i=0;i<k;i++){int z=S[i]^x;own[z]=id;S.push_back(z);}gr[id/7]++;return 1;}
void pop(int id,int len){auto&S=gs[id];if(S.size()==len)return;assert(S.size()==2*len);for(int k=len;k<2*len;k++)own[S[k]]=-1;S.resize(len);gr[id/7]--;}
Mask minusM(Mask M,const Mask&F){for(int i=0;i<16;i++)M[i]&=~F[i];return M;}

Mask sevenQ(const BB&K,Mask M){
 // Called only at saturation dim ker(E|R)=2; the actual extra
 // line must be one of the three nonzero vectors of this kernel.
 int eb[12]={},pre[12]={};BB H;
 for(int i=0;i<n;i++)if(o[i]>=0)for(int c=0;c<2;c++){
  int x=ten(pn[o[i]][c],nu[i],4),r=vraw[i][c];
  while(x){int j=31-__builtin_clz(x);if(!eb[j]){eb[j]=x;pre[j]=r;break;}x^=eb[j];r^=pre[j];}
  if(!x)H.add(r);
 }
 assert(H.r==2);vector<int>h;for(U x:H.b)if(x)h.push_back(x);int D[3]={h[0],h[1],h[0]^h[1]};
 Mask ans{};for(int d:D){
  bool ok=true;for(int p=1;p<8;p++)if(!K.red(ten(p,d,2*n))){ok=false;break;}
  if(!ok)continue;
  // f1: d cannot identify nonzero elements of two distinct groups.
  for(int id=0;id<21&&ok;id++)for(int x:gs[id])if(x&&own[x^d]>=0&&own[x^d]!=id){ok=false;break;}
  if(!ok)continue;
  int a=d&127,b=d>>7;int J0=vals[a],J1=vals[b];Mask N=M;int count=0;
  // completed nonzero cuts annihilating both defect coefficients
  vector<pair<U,int>> cuts;
  for(int f=1;f<16;f++)if(!__builtin_parity(f&J0)&&!__builtin_parity(f&J1)){
    U V=0;bool complete=true;int wt=0;for(int i=0;i<7;i++)if(__builtin_parity(f&nu[i])){wt++;if(o[i]<0)complete=false;else V|=1ull<<o[i];}
    if(complete&&wt<=4){assert(wt>0);cuts.push_back({V,__builtin_parity(f&gm)});count++;}
  }
  for(int k=0;k<1024;k++)if(N[k/64]>>(k%64)&1){
    auto sh=shapes[k];assert(sh[4]==9);
    int s0=sh[2]&~(1<<17),p=s0?__builtin_ctz(s0)%7+1:4;
    bool pass=false;for(int e=0;e<=(p==4);e++){
      bool yes=true;for(auto [v,h]:cuts)if(!Scalar::passes(v,p,e,h)){yes=false;break;}if(yes){pass=true;break;}
    }
    if(!pass)N[k/64]&=~(1ull<<(k%64));
  }
  for(int i=0;i<16;i++)ans[i]|=N[i];
 }
 return ans;
}
bool dfs(int pos,Mask M){
 M=minusM(M,found);if(!nonempty(M))return true;
 if(limit<=0){for(int i=0;i<16;i++)found[i]|=M[i];cap++;return false;}limit--;visits++;
 if(pos==n){
  for(int c=0;c<3;c++)if(gr[c]!=bmax[c])return true;
  if(Rpr[pos].r!=jtarget+df||Epr[pos].r<jtarget-1)return true;
  leaves++;{static ofstream out("leaf-models.txt");out<<prof<<" "<<gm;for(int i=0;i<n;i++)out<<" "<<nu[i];for(int i=0;i<n;i++)out<<" "<<o[i];for(U x:M)out<<" "<<x;out<<"\n";}
  for(int i=0;i<16;i++)seen[i]|=M[i];
  return true;
 }
 int i=ord[pos];
 for(int v=0;v<42;v++){
  bool ok=true;for(int j=0;j<n;j++)if(o[j]>=0){for(int c=0;c<3;c++)if(dd[c].root(i)==dd[c].root(j)&&pn[v][c]!=pn[o[j]][c])ok=0;
   // For t>g the same group triple can occur; duplicate nu/orientation not ruled out here.
   if(nu[i]==nu[j]&&v==o[j])ok=0;}
  if(!ok)continue;o[i]=v;
  for(auto a: {array<int,2>{0,4},array<int,2>{1,5},array<int,2>{2,3},array<int,2>{3,6}})if(o[a[0]]>=0&&o[a[1]]>=0&&o[a[0]]>o[a[1]])ok=false;
  if(!ok){o[i]=-1;continue;}

  Mask N=M;for(auto a:sc)if(a.last==pos){int support=0;for(int j=0;j<n;j++)if(a.S>>j&1){assert(o[j]>=0);for(int c=0;c<3;c++)support|=1<<(7*c+pn[o[j]][c]-1);}
   auto it=actual.find(support);assert(it!=actual.end());N=AND(N,it->second[a.h]);}
  // All missing-slot groups needing a pure gamma value must
  // have a compatible representation using the same assigned orientations.
  int un=0,avail[21]={};for(int j=0;j<n;j++)if(o[j]<0)un|=1<<j;else for(int c=0;c<3;c++)avail[7*c+pn[o[j]][c]-1]|=1<<j;
  for(int z=0;z<21;z++)if(!gammaok[un|avail[z]])N=minusM(N,reqmask[z]);
  bool pair=0;for(int S:minrep)if(!(S&~(un|avail[18]))&&gammaok[(un|avail[19])&~S]){pair=1;break;}if(!pair)N=minusM(N,bothreq);
  N=minusM(N,found);if(!nonempty(N)){killS++;o[i]=-1;continue;}
  int ids[3],sz[3],ct=0;for(int c=0;c<3;c++){ids[c]=7*c+pn[v][c]-1;sz[c]=gs[ids[c]].size();if(!push(ids[c],vraw[i][c])){ok=0;killG++;break;}ct++;}
  if(ok){
   auto E=Epr[pos],R=Rpr[pos];E.add(ten(pn[v][0],nu[i],4));E.add(ten(pn[v][1],nu[i],4));R.add(vraw[i][0]);R.add(vraw[i][1]);
   if(R.r-E.r>df+1){ok=0;killE++;}
   else{
    auto P=Ppr[pos],K=Kpr[pos];for(int c=0;c<3;c++){U z=ten(pn[v][c],vraw[i][c],2*n);P.add(z);K.add(z);}K.add(ten(pn[v][1],vraw[i][0],2*n));
    if(P.r!=gr[0]+gr[1]+gr[2]||K.r!=P.r+pos+1){ok=0;killK++;}
    else if(df==1&&R.r-E.r==2&&!nonempty(N=sevenQ(K,N))){ok=false;killQ++;}
    else{Epr[pos+1]=E;Rpr[pos+1]=R;Ppr[pos+1]=P;Kpr[pos+1]=K;}
   }
  }
  if(ok)dfs(pos+1,N);
  for(int c=ct-1;c>=0;c--)pop(ids[c],sz[c]);
  o[i]=-1;if(!nonempty(minusM(M,found)))break;
 }
 return true;
}
void solveNew(DS D[3],int id,int g,Mask M,const C&C0,const C&C1,const C&C2,int j,int t,const int*b){
 dd=D;gm=g;prof=id;df=t-n;jtarget=j;for(int c=0;c<3;c++)bmax[c]=b[c];
 BB L;for(int x:C0.w)L.add(x);for(int x:C1.w)L.add(x<<n);for(int x:C2.w)L.add(x|(x<<n));assert(L.r==2*n-j-df);
 for(int i=0;i<n;i++){vraw[i][0]=L.red(1<<i);vraw[i][1]=L.red(1<<(i+n));vraw[i][2]=vraw[i][0]^vraw[i][1];}
 sc.clear();for(int f=1;f<16;f++){int S=0;for(int i=0;i<n;i++)if(__builtin_parity(f&nu[i]))S|=1<<i;if(__builtin_popcount((unsigned)S)<=4)sc.push_back({__builtin_parity(f&g),S,0});}
 int done=0;for(int j=0;j<n;j++){int best=-1,score=-1;for(int i=0;i<n;i++)if(!(done>>i&1)){int s=0;for(auto a:sc)if(a.S>>i&1){int v=__builtin_popcount((unsigned)(done&a.S));s+=20*(1+v*v);}for(int z=0;z<n;z++)if(done>>z&1)for(int c=0;c<3;c++)if(D[c].root(z)==D[c].root(i))s+=35;if(s>score){best=i;score=s;}}ord[j]=best;done|=1<<best;for(auto&a:sc)if(a.S>>best&1)a.last=j;}
 minrep.clear();for(int S=1;S<(1<<n);S++)if(vals[S]==g&&dco[S]==__builtin_popcount((unsigned)S))minrep.push_back(S);
 for(int S=0;S<(1<<n);S++){gammaok[S]=0;for(int T=S;T;T=(T-1)&S)if(vals[T]==g){gammaok[S]=1;break;}}
 fill(o,o+n,-1);fill(gr,gr+3,0);fill(own,own+65536,-1);for(auto&S:gs)S={0};Epr[0]=Rpr[0]=Ppr[0]=Kpr[0]=BB{};
 found={};seen={};limit=nodecap;steps++;dfs(0,M); // on cap, keep entire input mask, not just one subtree, for safe stopping
 if(limit<=0)found=M;else found=seen;
 // record the exact remainder by code, gamma, mask.
 if(nonempty(found)){terminal++;cout<<id<<" "<<g;for(int i=0;i<n;i++)cout<<" "<<nu[i];for(auto C:{&C0,&C1,&C2}){cout<<" "<<C->w.size();for(int x:C->w)cout<<" "<<x;}for(U x:found)cout<<" "<<x;cout<<" "<<(limit<=0)<<"\n";}
}
