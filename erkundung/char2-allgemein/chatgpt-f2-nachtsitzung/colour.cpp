#include <bits/stdc++.h>
using namespace std;
using u32=uint32_t;using u64=uint64_t;
struct Gauss {u64 b[45]{};int n=0;void add(u64 x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;++n;return;}}}};
u64 ten(int p,u64 v,int d){u64 z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=v<<(a*d);return z;}
vector<int> elems(u32 m){vector<int>v;while(m){int x=__builtin_ctz(m);m&=m-1;v.push_back(x);}return v;}
u32 addv(u32 m,int v){if(m>>v&1)return m;u32 r=m;while(m){int x=__builtin_ctz(m);m&=m-1;r|=u32(1)<<(x^v);}return r;}
int dim(u32 m){return __builtin_ctz(__builtin_popcount(m));}
struct Tabs{vector<u32>S;map<u32,int>ind;vector<array<unsigned char,32>> add;vector<vector<unsigned char>>join;vector<unsigned char>dims;
Tabs(){} Tabs(u32 M){S={1};ind[1]=0;for(size_t i=0;i<S.size();i++)for(int x:elems(M)){auto r=addv(S[i],x);if(!ind.count(r)){ind[r]=S.size();S.push_back(r);}}assert(S.size()<=256);dims.resize(S.size());add.resize(S.size());join.assign(S.size(),vector<unsigned char>(S.size()));for(size_t i=0;i<S.size();i++){dims[i]=dim(S[i]);for(int x:elems(M))add[i][x]=ind.at(addv(S[i],x));for(size_t j=0;j<S.size();j++){u32 r=S[i];for(int x:elems(S[j]))r=addv(r,x);join[i][j]=ind.at(r);}}}};
struct Key {int id,p,q,l;u64 e;array<array<int,7>,3>de;vector<int>opts;};
struct Fib{int a,rho,j,BI,cap;array<u32,7>F;};
struct O{array<unsigned char,21>v;u64 e;unsigned kmask=0;int id=-1;};
using State=array<unsigned char,21>;
int k,nu,ng,jdim,nb,JA,JB; vector<int>J;array<u32,7>M;array<Tabs,7>T;vector<Key>K;vector<Fib>FS;
int yp[2],yq[2],yc[2],yP[2]; 
vector<array<int,3>> yr[2]; array<u64,2> Yx,Yy; array<int,3> nt; array<int,3> curA,curB; int currho; // c0/c1/c2 shifts
struct Tot {u64 yp=0,cap=0,nodes=0,complete=0,irank=0,pass=0,limit=0;}tot;
u64 limit_nodes=0; u64 split_nodes=0,split_calls=0,split_dead=0;
int rankpts(unsigned m){int B[3]={};int r=0;for(int p=1;p<8;p++)if(m>>(p-1)&1){int x=p;while(x){int t=31-__builtin_clz(x);if(B[t])x^=B[t];else{B[t]=x;r++;break;}}}return r;}
int overlap(const State&s,int tmax){int z=0;unsigned points=0;for(int p=0;p<7;p++){auto &a=T[p];int i=s[3*p],j=s[3*p+1],k2=s[3*p+2];int o=a.dims[i]+a.dims[j]+a.dims[k2]-a.dims[a.join[a.join[i][j]][k2]];if(o>k)return -1;z+=o;if(z>tmax)return -1;if(o)points|=1u<<p;}if(k==1&&rankpts(points)!=(int)__builtin_popcount(points))return -1;return z;}
State append(State s,const O&o){for(int p=0;p<7;p++)for(int c=0;c<3;c++)s[p*3+c]=T[p].add[s[p*3+c]][o.v[p*3+c]];return s;}
struct IOpt{O o;};

