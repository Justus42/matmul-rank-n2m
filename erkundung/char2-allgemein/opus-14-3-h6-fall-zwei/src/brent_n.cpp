// Generalisation of ../../opus-14-3-h6-saettigt/src/brent.cpp (order opus-14-3-h6-fall-zwei):
//  - the number of inactives is read from the model line (at most 16), not fixed to 12;
//  - dim Q is QD (environment, default TARGET) instead of 5, at most 8 (tag = u << 8 | e);
//  - TARGET may be smaller than QD (weakened target for counter-checks);
//  - tuple buffer TW = 40 words.
// Everything else is unchanged; on the saturated models it gives the same output byte for byte (run.sh).
// Original header:
// Stage E: width-zero Brent test with labels in the saturated H6 situation
// (profile 14.3, pi' = 2, u = 0, kappa0 = 12, s_* = 0).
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
// usage: brent models.txt TARGET START STEP MODE
//   MODE 0: both Y at one point P (six null colour types)
//   MODE 1: Y points P < Q (nine null colour types)
// output per case: line m support PQ ytype result flats
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static inline int par(u64 v){return __builtin_parityll(v);}
static inline int msb64(u64 v){return 63-__builtin_clzll(v);}
static inline int msb128(u128 v){u64 h=(u64)(v>>64); return h?127-__builtin_clzll(h):63-__builtin_clzll((u64)v);}
int TARGET=5; int QD=5; int NIN=12; const int EB=8; const u64 EM=255;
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
  int mm, sidx, k; int T[16][3];
  vector<pair<pair<int,int>,vector<int>>> groups; // (c,p) -> basis (14-bit)
  int x[16], y[16];
  vector<u64> annB[3]; vector<u64> Qs; int nc[3], off[3];
  u64 annEval[3][8][14]; int Qe[8][14];
};
static inline u64 ten(int a,u64 v){u64 t=0; for(int j=0;j<3;j++) if(a>>j&1) t|=v<<(14*j); return t;}
bool parse(const string&line, Model&M){
  // fields: m | support index | model index | 12 oriented types pq | groups c p : basis | x values | y values
  vector<string> parts; {size_t s=0; while(true){size_t e=line.find(" | ",s); parts.push_back(line.substr(s,e==string::npos?string::npos:e-s)); if(e==string::npos) break; s=e+3;}}
  if(parts.size()!=7) return false;
  M.mm=stoi(parts[0]); M.sidx=stoi(parts[1]); M.k=stoi(parts[2]);
  {istringstream is(parts[3]); NIN=0; string t; while(is>>t){int i=NIN++; int p=t[0]-'0', q=t[1]-'0'; M.T[i][0]=p; M.T[i][1]=q; M.T[i][2]=p^q;}}
  {istringstream is(parts[4]); string g; M.groups.clear(); while(is>>g){int c=g[0]-'0', p=g[1]-'0'; vector<int> b; string rest=g.substr(3); stringstream ss(rest); string tok; while(getline(ss,tok,',')) b.push_back(stoi(tok)); M.groups.push_back({{c,p},b});}}
  {istringstream is(parts[5]); for(int i=0;i<NIN;i++) is>>M.x[i];}
  {istringstream is(parts[6]); for(int i=0;i<NIN;i++) is>>M.y[i];}
  return true;
}
bool setup(Model&M){
  vector<u64> BE;
  for(int c=0;c<3;c++){ vector<u64> Bc; for(auto&g:M.groups) if(g.first.first==c) for(int w:g.second) Bc.push_back(ten(g.first.second,w));
    M.annB[c]=nullspace(Bc,42); M.nc[c]=M.annB[c].size(); for(u64 v:Bc) BE.push_back(v);}
  M.off[0]=0; M.off[1]=M.nc[0]; M.off[2]=M.nc[0]+M.nc[1];
  if(M.off[2]+M.nc[2]>128) return false;
  for(int i=0;i<NIN;i++) BE.push_back(ten(M.T[i][1],M.x[i]));
  M.Qs=nullspace(BE,42); if((int)M.Qs.size()!=QD) return false;
  for(int c=0;c<3;c++) for(int a=1;a<8;a++) for(int j=0;j<14;j++){u64 v=0; u64 t=ten(a,1ULL<<j); for(int f=0;f<M.nc[c];f++) if(par(M.annB[c][f]&t)) v|=1ULL<<f; M.annEval[c][a][j]=v;}
  for(int a=1;a<8;a++) for(int j=0;j<14;j++){int v=0; u64 t=ten(a,1ULL<<j); for(int f=0;f<QD;f++) if(par(M.Qs[f]&t)) v|=1<<f; M.Qe[a][j]=v;}
  return true;
}
// colour-c right of a Y with null colour nc: which of (A,B) appear. bit0: A, bit1: B
int yr(int nc,int c){ if(c==nc) return 0; if(nc==2) return c==0?1:2; if(nc==0) return c==1?2:3; return c==0?1:3; }
// key graph: echelon of tags (u<<EB | e) over the kernel of the label system
struct KG { Ech G; };
void key_graph(const Model&M,const int PP[2],const int yt[2],int p,int q,int t, Ech&G){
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
  for(int kk=0;kk<2;kk++){
    int nc=yt[kk]; int P=PP[kk];
    for(int ab=0;ab<2;ab++) for(int j=0;j<14;j++){
      int ubit=28*kk+14*ab+j; u64 tag=(1ULL<<(ubit+EB));
      u128 col=0;
      if(t>>kk&1){
        for(int c=0;c<3;c++){int m=yr(nc,c); if(m>>ab&1) col|=(u128)M.annEval[c][P][j]<<M.off[c];}
        if(nc!=1) tag|=(u64)M.Qe[P][j];
      }
      ins(col,tag);
    }
  }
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
const int TW=40;
struct Tup { u64 w[TW]; };
static inline int tmsb(const Tup&t){for(int i=TW-1;i>=0;i--) if(t.w[i]) return 64*i+msb64(t.w[i]); return -1;}
long long pruned=0, ndist=0, nkeys=0;
string test(const Model&M,const int PP[2],const int yt[2], long long &flatcount){
  vector<array<int,3>> keys; vector<Ech> G;
  Ech sup;
  for(int p=1;p<8;p++) for(int q=1;q<8;q++) if(p!=q) for(int t=1;t<=3;t++){
    Ech g; key_graph(M,PP,yt,p,q,t,g);
    bool w=false; for(u64 v:g.basis()) if(v&EM){w=true;}
    if(!w) continue;
    for(u64 v:g.basis()) sup.add(v&EM);
    keys.push_back({p,q,t}); G.push_back(g);
  }
  if(sup.r<TARGET) return "sup";
  int n=keys.size();
  vector<Ech> U(n); vector<vector<u64>> Mk(n);
  for(int i=0;i<n;i++) for(u64 v:G[i].basis()){ if(v>>EB) U[i].add(v>>EB); else Mk[i].push_back(v);}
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
      if(subset(Fb,U[i0])){ for(int i:members[gi]){ I.push_back(i); if(Pot.r<TARGET){ for(u64 v:Mk[i]) Pot.add(v); for(u64 b:Fb) Pot.add(G[i].red(b<<EB)&EM);} } }
      else { Ech h=zb_intersect(zf,U[i0]); if(h.r==0) continue; if(Pot.r<TARGET){ vector<u64> hb=h.basis(); for(int i:members[gi]){ for(u64 v:Mk[i]) Pot.add(v); for(u64 b:hb) Pot.add(G[i].red(b<<EB)&EM);} } J.push_back(i0); H.push_back(h);} 
    }
    sort(I.begin(),I.end());
    if(Pot.r<TARGET){ pruned++; continue; }
    Ech MI; for(int i:I) for(u64 v:Mk[i]) MI.add(v);
    Ech Ws=MI; for(int i:I) for(u64 b:Fb) Ws.add(G[i].red(b<<EB)&EM);
    if(Ws.r>=TARGET && F.r>0){
      if(MI.r>=TARGET){flatcount+=nfl; return "FOUND_M";}
      if((int)I.size()*EB>TW*64){flatcount+=nfl; return "toolong";}
      vector<Tup> tb;
      for(u64 b:Fb){
        Tup t; memset(t.w,0,sizeof t.w);
        for(size_t s=0;s<I.size();s++){
          u64 e=G[I[s]].red(b<<EB); if(e>>EB){return "ERR";}
          e=MI.fred(e)&EM;
          int bit=EB*s; t.w[bit/64]|=e<<(bit%64); if(bit%64>64-EB) t.w[bit/64+1]|=e>>(64-bit%64);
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
        for(size_t s=0;s<I.size() && R.r<TARGET;s++){int b=EB*s; u64 e=(cur.w[b/64]>>(b%64)); if(b%64>64-EB) e|=cur.w[b/64+1]<<(64-b%64); R.add(e&EM);}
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
int main(int argc,char**argv){
  // usage: brent FILE TARGET start step mode   (mode 0: both Y at one point, mode 1: Y points P<Q)
  if(argc>2) TARGET=atoi(argv[2]); QD=getenv("QD")?atoi(getenv("QD")):TARGET;
  int mode=argc>5?atoi(argv[5]):0;
  int start=argc>3?atoi(argv[3]):0, step=argc>4?atoi(argv[4]):1;
  ifstream in(argv[1]); string line; int ln=0;
  int YT[6][2]={{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}}; int fail=0;
  while(getline(in,line)){
    int my=ln++; if(my%step!=start) continue;
    Model M; if(!parse(line,M)){fprintf(stderr,"parse error line %d\n",my); return 2;}
    if(!setup(M)){printf("%d SETUPFAIL\n",my); fail=1; continue;}
    if(mode==0){
      for(int P=1;P<8;P++) for(int a=0;a<6;a++){
        int PP[2]={P,P}; long long fc=0; string r=test(M,PP,YT[a],fc);
        printf("%d %d %d %d%d %d%d %s %lld\n",my,M.mm,M.sidx,P,P,YT[a][0],YT[a][1],r.c_str(),fc);
      }
    } else {
      for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        int PP[2]={P,Q}; int yt[2]={a,b}; long long fc=0; string r=test(M,PP,yt,fc);
        printf("%d %d %d %d%d %d%d %s %lld\n",my,M.mm,M.sidx,P,Q,a,b,r.c_str(),fc);
      }
    }
    fflush(stdout);
  }
  fprintf(stderr,"keys %lld distinctU %lld pruned %lld\n",nkeys,ndist,pruned);
  return fail;
}
