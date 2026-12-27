// Fast C++ T1 + Satz P (transversal point laws) checker for non-binary H6 masks
// at u = 1 and u = 2, with updated bounds kappa0max = (11, 12, 14, 12).
//
// Satz P (exact necessary conditions for any active Omega set with references):
//   In any colour c with K_c = {0}:
//   (P-a) t_c = 1, Q_c = {0, b}: the two transversal labels {b1, b2} = {1,2,3}\{b}
//         must occupy the same single point q whenever both are used (q1 = q2).
//   (P-b) t_c = 1, Q_c = {0}: each active label a in {1,2,3} uses one point q_a;
//         any two used labels have q_a != q_b, and if all three are used then
//         q_1 ^ q_2 ^ q_3 = 0.
//   (P-c) t_c = 2, Q_c = {0}: all used labels share a single point q_1 = q_2 = q_3.
//   (P-d) gap_c = 0 (beta_c = w_c), t_c = 1, Q_c = {0, b}: if both b1 and b2 are
//         used at their common point q and b uses two distinct points {p1, p2},
//         then q in {p1, p2} (in particular q = p1 ^ p2 is impossible).
//   (P-e) gap_c = 0, t_c = 0, Q_c = D: if all three labels 1, 2, 3 each use two
//         distinct points {p_a, p_a'} with differences r_a = p_a ^ p_a', then
//         r_1 = r_2 = r_3 =: r, and the three cosets of p_a mod <r> are either
//         all equal or all distinct (never 2+1).
//
// Options:
//   --no-satzp   disable Satz P (reproduce plain T1 with KNEW)
//   --k13-rho1   use old rho'=1 bound kappa0max=13 (diagnostic)
//   --false-pa   negate (P-a) check q1==q2 -> q1!=q2 (counter-test)
//   --dump       print surviving mask IDs (id th n m_new d0d1d2) instead of summary
#include <bits/stdc++.h>
using namespace std;

int coset(int K, int a){
  int best=a;
  for(int x=0;x<4;x++) if((K>>x&1) && (a^x)<best) best=a^x;
  return best;
}

struct CapProf {
  uint8_t cap[3][4];
  uint8_t t[3];
  uint8_t Q[3];
  uint8_t g0[3];
  int rcls;
};
struct Key { uint8_t p, q, b, l[3], lm[3]; };
struct Cons { int c, lm, cp; uint8_t forced, avail; int r; };

bool USE_SATZP = true;
bool FALSE_PA = false;

static inline int count_usable(const Key* keys, int nk, const uint8_t allowed_mask[3][4],
                               uint8_t ref_mask[3][4]){
  // Check references still allowed
  for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++){
    if((ref_mask[c][lm] & allowed_mask[c][lm]) != ref_mask[c][lm]) return -1;
  }
  int tot = 0; uint8_t seen[49] = {0};
  for(int i=0;i<nk;i++){
    const Key&k = keys[i];
    bool ok = true;
    for(int c=0;c<3;c++){
      if(k.lm[c] == 0) continue;
      if(!(allowed_mask[c][k.lm[c]] & (1<<(k.l[c]-1)))){ ok=false; break; }
    }
    if(ok){
      int pq = (k.p-1)*7 + (k.q-1);
      if(seen[pq] < 2){ seen[pq]++; tot++; }
    }
  }
  return tot;
}

