 // Work in the one surviving U: N=M+eta, M=<3,4,8,16>.
 // Coordinates of X0=A tensor M + K, and eta at point 4.
 int enc(U x){
  int z=0;for(int p=0;p<3;p++){int v=(x>>(5*p))&31;assert(p==2||!par(v&3));z|=(v>>1)<<(4*p);}
  z|=((x>>15)&1)<<12;z|=par(x&3072)<<13;return z;
 }
 struct TC{B L;array<U,48>pay{};B err;
  void add(U x,U y){while(x){int i=bit(x);if(L.a[i]){x^=L.a[i];y^=pay[i];}else{L.a[i]=x;pay[i]=y;break;}}if(!x)err.add(y);}
 };
 TC tceq(const State&S){
  TC z;
  auto row=[&](int c,int p,int t,U x){
   for(int j=0;j<3;j++){
    U v=(p>>j&1)?enc(x):0;
    if((t&1)&&j==0)v^=1ull<<(14+2*c);
    if((t&2)&&j==1)v^=1ull<<(15+2*c);
    U nu=(p>>j&1)?((x>>(5*j))&31):0;
    U d=((c+1)&1?nu:0)|((c+1)&2?nu<<5:0);z.add(v,d);
   }
  };
  for(int c=0;c<3;c++)for(int p=1;p<8;p++){for(U x:S.P[c][p-1].rows())row(c,p,0,x);for(int t=1;t<4;t++)if(S.L[c][p-1][t]>=0)row(c,p,t,S.L[c][p-1][t]);}
  return z;
 }
 // All scalar transporters on X0 after eliminating eta and both native corrections.
 vector<int> tco(const TC&z,int f){
  vector<int>o{0};
  for(int j=0;j<13;j++){
   if(z.L.a[j]){for(int&v:o)if(par(z.L.a[j]&v)^par(z.pay[j]&f))v|=1<<j;}
   else{int n=o.size();for(int i=0;i<n;i++)o.push_back(o[i]|1<<j);}
  }
  return o;
 }
 using Mask=vector<U>;
 int smcount(const Mask&a){int n=0;for(U x:a)n+=__builtin_popcountll(x);return n;}
 Mask meet(const Mask&a,const Mask&b){Mask r(a.size());for(size_t i=0;i<a.size();i++)r[i]=a[i]&b[i];return r;}
 bool subsetmask(const Mask&a,const Mask&b){for(size_t i=0;i<a.size();i++)if(a[i]&~b[i])return false;return true;}
 vector<int> indexmask(const Mask&a){vector<int>o;for(int i=0;i<(int)a.size();i++){U x=a[i];while(x){int j=__builtin_ctzll(x);o.push_back(64*i+j);x&=x-1;}}return o;}
 struct Opt{int v;Mask mask;};
 bool upperT(const State&S,const vector<IC>&C,const vector<int>&avail,const Pat&P,int kap){
  if((int)avail.size()<kap)return false;
  array<B,21> G;B R,N=S.N;B CT=pureT(S);int old=CT.n;
  for(int j:avail){auto v=C[j];int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.x^v.y};for(int c=0;c<3;c++){G[7*c+p[c]-1].add(x[c]);R.add(x[c]);}N.add(v.normal);CT.add(v.cross);}
  if(R.n<P.j()||CT.n-old<kap||N.n<14)return false;
  int b=0;B pure,allpure,allcross;State forced=S;
  for(int c=0;c<3;c++){int bc=0,sc=0;B RR;
   for(int p=0;p<7;p++){B X=G[7*c+p];bc+=X.n;sc+=P.sg[7*c+p];for(U x:X.rows()){pure.add(tn(p+1,x,16));RR.add(x);}if(P.s>=0){int n=X.n;for(U x:S.P[c][p].rows())X.add(x);if(X.n-n>P.sg[7*c+p])return false;}}
   b+=bc;if(P.s>=0&&(bc<beta[c]-sc||RR.n<w[c]-sc))return false;
   if(P.s>=0&&bc==beta[c]-sc)for(int p=0;p<7;p++)for(U x:G[7*c+p].rows()){forced.P[c][p].add(x);forced.R.add(x);}
  }
  if(b<P.b()||pure.n<P.b())return false;
  allcross=pure;for(int j:avail)allcross.add(C[j].cross);
  if(allcross.n<P.b()+kap)return false;
  auto ps=vector<int>{int(&P-pats.data())};if(!valid(forced,ps,false))return false;
  return true;
 }
 map<pair<int,int>,bool> compatcache;
 bool compat(const State&S,const vector<IC>&C,int i,int j,int pi,int kap){
  if(i==j)return true;if(i>j)swap(i,j);auto k=make_pair(i,j);auto it=compatcache.find(k);if(it!=compatcache.end())return it->second;
  State T=iadd(iadd(S,C[i]),C[j]);auto pp=vector<int>{pi};IG I;I.add(C[i],i);I.add(C[j],j);
  bool ok=valid(T,pp,false)&&ipart(T,I,pats[pi],kap-2);
  compatcache[k]=ok;return ok;
 }
 Mask core(const State&S,const vector<IC>&C,Mask m,const Pat&P,int pi,int kap){
  if(smcount(m)>80)return m;
  bool change=true;while(change){change=false;auto A=indexmask(m);for(int i:A){if(!(m[i/64]>>(i%64)&1))continue;vector<int>L;for(int j:A)if((m[j/64]>>(j%64)&1)&&compat(S,C,i,j,pi,kap))L.push_back(j);if(!upperT(S,C,L,P,kap)){m[i/64]^=1ull<<(i%64);change=true;}}}
  return m;
 }
 set<Mask> fullmemo;vector<vector<int>> generators;
 void genperm(const State&S,const vector<IC>&C){
  generators.clear();fullmemo.clear();map<tuple<int,int,int,int,int>,int>I;
  for(int j=0;j<(int)C.size();j++)I[{C[j].p,C[j].q,C[j].nu,C[j].x,C[j].y}]=j;
  // candidate tuple on raw X0; global coordinate changes fixing the active state.
  auto addperm=[&](auto f){
   vector<int>v;for(auto&c:C){auto d=f(c);auto it=I.find({d.p,d.q,d.nu,d.x,d.y});if(it==I.end())return;v.push_back(it->second);}
   set<int>r(v.begin(),v.end());assert(r.size()==C.size());generators.push_back(move(v));};
  B M;vector<int>L{3};M.add(3);
  for(U x:S.R.rows())for(int p=0;p<3;p++){int v=(x>>(5*p))&31;v^=par(v&3);if(M.add(v))L.push_back(v);}
  int d=L.size();for(int v:{3,4,8,16})if(M.add(v))L.push_back(v);assert(L.size()==4);
  int inv[32];fill(inv,inv+32,-1);for(int a=0;a<16;a++){int v=0;for(int j=0;j<4;j++)if(a>>j&1)v^=L[j];inv[v]=a;}
  auto addM=[&](int j,int k,bool swap){
   int F[32];for(int v=0;v<32;v++){int e=par(v&3),m=v^e,a=inv[m];assert(a>=0);int z=m;if(swap){if(((a>>j)^(a>>k))&1)z^=L[j]^L[k];}else if(a>>j&1)z^=L[k];F[v]=z^e;}
   addperm([&](IC c){auto mapx=[&](int x){int z=x&32768;for(int p=0;p<3;p++)z|=F[(x>>(5*p))&31]<<(5*p);return z;};c.nu=F[c.nu];c.x=mapx(c.x);c.y=mapx(c.y);return c;});
  };
  for(int j=d;j<4;j++)for(int k=0;k<4;k++)if(j!=k)addM(j,k,false);
  // Raw kernel shear: phi on U, zero on all currently observed image values.
  B F;
  for(int v=1;v<(1<<14);v++)if(!(v>>12&1)){bool ok=true;for(U x:S.R.rows())if(par(v&enc(x))){ok=false;break;}if(ok&&F.add(v))addperm([&](IC c){c.x^=par(v&enc(c.x))<<15;c.y^=par(v&enc(c.y))<<15;return c;});}
 }
 bool orbitseen(const Mask&m){
  if(fullmemo.count(m))return true;
  vector<Mask>Q{m};fullmemo.insert(m);
  for(size_t j=0;j<Q.size();j++){auto v=indexmask(Q[j]);for(auto&g:generators){Mask z(m.size());for(int i:v)z[g[i]/64]|=1ull<<(g[i]%64);if(fullmemo.insert(z).second)Q.push_back(move(z));}}
  return false;
 }
 long long tnodes=0,tfull=0;map<int,set<Mask>> tmemo;
 int tdfs(State&S,const vector<IC>&C,const Pat&P,int pi,const vector<vector<Opt>>&O,const Mask&mm,vector<int>rem,int kap){
  Mask m=core(S,C,mm,P,pi,kap);
  if(++nodes>cap)return 2;
  int rm=0;for(int j:rem)rm|=1<<j;if(!tmemo[rm].insert(m).second){fail["Tmemo"]++;return 0;}tnodes++;
  auto avail=indexmask(m);
  if(!upperT(S,C,avail,P,kap)){fail["Tupper"]++;return 0;}
  if(rem.empty()||avail.size()<=60){
   if(orbitseen(m)){fail["Torbit"]++;return 0;}tfull++;IG I;int r=igo(S,I,C,avail,pi,kap);return r;
  }
  int best=-1;vector<Mask>v;
  for(int j:rem){vector<Mask>q;for(auto&opt:O[j]){
    Mask a=meet(m,opt.mask);if(smcount(a)<kap)continue;
    if(!upperT(S,C,indexmask(a),P,kap))continue;
    q.push_back(move(a));}
   if(q.empty()){fail["Tdomain"]++;return 0;}
   // identical surviving candidate sets are interchangeable for this scalar functional.
   sort(q.begin(),q.end());q.erase(unique(q.begin(),q.end()),q.end());
   sort(q.begin(),q.end(),[&](const Mask&a,const Mask&b){int x=smcount(a),y=smcount(b);return x!=y?x>y:a<b;});vector<Mask>maxi;for(auto&a:q){bool sub=false;for(auto&b:maxi)if(subsetmask(a,b)){sub=true;break;}if(!sub)maxi.push_back(move(a));}q.swap(maxi);
   if(best<0||q.size()<v.size()){best=j;v=move(q);}
  }
  rem.erase(find(rem.begin(),rem.end(),best));
  for(auto&a:v){int r=tdfs(S,C,P,pi,O,a,rem,kap);if(r)return r;}
  return 0;
 }
 int transporter(State&S,const vector<int>&pp){
  int kap=17-nact;bool lim=false;
  for(int pi:pp){
   Pat&P=pats[pi];
   if(P.g!=9){lim=true;continue;} // This exact transporter has no error channel.
   TC z=tceq(S);if(z.err.n){fail["Terror"]++;continue;}
   vector<IC>C;
   for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int nu=1;nu<32;nu++)if(!par(nu&3))for(int xx=0;xx<2;xx++)for(int yy=0;yy<2;yy++){
    IC v{p,q,nu,int(tn(p,nu,5))|(xx<<15),int(tn(q,nu,5))|(yy<<15),0,int(tn(norm(p,q),nu,5))};v.cross=tn(q,v.x,16);State T=iadd(S,v);auto p0=vector<int>{pi};if(!valid(T,p0,false))continue;
    IG I;I.add(v,0);if(ipart(T,I,P,kap-1))C.push_back(v);
   }
   if((int)C.size()<kap){fail["Tsize"]++;continue;}
   vector<int> fs;for(int c=0;c<2;c++)for(int b:{1,2,3,4})fs.push_back(1<<(c*5+b));
   int n=C.size(),nb=(n+63)/64;Mask all(nb);
   for(int i=0;i<n;i++)all[i/64]|=1ull<<(i%64);
   vector<vector<Opt>>O;
   for(int f:fs){vector<Opt>Q;auto choices=tco(z,f);for(int t:choices){Mask m(nb);
    for(int i=0;i<n;i++){auto&v=C[i];if(par(t&enc(v.x))==par(f&v.nu)&&par(t&enc(v.y))==par(f&(v.nu<<5)))m[i/64]|=1ull<<(i%64);}
    if(smcount(m)>=kap&&upperT(S,C,indexmask(m),P,kap))Q.push_back({t,move(m)});
   }O.push_back(move(Q));}
   vector<int>rem(8);iota(rem.begin(),rem.end(),0);
   tmemo.clear();compatcache.clear();genperm(S,C);int r=tdfs(S,C,P,pi,O,all,rem,kap);if(r==1)return 1;if(r==2)return 2;
  }
  return lim?2:0;
 }
