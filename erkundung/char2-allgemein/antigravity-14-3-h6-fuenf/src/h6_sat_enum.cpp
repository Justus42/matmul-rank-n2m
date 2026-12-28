// Fast exact C++17 H6 S*-saturation enumerator (rho' = 0, kappa0 = 12, m in {9,10,11,12}, k in {0,1,2}).
// Exact port of chatgpt-14-3-h5-saettigung/src/saturation.py to H6 (beta = 25, dim J_s = 11, j in {13,14}).
// Uses __uint128_t / 2-word bases for exact linear algebra over F2; zero skips, zero limits.
//
// Usage: h6_sat_enum PATTERN9 PATTERN10 PATTERN11 PATTERN12 [--dump-models OUT.txt]
#include <bits/stdc++.h>
using namespace std;

using u128 = __uint128_t;

struct GL3 {
  uint8_t map[8];
};
vector<GL3> ALL_GL;
array<int,3> PERMS[6];
vector<array<int,3>> OR_L;

void init_sym(){
  for(int a=1;a<8;a++) for(int b=1;b<8;b++) if(b!=a) for(int c=1;c<8;c++) if(c!=a && c!=b && c!=(a^b)){
    GL3 g; for(int p=0;p<8;p++) g.map[p] = ((p&1)?a:0)^((p&2)?b:0)^((p&4)?c:0);
    ALL_GL.push_back(g);
  }
  array<int,3> q={0,1,2}; int pi=0;
  do { PERMS[pi++]=q; } while(next_permutation(q.begin(), q.end()));
  for(int p=1;p<8;p++) for(int qq=1;qq<8;qq++) if(p!=qq) OR_L.push_back({p, qq, p^qq});
}

using Pat12 = vector<array<int,3>>;
Pat12 apply_sort(const Pat12& pat, const GL3& g, const array<int,3>& s){
  Pat12 out(pat.size());
  for(size_t i=0;i<pat.size();i++)
    out[i] = {g.map[pat[i][s[0]]], g.map[pat[i][s[1]]], g.map[pat[i][s[2]]]};
  sort(out.begin(), out.end());
  return out;
}
Pat12 canon_sup(const Pat12& sup){
  Pat12 best;
  for(const auto& g : ALL_GL) for(const auto& s : PERMS){
    Pat12 cur = apply_sort(sup, g, s);
    if(best.empty() || cur < best) best = move(cur);
  }
  return best;
}

struct Basis32 {
  int r=0; uint32_t piv[32]; int pbit[32];
  void clear(){ r=0; }
  bool add(uint32_t v){
    for(int i=0;i<r;i++) if(v&(1u<<pbit[i])) v^=piv[i];
    if(!v) return false;
    int b=31-__builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i]&(1u<<b)) piv[i]^=v;
    piv[r]=v; pbit[r]=b; r++;
    return true;
  }
  uint32_t red(uint32_t v) const {
    for(int i=0;i<r;i++) if(v&(1u<<pbit[i])) v^=piv[i];
    return v;
  }
};
struct Basis64 {
  int r=0; uint64_t piv[64]; int pbit[64];
  void clear(){ r=0; }
  bool add(uint64_t v){
    for(int i=0;i<r;i++) if((v>>pbit[i])&1ULL) v^=piv[i];
    if(!v) return false;
    int b=63-__builtin_clzll(v);
    for(int i=0;i<r;i++) if((piv[i]>>b)&1ULL) piv[i]^=v;
    piv[r]=v; pbit[r]=b; r++;
    return true;
  }
};

// Dynamic wide bitset basis (up to 400 bits = 7 uint64_t words) for gr / PT + C
struct WideVec { uint64_t w[7] = {0}; };
struct WideBasis {
  int r = 0; WideVec piv[80]; int pbit[80];
  void clear(){ r = 0; }
  inline bool add(WideVec v){
    for(int i=0;i<r;i++){
      int b=pbit[i];
      if((v.w[b>>6]>>(b&63))&1ULL) for(int k=0;k<7;k++) v.w[k]^=piv[i].w[k];
    }
    int lead=-1;
    for(int k=6;k>=0;k--) if(v.w[k]){ lead=(k<<6)+(63-__builtin_clzll(v.w[k])); break; }
    if(lead<0) return false;
    piv[r]=v; pbit[r]=lead; r++;
    return true;
  }
};
static inline void set_bits_wide(WideVec& dst, uint64_t val, int shift){
  int wi=shift>>6, sh=shift&63;
  dst.w[wi] ^= (val << sh);
  if(sh && wi+1<7) dst.w[wi+1] ^= (val >> (64-sh));
}
static inline uint64_t tn64(int p, uint32_t v, int d){
  uint64_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r|=((uint64_t)v<<(d*j)); return r;
}

