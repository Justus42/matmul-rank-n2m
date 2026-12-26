using U=uint64_t;
struct AB{array<U,48>b{};int r=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;r++;return 1;}};
U tn(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
U dp(int p,int v){return tn(p,tn(p,v,5),15);}
struct AE{array<U,64>b{};array<int,64>q{};bool add(U x,int y){while(x){int j=63-__builtin_clzll(x);if(!b[j]){b[j]=x;q[j]=y;return 1;}x^=b[j];y^=q[j];}return !y;}};
struct AG{int id;array<int,6>nat;vector<array<int,4>>br;vector<array<int,8>>keys;vector<int>req;};
vector<AG> GG;vector<array<int,3>> slots;
int Pnt[42][3],ori[8],order[8],cc[8];DS*DD;const C*CC[3];
vector<vector<int>> cut;
vector<int> cutH;
vector<array<int,8>> aut;
int currow;
long long symkill=0,scalkill=0;
#include "scalar.h"
void scalarinit();
int sk,gj,gm;long long budget;
long long visits=0,steps=0,dead=0,cap=0,found=0,leafs=0,relaxed=0,exact=0,precut=0,nowitness=0;
long long hg[36][4]={};
using Key=uint32_t;
unordered_map<Key,U> table[5][5];
vector<pair<int,U>> forced[5];map<int,U>fcache[5];
Key keyset(vector<int>v){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());Key k=0;for(int a:v)k=(k<<6)|(a+1);return k;}
void initA(){
 int i=0;for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){Pnt[i][0]=p;Pnt[i][1]=q;Pnt[i++][2]=p^q;}
 ifstream in("smallkeys.txt");int n;
 while(in>>n){assert(n==1);AG g;in>>g.id;for(int&x:g.nat)in>>x;in>>n;for(int t=0;t<n;t++){int c;in>>c;for(int p=1;p<8;p++){int pp,x,v;in>>pp>>x>>v;assert(pp==p);if(x||v)g.br.push_back({c,p,x,v});}}
  in>>n;g.keys.resize(n);for(auto&v:g.keys)for(int &x:v)in>>x;assert(n==9);
  for(int c=0;c<3;c++)for(int p=1;p<8;p++){set<pair<int,int>>S{{0,0}};for(auto a:g.br)if(a[0]==c&&a[1]==p){auto Q=S;for(auto[x,t]:Q)S.insert({x^a[2],t^a[3]});}if(S.count({int(tn(p,3,5)),0}))g.req.push_back(7*c+p-1);}
  GG.push_back(g);
 }
 assert(GG.size()==4);ifstream fs("asym-slots.txt");array<int,3>a;while(fs>>a[0]>>a[1]>>a[2])slots.push_back(a);assert(slots.size()==9);
 ifstream ff("smallplus.out");string line;
 while(getline(ff,line)){istringstream ss(line);int j,k,z;ss>>j>>k;vector<int>V;while(ss>>z)V.push_back(z);U mask=1ull<<(9*j+k);
  for(int s=V.size();s<=4;s++)for(int sub=0;sub<(1<<(int)V.size());sub++){
   vector<int>v;for(int l=0;l<(int)V.size();l++)if(sub>>l&1)v.push_back(V[l]);int l=v.size();
   for(int a=l;a<=s-(int)V.size()+l;a++)if(a==0||l)table[s][a][keyset(v)]|=mask;
  }
 }
 ifstream f("asymforced.txt");int s,m;U v;while(f>>s>>m>>v)forced[s].push_back({m,v});
}
void scalarinit(){
 for(int i=0;i<42;i++)for(int c=0;c<3;c++)Scalar::Pnt[i][c]=Pnt[i][c];
 for(int j=0;j<4;j++){auto &a=GG[j];auto &b=Scalar::g[j];b.id=a.id;b.e=0;
 for(int i=0;i<6;i++){int x=Scalar::proj(a.nat[i]);b.nat[i]=x&7;b.e|=(x>>3)<<i;}
 for(int i=0;i<9;i++){auto k=a.keys[i];int alpha=-1;for(int e=0;e<2;e++){bool ok=1;for(int c=0;c<3;c++){int p=c==0?k[1]:c==1?k[2]:k[1]^k[2];int y=k[5+c]^tn(p,e,5);int ep=0;for(int l=0;l<3;l++)if(__builtin_parity(y>>(5*l)&3))ep|=1<<l;if(ep&&ep!=4)ok=0;}if(ok){assert(alpha<0);alpha=e;}}assert(alpha>=0);
 int x=Scalar::proj(k[5]^tn(k[1],alpha,5)),y=Scalar::proj(k[6]^tn(k[2],alpha,5));
 b.keys.push_back({k[1],k[2],k[3],k[4],x&7,y&7});b.e|=(x>>3)<<(6+2*i);b.e|=(y>>3)<<(7+2*i);
 }
 for(auto v:a.br){int x=Scalar::proj(v[2]);b.rows.push_back({v[0],v[1],x&7,(x>>3)?4:0,v[3]});}
 }
}
U allow(int s,int m){auto&t=fcache[s];auto it=t.find(m);if(it!=t.end())return it->second;U h=0;for(auto [x,v]:forced[s])if((x&m)==m)h|=v;return t[m]=h;}
U tr(int x,int gam){U y=0;for(int j=0;j<3;j++){int a=(x>>(5*j))&31;assert(a<4);int v=(__builtin_parity(a)?16:0)^((a&2)?gam:0);y^=tn(1<<j,v,5);}return y;}
bool image(const AG&g,const array<AB,3>&C,int gam){
 AE eq;U nat[6];for(int c=0;c<6;c++)nat[c]=tr(g.nat[c],gam);
 auto add=[&](int c,int p,int t,U z,int key){
  if(t&1)z^=tn(1,nat[c],15);if(t&2)z^=tn(2,nat[3+c],15);
  z=C[c].red(z);array<U,60> v{};
  for(int j=0;j<4;j++){
   if(t&1)v[4*c+j]=C[c].red(dp(1,1<<j));
   if(t&2)v[4*(3+c)+j]=C[c].red(dp(2,1<<j));
   if(key>=0)v[24+4*key+j]=C[c].red(dp(p,1<<j));
  }
  U b=z;for(U w:v)b|=w;while(b){int l=__builtin_ctzll(b);b&=b-1;U a=0;for(int j=0;j<60;j++)if(v[j]>>l&1)a|=1ull<<j;if(!eq.add(a,(z>>l)&1))return false;}return true;
 };
 for(auto v:g.br)if(!add(v[0],v[1],v[3],tn(v[1],tr(v[2],gam),15),-1))return false;
 for(int k=0;k<9;k++){auto v=g.keys[k];int p[3]={v[1],v[2],v[1]^v[2]},t[3]={v[3],v[4],v[3]^v[4]};U y[3]={tr(v[5],gam),tr(v[6],gam),tr(v[7],gam)};
  int alpha=-1;for(int e=0;e<2;e++){bool ok=1;for(int c=0;c<3;c++){U z=y[c]^tn(p[c],16*e,5);if((z&(16|(16<<5)|(16<<10)))&&((z&(16|(16<<5)|(16<<10)))!=tn(4,16,5)))ok=0;}if(ok){assert(alpha<0);alpha=e;}}
  assert(alpha>=0);
  for(int c=0;c<3;c++)if(!add(c,p[c],t[c],tn(p[c],y[c]^tn(p[c],16*alpha,5),15),k))return false;
 }
 return true;
}
#include "rawlift.h"
#include "rawnew.h"
long long slotempty=0,slotcand=0,erfail=0,exfail=0,mrfail=0,k4fail=0;
bool ALeaf(){
 leafs++;
 AB E;int ss[21]={};
 for(int i=0;i<8;i++){int *p=Pnt[ori[i]];E.add(tn(p[0],nu[i],4));E.add(tn(p[1],nu[i],4));for(int c=0;c<3;c++)ss[7*c+p[c]-1]|=1<<i;}
 if(E.r!=12){erfail++;return false;}
 int extra=0;
 for(int c=0;c<3;c++)for(int p=0;p<7;p++)if(int S=ss[7*c+p]){
  extra+=__builtin_popcount((unsigned)S)-dco[S]-CC[c]->dim[S];if(extra>1){exfail++;return 0;}
  for(int e=0;e<3;e++)if(e!=c&&CC[e]->dim[S])return 0;
 }
 RawData R;if(!makeRaw(R)){mrfail++;return false;}

 // A colour-2 right span of dimension 9 is generated by its 8
 // inactives and a single eta-bearing slot. The other slot (or
 // its difference with the first) must be in the old colour span.
 auto [s0,s1,eta]=slots[sk];int g[2]={s0,s1};assert(g[0]/7==2&&g[1]/7==2);
 int first=__builtin_ctz(eta),other=1-first,p=g[other]%7+1;
 Lift::B C2;for(int i=14;i<21;i++)for(U x:R.G[i].rows())C2.add(x);
 assert(C2.r==8);
 Lift::B PT;for(int i=0;i<21;i++)for(U x:R.G[i].rows())PT.add(Lift::tn(i%7+1,x,14));
 assert(PT.r==21);
 for(int i=0;i<8;i++)if(!PT.add(Lift::tn(Pnt[ori[i]][1],R.x[i],14))){k4fail++;return false;}
 vector<int> cand;
 for(int k=0;k<32;k++){
  int x=Lift::tn(p,k&15,4)|((k>>4)<<12);if(!x||C2.red(x))continue;
  // Must add a genuine right direction in the second slot group.
  if(!R.G[g[other]].red(x))continue;
  // The new eta-free vector belongs to the second slot group also if both eta bits are 1.
  bool ok=true;for(int i=0;i<21;i++)if(i!=g[other]){
   auto T=R.G[g[other]];for(U y:R.G[i].rows())T.add(y);
   if(!T.red(x))ok=false;
  }
  if(!ok||!PT.red(Lift::tn(p,x,14)))continue;
  cand.push_back(k);
 }
 if(cand.empty()){slotempty++;return false;}slotcand+=cand.size();
 // Enumerate first coefficient and the actual second slot.
 for(int k:cand)for(int a=0;a<16;a++){
  int v[2];v[first]=a;v[other]=(k&15)^((eta>>other&1)?a:0);
  // rawtest enumerates both possible kernel bits; extra one safe.
  if(rawtest(R,v[0],v[1]))return true;
 }

 return false;
}
struct Wits{array<int,8>p{};};
vector<Wits> wit;
bool wrec(int j,const vector<int>&req,const vector<int>&rep,int used,Wits W){
 if(j==(int)req.size()){wit.push_back(W);return 1;}bool r=false;
 for(int x:rep)if(!(x&used)){auto V=W;for(int i=0;i<8;i++)if(x>>i&1)V.p[i]=req[j];r|=wrec(j+1,req,rep,used|x,V);}return r;
}

