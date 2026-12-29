#include <bits/stdc++.h>
using namespace std;
using B=unsigned __int128;
struct Basis {
 B a[128]{};int rank=0;
 B rem(B x)const{for(int j=127;j>=0;j--)if(x>>j&1)x^=a[j];return x;}
 void add(B x){x=rem(x);if(x){int j=127;while(!(x>>j&1))j--;a[j]=x;rank++;}}
};
// higher pivot reduction must NOT xor 0 and stop; loop all pivots.
struct Ty{int p,q,v,s,v0,n;int g[3];B val[3],sy;};
int W,MS=0,missingrank=-1;int U[3][8];vector<Ty>T;int need[21];int targetcap;B targ;
long long nodes=0,feas=0;vector<int>witness;
int quo(int x){int o=x;for(int y=0;y<8;y++)if(W>>y&1)o=min(o,x^y);return o;}
int dim(int s){return __builtin_ctz(__builtin_popcount(s))-__builtin_ctz(__builtin_popcount(W));}
B ten(int n,int v,int b=3){B r=0;for(int j=0;j<3;j++)if(n>>j&1)r|=B(v)<<(b*j);return r;}
void init(){
 T.clear();targ=0;
 for(int p=1;p<8;p++)if(!(MS>>p&1))targ|=B(1)<<(63+p-1);
 for(int c=0;c<3;c++)for(int p=1;p<8;p++)need[7*c+p-1]=2*dim(U[c][p]);
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){int r=p^q,n=1;while(__builtin_parity(n&p)||__builtin_parity(n&q))n++;
  for(int v=0;v<8;v++)if(quo(v)==v && (U[1][q]>>v&1) && (U[2][r]>>v&1)){
   for(int s=0;s<1+int(!(MS>>p&1));s++){int v0=v^(s?quo(p):0);if(!(U[0][p]>>v0&1)||!(v||v0||s))continue;
    Ty t{p,q,v,s,v0,n,{p-1,7+q-1,14+r-1},{ten(n,v0),ten(n,v),ten(n,v)},
      (B(v0)<<(3*(p-1)))|(B(v)<<(21+3*(q-1)))|(B(v)<<(42+3*(r-1)))|(B(s)<<(63+p-1))};T.push_back(t);
   }
  }
 }
}
// K4 in the quotient by only the chosen local code subspaces. Repeated formal
// types repeat all row entries; a nonzero forbidden dependency lifts verbatim.
bool K4(const vector<int>&sel,int M=0){
 int m=sel.size();vector<B>K;
 for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(int bit=0;bit<3;bit++){
  B v=0;
  for(int i=0;i<m;i++){auto t=T[sel[i]];int P=c==0?t.p:c==1?t.q:t.p^t.q;int z=c==0?t.v0:t.v;if(P==p&&(z>>bit&1)){
    if(c!=1)v|=B(1)<<i;if(c!=0)v|=B(1)<<(m+i);
  }}if(v)K.push_back(v);
 }
 if(M)for(int c=0;c<3;c++)for(int p=1;p<8;p++){
   B v=0;for(int i=0;i<m;i++)if(M>>i&1){
     auto t=T[sel[i]];int P=c==0?t.p:c==1?t.q:t.p^t.q;
     if(P==p){if(c!=1)v|=B(1)<<i;if(c!=0)v|=B(1)<<(m+i);}
   } if(v)K.push_back(v);
 }
 // Raw nonlocal relations from the forms vanishing on all missing points.
 for(int f=1;f<8;f++){
   bool van=true;for(int p=1;p<8;p++)if((MS>>p&1)&&__builtin_parity(f&p))van=false;
   if(!van)continue;
   B v=0;for(int i=0;i<m;i++)if(T[sel[i]].s&&__builtin_parity(f&T[sel[i]].p))v|=B(1)<<i;
   if(v)K.push_back(v);
 }
 Basis b;
 for(auto v:K)for(int j=0;j<3;j++)b.add(v<<(2*m*j));
 for(int i=0;i<m;i++){auto t=T[sel[i]];B a=B(1)<<i,c=B(1)<<(m+i);
   B x=0,y=0,z=0;
   for(int j=0;j<3;j++){
    if(t.p>>j&1)x^=a<<(2*m*j);
    if(t.q>>j&1)y^=c<<(2*m*j);
    if((t.p^t.q)>>j&1)z^=(a^c)<<(2*m*j);
   }b.add(x);b.add(y);b.add(z);
 }
 int r=b.rank;
 for(int i=0;i<m;i++){auto t=T[sel[i]];B x=0;for(int j=0;j<3;j++)if(t.q>>j&1)x^=B(1)<<(i+2*m*j);b.add(x);}
 return b.rank-r==m;
}

