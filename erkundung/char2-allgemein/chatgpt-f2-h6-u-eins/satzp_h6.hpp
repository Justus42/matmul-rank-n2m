#pragma once
// Shared exact Satz P (P-a..P-e) maximal-selection collector for H6 (u = 0 and u = 1).
// Supports per-colour gap_c <= 1 guard (gl1[c]) and per-profile (need, rho).
// Uses strict Pareto domination: (m1, need1) is dominated by (m2, need2) iff
// m1 <= m2 AND need2 <= need1.
#include <bits/stdc++.h>
using namespace std;

static inline int coset_k(int K, int a){
  int best = a;
  for(int x=0;x<4;x++) if((K>>x&1) && (a^x)<best) best = a^x;
  return best;
}

struct Mask128 {
  uint64_t lo = 0, hi = 0;
  inline void set(int i){ if(i < 64) lo |= (1ULL << i); else hi |= (1ULL << (i - 64)); }
  inline void clr(int i){ if(i < 64) lo &= ~(1ULL << i); else hi &= ~(1ULL << (i - 64)); }
  inline bool get(int i) const { return (i < 64) ? ((lo >> i) & 1) : ((hi >> (i - 64)) & 1); }
  inline bool operator<(const Mask128& o) const { return lo != o.lo ? lo < o.lo : hi < o.hi; }
  inline bool operator==(const Mask128& o) const { return lo == o.lo && hi == o.hi; }
  inline bool subset_of(const Mask128& o) const { return (lo & o.lo) == lo && (hi & o.hi) == hi; }
  inline int popcount() const { return __builtin_popcountll(lo) + __builtin_popcountll(hi); }
};

struct CapProf {
  int need, rho;
  uint8_t cap[3][4];
  uint8_t t[3], Q[3], g0[3], gl1[3];
};

struct RawKey {
  uint8_t p, q, b, is_ref;
  uint8_t l[3], lm[3];
  uint32_t e[3];
};

struct Cons { int c, lm, cp; uint8_t forced, avail; int r; };

static inline int count_usable_mask(const vector<RawKey>& keys, const uint8_t place[3][4],
                                    const uint8_t ref_mask[3][4], Mask128& outm){
  for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++){
    if((ref_mask[c][lm] & place[c][lm]) != ref_mask[c][lm]) return -1;
  }
  int tot = 0; uint8_t seen[49] = {0};
  outm = Mask128();
  for(size_t i=0;i<keys.size();i++){
    const RawKey& k = keys[i];
    bool ok = true;
    for(int c=0;c<3;c++){
      if(k.lm[c] == 0) continue;
      if(!(place[c][k.lm[c]] & (1<<(k.l[c]-1)))){ ok = false; break; }
    }
    if(ok){
      outm.set((int)i);
      int pq = (k.p-1)*7 + (k.q-1);
      if(seen[pq] < 2){ seen[pq]++; tot++; }
    }
  }
  return tot;
}

static inline int count_usable_fast(const vector<RawKey>& keys, const uint8_t place[3][4]){
  int tot = 0; uint8_t seen[49] = {0};
  for(size_t i=0;i<keys.size();i++){
    const RawKey& k = keys[i];
    bool ok = true;
    for(int c=0;c<3;c++){
      if(k.lm[c] == 0) continue;
      if(!(place[c][k.lm[c]] & (1<<(k.l[c]-1)))){ ok = false; break; }
    }
    if(ok){
      int pq = (k.p-1)*7 + (k.q-1);
      if(seen[pq] < 2){ seen[pq]++; tot++; }
    }
  }
  return tot;
}

