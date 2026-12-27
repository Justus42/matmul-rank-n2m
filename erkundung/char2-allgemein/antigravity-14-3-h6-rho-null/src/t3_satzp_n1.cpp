// Exact T3 (UC1 + UC2 + UC3 fixpoint + C <= N + F-rank) verifier for u = 1, n = 1
// with rho' = 0, kappa0 <= 11 (need = 7) and Satz P selections from rho0_satzp.hpp.
//
// Counter-test flags:
//   --no-satzp   disable Satz P filtering
//   --no-uc3     disable UC3 fixpoint
//   --no-gamma   disable C <= N check
//   --need N     override minimum active Omega count (default 7)
#include "rho0_satzp.hpp"

struct Basis6 {
  int r = 0; uint8_t piv[6]; int pbit[6];
  void clear(){ r = 0; }
  void add(uint8_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  uint8_t red(uint8_t v) const {
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    return v;
  }
  bool contains(uint8_t v) const { return red(v) == 0; }
};

struct Basis12 {
  int r = 0; uint16_t piv[12]; int pbit[12];
  void clear(){ r = 0; }
  void add(uint16_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
};

static inline uint8_t tensA(int a, uint8_t c){
  uint8_t r = 0; for(int j=0;j<3;j++) if(a>>j&1) r |= (uint8_t)(c << (2*j)); return r;
}
static inline uint8_t fc(int f, uint8_t x){
  uint8_t r = 0; for(int j=0;j<3;j++) if(f>>j&1) r ^= (uint8_t)((x >> (2*j)) & 3); return r;
}
static inline int dot3(int a, int b){ return __builtin_popcount(a & b) & 1; }
static inline int pmul(int a, int b){ int r=0; while(b){ if(b&1) r^=a; a<<=1; b>>=1; } return r; }
static inline int det2(int m[3][3], int i, int j, int k, int l){
  return pmul(m[i][k], m[j][l]) ^ pmul(m[i][l], m[j][k]);
}
int frank(const Basis6& U){
  int rows[6][3]; int nr = 0;
  for(int i=0;i<U.r;i++){
    int x = U.piv[i];
    rows[nr][0]=x&3; rows[nr][1]=(x>>2)&3; rows[nr][2]=(x>>4)&3;
    if(rows[nr][0]||rows[nr][1]||rows[nr][2]) nr++;
  }
  if(!nr) return 0;
  int best = 1;
  for(int i=0;i<nr && best<2;i++) for(int j=i+1;j<nr && best<2;j++)
    for(auto kl : {pair<int,int>{0,1},{0,2},{1,2}})
      if(det2(rows, i, j, kl.first, kl.second)){ best = 2; break; }
  if(best < 2) return 1;
  for(int i=0;i<nr;i++) for(int j=i+1;j<nr;j++) for(int k=j+1;k<nr;k++){
    int m[3][3] = {
      {rows[i][0], rows[i][1], rows[i][2]},
      {rows[j][0], rows[j][1], rows[j][2]},
      {rows[k][0], rows[k][1], rows[k][2]}
    };
    int d = pmul(m[0][0], det2(m,1,2,1,2)) ^ pmul(m[0][1], det2(m,1,2,0,2)) ^ pmul(m[0][2], det2(m,1,2,0,1));
    if(d) return 3;
  }
  return 2;
}

vector<Basis6> ALL_SUBS[6];
void build_all_subs(){
  for(int k=0;k<=5;k++){
    int p[6];
    function<void(int,int)> pick = [&](int idx, int start){
      if(idx == k){
        bool is_p[6] = {false}; for(int i=0;i<k;i++) is_p[p[i]] = true;
        int fb[6][6], nf[6];
        for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
        uint8_t rows[6];
        function<void(int)> fill = [&](int i){
          if(i == k){
            Basis6 B; B.clear(); for(int r=0;r<k;r++) B.add(rows[r]);
            ALL_SUBS[k].push_back(B); return;
          }
          int lim = 1 << nf[i];
          for(int m=0;m<lim;m++){
            uint8_t r = 1u << p[i];
            for(int j=0;j<nf[i];j++) if(m>>j&1) r |= 1u << fb[i][j];
            rows[i] = r; fill(i+1);
          }
        };
        fill(0); return;
      }
      for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; pick(idx+1, pos-1); }
    };
    pick(0, 5);
  }
}

struct Row64 { uint64_t w[6]; };
static inline int count_act_m(const vector<RawKey>& ks, Mask128 mask){
  uint8_t seen[49] = {0}; int tot = 0;
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    int pq = (ks[i].p-1)*7 + (ks[i].q-1);
    if(seen[pq] < 2){ seen[pq]++; tot++; }
  }
  return tot;
}
static inline void build_D(const vector<RawKey>& ks, Mask128 mask, Basis6& D, Basis6 Df[8]){
  D.clear(); for(int f=1;f<=7;f++) Df[f].clear();
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& k = ks[i];
    for(int c=0;c<3;c++) D.add((uint8_t)k.e[c]);
    for(int f=1;f<=7;f++){
      int inn = -1, cnt = 0;
      for(int c=0;c<3;c++) if(!dot3(f, k.l[c])){ inn = c; cnt++; }
      if(cnt == 1) Df[f].add((uint8_t)k.e[inn]);
    }
  }
}
static inline bool uc1_holds(const Basis6& U, const Basis6& D, const Basis6 Df[8]){
  Basis6 tmp = U; for(int i=0;i<D.r;i++) tmp.add(D.piv[i]);
  if(tmp.r < 6) return false;
  for(int f=1;f<=7;f++){
    Basis6 T = U; for(int i=0;i<Df[f].r;i++) T.add(Df[f].piv[i]);
    for(int i=0;i<U.r;i++){
      uint8_t c = fc(f, U.piv[i]);
      if(c){ for(int j=0;j<3;j++) if(!T.contains(tensA(1<<j, c))) return false; }
    }
  }
  return true;
}

