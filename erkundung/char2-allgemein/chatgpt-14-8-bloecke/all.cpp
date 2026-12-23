#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Lin {int n; vector<U> b; Lin(int n):n(n),b(n){} void add(U x){while(x){int k=63-__builtin_clzll(x);if(b[k])x^=b[k];else{b[k]=x;return;}}} vector<U> ker(){vector<U> r; for(int j=0;j<n;j++)if(!b[j]){U x=1ull<<j;for(int k=0;k<n;k++)if(b[k]&&(__builtin_popcountll(b[k]&x)&1))x|=1ull<<k;r.push_back(x);}return r;}};
struct Bbig{using V=array<U,4>;array<V,216>b{};int rk=0;void add(V x){for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])for(int j=0;j<=i;j++)x[j]^=b[k][j];else{b[k]=x;rk++;return;}}}bool has(V x)const{for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!b[k][i])return false;for(int j=0;j<=i;j++)x[j]^=b[k][j];}return true;}};
Bbig::V tensor(int a,U x){Bbig::V y{};for(int i=0;i<6;i++)if(a>>i&1){int q=36*i/64,r=36*i%64;y[q]^=x<<r;if(r>28)y[q+1]^=x>>(64-r);}return y;}
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
int eval(U x,int g){int a=0;for(int i=0;i<3;i++)a|=((x>>(6*i+g))&1)<<i;return a;}
vector<U> pre[64];
// x0,x1 are rho coefficients (swapped B order!!)
U swaprows(U x){return ((x&((1ull<<18)-1))<<18)|(x>>18);}
int main(){
 for(int a=1;a<64;a++){int a0=a&7,a1=a>>3;vector<array<U,3>> eq(16); //4 constants*3 coeff + 4 moving
 for(int j=0;j<36;j++){U xx=1ull<<j,x0=xx&((1ull<<18)-1),x1=xx>>18;int k=0;
 for(int g=0;g<4;g++){int y0=eval(x0,g),y1=eval(x1,g);for(int z:{cross(a0,y0),cross(a0,y1)^cross(a1,y0),cross(a1,y1)}){for(int l=0;l<3;l++)if(z>>l&1)eq[k][l]|=xx;k++;}}
 int y00=eval(x0,4),y01=eval(x1,4),y10=eval(x0,5),y11=eval(x1,5);
 for(int z:{cross(a0,y00),cross(a0,y01^y10)^cross(a1,y00),cross(a0,y11)^cross(a1,y01^y10),cross(a1,y11)}){for(int l=0;l<3;l++)if(z>>l&1)eq[k][l]|=xx;k++;}
 }
 Lin L(36);for(auto row:eq)for(U x:row)L.add(x);for(U x:L.b)if(x)pre[a].push_back(x);
 }

 ifstream f("product-reps.txt");ofstream out("all-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
 using V=Bbig::V;
 auto xorv=[](V a,V b){for(int i=0;i<4;i++)a[i]^=b[i];return a;};
 auto zero=[](V a){return !(a[0]|a[1]|a[2]|a[3]);};
 auto reduce=[](const Bbig& S,V x){for(int i=215;i>=0;i--)if((x[i/64]>>(i%64)&1)&&S.b[i][i/64])for(int j=0;j<4;j++)x[j]^=S.b[i][j];return x;};

 auto path=[&](V x){V ret{}; for(int a=0;a<6;a++)for(int b=0;b<36;b++)if(x[(36*a+b)/64]>>((36*a+b)%64)&1){
   int i=a%3, j=b%18, u=a/3,v=1-b/18;
   for(int c=0;c<3;c++)if((c==2||(c==u))&&(c==2||(c==v))){int k=54*c+18*i+j;ret[k/64]^=1ull<<(k%64);}
 }return ret;};
 auto purepath=[&](int p,U y,int c){V ret{};for(int i=0;i<3;i++)if(p>>i&1)for(int j=0;j<18;j++)if(y>>j&1){int k=54*c+18*i+j;ret[k/64]^=1ull<<(k%64);}return ret;};
 // all subspaces of binary dim <=4 in canonical mask form
 vector<vector<pair<int,int>>> subs(5);
 for(int n=0;n<=4;n++){set<int> done{1};vector<int> q{1};for(size_t i=0;i<q.size();i++)for(int a=1;a<(1<<n);a++)if(!(q[i]>>a&1)){
   int z=q[i];for(int j=0;j<(1<<n);j++)if(q[i]>>j&1)z|=1<<(j^a);if(done.insert(z).second)q.push_back(z);}
 for(int z:q)subs[n].push_back({z,__builtin_ctz(__builtin_popcount(z))});}
 map<array<int,5>,int> hist;map<array<int,3>,int> localhist; map<array<int,3>,int> combhist;int pass=0,cnt=0;int ps[2]={0,0};
 for(auto T:models){
  Lin R(18);for(U t:T)R.add(t);auto X=R.ker();assert(X.size()==14);
  Bbig Y;
  vector<pair<int,vector<U>>> Omega,Yall;
  Lin N(18);
  auto normal=[&](int a,U b){
      int a0=a&7,a1=a>>3,no=cross(a0,a1);
      U b0=b&((1ull<<18)-1),b1=b>>18;int eta=0;
      for(int g=0;g<4;g++)if(eval(b0,g))eta|=1<<g;
      if(eval(b0,4))eta|=16;
      if(eval(b1,5))eta|=32;
      U x=0;for(int i=0;i<3;i++)if(no>>i&1)x|=U(eta)<<(6*i);
      int g0=0,g1=0;for(int i=0;i<3;i++){g0|=(__builtin_popcountll((T[0]>>(6*i)&63)&eta)&1)<<i;g1|=(__builtin_popcountll((T[1]>>(6*i)&63)&eta)&1)<<i;}
      int xi=__builtin_popcount(a1&g0)&1;
      assert((__builtin_popcount(a0&g1)&1)==xi && (__builtin_popcount(a0&g0)&1)==0 && (__builtin_popcount(a1&g1)&1)==0);
      return x|(U(xi)<<18);
  };
  for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}auto K=L.ker();
   if(cross(a&7,a>>3)){for(U b:K)N.add(normal(a,b)&((1<<18)-1));Omega.push_back({a,K});}
   else {
      Yall.push_back({a,K});
      int p=(a&7)?(a&7):(a>>3);
      // Pure Y: each inner row separately sent to p by all 6 generators.
      for(int g=0;g<6;g++)for(int l=0;l<3;l++){
        U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);
        L.add(z);L.add(z<<18);
      }
      for(U b:L.ker())Y.add(tensor(a,swaprows(b)));
   }
  }
  Bbig Ypure=Y;

  // For each point, enumerate the actual triple cosets: all 3 allowed rho
  // have same residue modulo pure rows; a pure shift makes the sum tau.
  auto expand=[&](const vector<U>& K){vector<U> r{0};for(U b:K){int z=r.size();for(int i=0;i<z;i++)r.push_back(r[i]^b);}return r;};
  map<int,vector<U>> Ky; for(auto [a,K]:Yall)Ky[a]=K;
  set<pair<int,V>> singles;
  set<tuple<int,V,V>> triples; vector<U> wp[8];
  for(int p=1;p<8;p++){
    auto all=expand(Ky[p|(p<<3)]);
    // exact triple for every rho3 and nonzero pure t; rho1=(a,b+t), rho2=(a+t,b)
    Lin pure(18);for(U t:T)pure.add(t);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);pure.add(z);}
    auto ts=expand(pure.ker());wp[p]=pure.ker();
    for(U b:all){if(!b)continue; for(int a:{p,p<<3,p|(p<<3)})singles.insert({p,tensor(a,swaprows(b))});
      for(U t:ts){if(!t)continue;U b1=b^(t<<18), b2=b^t;if(!b1||!b2)continue;
        V v1=reduce(Y,tensor(p,swaprows(b1))),v2=reduce(Y,tensor(p<<3,swaprows(b2))),v3=reduce(Y,tensor(p|(p<<3),swaprows(b)));
        assert(xorv(v1,v2)==v3);
        assert(xorv(xorv(tensor(p,swaprows(b1)),tensor(p<<3,swaprows(b2))),tensor(p|(p<<3),swaprows(b)))==xorv(tensor(p,t),tensor(p<<3,t<<18)));
        triples.insert({p,tensor(p,swaprows(b1)),tensor(p<<3,swaprows(b2))});
      }
    }
  }

  // Independent dimensional control of the full pure hull.
  Bbig pureT, pureP;
  for(int p=1;p<8;p++)for(U y:wp[p]){
    pureT.add(xorv(tensor(p,y),tensor(p<<3,y<<18)));
    for(int c=0;c<3;c++)pureP.add(purepath(p,y,c));
  }
  assert(pureT.rk==24&&pureP.rk==72&&Ypure.rk==96);
  map<pair<int,V>,V> ss; for(auto [p,v]:singles)ss[{p,reduce(Y,v)}]=v;
  map<tuple<int,V,V>,pair<V,V>> tt;for(auto [p,a,b]:triples)tt[{p,reduce(Y,a),reduce(Y,b)}]={a,b};

  // Keep the point attribution of every block, not just its global coset span.
  struct Piece{int p;vector<V> orig;};
  struct Blocks{vector<Piece> pieces;vector<V> vv;int mask;};
  vector<Blocks> spaces[2];
  auto put=[&](int side,vector<Piece> pieces){Bbig Q;int mask=0;for(auto pc:pieces){mask|=1<<pc.p;for(V x:pc.orig)Q.add(reduce(Y,x));}
    vector<V> r;for(int i=0;i<216;i++)if(!zero(Q.b[i])){V v=Q.b[i];for(int j=0;j<i;j++)if(v[j/64]>>(j%64)&1)if(!zero(Q.b[j]))v=xorv(v,Q.b[j]);r.push_back(v);}
    spaces[side].push_back({pieces,r,mask});};
  for(auto [key,ab]:tt)for(auto [key2,c]:ss){auto [p,x,y]=key;put(0,{{p,{ab.first,ab.second}},{key2.first,{c}}});}
  for(auto it=tt.begin();it!=tt.end();++it)for(auto jt=it;jt!=tt.end();++jt){auto [key,ab]=*it;auto [key2,cd]=*jt;auto [p,x,y]=key;auto [q,z,w]=key2;put(1,{{p,{ab.first,ab.second}},{q,{cd.first,cd.second}}});}
  bool modelpass=false;int pairpass=0;
  bool sides[2]={false,false};
  int rkN=18-N.ker().size();assert(rkN==17||rkN==18);
  for(int side=0;side<2;side++)for(auto bl:spaces[side]){auto vv=bl.vv;
  // Need generic Y image dimension >=26: all pure target directions + two extra.
  Bbig Eval;
  auto addEval=[&](V v){U x[3]={};for(int c=0;c<3;c++)for(int j=0;j<54;j++){int k=54*c+j;if(v[k/64]>>(k%64)&1)x[c]|=1ull<<j;}
      U a=x[0]^x[1],b=x[0]^x[2];auto pack=[](U a,U b){return V{a|(b<<54),b>>10,0,0};};Eval.add(pack(a,b));Eval.add(pack(b,a^b));};
  for(int p=1;p<8;p++)for(U y:wp[p])addEval(purepath(p,y,0));
  for(auto pc:bl.pieces)for(V v:pc.orig)addEval(path(v));
  if(Eval.rk<52){hist[{side,rkN,-1,0,(int)vv.size()}]++;continue;}
  Y=Ypure;for(V v:vv)Y.add(v);
  Lin A(18);array<V,18> F{};Bbig extra;
  for(int p=0;p<3;p++)for(U y:X){
    U a=0;for(int g=0;g<6;g++){int no=cross(1<<p,eval(y,g));for(int i=0;i<3;i++)if(no>>i&1)a|=1ull<<(6*i+g);}
    V w=reduce(Y,xorv(tensor(1<<p,y),tensor(1<<(p+3),y<<18)));
    while(a){int k=63-__builtin_clzll(a);if(A.b[k]){a^=A.b[k];w=xorv(w,F[k]);}else{A.b[k]=a;F[k]=w;break;}}
    if(!a)extra.add(w);
  }
  int rkA=18-A.ker().size();assert(rkA==rkN);
  if(extra.rk>18-rkA){hist[{side,rkA,extra.rk,0,(int)vv.size()}]++;continue;}
  // extend Y by the forced image from ker Alt^T
  Bbig Q=Y;for(auto v:extra.b)if(!zero(v))Q.add(v);
  for(auto &w:F)w=reduce(Q,w);
  
  struct Row { V path; U m; };
  Lin base(19);map<V,vector<Row>> groups;vector<Row> baseRows;

  for(auto&[a,K]:Omega){
   vector<tuple<V,U,V>> basis;
   for(U b:K){
    U m=normal(a,b),x=m&((1<<18)-1);V w=reduce(Q,tensor(a,swaprows(b)));
    while(x){int k=63-__builtin_clzll(x);assert(A.b[k]);x^=A.b[k];w=xorv(w,F[k]);}
    basis.push_back({w,m,path(tensor(a,swaprows(b)))});
   }
   vector<tuple<V,U,V>> all{{V{},0,V{}}};
   for(auto [w,m,pth]:basis){int n=all.size();for(int i=0;i<n;i++){auto [v1,m1,p1]=all[i];all.push_back({xorv(v1,w),m1^m,xorv(p1,pth)});}}
   for(auto [w,m,pth]:all){if(m>>18&1)groups[w].push_back({pth,m});else if(zero(w)){base.add(m);if(m)baseRows.push_back({pth,m});}}
  }

  int best=0;
  bool localpass=false;
  for(auto& [key,rows]:groups){Lin L=base;for(auto r:rows)L.add(r.m);int rr=19-(int)L.ker().size();best=max(best,rr);if(rr<rkA+1)continue;
     // For every ordinary point, choose its three pure color spaces jointly.
     // Relax at every other point. The real selection must pass each such test.
     bool ok=true;vector<Row> allrows=baseRows;allrows.insert(allrows.end(),rows.begin(),rows.end());
     using Mask=array<U,8>;assert(allrows.size()<=512);
     auto rankmask=[&](const Mask& m){Lin B(19);for(int i=0;i<(int)allrows.size();i++)if(m[i/64]>>(i%64)&1)B.add(allrows[i].m);return 19-(int)B.ker().size();};
     auto subset=[](const Mask& x,const Mask& y){for(int i=0;i<8;i++)if(x[i]&~y[i])return false;return true;};
     auto insertMax=[&](vector<Mask>& vv,Mask a){for(auto b:vv)if(subset(a,b))return;vv.erase(remove_if(vv.begin(),vv.end(),[&](Mask b){return subset(b,a);}),vv.end());vv.push_back(a);};
     vector<vector<Mask>> choices;
     for(int p=1;p<8&&ok;p++){
       if(side==0&&(bl.mask>>p&1))continue;
       Bbig Z;for(int q=1;q<8;q++)if(q!=p)for(U y:wp[q])for(int c=0;c<3;c++)Z.add(purepath(q,y,c));
       for(auto pc:bl.pieces)if(pc.p!=p)for(V v:pc.orig)Z.add(path(v));

       int d=wp[p].size();assert(d<=4);
       int n=0;Bbig Jan;array<int,216> tag{};
       auto encode=[&](V x){int k=0;for(int i=161;i>=0;i--)if(x[i/64]>>(i%64)&1)if(!zero(Jan.b[i])){x=xorv(x,Jan.b[i]);k^=tag[i];}return make_pair(x,k);};
       auto intern=[&](V a){auto [rem,k]=encode(a);if(!zero(rem)){int i=161;while(!(rem[i/64]>>(i%64)&1))i--;Jan.b[i]=rem;tag[i]=1<<n;k^=1<<n;n++;}return k;};
       vector<vector<int>> pc(3,vector<int>(1<<d));
       for(int c=0;c<3;c++)for(int j=0;j<d;j++){
         pc[c][1<<j]=intern(reduce(Z,purepath(p,wp[p][j],c)));
       }
       for(int c=0;c<3;c++)for(int i=1;i<(1<<d);i++)if(i&(i-1))pc[c][i]=pc[c][i&(i-1)]^pc[c][i&-i];
       vector<vector<int>> fixed;int triplesat=0;
       for(auto bb:bl.pieces)if(bb.p==p){vector<int> v;for(V a:bb.orig)v.push_back(intern(reduce(Z,path(a))));fixed.push_back(v);triplesat+=(v.size()==2);}
       int budget=d-triplesat;if(budget<0){ok=false;break;}
       // Each triple has (a,0,w),(0,b,w), with arbitrary local pure shifts.
       // Each singleton has one path; permitting all three pure shifts is a relaxation.
       vector<vector<int>> shifts{vector<int>{}};
       for(auto v:fixed){set<vector<int>> next;for(auto base:shifts)for(int a:pc[0])for(int b:pc[1])for(int w:pc[2]){
          vector<int> t=base;if(v.size()==2){t.push_back(v[0]^a^w);t.push_back(v[1]^b^w);}else t.push_back(v[0]^a^b^w);
          next.insert(t);
       }shifts.assign(next.begin(),next.end());}
       vector<pair<int,int>> rr0;map<V,vector<pair<int,int>>> rr1;
       for(int i=0;i<(int)baseRows.size();i++){auto r=baseRows[i];auto [rem,k]=encode(reduce(Z,r.path));if(zero(rem))rr0.push_back({k,i});}
       for(int i=0;i<(int)rows.size();i++){auto r=rows[i];auto [rem,k]=encode(reduce(Z,r.path));rr1[rem].push_back({k,i+(int)baseRows.size()});}
       // For a projected local subspace, build its full element list as a small bit mask of vectors.
       vector<vector<pair<vector<int>,int>>> opt(3);
       for(int c=0;c<3;c++){map<vector<int>,int> mp;
        for(auto [mask,dim]:subs[d]){
           set<int> B;for(int i=0;i<(1<<d);i++)if(mask>>i&1)B.insert(pc[c][i]);
           vector<int> v(B.begin(),B.end());auto it=mp.find(v);if(it==mp.end()||dim<it->second)mp[v]=dim;
        }
        for(auto [v,k]:mp)opt[c].push_back({v,k});
       }
       bool pointpass=false;vector<Mask> sets;set<vector<int>> tested;
       for(auto [x,dx]:opt[0]){for(auto [y,dy]:opt[1]){if(dx+dy>budget)continue;for(auto [z,dz]:opt[2]){if(dx+dy+dz>budget)continue;
           
           vector<int> b0(n);auto add=[](vector<int>& b,int v){while(v){int t=31-__builtin_clz(v);if(b[t])v^=b[t];else{b[t]=v;break;}}};
           for(int i:x)add(b0,i);for(int i:y)add(b0,i);for(int i:z)add(b0,i);
           for(auto v:shifts){vector<int>b=b0;for(int i:v)add(b,i);
           for(int j=0;j<n;j++)if(b[j])for(int k=j+1;k<n;k++)if(b[k]>>j&1)b[k]^=b[j];
           if(!tested.insert(b).second)continue;
           auto red=[&](int v){for(int i=n-1;i>=0;i--)if((v>>i&1)&&b[i])v^=b[i];return v;};

           Mask a0{};for(auto [k,i]:rr0)if(!red(k))a0[i/64]|=1ull<<(i%64);
           for(auto& [rem,rs]:rr1){map<int,Mask> mm;for(auto [k,i]:rs){auto& a=mm[red(k)];a[i/64]|=1ull<<(i%64);}
             for(auto [key,ms]:mm){for(int i=0;i<8;i++)ms[i]|=a0[i];if(rankmask(ms)>=rkA+1){pointpass=true;insertMax(sets,ms);}}
           }
       }}}}
       choices.push_back(sets);
       localhist[{side,p,pointpass}]++;
       if(!pointpass)ok=false;
     }
     if(ok){
       sort(choices.begin(),choices.end(),[](auto& a,auto& b){return a.size()<b.size();});
       vector<Mask> cur(1);cur[0].fill(~0ull);
       for(auto& vv:choices){
          vector<Mask> nxt;for(auto a:cur)for(auto b:vv){Mask c;for(int i=0;i<8;i++)c[i]=a[i]&b[i];if(rankmask(c)>=rkA+1)insertMax(nxt,c);}
          cur=move(nxt);if(cur.empty())break;
       }
       combhist[{side,(int)choices.size(),(int)cur.size()}]++;
       if(!cur.empty())localpass=true;
     }
  }
  if(best>=rkA+1&&!localpass)best=0;
  hist[{side,rkA,extra.rk,best,(int)vv.size()}]++;
  if(best>=rkA+1){modelpass=true;pairpass++;sides[side]=true;} 
  }
  for(int i=0;i<2;i++)ps[i]+=sides[i];if(modelpass){pass++;for(U t:T)out<<t<<' ';out<<' '<<sides[0]<<' '<<sides[1]<<'\n';}

 }
 cout<<"Modelle "<<models.size()<<" gemeinsam hebbar (notwendig) "<<pass<<"\n";cout<<ps[0]<<" "<<ps[1]<<"\n";for(auto [k,v]:combhist)cout<<"COMB "<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<v<<"\n";for(auto [k,v]:localhist)cout<<"LOCAL "<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<v<<"\n";for(auto [k,v]:hist)cout<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<k[3]<<" "<<k[4]<<" "<<v<<"\n";
}
