struct BB{array<U,48>b{};int r=0;U piv=0;U red(U x)const{U y=x&piv;while(y){x^=b[63-__builtin_clzll(y)];y=x&piv;}return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;piv|=1ull<<(63-__builtin_clzll(x));r++;return 1;}};
U ten(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
int pn[42][3],vraw[8][3],o[8],ord[8],gr[3],bmax[3],df,jtarget,prof,gm;
DS*dd;
BB Epr[9],Rpr[9],Ppr[9],Kpr[9];
vector<int>gs[21];int own[65536];
struct Cut{int h,S,last,f;};vector<Cut> sc;
unordered_map<int,array<Mask,2>> actual;
long long visits=0,killQ=0,killE=0,killK=0,killG=0,killS=0,leaves=0,cap=0,steps=0,terminal=0;
long long limit; long long nodecap=10000;
map<int,int> grreq;int need[1024];Mask reqmask[21];bool gammaok[256]; vector<int> minrep; Mask bothreq;
Mask found;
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


#include "model.h"
#include "raw.h"
using DBits=array<U,4>;
array<DBits,1024> DB[9];
DBits allowedDef[16][4];
BB formalL;vector<vector<int>> autos;long long symkill=0,scalarKill=0;
bool symok(){for(auto&pi:autos)for(int i=0;i<n;i++){int j=ord[i],a=o[j],b=o[pi[j]];if(a<0||b<0)break;if(a>b)return false;if(a<b)break;}return true;}
template<class F> void each(Mask M,F f){for(int w=0;w<16;w++){U x=M[w];while(x){int b=__builtin_ctzll(x);x&=x-1;f(64*w+b);}}}
void clear(Mask&M,int s){M[s/64]&=~(1ull<<(s%64));}
bool alive(const DBits&D){return D[0]||D[1]||D[2]||D[3];}
bool dfs2(int pos,Mask M){
 M=minusM(M,found);if(!nonempty(M))return true;
 if(limit<=0){cap++;return false;}limit--;visits++;
 if(pos==n){
  for(int c=0;c<3;c++)if(gr[c]!=bmax[c])return true;
  if(Rpr[pos].r!=jtarget+df||Epr[pos].r<jtarget-1)return true;
  vector<int>D;if(jtarget==13)D=rawD(Kpr[pos]);else D={0};
  if(D.empty())return true;
  leaves++;
  each(M,[&](int s){vector<int>d;for(int x:D){int v=coeff(x);if(!df||(DB[pos][s][v/64]>>(v%64)&1))d.push_back(x);}if(!d.empty()&&rawShape(s,formalL,d))found[s/64]|=1ull<<(s%64);});
  return true;
 }
 int i=ord[pos];
 for(int v=0;v<42;v++){
  bool ok=true;for(int j=0;j<n;j++)if(o[j]>=0){for(int c=0;c<3;c++)if(dd[c].root(i)==dd[c].root(j)&&pn[v][c]!=pn[o[j]][c])ok=0;if(nu[i]==nu[j]&&v==o[j])ok=0;}
  if(!ok)continue;o[i]=v;if(!symok()){o[i]=-1;symkill++;continue;}
  Mask N=M;
  for(auto a:sc)if(a.last==pos){int support=0;for(int j=0;j<n;j++)if(a.S>>j&1)for(int c=0;c<3;c++)support|=1<<(7*c+pn[o[j]][c]-1);auto it=actual.find(support);assert(it!=actual.end());N=AND(N,it->second[a.h]);}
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
    else{Epr[pos+1]=E;Rpr[pos+1]=R;Ppr[pos+1]=P;Kpr[pos+1]=K;}
   }
  }
  if(ok) {
   // Carry the allowed common defect images across every cut.
   if(df)each(N,[&](int s){DB[pos+1][s]=DB[pos][s];});
   for(auto a:sc)if(a.last==pos&&nonempty(N)){
    U ori=0;for(int j=0;j<n;j++)if(a.S>>j&1)ori|=1ull<<o[j];
    each(N,[&](int s){
      if(!df){if(!scalarShape(ori,s,a.h,0)){clear(N,s);scalarKill++;}return;}
      auto& DD=DB[pos+1][s];DBits M0{};
      for(int d=0;d<4;d++){DBits X{};for(int w=0;w<4;w++)X[w]=DD[w]&allowedDef[a.f][d][w];if(alive(X)&&scalarShape(ori,s,a.h,d))for(int w=0;w<4;w++)M0[w]|=X[w];}
      DD=M0;if(!alive(DD)){clear(N,s);scalarKill++;}
    });
   }
   if(nonempty(N))dfs2(pos+1,N);
  }
  for(int c=ct-1;c>=0;c--)pop(ids[c],sz[c]);
  o[i]=-1;if(limit<=0||!nonempty(minusM(M,found)))break;
 }
 return true;
}
void solve2(DS D[3],int id,int g,Mask M,const C&C0,const C&C1,const C&C2,int j,int t,const int*b,bool old){
 dd=D;gm=g;prof=id;df=t-n;jtarget=j;for(int c=0;c<3;c++)bmax[c]=b[c];
 BB L;for(int x:C0.w)L.add(x);for(int x:C1.w)L.add(x<<n);for(int x:C2.w)L.add(x|(x<<n));assert(L.r==2*n-j-df);formalL=L;
 for(int i=0;i<n;i++){vraw[i][0]=L.red(1<<i);vraw[i][1]=L.red(1<<(i+n));vraw[i][2]=vraw[i][0]^vraw[i][1];}
 sc.clear();for(int f=1;f<16;f++){int S=0;for(int i=0;i<n;i++)if(__builtin_parity(f&nu[i]))S|=1<<i;if(__builtin_popcount((unsigned)S)<=4)sc.push_back({__builtin_parity(f&g),S,0,f});}
 minrep.clear();for(int S=1;S<(1<<n);S++)if(vals[S]==g&&dco[S]==__builtin_popcount((unsigned)S)){int T=S;for(int i=0;i<n;i++)if(S>>i&1)for(int j=0;j<n;j++)if(D[2].root(i)==D[2].root(j))T|=1<<j;minrep.push_back(T);}
 for(int S=0;S<(1<<n);S++){gammaok[S]=0;for(int T=S;T;T=(T-1)&S)if(vals[T]==g){gammaok[S]=1;break;}}
 int done=0;for(int j=0;j<n;j++){int best=-1,score=-1,small=9;for(auto a:sc){int z=__builtin_popcount((unsigned)(a.S&~done));if(z)small=min(small,z);}
  for(int i=0;i<n;i++)if(!(done>>i&1)){int s=0;for(auto a:sc)if(a.S>>i&1){int v=__builtin_popcount((unsigned)(done&a.S));s+=20*(1+v*v)+(!old&&__builtin_popcount((unsigned)(a.S&~done))==small?1000:0);}for(int z=0;z<n;z++)if(done>>z&1)for(int c=0;c<3;c++)if(D[c].root(z)==D[c].root(i))s+=35;if(s>score){best=i;score=s;}}
  ord[j]=best;done|=1<<best;for(auto&a:sc)if(a.S>>best&1)a.last=j;
 }
 // Only shapes actually present in the final incoming register.
 each(M,[&](int s){if(modlist[s].empty())clear(M,s);else if(df)DB[0][s].fill(~0ull);});
 fill(o,o+n,-1);fill(gr,gr+3,0);fill(own,own+65536,-1);for(auto&S:gs)S={0};Epr[0]=Rpr[0]=Ppr[0]=Kpr[0]=BB{};
 found={};limit=nodecap;steps++;dfs2(0,M);if(limit<=0)found=M;
 if(nonempty(found))terminal++;
}