array<uint8_t,3> Lb[18];
static inline uint8_t Lp(const array<uint8_t,3>& L, int p){
  uint8_t r = 0; for(int j=0;j<3;j++) if(p>>j&1) r ^= L[j]; return r;
}
bool NO_UC3 = false, NO_GAMMA = false;

bool t3_check_U(const Basis6& U, const vector<RawKey>& ks, Mask128 init_mask, Mask128 ref_mask, int need){
  Mask128 mask = init_mask;
  while(true){
    if(count_act_m(ks, mask) < need) return false;
    if(!ref_mask.subset_of(mask)) return false;
    Basis6 D, Df[8]; build_D(ks, mask, D, Df);
    if(!(mask == init_mask) && !uc1_holds(U, D, Df)) return false;

    Basis6 pivf[8];
    for(int f=1;f<=7;f++){ pivf[f]=U; for(int i=0;i<Df[f].r;i++) pivf[f].add(Df[f].piv[i]); }
    Row64 piv[378]; int pbit[378]; uint32_t pcomb[378]; int npiv = 0;
    vector<array<uint8_t,3>> SL;
    for(int i=0;i<18;i++){
      Row64 row; memset(&row, 0, sizeof row);
      int bit = 0;
      for(int f=1;f<=7;f++) for(int a : {1,2,4}) for(int p : {1,2,4}){
        uint8_t x = tensA(a, fc(f, Lp(Lb[i], p)));
        if(dot3(f, p)) x ^= Lp(Lb[i], a);
        uint64_t e = pivf[f].red(x);
        int wi = bit >> 6, sh = bit & 63;
        row.w[wi] |= (e << sh);
        if(sh + 6 > 64) row.w[wi+1] |= (e >> (64 - sh));
        bit += 6;
      }
      uint32_t comb = 1u << i;
      for(int pi=0;pi<npiv;pi++){
        int b = pbit[pi];
        if((row.w[b>>6] >> (b&63)) & 1){
          for(int w=0;w<6;w++) row.w[w] ^= piv[pi].w[w];
          comb ^= pcomb[pi];
        }
      }
      int lead = -1;
      for(int w=5;w>=0;w--) if(row.w[w]){ lead = (w<<6) + (63 - __builtin_clzll(row.w[w])); break; }
      if(lead < 0){
        array<uint8_t,3> L = {0,0,0};
        for(int j=0;j<18;j++) if(comb>>j&1) for(int c=0;c<3;c++) L[c] ^= Lb[j][c];
        SL.push_back(L);
      } else { piv[npiv]=row; pbit[npiv]=lead; pcomb[npiv]=comb; npiv++; }
    }
    Mask128 nmask = mask;
    if(!NO_UC3){
      for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
        const auto& k = ks[i];
        Basis12 G; G.clear();
        for(const auto& L : SL) G.add(((uint16_t)U.red(Lp(L, k.p)) << 6) | U.red(Lp(L, k.q)));
        for(uint8_t nu : {1, 2}) G.add(((uint16_t)U.red(tensA(k.p, nu)) << 6) | U.red(tensA(k.q, nu)));
        uint16_t tgt = ((uint16_t)U.red((uint8_t)k.e[0]) << 6) | U.red((uint8_t)k.e[1]);
        int old = G.r; G.add(tgt);
        if(G.r > old) nmask.clr((int)i);
      }
    }
    if(nmask == mask){
      if(NO_GAMMA) return true;
      int rgs = 0; uint8_t gb[2] = {0,0};
      auto addgb = [&](uint8_t v){
        v &= 3; for(int i=0;i<rgs;i++) v = min(v, (uint8_t)(v ^ gb[i]));
        if(v) gb[rgs++] = v;
      };
      for(int f=1;f<=7;f++) for(int i=0;i<U.r;i++) addgb(fc(f, U.piv[i]));
      if(rgs == 2) return true;
      for(const auto& L : SL){
        uint8_t img[8]; for(int p=0;p<8;p++) img[p] = Lp(L, p);
        int one = -1;
        for(int f=1;f<=7;f++) for(int p=1;p<=7;p++){
          uint8_t g = fc(f, img[p]);
          if(!dot3(f, p)) addgb(g);
          else if(one < 0) one = g;
          else addgb(g ^ (uint8_t)one);
        }
        if(rgs == 2) return true;
      }
      return rgs == 2;
    }
    mask = nmask;
  }
}