// Recursively apply Satz P branching on optional labels / (P-d) point drops.
bool check_satzp_rec(int c, const int K[3], const CapProf& pr, const Key* keys, int nk,
                     const uint8_t place[3][4], uint8_t ref_mask[3][4], int need){
  if(c == 3){
    return count_usable(keys, nk, place, ref_mask) >= need;
  }
  if(!USE_SATZP || K[c] != 1){
    return check_satzp_rec(c+1, K, pr, keys, nk, place, ref_mask, need);
  }
  auto pt_of = [](uint8_t m) -> int {
    return m ? (__builtin_ctz(m) + 1) : 0;
  };
  auto try_with = [&](const uint8_t np[3][4]) -> bool {
    return check_satzp_rec(c+1, K, pr, keys, nk, np, ref_mask, need);
  };
  auto drop_label = [&](int lb, uint8_t np[3][4]) -> bool {
    // Drop all keys with label lb in colour c if lb is not referenced
    // We encode this by setting np[c][lb] = 0; wait: verify no ref has label lb in colour c
    if(ref_mask[c][lb]) return false;
    memcpy(np, place, 12);
    np[c][lb] = 0;
    return true;
  };
  int tc = pr.t[c], Qc = pr.Q[c], g0 = pr.g0[c];
  int qpop = __builtin_popcount(Qc);

  if(tc == 1 && qpop == 2){
    // (P-a) and (P-d)
    int b = 0;
    for(int x=1;x<=3;x++) if(Qc>>x&1) b = x;
    int b1 = (b==1?2:1), b2 = (b==3?2:3);
    int q1 = pt_of(place[c][b1]), q2 = pt_of(place[c][b2]);
    if(q1 && q2){
      bool bad_pa = FALSE_PA ? (q1 == q2) : (q1 != q2);
      if(bad_pa){
        uint8_t np[3][4];
        if(drop_label(b1, np) && try_with(np)) return true;
        if(drop_label(b2, np) && try_with(np)) return true;
        return false;
      }
      // q1 == q2 == q: check (P-d) if gap_c == 0
      if(g0 && !FALSE_PA){
        uint8_t mb = place[c][b];
        int pc = __builtin_popcount(mb);
        if(pc == 2 && !(mb & (1<<(q1-1)))){
          // Cannot use both points of b together with both b1 and b2
          uint8_t np[3][4];
          if(drop_label(b1, np) && try_with(np)) return true;
          if(drop_label(b2, np) && try_with(np)) return true;
          // Or keep b1, b2 and drop one of the two points in mb
          int bits[2], nb=0;
          for(int x=0;x<7;x++) if(mb>>x&1) bits[nb++]=x;
          for(int i=0;i<2;i++){
            uint8_t nm = mb & ~(1<<bits[i]);
            if((ref_mask[c][b] & nm) == ref_mask[c][b]){
              memcpy(np, place, 12); np[c][b] = nm;
              if(try_with(np)) return true;
            }
          }
          return false;
        }
      }
    }
    return check_satzp_rec(c+1, K, pr, keys, nk, place, ref_mask, need);
  }
  if(tc == 1 && qpop == 1){
    // (P-b): all used labels have distinct points; if all 3 used, q1^q2^q3 == 0
    int q[4] = {0, pt_of(place[c][1]), pt_of(place[c][2]), pt_of(place[c][3])};
    bool ok = true;
    if(q[1] && q[2] && q[1] == q[2]) ok = false;
    if(q[1] && q[3] && q[1] == q[3]) ok = false;
    if(q[2] && q[3] && q[2] == q[3]) ok = false;
    if(q[1] && q[2] && q[3] && (q[1]^q[2]^q[3]) != 0) ok = false;
    if(!ok){
      uint8_t np[3][4];
      for(int lb=1;lb<=3;lb++){
        if(q[lb] && drop_label(lb, np)){
          // re-check colour c with lb dropped
          if(check_satzp_rec(c, K, pr, keys, nk, np, ref_mask, need)) return true;
        }
      }
      return false;
    }
    return check_satzp_rec(c+1, K, pr, keys, nk, place, ref_mask, need);
  }
  if(tc == 2 && qpop == 1){
    // (P-c): all used labels share one point
    int q[4] = {0, pt_of(place[c][1]), pt_of(place[c][2]), pt_of(place[c][3])};
    int refq = 0; bool ok = true;
    for(int lb=1;lb<=3;lb++) if(q[lb]){
      if(!refq) refq = q[lb];
      else if(q[lb] != refq) ok = false;
    }
    if(!ok){
      uint8_t np[3][4];
      for(int lb=1;lb<=3;lb++){
        if(q[lb] && drop_label(lb, np)){
          if(check_satzp_rec(c, K, pr, keys, nk, np, ref_mask, need)) return true;
        }
      }
      return false;
    }
    return check_satzp_rec(c+1, K, pr, keys, nk, place, ref_mask, need);
  }
  if(tc == 0 && qpop == 4 && g0){
    // (P-e): if all 3 labels have exactly 2 points {p_a, p_a'}, check differences r_a
    // Note: dropping a point from any label is valid (conservative if a label isn't actually using both points)
    int cnt[4]; uint8_t ms[4];
    bool all2 = true;
    for(int lb=1;lb<=3;lb++){
      ms[lb] = place[c][lb];
      cnt[lb] = __builtin_popcount(ms[lb]);
      if(cnt[lb] != 2) all2 = false;
    }
    if(all2){
      int r[4], p0[4];
      for(int lb=1;lb<=3;lb++){
        int a = __builtin_ctz(ms[lb]);
        int b = __builtin_ctz(ms[lb] & ~(1<<a));
        p0[lb] = a + 1;
        r[lb] = (a + 1) ^ (b + 1);
      }
      bool ok = (r[1] == r[2] && r[2] == r[3]);
      if(ok){
        int rr = r[1];
        auto cos_r = [&](int p){ return min(p, p^rr); };
        int c1 = cos_r(p0[1]), c2 = cos_r(p0[2]), c3 = cos_r(p0[3]);
        int ndist = (c1!=c2) + (c1!=c3) + (c2!=c3);
        // Either all equal (ndist==0) or all distinct (ndist==3), never 2+1 (ndist==2)
        if(ndist == 2) ok = false;
      }
      if(!ok){
        // Must drop at least one point from at least one label (if not forced by refs)
        uint8_t np[3][4];
        for(int lb=1;lb<=3;lb++){
          int bits[2], nb=0;
          for(int x=0;x<7;x++) if(ms[lb]>>x&1) bits[nb++]=x;
          for(int i=0;i<2;i++){
            uint8_t nm = ms[lb] & ~(1<<bits[i]);
            if((ref_mask[c][lb] & nm) == ref_mask[c][lb]){
              memcpy(np, place, 12); np[c][lb] = nm;
              if(check_satzp_rec(c, K, pr, keys, nk, np, ref_mask, need)) return true;
            }
          }
        }
        return false;
      }
    }
  }
  return check_satzp_rec(c+1, K, pr, keys, nk, place, ref_mask, need);
}