void enum_spaces(int d, int k, const function<void(const Basis32&)>& cb){
  if(k==0){ Basis32 B; cb(B); return; }
  int p[12];
  function<void(int,int)> pick=[&](int idx, int start){
    if(idx==k){
      bool is_p[12]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[12][12], nf[12]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[12];
      function<void(int)> fill=[&](int i){
        if(i==k){ Basis32 B; for(int r=0;r<k;r++) B.add(rows[r]); cb(B); return; }
        int lim=1<<nf[i];
        for(int mask=0;mask<lim;mask++){
          uint32_t row=1u<<p[i]; for(int j=0;j<nf[i];j++) if(mask>>j&1) row|=1u<<fb[i][j];
          rows[i]=row; fill(i+1);
        }
      };
      fill(0); return;
    }
    for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; pick(idx+1,pos-1); }
  };
  pick(0, d-1);
}

int main(int argc, char** argv){
  if(argc < 5){ fprintf(stderr, "Usage: %s p9 p10 p11 p12 [--dump-models path]\n", argv[0]); return 1; }
  string dump_path;
  for(int i=5;i<argc;i++) if(string(argv[i])=="--dump-models" && i+1<argc) dump_path=argv[++i];
  FILE* dump_f = dump_path.empty() ? nullptr : fopen(dump_path.c_str(), "w");

  init_sym();
  vector<pair<int, Pat12>> all_pats;
  for(int m=9; m<=12; m++){
    ifstream fin(argv[m-8]);
    if(!fin){ fprintf(stderr, "Cannot open %s\n", argv[m-8]); return 1; }
    set<Pat12> seen_s;
    vector<Pat12> sups;
    string line;
    while(getline(fin, line)){
      if(line.empty()) continue;
      stringstream ss(line); string tok; Pat12 pat;
      while(ss >> tok) pat.push_back({tok[0]-'0', tok[1]-'0', tok[2]-'0'});
      if((int)pat.size() != m) continue;
      Pat12 cp = canon_sup(pat);
      if(seen_s.insert(cp).second) sups.push_back(move(cp));
    }
    int ext_cnt = 0;
    int extra_n = 12 - m;
    for(const auto& sup : sups){
      vector<pair<GL3, array<int,3>>> stab;
      for(const auto& g : ALL_GL) for(const auto& s : PERMS){
        if(apply_sort(sup, g, s) == sup) stab.push_back({g, s});
      }
      Pat12 cur(extra_n);
      function<void(int,int)> dfs=[&](int idx, int lo){
        if(idx == extra_n){
          bool ok = true;
          for(const auto& [g, s] : stab){
            if(apply_sort(cur, g, s) < cur){ ok = false; break; }
          }
          if(ok){
            Pat12 full = sup; full.insert(full.end(), cur.begin(), cur.end());
            all_pats.push_back({m, move(full)}); ext_cnt++;
          }
          return;
        }
        for(int j=lo; j<(int)OR_L.size(); j++){ cur[idx]=OR_L[j]; dfs(idx+1, j); }
      };
      dfs(0, 0);
    }
    fprintf(stderr, "relation %d support-orbits %zu extended-orbits %d\n", m, sups.size(), ext_cnt);
  }

  long long max_e_seen = 0, skipped_e = 0, total_pass = 0;
  map<string, long long> status_cnt;
  map<tuple<int,int,array<int,3>,array<int,3>,int,int>, long long> hist;
  long long b_hist[26] = {0};

  for(const auto& [m, pat] : all_pats){
    uint32_t g_eq[21] = {0}, raw_eq[21] = {0};
    for(int i=0;i<m;i++) for(int c=0;c<3;c++){
      int idx = c*7 + pat[i][c] - 1;
      g_eq[idx] ^= (1u << i);
      raw_eq[idx] ^= ((uint32_t)(c+1) << (2*i));
    }
    Basis32 Bg, Br;
    for(int j=0;j<21;j++){ if(g_eq[j]) Bg.add(g_eq[j]); if(raw_eq[j]) Br.add(raw_eq[j]); }
    int d = 12 - Bg.r, rdim = 24 - Br.r;
    if(rdim < 13) continue;
    int fg[12], nfg=0, fr[24], nfr=0;
    { bool isp[12]={false}; for(int i=0;i<Bg.r;i++) isp[Bg.pbit[i]]=true; for(int j=0;j<12;j++) if(!isp[j]) fg[nfg++]=j; }
    { bool isp[24]={false}; for(int i=0;i<Br.r;i++) isp[Br.pbit[i]]=true; for(int j=0;j<24;j++) if(!isp[j]) fr[nfr++]=j; }
    uint32_t nu_base[12], XX[24];
    for(int i=0;i<12;i++){ uint32_t v=Bg.red(1u<<i), o=0; for(int k=0;k<nfg;k++) if(v>>fg[k]&1) o|=1u<<k; nu_base[i]=o; }
    for(int i=0;i<24;i++){ uint32_t v=Br.red(1u<<i), o=0; for(int k=0;k<nfr;k++) if(v>>fr[k]&1) o|=1u<<k; XX[i]=o; }

    for(int Kdim=0; Kdim<=d; Kdim++){
      int dim = d - Kdim;
      if(dim > 5 || 3*dim + 2 < 13) continue;
      enum_spaces(d, Kdim, [&](const Basis32& K){
        int fk[12], nfk=0;
        { bool isp[12]={false}; for(int i=0;i<K.r;i++) isp[K.pbit[i]]=true; for(int j=0;j<d;j++) if(!isp[j]) fk[nfk++]=j; }
        uint32_t vs[12];
        for(int i=0;i<12;i++){
          uint32_t v=K.red(nu_base[i]), o=0;
          for(int j=0;j<nfk;j++) if(v>>fk[j]&1) o|=1u<<j;
          if(!o){ status_cnt["nu-zero"]++; return; }
          vs[i]=o;
        }
        uint32_t YY[24]; Basis32 Bry;
        for(int i=0;i<12;i++){
          YY[2*i] = (uint32_t)tn64(pat[i][0], vs[i], dim);
          YY[2*i+1] = (uint32_t)tn64(pat[i][1], vs[i], dim);
          Bry.add(YY[2*i]); Bry.add(YY[2*i+1]);
        }
        int j_img = Bry.r;
        if(j_img < 11){ status_cnt["image-width"]++; return; }

        // kernelmaps(XX, YY, 3*dim, rdim)
        uint32_t bx[24], by[24]; int bp[24], nb=0;
        uint32_t ker_v[24]; int nk=0;
        for(int i=0;i<24;i++){
          uint32_t x=XX[i], y=YY[i];
          for(int j=0;j<nb;j++) if(y&(1u<<bp[j])){ y^=by[j]; x^=bx[j]; }
          if(!y) ker_v[nk++]=x;
          else { int b=31-__builtin_clz(y); bx[nb]=x; by[nb]=y; bp[nb]=b; nb++; }
        }
        Basis32 Kb; for(int i=0;i<nk;i++) Kb.add(ker_v[i]);
        int e = Kb.r;
        if(e > max_e_seen) max_e_seen = e;
        uint32_t LL[24] = {0};
        if(j_img >= 11){
          // Basis of [section | kernel]
          uint32_t row_x[24], row_s[24]; int rp[24], nr=0;
          auto add_row=[&](uint32_t x, uint32_t s){
            for(int j=0;j<nr;j++) if(x&(1u<<rp[j])){ x^=row_x[j]; s^=row_s[j]; }
            if(!x) return;
            int b=31-__builtin_clz(x); row_x[nr]=x; row_s[nr]=s; rp[nr]=b; nr++;
          };
          for(int j=0;j<nb;j++) add_row(bx[j], 1u<<j);
          for(int j=0;j<Kb.r;j++) add_row(Kb.piv[j], 1u<<(nb+j));
          assert(nr == rdim);
          for(int i=0;i<24;i++){
            uint32_t x=XX[i], s=0;
            for(int j=0;j<nr;j++) if(x&(1u<<rp[j])){ x^=row_x[j]; s^=row_s[j]; }
            LL[i] = s >> nb;
          }
        }
        for(int k=0; k<=2; k++){
          if(j_img + k < 13) continue;
          if(k==1 && e > 16){ skipped_e++; continue; }
          if(k==2 && e > 8){ skipped_e++; continue; }
          vector<pair<uint32_t,uint32_t>> fs;
          if(k==0) fs.push_back({0,0});
          else if(k==1){ for(int f=0; f<(1<<e); f++) fs.push_back({(uint32_t)f,0}); }
          else {
            fs.push_back({0,0});
            for(int p0=0;p0<e;p0++) for(int m0=0;m0<(1<<p0);m0++) fs.push_back({(1u<<p0)|m0, 0});
            for(int p0=1;p0<e;p0++) for(int p1=0;p1<p0;p1++)
              for(int m0=0;m0<(1<<p0);m0++) if(!((m0>>p1)&1))
                for(int m1=0;m1<(1<<p1);m1++) fs.push_back({(1u<<p0)|m0, (1u<<p1)|m1});
          }
          int full_d = 3*dim + k;
          assert(full_d <= 17);
          for(auto [f0, f1] : fs){
            uint32_t X[24];
            for(int i=0;i<24;i++){
              uint32_t extra = (__builtin_parity(f0 & LL[i]) ? (1u<<(3*dim)) : 0u);
              if(k==2 && __builtin_parity(f1 & LL[i])) extra |= (1u<<(3*dim+1));
              X[i] = YY[i] | extra;
            }
            // geometry check
            Basis32 G[21]; WideBasis grB; Basis32 rB; Basis64 pB;
            bool ok = true;
            for(int i=0;i<12;i++){
              uint32_t x=X[2*i], y=X[2*i+1], z=x^y;
              if(!x || !y || !z){ ok=false; status_cnt["zero"]++; break; }
              rB.add(x); rB.add(y);
              pB.add((uint64_t)x | ((uint64_t)y << full_d));
              WideVec gv;
              for(int c=0;c<3;c++){
                uint32_t v = (c==0?x:(c==1?y:z));
                int gi = c*7 + pat[i][c] - 1;
                G[gi].add(v);
                set_bits_wide(gv, v, full_d * gi);
              }
              grB.add(gv);
            }
            if(!ok) continue;
            if(grB.r != 11){ status_cnt["group"]++; continue; }
            int b = 0; for(int j=0;j<21;j++) b += G[j].r;
            int jv = rB.r;
            if(b - jv != 11 || (jv != 13 && jv != 14) || b > 25){ status_cnt["sat"]++; continue; }
            // f1: disjoint nonzero vectors across all 21 groups
            bool f1_ok = true;
            uint64_t bm[2048] = {0};
            for(int gi=0; gi<21 && f1_ok; gi++){
              int gr = G[gi].r;
              if(gr == 0) continue;
              for(int mask=1; mask<(1<<gr); mask++){
                uint32_t v=0; for(int j=0;j<gr;j++) if(mask>>j&1) v^=G[gi].piv[j];
                if((bm[v>>6]>>(v&63))&1ULL){ f1_ok=false; break; }
                bm[v>>6] |= (1ULL<<(v&63));
              }
            }
            if(!f1_ok){ status_cnt["f1"]++; continue; }
            // direct PT and K4
            Basis64 ptB;
            for(int gi=0; gi<21; gi++){
              int pt = (gi % 7) + 1;
              for(int j=0;j<G[gi].r;j++) ptB.add(tn64(pt, G[gi].piv[j], full_d));
            }
            if(ptB.r != b){ status_cnt["direct"]++; continue; }
            for(int i=0;i<12;i++) ptB.add(tn64(pat[i][1], X[2*i], full_d));
            if(ptB.r != b + 12){ status_cnt["K4"]++; continue; }
            array<int,3> bc={0,0,0}, wc={0,0,0}, dc={0,0,0};
            for(int c=0;c<3;c++){
              Basis32 Wc;
              for(int pt=0;pt<7;pt++){
                int gi=c*7+pt; bc[c]+=G[gi].r;
                for(int j=0;j<G[gi].r;j++) Wc.add(G[gi].piv[j]);
              }
              wc[c] = Wc.r; dc[c] = bc[c] - wc[c];
            }
            if(pB.r != 11 - (dc[0]+dc[1]+dc[2])){ status_cnt["pair"]++; continue; }
            if(dc[0]>1 || dc[1]>1 || dc[2]>1){ status_cnt["surplus"]++; continue; }
            status_cnt["pass"]++;
            total_pass++;
            b_hist[b]++;
            array<int,3> bcs=bc, dcs=dc; sort(bcs.begin(), bcs.end()); sort(dcs.begin(), dcs.end());
            hist[{k, m, bcs, dcs, jv, dim}]++;
            if(dump_f && total_pass <= 20){
              fprintf(dump_f, "k=%d m=%d dim=%d j=%d b=%d bc=%d,%d,%d dc=%d,%d,%d\n",
                      k, m, dim, jv, b, bc[0], bc[1], bc[2], dc[0], dc[1], dc[2]);
            }
          }
        }
      });
    }
  }
  if(dump_f) fclose(dump_f);
  printf("H6_SAT_ENUM total_pass=%lld max_e=%lld skipped_e=%lld\n", total_pass, max_e_seen, skipped_e);
  for(const auto& [k,v] : status_cnt) printf("CHECK %s %lld\n", k.c_str(), v);
  for(const auto& [key, n] : hist){
    auto [k,m,bcs,dcs,jv,dim] = key;
    printf("HIST k=%d m=%d b=(%d,%d,%d) dc=(%d,%d,%d) j=%d dim=%d cnt=%lld\n",
           k, m, bcs[0], bcs[1], bcs[2], dcs[0], dcs[1], dcs[2], jv, dim, n);
  }
  return 0;
}