static inline void collect_satzp_rec(int c, const int K[3], const CapProf& pr,
                                     const vector<RawKey>& keys, const uint8_t place[3][4],
                                     const uint8_t ref_mask[3][4], int need, bool use_satzp,
                                     map<Mask128, int>& out){
  if(c == 3){
    Mask128 m;
    int tot = count_usable_mask(keys, place, ref_mask, m);
    if(tot >= need){
      auto it = out.find(m);
      if(it == out.end() || need < it->second) out[m] = need;
    }
    return;
  }
  // Satz P (P-a..P-e) requires K_c = {0} (delta_c = 2) and gap_c <= 1 (rho'_c = 0).
  if(!use_satzp || K[c] != 1 || !pr.gl1[c]){
    collect_satzp_rec(c+1, K, pr, keys, place, ref_mask, need, use_satzp, out);
    return;
  }
  auto pt_of = [](uint8_t m) -> int { return m ? (__builtin_ctz(m)+1) : 0; };
  auto drop_label = [&](int lb, uint8_t np[3][4]) -> bool {
    if(ref_mask[c][lb]) return false;
    memcpy(np, place, 12); np[c][lb] = 0; return true;
  };
  int tc = pr.t[c], Qc = pr.Q[c], g0 = pr.g0[c];
  int qpop = __builtin_popcount(Qc);
  if(tc == 1 && qpop == 2){
    int b = 0; for(int x=1;x<=3;x++) if(Qc>>x&1) b = x;
    int b1 = (b==1?2:1), b2 = (b==3?2:3);
    int q1 = pt_of(place[c][b1]), q2 = pt_of(place[c][b2]);
    if(q1 && q2){
      if(q1 != q2){
        uint8_t np[3][4];
        if(drop_label(b1, np)) collect_satzp_rec(c+1, K, pr, keys, np, ref_mask, need, use_satzp, out);
        if(drop_label(b2, np)) collect_satzp_rec(c+1, K, pr, keys, np, ref_mask, need, use_satzp, out);
        return;
      }
      if(g0){
        uint8_t mb = place[c][b];
        if(__builtin_popcount(mb) == 2 && !(mb & (1<<(q1-1)))){
          uint8_t np[3][4];
          if(drop_label(b1, np)) collect_satzp_rec(c+1, K, pr, keys, np, ref_mask, need, use_satzp, out);
          if(drop_label(b2, np)) collect_satzp_rec(c+1, K, pr, keys, np, ref_mask, need, use_satzp, out);
          int bits[2], nb = 0;
          for(int x=0;x<7;x++) if(mb>>x&1) bits[nb++] = x;
          for(int i=0;i<2;i++){
            uint8_t nm = mb & ~(1<<bits[i]);
            if((ref_mask[c][b] & nm) == ref_mask[c][b]){
              memcpy(np, place, 12); np[c][b] = nm;
              collect_satzp_rec(c+1, K, pr, keys, np, ref_mask, need, use_satzp, out);
            }
          }
          return;
        }
      }
    }
    collect_satzp_rec(c+1, K, pr, keys, place, ref_mask, need, use_satzp, out);
    return;
  }
  if(tc == 1 && qpop == 1){
    int q[4] = {0, pt_of(place[c][1]), pt_of(place[c][2]), pt_of(place[c][3])};
    bool ok = true;
    if(q[1]&&q[2]&&q[1]==q[2]) ok = false;
    if(q[1]&&q[3]&&q[1]==q[3]) ok = false;
    if(q[2]&&q[3]&&q[2]==q[3]) ok = false;
    if(q[1]&&q[2]&&q[3]&&(q[1]^q[2]^q[3])!=0) ok = false;
    if(!ok){
      uint8_t np[3][4];
      for(int lb=1;lb<=3;lb++) if(q[lb] && drop_label(lb, np))
        collect_satzp_rec(c, K, pr, keys, np, ref_mask, need, use_satzp, out);
      return;
    }
    collect_satzp_rec(c+1, K, pr, keys, place, ref_mask, need, use_satzp, out);
    return;
  }
  if(tc == 2 && qpop == 1){
    int q[4] = {0, pt_of(place[c][1]), pt_of(place[c][2]), pt_of(place[c][3])};
    int refq = 0; bool ok = true;
    for(int lb=1;lb<=3;lb++) if(q[lb]){ if(!refq) refq=q[lb]; else if(q[lb]!=refq) ok=false; }
    if(!ok){
      uint8_t np[3][4];
      for(int lb=1;lb<=3;lb++) if(q[lb] && drop_label(lb, np))
        collect_satzp_rec(c, K, pr, keys, np, ref_mask, need, use_satzp, out);
      return;
    }
    collect_satzp_rec(c+1, K, pr, keys, place, ref_mask, need, use_satzp, out);
    return;
  }
  if(tc == 0 && qpop == 4 && g0){
    uint8_t ms[4]; bool all2 = true;
    for(int lb=1;lb<=3;lb++){ ms[lb] = place[c][lb]; if(__builtin_popcount(ms[lb])!=2) all2=false; }
    if(all2){
      int r[4], p0[4];
      for(int lb=1;lb<=3;lb++){
        int a = __builtin_ctz(ms[lb]), b = __builtin_ctz(ms[lb] & ~(1<<a));
        p0[lb] = a+1; r[lb] = (a+1)^(b+1);
      }
      bool ok = (r[1]==r[2] && r[2]==r[3]);
      if(ok){
        int rr = r[1]; auto cr = [&](int p){ return min(p, p^rr); };
        int c1=cr(p0[1]), c2=cr(p0[2]), c3=cr(p0[3]);
        if((c1!=c2)+(c1!=c3)+(c2!=c3) == 2) ok = false;
      }
      if(!ok){
        uint8_t np[3][4];
        for(int lb=1;lb<=3;lb++){
          int bits[2], nb = 0;
          for(int x=0;x<7;x++) if(ms[lb]>>x&1) bits[nb++] = x;
          for(int i=0;i<2;i++){
            uint8_t nm = ms[lb] & ~(1<<bits[i]);
            if((ref_mask[c][lb] & nm) == ref_mask[c][lb]){
              memcpy(np, place, 12); np[c][lb] = nm;
              collect_satzp_rec(c, K, pr, keys, np, ref_mask, need, use_satzp, out);
            }
          }
        }
        return;
      }
    }
  }
  collect_satzp_rec(c+1, K, pr, keys, place, ref_mask, need, use_satzp, out);
}