int loss_limit=100000;
int actual_loss(const vector<int>&sel,int* shape=nullptr,int* proj=nullptr,int* cost=nullptr){
 int m=sel.size();vector<B>K;int D=0;
 for(int c=0;c<3;c++)for(int p=1;p<8;p++){
   Basis loc;
   for(int bit=0;bit<3;bit++){
    int v=0;for(int i=0;i<m;i++){auto&t=T[sel[i]];int z=c==0?t.v0:t.v;if(t.g[c]==7*c+p-1&&(z>>bit&1))v|=1<<i;}
    loc.add(v);
   }
   D+=loc.rank;
   for(int j=0;j<m;j++)if(loc.a[j]){B v=loc.a[j];K.push_back(c==0?v:c==1?v<<m:v|(v<<m));}
 }
 int r=__builtin_ctz(__builtin_popcount(W));Basis ms;
 for(int p=1;p<8;p++)if(MS>>p&1)ms.add(p);
 int e0=r-ms.rank;
 for(int f=1;f<8;f++){
   bool van=true;for(int p=1;p<8;p++)if((MS>>p&1)&&__builtin_parity(f&p))van=false;
   if(!van)continue;
   B v=0;for(int i=0;i<m;i++)if(T[sel[i]].s&&__builtin_parity(f&T[sel[i]].p))v|=B(1)<<i;
   K.push_back(v);
 }
 if(cost)*cost=D;
 int sum=0;
 for(int n=1;n<8;n++){
   B mask=0;int ct=0;for(int i=0;i<m;i++)if(T[sel[i]].n==n){mask|=(B(1)<<i)|(B(1)<<(m+i));ct++;}
   Basis b;for(auto v:K)b.add(v&mask);sum+=b.rank;if(shape)shape[n]=ct;if(proj)proj[n]=b.rank;
 }
 return 3*D+7*e0-sum;
}