array<vector<int>,21> spans;
array<int,65536> owner;
int RV[8][3], gr[3], bb[3]={6,7,8};
long long prefixbad=0,prefixE=0,prefixK=0;
AB Eranks[9],Rranks[9],Pranks[9],Kranks[9];
void prepRawPrefix(){
 Lift::B L;for(int a:CC[0]->w)L.add(a);for(int a:CC[1]->w)L.add(a<<8);for(int a:CC[2]->w)L.add(a|(a<<8));assert(L.r==3);
 for(int i=0;i<8;i++){RV[i][0]=L.red(1<<i);RV[i][1]=L.red(1<<(i+8));RV[i][2]=RV[i][0]^RV[i][1];}
 for(auto&S:spans)S={0};owner.fill(-1);fill(gr,gr+3,0);Eranks[0]=AB{};Rranks[0]=AB{};Pranks[0]=AB{};Kranks[0]=AB{};
}
bool pushGroup(int id,int x){
 if(owner[x]==id||!x)return true;
 int c=id/7;if(gr[c]>=bb[c])return false;
 auto&S=spans[id];for(int y:S)if(owner[x^y]>=0)return false;
 int k=S.size();for(int j=0;j<k;j++){int z=S[j]^x;owner[z]=id;S.push_back(z);}gr[c]++;return true;
}
void undoGroup(int id,int len){
 auto&S=spans[id];if((int)S.size()==len)return;assert((int)S.size()==2*len);
 for(int j=len;j<2*len;j++)owner[S[j]]=-1;S.resize(len);gr[id/7]--;
}
bool dfsA(int pos,const vector<int>&wi){
 if(budget<=0)return false;budget--;visits++;
 if(pos==8){for(int c=0;c<3;c++)if(gr[c]!=bb[c])return false;return ALeaf();}
 int i=order[pos];
 for(int v=0;v<42;v++){
  bool ok=true;for(int j=0;j<8;j++)if(ori[j]>=0){for(int c=0;c<3;c++)if(DD[c].root(i)==DD[c].root(j)&&Pnt[v][c]!=Pnt[ori[j]][c])ok=false;if(nu[i]==nu[j]&&v==ori[j])ok=false;}
  if(!ok)continue;
  vector<int>w;for(int j:wi)if(!wit[j].p[i]||wit[j].p[i]==Pnt[v][2])w.push_back(j);if(w.empty())continue;
  ori[i]=v;
  for(auto &pi:aut){for(int k=0;k<8;k++){int j=order[k],l=pi[j];if(ori[j]<0||ori[l]<0)break;if(ori[j]<ori[l])break;if(ori[j]>ori[l]){ok=false;symkill++;break;}}if(!ok)break;}
  if(!ok){ori[i]=-1;continue;}
  for(size_t ci=0;ci<cut.size();ci++){auto &S=cut[ci];if(find(S.begin(),S.end(),i)==S.end())continue;vector<int>V;U mask=0;for(int z:S)if(ori[z]>=0){V.push_back(ori[z]);mask|=1ull<<ori[z];}
  if(cutH[ci]&&V.size()<S.size()){auto &T=table[S.size()][V.size()];auto it=T.find(keyset(V));if(it==T.end()||!(it->second>>(9*gj+sk)&1)){ok=false;break;}}
  if(V.size()==S.size()){auto [s0,s1,eta]=slots[sk];int other=1-__builtin_ctz(eta),p=(other?s1:s0)%7+1; if(!Scalar::passes(mask,gj,p,(eta>>other)&1,cutH[ci])){scalkill++;ok=false;break;}}
  }
  /* for(auto &S:cut)if(find(S.begin(),S.end(),i)!=S.end()){vector<int>V;for(int z:S)if(ori[z]>=0)V.push_back(ori[z]);auto &T=table[S.size()][V.size()];auto it=T.find(keyset(V));if(it==T.end()||!(it->second>>(9*gj+sk)&1)){ok=false;break;}}
  */
  if(ok){
   int ids[3],sz[3],ct=0;for(int c=0;c<3;c++){ids[c]=7*c+Pnt[v][c]-1;sz[c]=spans[ids[c]].size();if(!pushGroup(ids[c],RV[i][c])){ok=0;prefixbad++;break;}ct++;}
   if(ok){
   auto E=Eranks[pos],R=Rranks[pos];E.add(tn(Pnt[v][0],nu[i],4));E.add(tn(Pnt[v][1],nu[i],4));R.add(RV[i][0]);R.add(RV[i][1]);
   if(R.r-E.r>1){prefixE++;ok=false;}
   else{
    Eranks[pos+1]=E;Rranks[pos+1]=R;
    auto P=Pranks[pos],K=Kranks[pos];
    for(int c=0;c<3;c++){U z=tn(Pnt[v][c],RV[i][c],16);P.add(z);K.add(z);}
    K.add(tn(Pnt[v][1],RV[i][0],16));
    if(P.r!=gr[0]+gr[1]+gr[2]||K.r!=P.r+pos+1){prefixK++;ok=false;}
    else{Pranks[pos+1]=P;Kranks[pos+1]=K;}
   }
  }
  bool pass=ok&&dfsA(pos+1,w);
   for(int c=ct-1;c>=0;c--)undoGroup(ids[c],sz[c]);
   if(pass){ori[i]=-1;return true;}
  }ori[i]=-1;if(budget<=0)return false;
 }
 return false;
}