vector<O>inact;
int target,tmax; State fullstate;unsigned mustK=0, activeMask=0; array<int,3> chosenGap{},chosenNt{};
using Mask=array<u64,4>;
Mask both(Mask a,const Mask&b){for(int i=0;i<4;i++)a[i]&=b[i];return a;}
Mask either(Mask a,const Mask&b){for(int i=0;i<4;i++)a[i]|=b[i];return a;}
struct Triple {array<unsigned char,3>b;int o;Mask mask;};
array<vector<Triple>,7> TD;
array<map<int,vector<int>>,7> cache;
struct Domain {int p;vector<int> ix;Mask all;};
bool checkrank(Mask x,const Gauss&base){
  Gauss g=base;
  for(int j=0;j<4;j++)while(x[j]){int i=__builtin_ctzll(x[j]);x[j]&=x[j]-1;g.add(inact[64*j+i].e);if(g.n==nu)return true;}
  return g.n==nu;
}
void maskbudgets(){
 chosenGap={0,0,0};chosenNt={1,1,1};
 for(int c=1;c<=2;c++){
    int mm[4]={};for(int j=0;j<2;j++)mm[1<<j]|=1<<yP[j];
    for(int i=0;i<ng;i++)if(activeMask>>i&1){auto&key=K[i];int P=c==1?key.q:key.p^key.q;mm[key.l]|=1<<P;}
    for(int l=1;l<4;l++){int ct=__builtin_popcount((unsigned)mm[l]);if(ct>=2)chosenNt[c]=addv(chosenNt[c],l);chosenGap[c]=max(chosenGap[c],ct>=4?2:ct>=3?1:0);}
 }
}
int gf2rank15(vector<u64> v){Gauss g;for(auto x:v)g.add(x);return g.n;}
u64 yright(int j,int c,const array<int,3>&y){
   u64 x=c==0?Yx[j]:c==1?Yy[j]:Yx[j]^Yy[j]; return x^ten(yP[j],y[c],5);
}
Gauss Bbase;
bool colorOK(const State&s){
    int bb[3]={};int w[3]={};int gap[3]={};int tr[3]={};
    array<Gauss,3> W;
    for(int p=0;p<7;p++)for(int c=0;c<3;c++){
       auto&TT=T[p];int t=s[3*p+c];bb[c]+=TT.dims[t];
       for(int v:elems(TT.S[t]))W[c].add(ten(p+1,v,5));
    }
    for(int c=0;c<3;c++){
       w[c]=W[c].n;
       Gauss wc=W[c];u64 v[2]={yright(0,c,curA),yright(1,c,curB)};
       for(int t=1;t<4;t++)if(chosenNt[c]>>t&1){
           // nontransverse label combinations lie among the pure rights.
           Gauss g=wc;g.add((t&1?v[0]:0)^(t&2?v[1]:0));if(g.n!=wc.n)return false;
       }
       if(c) {wc.add(v[0]);wc.add(v[1]);} // both references visible for new family
       tr[c]=wc.n-w[c]; // projected transversality
       Gauss g=Bbase;for(int j=0;j<15;j++)if(wc.b[j])for(int a:{1,2,4})g.add(ten(a,wc.b[j],15));
       if(c==0){g.add(ten(yq[0],Yx[0]^ten(yP[0],curA[1]^curA[2],5),15));g.add(ten(yq[1],Yx[1]^ten(yP[1],curB[1]^curB[2],5),15));}
       if(g.n!=nu)return false;
    }
    // Exact possible total colour dimensions, with relaxed physical kernel choices.
    int d=25+currho-bb[0]-bb[1]-bb[2];if(d<0||d>1)return false;
    for(int a=0;a<=d;a++)for(int b=0;b<=d-a;b++)for(int rc=0;rc<3;rc++){
      if(!currho&&rc)continue;int caps[3]={a,b,d-a-b};bool ok=true;
      for(int c=0;c<3;c++){
         int beta=bb[c]+caps[c]-(currho&&rc==c?1:0);
         int tmax2=(c==0?0:2-__builtin_ctz(__builtin_popcount(chosenNt[c])));
         int wcmax=min(w[c]+k,beta-max(chosenGap[c],2*(currho&&rc==c)));
         if(mustK && ((mustK>>(0)) !=0)){int kc=__builtin_ctz(mustK)%3;if(d!=1||caps[kc]!=1){ok=false;break;}}
         if(wcmax<w[c] || 3*(wcmax+tmax2)-beta<17-(c==0?2:0)){ok=false;break;}
      }
      if(ok)return true;
    }
    return false;
}
bool completeSplit(const vector<Domain>&D,int i,Mask x,int used,unsigned ps,const Gauss&base){
  ++split_nodes;
  if(limit_nodes&&tot.nodes+split_nodes>=limit_nodes){++tot.limit;return true;}
  if(i==(int)D.size()){
      int diff=tmax-used;if(diff<0||diff>1)return false;
      if(mustK){if(diff!=1)return false;int p=__builtin_ctz(mustK)/3;if(ps>>p&1)return false;unsigned s=ps|(1u<<p);if(rankpts(s)!=(int)__builtin_popcount(s))return false;}
      else if(diff==1){bool ok=false;for(int p=0;p<7;p++)if(!(ps>>p&1)){unsigned s=ps|(1u<<p);if(rankpts(s)==(int)__builtin_popcount(s)){ok=true;break;}}if(!ok)return false;}
      return colorOK(fullstate);
  } // rank tested on entry
  int p=D[i].p;
  for(int t:D[i].ix){auto &v=TD[p][t];int u=used+v.o;if(u>tmax-(mustK?1:0))continue;if(mustK&&(__builtin_ctz(mustK)/3==p)&&v.o)continue;
     unsigned ss=ps|(v.o?1u<<p:0);if(k==1&&rankpts(ss)!=(int)__builtin_popcount(ss))continue;
     auto y=both(x,v.mask);
     if(!checkrank(y,base))continue;
     for(int c=0;c<3;c++)fullstate[3*p+c]=v.b[c];
     if(completeSplit(D,i+1,y,u,ss,base))return true;
  }
  return false;
}
void makeTD(const Fib&f){
 for(int p=0;p<7;p++){
  TD[p].clear();cache[p].clear();auto &G=T[p];
  vector<int>sub;for(int i=0;i<(int)G.S.size();i++)if((G.S[i]&f.F[p])==G.S[i])sub.push_back(i);
  for(int a:sub)for(int b:sub)for(int c:sub){
    int u=G.join[G.join[a][b]][c];if(G.S[u]!=f.F[p])continue;
    int o=G.dims[a]+G.dims[b]+G.dims[c]-G.dims[u];if(o>k)continue;
    Triple t{{(unsigned char)a,(unsigned char)b,(unsigned char)c},o,{}};for(int i=0;i<(int)inact.size();i++){
       bool ok=true;for(int j=0;j<3;j++)if(!(G.S[t.b[j]]>>inact[i].v[3*p+j]&1)){ok=false;break;}
       if(ok)t.mask[i/64]|=1ull<<(i%64);
    }
    TD[p].push_back(t);
  }
 }
}
bool splitTest(const State&s,const Gauss&base){
 ++split_calls;Mask MM{};for(int i=0;i<(int)inact.size();i++)MM[i/64]|=1ull<<(i%64);
 vector<Domain>D;
 for(int p=0;p<7;p++){
   int key=s[3*p]|(s[3*p+1]<<8)|(s[3*p+2]<<16);
   auto it=cache[p].find(key);
   if(it==cache[p].end()){
     vector<int>idx;auto &G=T[p];
     for(int i=0;i<(int)TD[p].size();i++){auto&t=TD[p][i];bool ok=true;for(int c=0;c<3;c++)if((G.S[t.b[c]]&G.S[s[3*p+c]])!=G.S[s[3*p+c]]){ok=false;break;}if(ok)idx.push_back(i);}
     it=cache[p].emplace(key,move(idx)).first;
   }
   Domain d{p,{},{}};
   // dedup domains identical for rank and overlap
   set<tuple<int,Mask,array<unsigned char,3>>>seen;
   for(int i:it->second){auto &tr=TD[p][i];if(seen.emplace(tr.o,tr.mask,tr.b).second){d.ix.push_back(i);d.all=either(d.all,tr.mask);}}
   if(d.ix.empty()){++split_dead;return false;}
   MM=both(MM,d.all);D.push_back(move(d));
 }
 if(!checkrank(MM,base)){++split_dead;return false;}
 sort(D.begin(),D.end(),[](auto&a,auto&b){return a.ix.size()<b.ix.size();});
 if(completeSplit(D,0,MM,0,0,base))return true;
 ++split_dead;return false;
}

