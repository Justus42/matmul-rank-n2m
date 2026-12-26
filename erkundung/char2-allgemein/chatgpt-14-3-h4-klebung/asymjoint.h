using U=uint64_t;
struct AB{array<U,48>b{};int r=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;r++;return 1;}};
U tn(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
U dp(int p,int v){return tn(p,tn(p,v,5),15);}
struct AE{array<U,64>b{};array<int,64>q{};bool add(U x,int y){while(x){int j=63-__builtin_clzll(x);if(!b[j]){b[j]=x;q[j]=y;return 1;}x^=b[j];y^=q[j];}return !y;}};
struct AG{int id;array<int,6>nat;vector<array<int,4>>br;vector<array<int,8>>keys;vector<int>req;};
vector<AG> GG;vector<array<int,3>> slots;
int Pnt[42][3],ori[8],order[8],cc[8];DS*DD;const C*CC[3];
vector<vector<int>> cut;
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
bool ALeaf(){
 leafs++;
 AB E;int ss[21]={};
 for(int i=0;i<8;i++){int *p=Pnt[ori[i]];E.add(tn(p[0],nu[i],4));E.add(tn(p[1],nu[i],4));for(int c=0;c<3;c++)ss[7*c+p[c]-1]|=1<<i;}
 if(E.r!=12)return false;
 int extra=0;
 for(int c=0;c<3;c++)for(int p=0;p<7;p++)if(int S=ss[7*c+p]){
  extra+=__builtin_popcount((unsigned)S)-dco[S]-CC[c]->dim[S];if(extra>1)return 0;
  for(int e=0;e<3;e++)if(e!=c&&CC[e]->dim[S])return 0;
 }
 array<AB,21>B0;array<AB,3>C;
 for(int i=0;i<8;i++)for(int c=0;c<3;c++){int p=Pnt[ori[i]][c];B0[7*c+p-1].add(nu[i]);C[c].add(dp(p,nu[i]));}
 auto [s0,s1,eta]=slots[sk];int g[2]={s0,s1};
 auto Cr=C;for(int k=0;k<2;k++){int p=g[k]%7+1,c=g[k]/7;for(int j=0;j<4;j++)Cr[c].add(dp(p,1<<j));if(eta>>k&1)Cr[c].add(dp(p,16));}
 if(!image(GG[gj],Cr,gm))return false;
 relaxed++;
 for(int a=0;a<16;a++)for(int b=0;b<16;b++){
  int v[2]={a|((eta&1)?16:0),b|((eta&2)?16:0)};auto B=B0;auto C1=C;
  for(int k=0;k<2;k++){B[g[k]].add(v[k]);C1[g[k]/7].add(dp(g[k]%7+1,v[k]));}
  int r[3]={};for(int k=0;k<21;k++)r[k/7]+=B[k].r;
  if(r[0]>6||r[1]>7||r[2]>10||r[0]+r[1]+r[2]<22)continue;
  bool ok=true;for(int z:GG[gj].req)if(B[z].red(gm))ok=false;if(!ok)continue;
  if(image(GG[gj],C1,gm)){exact++;return true;}
 }
 return false;
}
struct Wits{array<int,8>p{};};
vector<Wits> wit;
bool wrec(int j,const vector<int>&req,const vector<int>&rep,int used,Wits W){
 if(j==(int)req.size()){wit.push_back(W);return 1;}bool r=false;
 for(int x:rep)if(!(x&used)){auto V=W;for(int i=0;i<8;i++)if(x>>i&1)V.p[i]=req[j];r|=wrec(j+1,req,rep,used|x,V);}return r;
}
bool dfsA(int pos,const vector<int>&wi){
 if(budget<=0)return false;budget--;visits++;
 if(pos==8)return ALeaf();
 int i=order[pos];
 for(int v=0;v<42;v++){
  bool ok=true;for(int j=0;j<8;j++)if(ori[j]>=0){for(int c=0;c<3;c++)if(DD[c].root(i)==DD[c].root(j)&&Pnt[v][c]!=Pnt[ori[j]][c])ok=false;if(nu[i]==nu[j]&&v==ori[j])ok=false;}
  if(!ok)continue;
  vector<int>w;for(int j:wi)if(!wit[j].p[i]||wit[j].p[i]==Pnt[v][2])w.push_back(j);if(w.empty())continue;
  ori[i]=v;
  for(auto &S:cut)if(find(S.begin(),S.end(),i)!=S.end()){vector<int>V;for(int z:S)if(ori[z]>=0)V.push_back(ori[z]);auto &T=table[S.size()][V.size()];auto it=T.find(keyset(V));if(it==T.end()||!(it->second>>(9*gj+sk)&1)){ok=false;break;}}
  if(ok&&dfsA(pos+1,w)){ori[i]=-1;return true;}ori[i]=-1;if(budget<=0)return false;
 }
 return false;
}
void Atest(DS D[3],const C*C0[3]){
 DD=D;for(int c=0;c<3;c++)CC[c]=C0[c];
 for(gm=1;gm<16;gm++){
  cut.clear();U mask=(1ull<<36)-1;
  for(int f=1;f<16;f++)if(__builtin_parity(f&gm)){
   vector<int>S;for(int i=0;i<8;i++)if(__builtin_parity(f&nu[i]))S.push_back(i);if(S.size()>4)continue;cut.push_back(S);
   int m=0,z=0;for(int i=0;i<(int)S.size();i++)for(int j=i+1;j<(int)S.size();j++,z++)for(int c=0;c<3;c++)if(D[c].root(S[i])==D[c].root(S[j]))m|=1<<(3*z+c);
   mask&=allow(S.size(),m);if(!mask)break;
  }
  if(!mask){precut++;continue;}
  vector<int>rep;for(int S=1;S<256;S++)if(vals[S]==gm&&dco[S]==__builtin_popcount((unsigned)S)){
   int C=S;for(int T:D[2].groups(8))if(T&S)C|=T;rep.push_back(C);}
  sort(rep.begin(),rep.end());rep.erase(unique(rep.begin(),rep.end()),rep.end());
  for(gj=0;gj<4;gj++)for(sk=0;sk<9;sk++)if(mask>>(9*gj+sk)&1){
   auto[s0,s1,w]=slots[sk];int exception=(w==3?s0:w==1?s1:s0);assert(w!=3||s0==s1);
   vector<int>req;for(int z:GG[gj].req)if(z!=exception){assert(z/7==2);req.push_back(z%7+1);}
   wit.clear();if(!wrec(0,req,rep,0,Wits{})){nowitness++;continue;}
   fill(ori,ori+8,-1);int done=0;
   for(int j=0;j<8;j++){int best=-1,score=-1;for(int i=0;i<8;i++)if(!(done>>i&1)){
    int s=0;for(auto &S:cut)if(find(S.begin(),S.end(),i)!=S.end()){int v=0;for(int z:S)v+=(done>>z&1);s+=20*(1+v*v);}
    for(auto &W:wit)if(W.p[i])s++;for(int z=0;z<8;z++)if(done>>z&1)for(int c=0;c<3;c++)if(D[c].root(z)==D[c].root(i))s+=35;
    if(s>score){best=i;score=s;}}
    order[j]=best;done|=1<<best;
   }
   vector<int>wi(wit.size());iota(wi.begin(),wi.end(),0);
   steps++;budget=5000;bool ok=dfsA(0,wi);int r=ok?2:budget<=0?1:0;hg[9*gj+sk][r]++;
   if(r){static ofstream out("asym-register.txt");out<<GG[gj].id<<" "<<sk<<" "<<gm<<" "<<r;for(int i=0;i<8;i++)out<<" "<<nu[i];for(int c=0;c<3;c++){out<<" "<<C0[c]->w.size();for(int x:C0[c]->w)out<<" "<<x;}out<<"\\n";}
  }
 }
}
