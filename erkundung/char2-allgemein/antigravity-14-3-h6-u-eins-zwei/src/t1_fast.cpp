// Fast C++ T1 (budget capacity) checker for non-binary H6 masks (n=1..5) at u=1,2.
// Splits rho' into 4 classes:
//   0: rho'=(0,0,0) -> baseline kappa0max=12, improved=11
//   1: rho'=(1,0,0) -> baseline kappa0max=14, improved=13
//   2: rho'=(1,1,0) -> baseline kappa0max=15, improved=14
//   3: rho'=(2,0,0) -> baseline kappa0max=15, improved=12
// Also supports --k12-rho0 to test only the rho' in {1,2} improvements.
#include <bits/stdc++.h>
using namespace std;

int coset(int K, int a){
  int best=a;
  for(int x=0;x<4;x++) if((K>>x&1) && (a^x)<best) best=a^x;
  return best;
}

struct CapProf {
  uint8_t cap[3][4];
  int rcls;
};
struct Key { uint8_t p, q, b, l[3], lm[3]; };
struct Cons { int c, lm, cp; uint8_t forced, avail; int r; };

bool dfs_cons(int idx, int ncons, const Cons* cons, uint8_t place[3][4],
              const Key* keys, int nk, int need){
  if(idx == ncons){
    int tot = 0;
    uint8_t seen[49] = {0};
    for(int i=0;i<nk;i++){
      const Key&k = keys[i];
      bool ok = true;
      for(int c=0;c<3;c++){
        if(place[c][k.lm[c]] == 0xFF) continue;
        if(!(place[c][k.lm[c]] & (1<<(k.l[c]-1)))){ ok=false; break; }
      }
      if(ok){
        int pq = (k.p-1)*7 + (k.q-1);
        if(seen[pq] < 2){ seen[pq]++; tot++; if(tot >= need) return true; }
      }
    }
    return false;
  }
  const Cons&cn = cons[idx];
  int av[7], nav=0;
  for(int b=0;b<7;b++) if(cn.avail>>b&1) av[nav++]=b;
  int r = cn.r;
  if(r == 0){
    place[cn.c][cn.lm] = cn.forced;
    bool res = dfs_cons(idx+1, ncons, cons, place, keys, nk, need);
    place[cn.c][cn.lm] = 0xFF;
    return res;
  }
  int comb = (1<<r) - 1, lim = 1<<nav;
  while(comb < lim){
    uint8_t mask = cn.forced;
    for(int i=0;i<nav;i++) if(comb>>i&1) mask |= (1<<av[i]);
    place[cn.c][cn.lm] = mask;
    if(dfs_cons(idx+1, ncons, cons, place, keys, nk, need)){
      place[cn.c][cn.lm] = 0xFF;
      return true;
    }
    int c0 = comb & -comb, r0 = comb + c0;
    comb = (((r0 ^ comb) >> 2) / c0) | r0;
  }
  place[cn.c][cn.lm] = 0xFF;
  return false;
}

bool max_active_fast(const int K[3], const vector<array<int,4>>& refs,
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
  uint8_t place[3][4]; memset(place, 0xFF, sizeof place);
  for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++){
    int cp = pr.cap[c][lm];
    if(cp==0 || cp>=7) continue;
    uint8_t f = forced[c][lm], av = rel[c][lm] & ~f;
    int fc = __builtin_popcount(f), ac = __builtin_popcount(av);
    int r = min(cp - fc, ac); if(r<0) r=0;
    if(r == ac){ place[c][lm] = f | av; continue; }
    cons[ncons++] = {c, lm, cp, f, av, r};
  }
  sort(cons, cons+ncons, [](const Cons&a, const Cons&b){
    auto ncomb=[](int n,int r){int x=1;for(int i=0;i<r;i++)x=x*(n-i)/(i+1);return x;};
    return ncomb(__builtin_popcount(a.avail), a.r) < ncomb(__builtin_popcount(b.avail), b.r);
  });
  return dfs_cons(0, ncons, cons, place, keys, nk, need);
}

int main(int argc, char** argv){
  const int KOLD[4] = {12, 14, 15, 15};
  int KNEW[4] = {11, 13, 14, 12};
  if(argc>1 && string(argv[1])=="--k12-rho0") KNEW[0] = 12;
  int u=0, th=0, d[3]={0}, K[3]={0}, O=0;
  vector<CapProf> profs;
  map<array<int,4>, int> stats;      // (th, n, old_ok, new_ok)
  map<array<int,4>, int> by_rcls;    // (th, n, m_old, m_new)
  string tok;
  while(cin >> tok){
    if(tok == "TYPE"){
      cin >> u >> th >> d[0] >> d[1] >> d[2] >> K[0] >> K[1] >> K[2];
      O = 17 + u;
      int np; cin >> np; profs.resize(np);
      for(int i=0;i<np;i++){
        memset(profs[i].cap, 0, sizeof profs[i].cap);
        cin >> profs[i].rcls;
        for(int c=0;c<3;c++) for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm]=v; }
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
          if(max_active_fast(K, refs, keys, pr, O - KOLD[pr.rcls])) m_old |= bit;
        }
        if(!(m_new & bit)){
          if(max_active_fast(K, refs, keys, pr, O - KNEW[pr.rcls])) m_new |= bit;
        }
      }
      stats[{th, n, m_old ? 1 : 0, m_new ? 1 : 0}]++;
      by_rcls[{th, n, m_old, m_new}]++;
    }
  }
  for(auto&kv : stats){
    auto&k = kv.first;
    printf("T1 u=%d th=%d n=%d old=%d new=%d masks=%d\n", u, k[0], k[1], k[2], k[3], kv.second);
  }
  for(auto&kv : by_rcls){
    auto&k = kv.first;
    printf("RCLS u=%d th=%d n=%d mold=%d mnew=%d masks=%d\n", u, k[0], k[1], k[2], k[3], kv.second);
  }
  return 0;
}