// Fast partial upper bound: keys compatible with currently placed masks
// (unset masks are 0x7F so they accept everything).
static inline int count_usable_fast(const Key* keys, int nk, const uint8_t place[3][4]){
  int tot = 0; uint8_t seen[49] = {0};
  for(int i=0;i<nk;i++){
    const Key&k = keys[i];
    bool ok = true;
    for(int c=0;c<3;c++){
      if(k.lm[c] == 0) continue;
      if(!(place[c][k.lm[c]] & (1<<(k.l[c]-1)))){ ok=false; break; }
    }
    if(ok){
      int pq = (k.p-1)*7 + (k.q-1);
      if(seen[pq] < 2){ seen[pq]++; tot++; }
    }
  }
  return tot;
}

bool dfs_cons(int idx, int ncons, const Cons* cons, uint8_t place[3][4],
              const int K[3], const CapProf& pr, const Key* keys, int nk,
              uint8_t ref_mask[3][4], int need){
  if(idx == ncons){
    return check_satzp_rec(0, K, pr, keys, nk, place, ref_mask, need);
  }
  // Exact upper bound: if even with all remaining constraints unconstrained we
  // cannot reach `need`, prune immediately.
  if(idx > 0 && count_usable_fast(keys, nk, place) < need) return false;
  // Early check on any colour whose constraints are already all fixed
  // (or partial (P-a)/(P-b)/(P-c) when unreferenced labels can't save it).
  const Cons&cn = cons[idx];
  int av[7], nav=0;
  for(int b=0;b<7;b++) if(cn.avail>>b&1) av[nav++]=b;
  int r = cn.r;
  if(r == 0){
    place[cn.c][cn.lm] = cn.forced;
    bool res = dfs_cons(idx+1, ncons, cons, place, K, pr, keys, nk, ref_mask, need);
    place[cn.c][cn.lm] = 0x7F;
    return res;
  }
  int comb = (1<<r) - 1, lim = 1<<nav;
  while(comb < lim){
    uint8_t mask = cn.forced;
    for(int i=0;i<nav;i++) if(comb>>i&1) mask |= (1<<av[i]);
    place[cn.c][cn.lm] = mask;
    if(dfs_cons(idx+1, ncons, cons, place, K, pr, keys, nk, ref_mask, need)){
      place[cn.c][cn.lm] = 0x7F;
      return true;
    }
    int c0 = comb & -comb, r0 = comb + c0;
    comb = (((r0 ^ comb) >> 2) / c0) | r0;
  }
  place[cn.c][cn.lm] = 0x7F;
  return false;
}