Gauss BB;
vector<vector<O>> Olist;
vector<pair<int,int>> selected;
vector<u64>chosen;
int purepoint(const Key&key,int cc) {int p=cc==0?key.p:cc==1?key.q:key.p^key.q;for(int j=0;j<2;j++)if((key.l>>j&1)&&yc[j]!=cc&&yP[j]!=p)return 0;return p;}
u64 ye(int j,const array<int,3>&y){return ten(yq[j],ten(yP[j],y[2],5),15);}
bool testleaf(const State&s){
    ++tot.complete;maskbudgets();
    Gauss g=BB;for(u64 e:chosen)g.add(e);
    // All compatible inactives are allowed simultaneously in this relaxation.
    for(const O&o:inact) {if(overlap(append(s,o),tmax)>=0)g.add(o.e);if(g.n==nu){Gauss bb=BB;for(u64 ee:chosen)bb.add(ee);if(!splitTest(s,bb))return false;++tot.pass;if(getenv("WIT")){cerr<<"WIT ";for(int p=0;p<7;p++)for(int c=0;c<3;c++)cerr<<T[p].S[s[3*p+c]]<<" ";cerr<<"\n";}return true;}}
    ++tot.irank;return false;
}
bool dfs(const State&s,int ix,int n){
    ++tot.nodes;if(limit_nodes&&tot.nodes+split_nodes>=limit_nodes){++tot.limit;return true;}
    if(n==target)return testleaf(s);
    if((int)Olist.size()-ix<target-n)return false;
    for(int j=0;j<(int)Olist[ix].size();j++){
        auto &o=Olist[ix][j];auto ns=append(s,o);unsigned prev=mustK;mustK|=o.kmask;if(__builtin_popcount(mustK)>1){mustK=prev;continue;}int ov=overlap(ns,tmax-(mustK?1:0));if(ov<0){mustK=prev;continue;}if(mustK){int p=__builtin_ctz(mustK)/3;auto &G=T[p];int a=ns[3*p],b=ns[3*p+1],c=ns[3*p+2];if(G.dims[a]+G.dims[b]+G.dims[c]>G.dims[G.join[G.join[a][b]][c]]){mustK=prev;continue;}}int cb[3]={};for(int p=0;p<7;p++)for(int c=0;c<3;c++)cb[c]+=T[p].dims[ns[3*p+c]];int need=0;for(int c=0;c<3;c++){int tm=c==0?0:2-__builtin_ctz(__builtin_popcount(nt[c]));int mn=(17-(c==0?2:0)-3*tm+1)/2;need+=max(mn,cb[c]);}if(need>25+currho){mustK=prev;continue;}
        chosen.push_back(o.e);selected.push_back({ix,j});activeMask|=1u<<o.id;
        if(dfs(ns,ix+1,n+1))return true;
        selected.pop_back();chosen.pop_back();activeMask^=1u<<o.id;mustK=prev;
    }
    if(dfs(s,ix+1,n))return true;
    return false;
}
vector<O> opts(const Fib&f,const Key&key,const array<int,3>&a,const array<int,3>&b){
    vector<O>out;int pp[]={key.p,key.q,key.p^key.q};auto y0=ye(0,a),y1=ye(1,b);
    for(int v:key.opts){
        auto D=key.de;u64 e=key.e^ten(key.q,ten(key.p^key.q,v,5),15);
        for(int c=0;c<3;c++){D[c][pp[c]-1]^=v;if(key.l&1)D[c][yP[0]-1]^=a[c];if(key.l&2)D[c][yP[1]-1]^=b[c];}
        if(key.l&1)e^=y0;if(key.l&2)e^=y1;
        vector<array<int,7>>F[3];
        for(int c=0;c<3;c++){
            int pure=purepoint(key,c);
            for(int j:J){
                auto d=D[c];bool valid=true;
                for(int p=0;p<7;p++){d[p]^=j;if(!(f.F[p]>>d[p]&1)|| (pure&&p!=pure-1&&d[p])){valid=false;break;}}
                if(valid)F[c].push_back(d);
            }
            if(F[c].empty())break;
        }
        for(auto A:F[0])for(auto B:F[1])for(auto C:F[2]){O o{};o.e=e;o.id=key.id;if(A[key.p-1]==0)o.kmask=1u<<(3*(key.p-1));for(int p=0;p<7;p++){o.v[3*p]=A[p];o.v[3*p+1]=B[p];o.v[3*p+2]=C[p];}out.push_back(o);}
    }
    sort(out.begin(),out.end(),[](auto&a,auto&b){return tie(a.v,a.e)<tie(b.v,b.e);});
    out.erase(unique(out.begin(),out.end(),[](auto&a,auto&b){return a.v==b.v&&a.e==b.e;}),out.end());
    return out;
}
bool scan(const Fib&f){
    tmax=f.a+f.rho-f.j;currho=f.rho;BB=Gauss();inact.clear();
    for(int p=1;p<8;p++)for(int v:elems(f.F[p-1]))BB.add(ten(p,ten(p,v,5),15));
    assert(BB.n==25-f.a);Bbase=BB;
    for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int v:elems(f.F[p-1]&f.F[q-1]&f.F[(p^q)-1])){
        if(!v)continue;O o{};o.v[3*(p-1)]=v;o.v[3*(q-1)+1]=v;o.v[3*((p^q)-1)+2]=v;o.e=ten(q,ten(p,v,5),15);inact.push_back(o);}
    makeTD(f);
    // For rho=1 the common diagonal relation has nonzero image J, and one colour.
    vector<State> initial;
    if(f.rho){assert(J.size()==2);for(int c=0;c<3;c++){State s{};for(int p=0;p<7;p++)s[p*3+c]=T[p].add[0][J[1]];initial.push_back(s);}}
    else initial.push_back(State{});
    for(auto a:yr[0])for(auto b:yr[1]){
        ++tot.yp;curA=a;curB=b;Olist.clear();int valid=0;
        for(auto &key:K){auto O=opts(f,key,a,b);if(!O.empty()){Olist.push_back(move(O));++valid;}}
        int mn=f.rho?7:6;if(valid<mn){++tot.cap;continue;}
        // sorted lists only; new cores have distinct frames.
        sort(Olist.begin(),Olist.end(),[](auto&a,auto&b){return a.size()<b.size();});
        for(target=mn;target<=min(7,valid);target++)for(auto s:initial){
            chosen.clear();selected.clear();mustK=0;activeMask=0;
            if(dfs(s,0,0))return true;
        }
    }
    return false;
}
int main(int argc,char**argv){
    if(argc>1)limit_nodes=stoull(argv[1]);int end=argc>2?stoi(argv[2]):-1;
    cin>>k>>nu>>ng>>jdim>>nb;for(int j=0;j<jdim;j++){int x;cin>>x;J.push_back(x);}
    for(int p=0;p<7;p++){cin>>M[p];T[p]=Tabs(M[p]);}
    for(int j=0;j<2;j++){u64 x,y;cin>>yp[j]>>yq[j]>>x>>y;Yx[j]=x;Yy[j]=y;yP[j]=yp[j]?yp[j]:yq[j];yc[j]=yp[j]==0?0:yq[j]==0?1:2;auto W=elems(M[yP[j]-1]);for(int u:W)for(int v:W){array<int,3>a{};a[(yc[j]+1)%3]=u;a[(yc[j]+2)%3]=v;yr[j].push_back(a);}}
    for(int i=0;i<ng;i++){Key key;key.id=i;int n;cin>>key.p>>key.q>>key.l>>n>>key.e;for(int c=0;c<3;c++)for(int p=0;p<7;p++)cin>>key.de[c][p];while(n--){int v;cin>>v;key.opts.push_back(v);}K.push_back(key);}
    nt={15,15,15};
    for(int mask=0;mask<(1<<ng);mask++)if(__builtin_popcount((unsigned)mask)>=6){
      for(int c=0;c<3;c++){
        int mm[4]={};for(int j=0;j<2;j++)if(yc[j]!=c)mm[1<<j]|=1<<yP[j];
        if(c!=0)for(int i=0;i<ng;i++)if(mask>>i&1){auto &q=K[i];int P=c==1?q.q:q.p^q.q;mm[q.l]|=1<<P;}
        unsigned b=1;for(int l=1;l<4;l++)if(__builtin_popcount((unsigned)mm[l])>=2)b=addv(b,l);
        nt[c]&=b;
      }
    }
    set<pair<int,int>>frames;for(auto&key:K)frames.insert({key.p,key.q});assert((int)frames.size()==ng);
    for(int i=0;i<nb;i++){Fib f;cin>>f.a>>f.rho>>f.j>>f.BI>>f.cap;for(auto &x:f.F)cin>>x;FS.push_back(f);}
    int keep=0,lim=0;map<tuple<int,int,int>,array<int,3>>hist;
    for(int i=0;i<nb;i++){if(end>=0&&i>=end)break;auto&f=FS[i];tot=Tot{};split_nodes=split_calls=split_dead=0;bool yes=scan(f);auto &h=hist[{f.a,f.rho,f.j}];h[0]++;if(yes){keep++;h[1]++;}if(tot.limit){++lim;h[2]++;}
        cout<<"F "<<i<<" "<<f.a<<" "<<f.rho<<" "<<f.j<<" "<<yes<<" Y "<<tot.yp<<" cap "<<tot.cap<<" nodes "<<tot.nodes<<" leaves "<<tot.complete<<" irank "<<tot.irank<<" pass "<<tot.pass<<" split "<<split_calls<<" "<<split_nodes<<" "<<split_dead<<" limit "<<tot.limit<<"\n"<<flush;
    }
    for(auto&[z,h]:hist){auto[a,r,j]=z;cout<<"H "<<a<<" "<<r<<" "<<j<<" "<<h[0]<<" "<<h[1]<<" "<<h[2]<<"\n";}
    cout<<"TOTAL "<<nb<<" "<<keep<<" "<<lim<<"\n";
}