int main(int argc, char** argv){
  bool use_satzp = true;
  int need = 7;
  for(int i=1;i<argc;i++){
    string a = argv[i];
    if(a == "--no-satzp") use_satzp = false;
    else if(a == "--no-uc3") NO_UC3 = true;
    else if(a == "--no-gamma") NO_GAMMA = true;
    else if(a == "--need" && i+1<argc) need = atoi(argv[++i]);
  }
  build_all_subs();
  int nl = 0;
  for(int j=0;j<3;j++) for(int i=0;i<6;i++){ Lb[nl]={0,0,0}; Lb[nl][j]=1u<<i; nl++; }
  vector<uint8_t> OK_FRANK[6];
  for(int d=0;d<=5;d++){
    OK_FRANK[d].resize(ALL_SUBS[d].size());
    for(size_t i=0;i<ALL_SUBS[d].size();i++) OK_FRANK[d][i] = (frank(ALL_SUBS[d][i]) >= 2) ? 1 : 0;
  }
  struct Pat { int k, v, dU; };
  vector<Pat> PATS;
  for(int k=0;k<=3;k++) for(int v=3;v<=5;v++){
    int dU = 14 - k - 3*v;
    if(dU >= 0 && dU <= 5) PATS.push_back({k, v, dU});
  }
  int np = (int)PATS.size();

  map<pair<int,int>, array<int,3>> tot_td; // (th, delta) -> (uc1_in, satzp, t3_surv)
  map<array<int,5>, int> pat_td;
  int th = 0, dstr = 0, K[3] = {0};
  vector<CapProf> profs;
  string tok;
  while(cin >> tok){
    if(tok == "TYPE"){
      int np_pr; cin >> th >> dstr >> K[0] >> K[1] >> K[2] >> np_pr;
      profs.resize(np_pr);
      for(int i=0;i<np_pr;i++){
        memset(profs[i].cap, 0, sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv, qv, gv; cin >> tv >> qv >> gv;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv;
          for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok == "MASK"){
      int id, mth, mds, n, nr, nv, nk;
      cin >> id >> mth >> mds >> n >> nr >> nv >> nk;
      assert(n == 1);
      vector<array<int,4>> refs(nr);
      for(int i=0;i<nr;i++) cin >> refs[i][0] >> refs[i][1] >> refs[i][2] >> refs[i][3];
      for(int i=0;i<nv;i++){ uint32_t dummy; cin >> dummy; }
      vector<RawKey> keys(nk); Mask128 ref_mask;
      for(int i=0;i<nk;i++){
        int p, q, b, ir;
        cin >> p >> q >> b >> ir >> keys[i].e[0] >> keys[i].e[1] >> keys[i].e[2];
        keys[i].p=p; keys[i].q=q; keys[i].b=b; keys[i].is_ref=ir;
        keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
        for(int c=0;c<3;c++) keys[i].lm[c] = (K[c]>>b&1) ? 0 : coset_k(K[c], b);
        if(ir) ref_mask.set(i);
      }
      auto& st = tot_td[{mth, mds}];
      st[0]++;
      auto maxs = maximal_satzp_selections(K, refs, keys, profs, need, use_satzp);
      if(maxs.empty()) continue;
      st[1]++;
      uint32_t pat_ok = 0;
      for(const auto& sel : maxs){
        if(pat_ok == (1u << np) - 1) break;
        Basis6 D0, Df0[8]; build_D(keys, sel, D0, Df0);
        for(int dU=0;dU<=5;dU++){
          uint32_t need_p = 0;
          for(int pi=0;pi<np;pi++) if(PATS[pi].dU == dU && !(pat_ok>>pi&1)) need_p |= (1u<<pi);
          if(!need_p) continue;
          for(size_t ui=0; ui<ALL_SUBS[dU].size(); ui++){
            if(!need_p) break;
            const auto& U = ALL_SUBS[dU][ui];
            if(!uc1_holds(U, D0, Df0)) continue;
            if(!t3_check_U(U, keys, sel, ref_mask, need)) continue;
            for(int pi=0;pi<np;pi++) if(need_p>>pi&1){
              bool ok = !(PATS[pi].v == 3 && !OK_FRANK[dU][ui]);
              if(ok){ pat_ok |= (1u<<pi); need_p &= ~(1u<<pi); }
            }
          }
        }
      }
      if(pat_ok){
        st[2]++;
        for(int pi=0;pi<np;pi++) if(pat_ok>>pi&1)
          pat_td[{mth, mds, PATS[pi].k, PATS[pi].v, PATS[pi].dU}]++;
      }
    }
  }
  for(const auto& kv : tot_td){
    int mth=kv.first.first, mds=kv.first.second;
    const auto& s = kv.second;
    printf("T3P th=%d delta=%03d uc1_in=%d satzp=%d surv=%d\n", mth, mds, s[0], s[1], s[2]);
    for(const auto& pk : pat_td){
      const auto& a = pk.first;
      if(a[0]==mth && a[1]==mds) printf("  PAT (%d,%d,%d): %d\n", a[2], a[3], a[4], pk.second);
    }
  }
  return 0;
}