bool max_active_satzp(const int K[3], const vector<array<int,4>>& refs,
                      const vector<array<int,3>>& rawkeys, const CapProf& pr, int need){
  uint8_t forced[3][4] = {{0}}, rel[3][4] = {{0}};
  for(auto&rf : refs){
    int a = rf[0], l[3] = {rf[1], rf[2], rf[3]};
    bool isY = (l[0]==0 || l[1]==0 || l[2]==0 || l[0]==l[1]);
    for(int c=0;c<3;c++){
      if(isY){ if(l[c]) forced[c][coset(K[c], a)] |= (1<<(l[c]-1)); }
      else { if(!(K[c]>>a&1)) forced[c][coset(K[c], a)] |= (1<<(l[c]-1)); }
    }
  }
  for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++) if(pr.cap[c][lm]){
    if(__builtin_popcount(forced[c][lm]) > pr.cap[c][lm]) return false;
  }
  // Quick reference-only check for (P-a), (P-b), (P-c) before DFS
  if(USE_SATZP){
    for(int c=0;c<3;c++) if(K[c]==1 && pr.t[c]>0){
      int qpop = __builtin_popcount(pr.Q[c]);
      int q[4] = {0,0,0,0};
      for(int lb=1;lb<=3;lb++) if(forced[c][lb]) q[lb] = __builtin_ctz(forced[c][lb]) + 1;
      if(pr.t[c]==1 && qpop==2){
        int b=0; for(int x=1;x<=3;x++) if(pr.Q[c]>>x&1) b=x;
        int b1=(b==1?2:1), b2=(b==3?2:3);
        if(q[b1] && q[b2]){
          if(FALSE_PA ? (q[b1]==q[b2]) : (q[b1]!=q[b2])) return false;
        }
      } else if(pr.t[c]==1 && qpop==1){
        if(q[1] && q[2] && q[1]==q[2]) return false;
        if(q[1] && q[3] && q[1]==q[3]) return false;
        if(q[2] && q[3] && q[2]==q[3]) return false;
        if(q[1] && q[2] && q[3] && (q[1]^q[2]^q[3])!=0) return false;
      } else if(pr.t[c]==2 && qpop==1){
        int refq=0;
        for(int lb=1;lb<=3;lb++) if(q[lb]){ if(!refq) refq=q[lb]; else if(q[lb]!=refq) return false; }
      }
    }
  }
  Key keys[128]; int nk = rawkeys.size();
  for(int i=0;i<nk;i++){
    int p=rawkeys[i][0], q=rawkeys[i][1], b=rawkeys[i][2];
    keys[i].p=p; keys[i].q=q; keys[i].b=b;
    keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
    for(int c=0;c<3;c++){
      if(K[c]>>b&1) keys[i].lm[c]=0;
      else { int lm=coset(K[c], b); keys[i].lm[c]=lm; rel[c][lm] |= (1<<(keys[i].l[c]-1)); }
    }
  }
  Cons cons[9]; int ncons=0;
  uint8_t place[3][4];
  for(int c=0;c<3;c++) for(int lm=0;lm<4;lm++) place[c][lm] = 0x7F;
  for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++){
    int cp = pr.cap[c][lm];
    if(cp==0 || cp>=7) continue;
    uint8_t f = forced[c][lm], av = rel[c][lm] & ~f;
    int fc = __builtin_popcount(f), ac = __builtin_popcount(av);
    int r = min(cp - fc, ac); if(r<0) r=0;
    if(r == ac){ place[c][lm] = f | av; continue; }
    cons[ncons++] = {c, lm, cp, f, av, r};
  }
  // Immediately check fixed constraints upper bound
  if(count_usable_fast(keys, nk, place) < need) return false;
  sort(cons, cons+ncons, [](const Cons&a, const Cons&b){
    // Prefer tighter constraints (smaller combination count, and cap==1 first)
    auto ncomb=[](int n,int r){int x=1;for(int i=0;i<r;i++)x=x*(n-i)/(i+1);return x;};
    return ncomb(__builtin_popcount(a.avail), a.r) < ncomb(__builtin_popcount(b.avail), b.r);
  });
  return dfs_cons(0, ncons, cons, place, K, pr, keys, nk, forced, need);
}