vector<array<int,8>> DS;
int eqmode=0;
long long eqtries=0,eqpass=0;
void readsig(const string& fname){
 ifstream f(fname);string line;set<array<int,8>> all;
 while(getline(f,line))if(line.rfind("signature ",0)==0){
   stringstream ss(line);string z;int p,q,c1,c2;array<int,8> d{};
   ss>>z>>p>>q>>c1>>c2;for(int n=1;n<8;n++)ss>>d[n];if(accumulate(d.begin(),d.end(),0)!=5)continue;
   for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++)if(a!=b&&a!=c&&b!=c&&(a^b)!=c){
     array<int,8>x{};for(int n=1;n<8;n++){int g=(n&1?a:0)^(n&2?b:0)^(n&4?c:0);x[g]=d[n];}all.insert(x);
   }
 }
 DS={all.begin(),all.end()};
}
bool eqslot(const vector<int>&sel){
 if(!eqmode)return true;
 int cnt[8]{},rp[8]{},D;int loss=actual_loss(sel,cnt,rp,&D);
 if(loss!=5)return false; // only used after separate complete lower-bound test
 // Kappa=7, k=0, r=t=2, e=0, j in {8,9}, equality D_N=5.
 bool ok=false;
 for(int j:{8,9}){
  int extra=14-j-D;if(extra<0||extra>1)continue;
  int v=14-j,sp=26-j-7;
  function<void(int,int)> rec=[&](int n,int rem){
    if(n==8){
      if(rem)return;
      for(int P=extra?1:0;P<=(extra?7:0);P++){
       int din[8]{};bool good=true;
       for(int a=1;a<8;a++){
         din[a]=2*cnt[a]-rp[a]-(P&&!__builtin_parity(P&a));
         if(din[a]<0)good=false;
       }
       if(!good)continue;
       for(auto d:DS){
        int c[8]{},ss=0;
        for(int a=1;a<8;a++){
          bool eta=false;for(int x=1;x<8;x++)if((MS>>x&1)&&__builtin_parity(a&x))eta=true;
          c[a]=din[a]+v+eta-d[a];ss+=c[a];
        }
        if(ss!=4*sp)continue;
        eqtries++;bool yes=true;
        for(int p=1;p<8;p++){
         int h=0;for(int a=1;a<8;a++)if(__builtin_parity(a&p))h+=c[a];
         if(h%2||h/2-sp<int(MS>>p&1))yes=false;
        }
        if(yes){eqpass++;ok=true;return;}
       }
      }
      return;
    }
    for(int t=0;t<=rem;t++){cnt[n]+=t;rec(n+1,rem-t);cnt[n]-=t;if(ok)return;}
  };
  rec(1,7-sel.size());if(ok)return true;
 }
 return false;
}
bool usek4=true;
int totmax=-1;
long long mtries=0,mfit=0,mstrong=0;
bool kernelword(const vector<int>&sel){
 int m=sel.size();Basis local[3][8],whole[3];int cost=0;
 for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(int bit=0;bit<3;bit++){
   int v=0;for(int i=0;i<m;i++){auto t=T[sel[i]];int P=c==0?t.p:c==1?t.q:t.p^t.q;int z=c==0?t.v0:t.v;if(P==p&&(z>>bit&1))v|=1<<i;}
   local[c][p].add(v);whole[c].add(v);
 }
 for(int c=0;c<3;c++)for(int p=1;p<8;p++)cost+=local[c][p].rank;
 int slack=totmax-cost;if(slack<0)return false;
 // At most one extra local code dimension in the tested rank-one cases.
 // If slack>=3 the pruning requires a different enumeration.
 if(slack>=3)return true;
 vector<int> words;
 for(int c=0;c<3;c++){
  vector<int> w{0};for(int j=0;j<m;j++)if(whole[c].a[j]){
    int l=w.size();for(int i=0;i<l;i++)w.push_back(w[i]^int(whole[c].a[j]));
  }for(int v:w)if(v)words.push_back(v);
 }
 sort(words.begin(),words.end());words.erase(unique(words.begin(),words.end()),words.end());
 for(int M:words){
   if(__builtin_popcount((unsigned)M)+targetcap-m<9)continue;
   int lines=0;for(int i=0;i<m;i++)if(M>>i&1)lines|=1<<T[sel[i]].n;
   /* We deliberately need only the weight-nine input, not six distinct normals. */
   mtries++;int extra=0;
   for(int c=0;c<3;c++)for(int p=1;p<8;p++){
     int v=0;for(int i=0;i<m;i++)if(M>>i&1){auto&t=T[sel[i]];if(t.g[c]==7*c+p-1)v|=1<<i;}
     if(local[c][p].rem(v))extra++;
   }
   if(extra>slack)continue;mfit++;
   Basis b;for(int i=0;i<m;i++){auto&t=T[sel[i]];B sy=t.sy;if(M>>i&1)for(int c=0;c<3;c++)sy|=B(1)<<(70+t.g[c]);b.add(sy);}
   if(b.rem(targ))continue;
   if(usek4&&!K4(sel,M))continue;mstrong++;
   return true;
 }
 return false;
}
bool dfs(vector<int>&sel,vector<int> av){
 ++nodes;
 Basis bs[21],ss;
 for(int i:sel){auto&t=T[i];for(int c=0;c<3;c++)bs[t.g[c]].add(t.val[c]);ss.add(t.sy);}
 int left=targetcap-sel.size(),bound[3]={};vector<int> choice; bool chosen=false;
 auto consider=[&](vector<int>&v){if(!chosen||v.size()<choice.size()){choice=v;chosen=true;}};
 for(int g=0;g<21;g++){
  int n=need[g]-bs[g].rank;if(!n)continue;bound[g/7]+=n;
  if(bound[g/7]>left)return false;
  Basis all;vector<pair<int,B>> ar;
  for(int i:av){auto&t=T[i];int c=g/7;if(t.g[c]!=g)continue;B x=bs[g].rem(t.val[c]);if(x){ar.push_back({i,x});all.add(x);}}
  if(all.rank<n)return false;
  for(int bit=0;bit<9;bit++){
   vector<int> v;
   for(auto [i,x]:ar)if(x>>bit&1)v.push_back(i);
   if(!v.empty())consider(v);
  }
 }
 B st=ss.rem(targ);
 if(st){
  if(left==0)return false;Basis all;vector<pair<int,B>> ar;
  for(int i:av){B x=ss.rem(T[i].sy);if(x){ar.push_back({i,x});all.add(x);}}
  if(all.rem(st))return false;
  for(int b=0;b<70;b++)if(st>>b&1){
    vector<int>v;for(auto [i,x]:ar)if(x>>b&1)v.push_back(i);
    if(v.empty())return false;consider(v);
  }
 }
 if(!chosen){
   ++feas;
   if(actual_loss(sel)<=loss_limit&&(!usek4||K4(sel))&&(totmax<0||kernelword(sel))&&eqslot(sel)){witness=sel;return true;}
   // no monotonicity of K4 assumed; adding a genuine new type may change the code.
   if(left==0)return false;
   choice=av;
 }
 if(left<=0||choice.empty())return false;
 for(int i:choice){
  auto it=find(av.begin(),av.end(),i);if(it==av.end())continue;av.erase(it);
  sel.push_back(i);if(dfs(sel,av))return true;sel.pop_back();
 }
 return false;
}
int main(int argc,char**argv){
 W=atoi(argv[1]);targetcap=atoi(argv[2]);if(argc>=4)usek4=atoi(argv[3]);if(argc>=5)totmax=atoi(argv[4]);if(argc>=6)missingrank=atoi(argv[5]);if(argc>=7)loss_limit=atoi(argv[6]);if(argc>=8){eqmode=1;readsig(argv[7]);}
 string line;long long total[16]{},pass[16]{};
 while(getline(cin,line)){
   if(line.rfind("SCALAR S U0=",0)!=0)continue;
   for(char& c:line)if(c==','||c=='=')c=' ';
   stringstream ss(line);string z;ss>>z>>z;int cost=0,cap=0;
   for(int c=0;c<3;c++){ss>>z;int dd=0;for(int p=1;p<8;p++){ss>>U[c][p];dd+=dim(U[c][p]);}cost+=dd;cap=max(cap,2*dd);}
   if(cap>targetcap||(totmax>=0&&cost>totmax))continue;
   vector<int> msets;
   if(missingrank<0)msets.push_back(W^1);
   else for(int m=2;m<256;m+=2)if((m&W)==m){
     Basis b;for(int p=1;p<8;p++)if(m>>p&1)b.add(p);
     if(b.rank==missingrank)msets.push_back(m);
   }
   for(int ms:msets){MS=ms;init();vector<int>av(T.size()),sel;iota(av.begin(),av.end(),0);
   total[cost]++;
   if(dfs(sel,av)){
     if(!pass[cost]){
       cout<<"witness "<<cost<<" missing "<<MS<<" loss "<<actual_loss(witness)<<" size "<<witness.size()<<" ";
       for(int i:witness){auto t=T[i];cout<<"("<<t.p<<","<<t.q<<","<<t.v<<","<<t.s<<")";}
       cout<<"\n";
     }
     pass[cost]++;
   }}
 }
 cout<<"W "<<W<<" cap "<<targetcap<<" K4 "<<usek4<<" nodes "<<nodes<<" loss_limit "<<loss_limit<<" missingrank "<<missingrank<<" totalbudget "<<totmax<<" full "<<feas<<" mtries "<<mtries<<" mfit "<<mfit<<" mstrong "<<mstrong<<" eqsig "<<DS.size()<<" eqtries "<<eqtries<<" eqpass "<<eqpass<<"\n";
 for(int i=0;i<16;i++)if(total[i])cout<<"cost "<<i<<" total "<<total[i]<<" pass "<<pass[i]<<"\n";
}