static inline void dfs_satzp(int idx, int ncons, const Cons* cons, uint8_t place[3][4],
                             const int K[3], const CapProf& pr, const vector<RawKey>& keys,
                             const uint8_t ref_mask[3][4], int need, bool use_satzp,
                             map<Mask128, int>& out){
  if(idx == ncons){
    collect_satzp_rec(0, K, pr, keys, place, ref_mask, need, use_satzp, out);
    return;
  }
  if(idx > 0 && count_usable_fast(keys, place) < need) return;
  const Cons& cn = cons[idx];
  int av[7], nav = 0;
  for(int b=0;b<7;b++) if(cn.avail>>b&1) av[nav++] = b;
  int r = cn.r;
  if(r == 0){
    place[cn.c][cn.lm] = cn.forced;
    dfs_satzp(idx+1, ncons, cons, place, K, pr, keys, ref_mask, need, use_satzp, out);
    place[cn.c][cn.lm] = 0x7F;
    return;
  }
  int comb = (1<<r) - 1, lim = 1<<nav;
  while(comb < lim){
    uint8_t mask = cn.forced;
    for(int i=0;i<nav;i++) if(comb>>i&1) mask |= (1<<av[i]);
    place[cn.c][cn.lm] = mask;
    dfs_satzp(idx+1, ncons, cons, place, K, pr, keys, ref_mask, need, use_satzp, out);
    int c0 = comb & -comb, r0 = comb + c0;
    comb = (((r0 ^ comb) >> 2) / c0) | r0;
  }
  place[cn.c][cn.lm] = 0x7F;
}

static inline vector<pair<Mask128, int>> maximal_satzp_h6(
    const int K[3], const vector<array<int,4>>& refs, const vector<RawKey>& keys,
    const vector<CapProf>& profs, bool use_satzp = true, int max_rho = 2){
  uint8_t forced[3][4] = {{0}}, rel[3][4] = {{0}};
  for(const auto& rf : refs){
    int a = rf[0], l[3] = {rf[1], rf[2], rf[3]};
    bool isY = (l[0]==0 || l[1]==0 || l[2]==0 || l[0]==l[1]);
    for(int c=0;c<3;c++){
      if(isY){ if(l[c]) forced[c][coset_k(K[c], a)] |= (1<<(l[c]-1)); }
      else { if(!(K[c]>>a&1)) forced[c][coset_k(K[c], a)] |= (1<<(l[c]-1)); }
    }
  }
  for(const auto& k : keys){
    for(int c=0;c<3;c++) if(k.lm[c]) rel[c][k.lm[c]] |= (1<<(k.l[c]-1));
  }
  map<Mask128, int> all;
  for(const auto& pr : profs){
    if(pr.rho > max_rho) continue;
    bool okf = true;
    for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++) if(pr.cap[c][lm]){
      if(__builtin_popcount(forced[c][lm]) > pr.cap[c][lm]) okf = false;
    }
    if(!okf) continue;
    Cons cons[9]; int ncons = 0;
    uint8_t place[3][4];
    for(int c=0;c<3;c++) for(int lm=0;lm<4;lm++) place[c][lm] = 0x7F;
    for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++){
      int cp = pr.cap[c][lm];
      if(cp == 0 || cp >= 7) continue;
      uint8_t f = forced[c][lm], av = rel[c][lm] & ~f;
      int fc = __builtin_popcount(f), ac = __builtin_popcount(av);
      int r = min(cp - fc, ac); if(r < 0) r = 0;
      if(r == ac){ place[c][lm] = f | av; continue; }
      cons[ncons++] = {c, lm, cp, f, av, r};
    }
    if(count_usable_fast(keys, place) < pr.need) continue;
    sort(cons, cons+ncons, [](const Cons& a, const Cons& b){
      auto nc = [](int n, int r){ int x=1; for(int i=0;i<r;i++) x=x*(n-i)/(i+1); return x; };
      return nc(__builtin_popcount(a.avail), a.r) < nc(__builtin_popcount(b.avail), b.r);
    });
    dfs_satzp(0, ncons, cons, place, K, pr, keys, forced, pr.need, use_satzp, all);
  }
  vector<pair<Mask128, int>> sorted(all.begin(), all.end());
  sort(sorted.begin(), sorted.end(), [](const auto& a, const auto& b){
    if(a.first.popcount() != b.first.popcount()) return a.first.popcount() > b.first.popcount();
    return a.second != b.second ? a.second < b.second : a.first < b.first;
  });
  vector<pair<Mask128, int>> maxs;
  for(const auto& item : sorted){
    bool sub = false;
    for(const auto& t : maxs) if(item.first.subset_of(t.first) && t.second <= item.second){ sub = true; break; }
    if(!sub) maxs.push_back(item);
  }
  return maxs;
}