int main(int argc, char** argv){
  int KOLD[4] = {11, 13, 14, 12};
  int KNEW[4] = {11, 12, 14, 12};
  bool DUMP = false;
  string DUMP_FILE;
  for(int i=1;i<argc;i++){
    string a = argv[i];
    if(a == "--no-satzp") USE_SATZP = false;
    else if(a == "--k13-rho1") KNEW[1] = 13;
    else if(a == "--false-pa") FALSE_PA = true;
    else if(a == "--dump") DUMP = true;
    else if(a == "--dump-file" && i+1<argc) DUMP_FILE = argv[++i];
  }
  FILE* dfp = nullptr;
  if(!DUMP_FILE.empty()){
    dfp = fopen(DUMP_FILE.c_str(), "w");
    if(!dfp){ perror("fopen dump-file"); return 1; }
  }
  int u=0, th=0, d[3]={0}, K[3]={0}, O=0;
  vector<CapProf> profs;
  map<array<int,4>, int> stats;
  map<array<int,4>, int> by_rcls;
  map<array<int,5>, int> by_delta;
  string tok; int id = 0;
  while(cin >> tok){
    if(tok == "TYPE"){
      cin >> u >> th >> d[0] >> d[1] >> d[2] >> K[0] >> K[1] >> K[2];
      O = 17 + u;
      int np; cin >> np; profs.resize(np);
      for(int i=0;i<np;i++){
        memset(profs[i].cap, 0, sizeof profs[i].cap);
        cin >> profs[i].rcls;
        for(int c=0;c<3;c++){
          int tv, qv, gv; cin >> tv >> qv >> gv;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv;
          for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok == "MASK"){
      int n, old_ok, nr, nk; cin >> n >> old_ok >> nr;
      vector<array<int,4>> refs(nr);
      for(int i=0;i<nr;i++) cin >> refs[i][0] >> refs[i][1] >> refs[i][2] >> refs[i][3];
      cin >> nk;
      vector<array<int,3>> keys(nk);
      for(int i=0;i<nk;i++) cin >> keys[i][0] >> keys[i][1] >> keys[i][2];
      int m_old = 0, m_new = 0;
      for(auto&pr : profs){
        int bit = 1 << pr.rcls;
        if(!(m_old & bit)){
          // old = plain T1 with KOLD=(11,13,14,12)
          bool saved = USE_SATZP; USE_SATZP = false;
          if(max_active_satzp(K, refs, keys, pr, O - KOLD[pr.rcls])) m_old |= bit;
          USE_SATZP = saved;
        }
        if(!(m_new & bit)){
          if(max_active_satzp(K, refs, keys, pr, O - KNEW[pr.rcls])) m_new |= bit;
        }
      }
      if(DUMP){
        if(m_new) printf("%d %d %d %d %d%d%d\n", id, th, n, m_new, d[0], d[1], d[2]);
      } else {
        if(dfp && m_new) fprintf(dfp, "%d %d %d %d %d%d%d\n", id, th, n, m_new, d[0], d[1], d[2]);
        stats[{th, n, m_old ? 1 : 0, m_new ? 1 : 0}]++;
        by_rcls[{th, n, m_old, m_new}]++;
        if(m_new) by_delta[{th, d[0]*100+d[1]*10+d[2], n, m_new, 1}]++;
      }
      id++;
    }
  }
  if(dfp) fclose(dfp);
  if(!DUMP){
    for(auto&kv : stats){
      auto&k = kv.first;
      printf("T1P u=%d th=%d n=%d prev=%d new=%d masks=%d\n", u, k[0], k[1], k[2], k[3], kv.second);
    }
    for(auto&kv : by_rcls){
      auto&k = kv.first;
      printf("RCLS u=%d th=%d n=%d mprev=%d mnew=%d masks=%d\n", u, k[0], k[1], k[2], k[3], kv.second);
    }
    for(auto&kv : by_delta){
      auto&k = kv.first;
      printf("DELT u=%d th=%d delta=%03d n=%d mnew=%d masks=%d\n", u, k[0], k[1], k[2], k[3], kv.second);
    }
  }
  return 0;
}
