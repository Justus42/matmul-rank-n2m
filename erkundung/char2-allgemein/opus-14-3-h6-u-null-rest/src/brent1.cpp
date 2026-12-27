// Stage E for s_* = 1: width-zero Brent test with labels in the saturated H6 situation
// (profile 14.3, pi' = 2, u = 0, kappa0 = 12, s_* = 1, j = 13, b = 24), Y points P < Q.
// Derived from ../opus-14-3-h6-saettigt/src/brent.cpp.  Changes: X = X_in + <z> with
// X_in = F2^13 (compressed coordinates of the model file) and z = bit 13; the missing
// pure path p_* (x) z is added to group (c_*, p_*) (all 21 placements).  Q = Q_in + Q_z.
// z-pre-test (model independent): for every zbar in F2^4 (z-bits of the four Y rights)
// S_z(zbar) = sum over keys with zbar solvable of span E^z_k(zbar) must be Q_z = (A/<p_*>) z.
// For every surviving zbar the flat lattice search runs on the 53-bit subspace
// V = X_in^4 + <zbar> of Y rights (zbar = 0: X_in^4, 52 bits).  The union of these
// subspaces contains every u whose z-part survives the pre-test.
// Model: twelve inactive Omega, X = F2^14 (compressed coordinates), pure groups
// W_{c,p}.  B_c = sum_p p (x) W_{c,p}; Q = E / (B^E + C_in), C_in = <q_i (x) x_i>.
// Five actives with keys (p, q; t), two Y with points P_1, P_2 and null colours.
// Label system (L) per colour c:  l_c (x) v_c + sum_k t_k P_k (x) u_{k,c} in B_c.
// Brent vector e = q (x) (x + y) + sum_k t_k psi(Y_k) in Q.
// For every key the graph G = {(u, e)} over the solutions of (L) is formed
// (u = Y rights, 56 bits).  A case is excluded iff no u has
// sum over keys with u in U_k of span E_k(u) = Q (TARGET = 5); this is decided
// exactly by a span pre-test and a search of the flat lattice of the U_k
// (potential bound, image test).
// usage: brent1 models1.txt TARGET START STEP [PLACEMENT [LO HI]]
//   (model lines with running number = START mod STEP and LO <= number < HI)
//   Y points P < Q (nine null colour types), all 21 placements c_* p_* (or only the given
//   placement index 0..20 = 7 c_* + p_* - 1); TARGET < 5 switches the z-pre-test off
//   (all zbar are searched).  PLACEMENT -2: in-projection test only (Q_in, target 3);
//   PLACEMENT -3: in-projection test, and on its survivors the full test for all
//   21 placements (the production mode).
// output per case: line m support PQ ytype c*p* result flats nzbar
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static inline int par(u64 v){return __builtin_parityll(v);}
static inline int msb64(u64 v){return 63-__builtin_clzll(v);}
static inline int msb128(u128 v){u64 h=(u64)(v>>64); return h?127-__builtin_clzll(h):63-__builtin_clzll((u64)v);}
int TARGET=5; int QD=5;
// ---------- generic GF(2) helpers on u64 ----------
struct Ech { // echelon basis by highest bit
  u64 p[64]; int r=0; Ech(){memset(p,0,sizeof p);}
  u64 red(u64 v) const {while(v){int b=msb64(v); if(!p[b]) return v; v^=p[b];} return 0;}
  // full reduce (only clears pivot bits), returns canonical rep
  u64 fred(u64 v) const {for(int b=63;b>=0;b--) if((v>>b&1)&&p[b]) v^=p[b]; return v;}
  bool add(u64 v){v=red(v); if(!v) return false; p[msb64(v)]=v; r++; return true;}
  vector<u64> basis() const {vector<u64> o; for(int b=63;b>=0;b--) if(p[b]) o.push_back(p[b]); return o;}
  vector<u64> canon() const { // fully reduced, sorted
    u64 q[64]; memcpy(q,p,sizeof q);
    for(int b=0;b<64;b++) if(q[b]) for(int c=b+1;c<64;c++) if(q[c] && (q[c]>>b&1)) q[c]^=q[b];
    vector<u64> o; for(int b=63;b>=0;b--) if(q[b]) o.push_back(q[b]); return o;}
};
int rank64(const vector<u64>&v){Ech e; for(u64 x:v) e.add(x); return e.r;}
// nullspace of rows (each row a nbits-bit vector) : returns basis of {x : row.x = 0 for all rows}
vector<u64> nullspace(const vector<u64>&rows,int n){
  vector<u64> piv(n,0); // piv[b]: row with leading bit b, fully reduced
  for(u64 r:rows){ for(int b=n-1;b>=0;b--) if((r>>b&1)&&piv[b]) r^=piv[b];
    if(r){int b=msb64(r); for(int c=0;c<n;c++) if(piv[c]&&(piv[c]>>b&1)) piv[c]^=r; piv[b]=r;} }
  vector<u64> out;
  for(int f=0;f<n;f++){ if(piv[f]) continue; u64 v=1ULL<<f; for(int b=0;b<n;b++) if(piv[b]&&(piv[b]>>f&1)) v|=1ULL<<b; out.push_back(v);}
  return out;
}
// ---------- model ----------
struct Model {
  int mm, sidx, k; int T[12][3];
  vector<pair<pair<int,int>,vector<int>>> groups; // (c,p) -> basis (14-bit)
  int x[12], y[12];
  vector<u64> annB[3]; vector<u64> Qs; int nc[3], off[3];
  u64 annEval[3][8][14]; int Qe[8][14];
};
static inline u64 ten(int a,u64 v){u64 t=0; for(int j=0;j<3;j++) if(a>>j&1) t|=v<<(14*j); return t;}
bool parse(const string&line, Model&M){
  // fields: m | support index | model index | 12 oriented types pq | groups c p : basis | x values | y values
  vector<string> parts; {size_t s=0; while(true){size_t e=line.find(" | ",s); parts.push_back(line.substr(s,e==string::npos?string::npos:e-s)); if(e==string::npos) break; s=e+3;}}
  if(parts.size()!=7) return false;
  M.mm=stoi(parts[0]); M.sidx=stoi(parts[1]); M.k=stoi(parts[2]);
  {istringstream is(parts[3]); for(int i=0;i<12;i++){string t; is>>t; int p=t[0]-'0', q=t[1]-'0'; M.T[i][0]=p; M.T[i][1]=q; M.T[i][2]=p^q;}}
  {istringstream is(parts[4]); string g; M.groups.clear(); while(is>>g){int c=g[0]-'0', p=g[1]-'0'; vector<int> b; string rest=g.substr(3); stringstream ss(rest); string tok; while(getline(ss,tok,',')) b.push_back(stoi(tok)); M.groups.push_back({{c,p},b});}}
  {istringstream is(parts[5]); for(int i=0;i<12;i++) is>>M.x[i];}
  {istringstream is(parts[6]); for(int i=0;i<12;i++) is>>M.y[i];}
  return true;
}
bool setup(Model&M){
  vector<u64> BE;
  for(int c=0;c<3;c++){ vector<u64> Bc; for(auto&g:M.groups) if(g.first.first==c) for(int w:g.second) Bc.push_back(ten(g.first.second,w));
    M.annB[c]=nullspace(Bc,42); M.nc[c]=M.annB[c].size(); for(u64 v:Bc) BE.push_back(v);}
  M.off[0]=0; M.off[1]=M.nc[0]; M.off[2]=M.nc[0]+M.nc[1];
  if(M.off[2]+M.nc[2]>128) return false;
  for(int i=0;i<12;i++) BE.push_back(ten(M.T[i][1],M.x[i]));
  M.Qs=nullspace(BE,42); if((int)M.Qs.size()!=QD) return false;
  for(int c=0;c<3;c++) for(int a=1;a<8;a++) for(int j=0;j<14;j++){u64 v=0; u64 t=ten(a,1ULL<<j); for(int f=0;f<M.nc[c];f++) if(par(M.annB[c][f]&t)) v|=1ULL<<f; M.annEval[c][a][j]=v;}
  for(int a=1;a<8;a++) for(int j=0;j<14;j++){int v=0; u64 t=ten(a,1ULL<<j); for(int f=0;f<QD;f++) if(par(M.Qs[f]&t)) v|=1<<f; M.Qe[a][j]=v;}
  return true;
}
// colour-c right of a Y with null colour nc: which of (A,B) appear. bit0: A, bit1: B
int yr(int nc,int c){ if(c==nc) return 0; if(nc==2) return c==0?1:2; if(nc==0) return c==1?2:3; return c==0?1:3; }
// key graph: echelon of tags (u<<5 | e) over the kernel of the label system
struct KG { Ech G; };
void key_graph(const Model&M,const int PP[2],const int yt[2],int p,int q,int t,int zbar, Ech&G){
  int r=p^q; int l[3]={p,q,r};
  u128 pc[128]; u64 pt[128]; bool has[128]; memset(has,0,sizeof has);
  auto ins=[&](u128 col,u64 tag){
    while(col){int b=msb128(col); if(!has[b]){has[b]=true; pc[b]=col; pt[b]=tag; return;} col^=pc[b]; tag^=pt[b];}
    G.add(tag);
  };
  for(int j=0;j<14;j++){
    u128 cx=((u128)M.annEval[0][l[0]][j]<<M.off[0])|((u128)M.annEval[2][l[2]][j]<<M.off[2]);
    ins(cx,(u64)M.Qe[q][j]);
    u128 cy=((u128)M.annEval[1][l[1]][j]<<M.off[1])|((u128)M.annEval[2][l[2]][j]<<M.off[2]);
    ins(cy,(u64)M.Qe[q][j]);
  }
  u128 lamcol=0; u64 lamtag=0;
  for(int kk=0;kk<2;kk++){
    int nc=yt[kk]; int P=PP[kk];
    for(int ab=0;ab<2;ab++) for(int j=0;j<14;j++){
      u64 tag=0;
      u128 col=0;
      if(t>>kk&1){
        for(int c=0;c<3;c++){int m=yr(nc,c); if(m>>ab&1) col|=(u128)M.annEval[c][P][j]<<M.off[c];}
        if(nc!=1) tag|=(u64)M.Qe[P][j];
      }
      if(j<13){ int ubit=26*kk+13*ab+j; ins(col,tag|(1ULL<<(ubit+5))); }
      else if(zbar>>(2*kk+ab)&1){ lamcol^=col; lamtag^=tag; }
    }
  }
  if(zbar) ins(lamcol,lamtag|(1ULL<<(52+5)));
}
// ---------- 56-bit subspaces ----------
Ech intersect(const Ech&A,const Ech&B){
  // Zassenhaus on 112-bit rows (a,a) and (b,0)
  u128 piv[112]; bool has[112]; memset(has,0,sizeof has);
  auto ins=[&](u128 r){ while(r){int b=msb128(r); if(!has[b]){has[b]=true; piv[b]=r; return;} r^=piv[b];} };
  for(int b=63;b>=0;b--) if(A.p[b]) ins(((u128)A.p[b]<<56)|A.p[b]);
  for(int b=63;b>=0;b--) if(B.p[b]) ins((u128)B.p[b]<<56);
  Ech out; for(int b=0;b<56;b++) if(has[b]) out.add((u64)piv[b]); return out;
}
struct ZB { u128 piv[112]; unsigned char has[112]; };
void zb_init(ZB&z,const Ech&A){ memset(z.has,0,sizeof z.has); for(int b=63;b>=0;b--) if(A.p[b]){ u128 r=((u128)A.p[b]<<56)|A.p[b]; while(r){int t=msb128(r); if(!z.has[t]){z.has[t]=1; z.piv[t]=r; break;} r^=z.piv[t];} } }
Ech zb_intersect(const ZB&z0,const Ech&B){
  ZB z; memcpy(&z,&z0,sizeof z);
  for(int b=63;b>=0;b--) if(B.p[b]){ u128 r=(u128)B.p[b]<<56; while(r){int t=msb128(r); if(!z.has[t]){z.has[t]=1; z.piv[t]=r; break;} r^=z.piv[t];} }
  Ech out; for(int b=0;b<56;b++) if(z.has[b]) out.add((u64)z.piv[b]); return out;
}
bool subset(const vector<u64>&Fb,const Ech&U){ for(u64 v:Fb) if(U.red(v)) return false; return true; }
// tuple vectors (bitset of up to 126*5 bits)
const int TW=10;
struct Tup { u64 w[TW]; };
static inline int tmsb(const Tup&t){for(int i=TW-1;i>=0;i--) if(t.w[i]) return 64*i+msb64(t.w[i]); return -1;}
long long pruned=0, ndist=0, nkeys=0;
string test(const Model&M,const int PP[2],const int yt[2],int zbar, long long &flatcount){
  vector<array<int,3>> keys; vector<Ech> G;
  Ech sup;
  for(int p=1;p<8;p++) for(int q=1;q<8;q++) if(p!=q) for(int t=1;t<=3;t++){
    Ech g; key_graph(M,PP,yt,p,q,t,zbar,g);
    bool w=false; for(u64 v:g.basis()) if(v&31){w=true;}
    if(!w) continue;
    for(u64 v:g.basis()) sup.add(v&31);
    keys.push_back({p,q,t}); G.push_back(g);
  }
  if(sup.r<TARGET) return "sup";
  int n=keys.size();
  vector<Ech> U(n); vector<vector<u64>> Mk(n);
  for(int i=0;i<n;i++) for(u64 v:G[i].basis()){ if(v>>5) U[i].add(v>>5); else Mk[i].push_back(v);}
  // group keys by identical U
  map<vector<u64>,int> uid; vector<int> grp(n); vector<int> rep;
  for(int i=0;i<n;i++){auto c=U[i].canon(); auto it=uid.find(c); if(it==uid.end()){uid[c]=rep.size(); grp[i]=rep.size(); rep.push_back(i);} else grp[i]=it->second;}
  int ng=rep.size(); vector<vector<int>> members(ng); for(int i=0;i<n;i++) members[grp[i]].push_back(i);
  ndist+=ng; nkeys+=n;
  { Ech Z; for(int i=0;i<n;i++) for(u64 v:Mk[i]) Z.add(v); if(Z.r>=TARGET) return "FOUND_U0"; }
  set<vector<u64>> seen; vector<Ech> todo;
  for(int gi=0;gi<ng;gi++){int i=rep[gi]; auto c=U[i].canon(); if(!seen.count(c)){seen.insert(c); todo.push_back(U[i]);}}
  long long nfl=0;
  while(!todo.empty()){
    Ech F=todo.back(); todo.pop_back(); nfl++;
    if(nfl>2000000){flatcount+=nfl; return "toomany";}
    vector<u64> Fb=F.basis();
    vector<int> I; vector<int> J; vector<Ech> H;
    Ech Pot; ZB zf; zb_init(zf,F);
    for(int gi=0;gi<ng;gi++){
      int i0=rep[gi];
      if(subset(Fb,U[i0])){ for(int i:members[gi]){ I.push_back(i); if(Pot.r<TARGET){ for(u64 v:Mk[i]) Pot.add(v); for(u64 b:Fb) Pot.add(G[i].red(b<<5)&31);} } }
      else { Ech h=zb_intersect(zf,U[i0]); if(h.r==0) continue; if(Pot.r<TARGET){ vector<u64> hb=h.basis(); for(int i:members[gi]){ for(u64 v:Mk[i]) Pot.add(v); for(u64 b:hb) Pot.add(G[i].red(b<<5)&31);} } J.push_back(i0); H.push_back(h);} 
    }
    sort(I.begin(),I.end());
    if(Pot.r<TARGET){ pruned++; continue; }
    Ech MI; for(int i:I) for(u64 v:Mk[i]) MI.add(v);
    Ech Ws=MI; for(int i:I) for(u64 b:Fb) Ws.add(G[i].red(b<<5)&31);
    if(Ws.r>=TARGET && F.r>0){
      if(MI.r>=TARGET){flatcount+=nfl; return "FOUND_M";}
      if((int)I.size()*5>TW*64){flatcount+=nfl; return "toolong";}
      vector<Tup> tb;
      for(u64 b:Fb){
        Tup t; memset(t.w,0,sizeof t.w);
        for(size_t s=0;s<I.size();s++){
          u64 e=G[I[s]].red(b<<5); if(e>>5){return "ERR";}
          e=MI.fred(e)&31;
          int bit=5*s; t.w[bit/64]|=e<<(bit%64); if(bit%64>59) t.w[bit/64+1]|=e>>(64-bit%64);
        }
        tb.push_back(t);
      }
      vector<Tup> ib; vector<int> ibm;
      for(Tup t:tb){
        while(true){int b=tmsb(t); if(b<0) break; int found=-1; for(size_t s=0;s<ib.size();s++) if(ibm[s]==b){found=s;break;}
          if(found<0){ib.push_back(t); ibm.push_back(b); break;} for(int i=0;i<TW;i++) t.w[i]^=ib[found].w[i];}
      }
      int d=ib.size();
      if(d>24){flatcount+=nfl; return "bigimg";}
      vector<u64> mib=MI.basis();
      Tup cur; memset(cur.w,0,sizeof cur.w);
      bool ok=false;
      for(u64 g=1; g< (1ULL<<d) && !ok; g++){
        int bit=__builtin_ctzll(g); for(int i=0;i<TW;i++) cur.w[i]^=ib[bit].w[i];
        Ech R; for(u64 v:mib) R.add(v);
        for(size_t s=0;s<I.size() && R.r<TARGET;s++){int b=5*s; u64 e=(cur.w[b/64]>>(b%64)); if(b%64>59) e|=cur.w[b/64+1]<<(64-b%64); R.add(e&31);}
        if(R.r>=TARGET) ok=true;
      }
      if(ok){flatcount+=nfl; return "FOUND";}
    }
    for(size_t j=0;j<J.size();j++){
      auto c=H[j].canon(); if(seen.count(c)) continue; seen.insert(c); todo.push_back(H[j]);
    }
  }
  flatcount+=nfl;
  return "excl";
}
// z-pre-test: returns the bitmask of zbar in F2^4 with S_z(zbar) = Q_z
int zpre(const int PP[2],const int yt[2],int cs,int ps){
  int ok=0;
  auto modp=[&](int v){return min(v,v^ps);};
  for(int zb=0;zb<16;zb++){
    int span=0; vector<int> es;
    for(int p=1;p<8;p++) for(int q=1;q<8;q++) if(p!=q) for(int t=1;t<=3;t++){
      int l[3]={p,q,p^q};
      for(int xy=0;xy<4;xy++){
        int xb=xy&1, yb=xy>>1; int v[3]={xb,yb,xb^yb};
        bool good=true;
        for(int c=0;c<3&&good;c++){
          int val=v[c]?l[c]:0;
          for(int k=0;k<2;k++) if(t>>k&1){int m=yr(yt[k],c); int a=zb>>(2*k)&1, b=zb>>(2*k+1)&1; int uk=((m&1)?a:0)^((m&2)?b:0); if(uk) val^=PP[k];}
          if(!(val==0 || (c==cs && val==ps))) good=false;
        }
        if(!good) continue;
        int e=(xb^yb)?q:0;
        for(int k=0;k<2;k++) if(t>>k&1){int a=zb>>(2*k)&1, b=zb>>(2*k+1)&1; if(yt[k]!=1 && (a^b)) e^=PP[k];}
        es.push_back(modp(e));
      }
    }
    // rank of es together with ps in A must be 3
    int piv[3]={0,0,0};
    auto add=[&](int v){for(int b=2;b>=0;b--) if(v>>b&1){ if(!piv[b]){piv[b]=v; return;} v^=piv[b];}};
    add(ps); for(int e:es) add(e);
    if(piv[0]&&piv[1]&&piv[2]) ok|=1<<zb;
    (void)span;
  }
  return ok;
}
int main(int argc,char**argv){
  if(argc>2) TARGET=atoi(argv[2]);
  int start=argc>3?atoi(argv[3]):0, step=argc>4?atoi(argv[4]):1;
  int onlypl=argc>5?atoi(argv[5]):-1;
  int lo=argc>6?atoi(argv[6]):0, hi=argc>7?atoi(argv[7]):INT_MAX;
  if(onlypl==-2){QD=3; if(TARGET>3) TARGET=3;}
  // precompute z-pre-test
  static int ZP[8][8][3][3][21];
  long long zcases=0, zsurv=0;
  for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++) for(int pl=0;pl<21;pl++){
    int PP[2]={P,Q}; int yt[2]={a,b}; ZP[P][Q][a][b][pl]=zpre(PP,yt,pl/7,pl%7+1); zcases++; if(ZP[P][Q][a][b][pl]) zsurv++; }
  fprintf(stderr,"zpre cases %lld survive %lld\n",zcases,zsurv);
  ifstream in(argv[1]); string line; int ln=0; int fail=0;
  while(getline(in,line)){
    int my=ln++; if(my%step!=start || my<lo || my>=hi) continue;
    Model M0; if(!parse(line,M0)){fprintf(stderr,"parse error line %d\n",my); return 2;}
    if(onlypl==-3){
      // combined mode: in-projection test first (QD = 3); on survivors the full test
      // for all 21 placements.  Output: line m support PQ ytype in-result placements
      // (21 letters: z zsup, x excluded, F found) flats
      Model Mi=M0;
      for(int c=0;c<3;c++) for(int a=1;a<=4;a<<=1){bool d=false; for(auto&g:Mi.groups) if(g.first.first==c&&g.first.second==a){g.second.push_back(1<<13); d=true;} if(!d) Mi.groups.push_back({{c,a},vector<int>{1<<13}});}
      QD=3; int T0=TARGET; TARGET=3;
      if(!setup(Mi)){printf("%d SETUPFAIL in\n",my); fail=1; continue;}
      vector<Model> Mp(21); bool okp=true;
      QD=5; TARGET=T0;
      for(int pl=0;pl<21;pl++){int cs=pl/7, ps=pl%7+1; Mp[pl]=M0; bool d=false;
        for(auto&g:Mp[pl].groups) if(g.first.first==cs&&g.first.second==ps){g.second.push_back(1<<13); d=true;}
        if(!d) Mp[pl].groups.push_back({{cs,ps},vector<int>{1<<13}});
        if(!setup(Mp[pl])){okp=false;}}
      if(!okp){printf("%d SETUPFAIL pl\n",my); fail=1; continue;}
      for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        int PP[2]={P,Q}; int yt[2]={a,b}; long long fc=0;
        QD=3; TARGET=3; string ri=test(Mi,PP,yt,0,fc); QD=5; TARGET=T0;
        string pls="-";
        if(ri!="sup" && ri!="excl"){
          pls="";
          for(int pl=0;pl<21;pl++){ int zm=ZP[P][Q][a][b][pl]; char ch='x';
            if(!zm) ch='z';
            else for(int zb=0;zb<16;zb++) if(zm>>zb&1){ string rr=test(Mp[pl],PP,yt,zb,fc); if(rr!="sup"&&rr!="excl"){ch='F'; break;} }
            pls+=ch; }
        }
        printf("%d %d %d %d%d %d%d %s %s %lld\n",my,M0.mm,M0.sidx,P,Q,a,b,ri.c_str(),pls.c_str(),fc);
      }
      fflush(stdout); continue;
    }
    if(onlypl==-2){
      // in-projection test (placement independent): z is put into every B_c, so the
      // z-parts of (L) and of e are free; Q_in = (A (x) X_in) / (B_in + C_in), dim 3.
      Model M=M0;
      for(int c=0;c<3;c++) for(int a=1;a<=4;a<<=1){bool d=false; for(auto&g:M.groups) if(g.first.first==c&&g.first.second==a){g.second.push_back(1<<13); d=true;} if(!d) M.groups.push_back({{c,a},vector<int>{1<<13}});}
      if(!setup(M)){printf("%d SETUPFAIL in\n",my); fail=1; continue;}
      for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        int PP[2]={P,Q}; int yt[2]={a,b}; long long fc=0; string r=test(M,PP,yt,0,fc);
        printf("%d %d %d %d%d %d%d in %s %lld\n",my,M.mm,M.sidx,P,Q,a,b,r.c_str(),fc);
      }
      fflush(stdout); continue;
    }
    for(int pl=0;pl<21;pl++){
      if(onlypl>=0 && pl!=onlypl) continue;
      int cs=pl/7, ps=pl%7+1;
      Model M=M0; bool done=false;
      for(auto&g:M.groups) if(g.first.first==cs && g.first.second==ps){g.second.push_back(1<<13); done=true;}
      if(!done) M.groups.push_back({{cs,ps},vector<int>{1<<13}});
      if(!setup(M)){printf("%d SETUPFAIL %d\n",my,pl); fail=1; continue;}
      for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        int PP[2]={P,Q}; int yt[2]={a,b}; long long fc=0; string r; int zm=(TARGET<5?0xFFFF:ZP[P][Q][a][b][pl]);
        if(!zm) r="zsup";
        else { r="excl"; for(int zb=0;zb<16;zb++) if(zm>>zb&1){ string rr=test(M,PP,yt,zb,fc); if(rr!="sup" && rr!="excl"){ r=rr+"_z"+to_string(zb); break; } } }
        printf("%d %d %d %d%d %d%d %d%d %s %lld %d\n",my,M.mm,M.sidx,P,Q,a,b,cs,ps,r.c_str(),fc,__builtin_popcount(zm));
      }
    }
    fflush(stdout);
  }
  fprintf(stderr,"keys %lld distinctU %lld pruned %lld\n",nkeys,ndist,pruned);
  return fail;
}
