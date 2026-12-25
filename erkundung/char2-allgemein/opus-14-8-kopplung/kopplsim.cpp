// Decision of the coupled instances of opus-14-8-kopplung (format of
// opus-14-8-d2/h6inst.py, written by kopplung.py).  Uses the exact search of
// opus-14-8-d2/search.hpp unchanged.  Per instance:
//   stage 5: per-point price with the bookkeeping of linear.py (as h6sim);
//   stage 6: the simultaneous search on growing point sets: all pairs, then
//            all triples, then all seven points.  A failing search on a
//            subset of the points excludes the instance (the other points
//            enter with their stage-5 price only, a relaxation).
// Usage: kopplsim [-part=r/K] [-sizes=2,3,7] [-fault=..] < instances.txt
// Lines "SAME a b" of kopplung.py (plan mode) are copied by part 0.
// Output: per instance one line "INST <no> <table> <d2:blocks> N <N> n <n>
//   lp <stage-5 prices> -> <result> [<mask>]" with result local / sub / full
//   / PASS; for PASS a line WITNESS with dims and picks.
#include "../opus-14-8-d2/search.hpp"

string FAULT;

int main(int argc, char** argv) {
  int part = 0, parts = 1; vector<int> sizes = {2, 3, 7};
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    if (a.rfind("-fault=", 0) == 0) FAULT = a.substr(7);
    else if (a.rfind("-part=", 0) == 0) { part = stoi(a.substr(6)); parts = stoi(a.substr(a.find('/') + 1)); }
    else if (a.rfind("-sizes=", 0) == 0) {
      sizes.clear(); string s = a.substr(7); size_t q = 0;
      while (q < s.size()) { size_t e = s.find(',', q); if (e == string::npos) e = s.size(); sizes.push_back(stoi(s.substr(q, e - q))); q = e + 1; }
    }
    else { cerr << "unknown flag " << a << "\n"; return 2; }
  }
  string tag; long instno = 0, totnodes = 0;
  while (cin >> tag) {
    if (tag == "STAT") { string rest; getline(cin, rest); continue; }
    if (tag == "SAME") { string rest; getline(cin, rest); if (part == 0) cout << "SAME" << rest << "\n"; continue; }
    assert(tag == "INST");
    instno++;
    U t[4]; int u; string desc; Inst I;
    cin >> t[0] >> t[1] >> t[2] >> t[3] >> u >> desc >> I.N >> I.padding;
    I.u = u;
    string w; cin >> w; assert(w == "CAP"); for (int p = 1; p < 8; p++) cin >> I.cap[p];
    cin >> w; assert(w == "BASE"); for (int p = 1; p < 8; p++) cin >> I.base[p];
    cin >> I.n;
    I.v.resize(I.n); I.row.assign(I.n, R8{}); I.a.assign(I.n, 0); I.B.assign(I.n, 0);
    for (int i = 0; i < I.n; i++) {
      cin >> I.v[i];
      for (int p = 1; p < 8; p++) { U x; cin >> x; assert(x < (1ull << 32)); I.row[i][p] = (uint32_t)x; }
    }
    if ((instno - 1) % parts != part) continue;
    auto t0 = chrono::steady_clock::now(); long nodes0 = totnodes;
    bool ok5 = true; int lower_total = 0, lower_pad = 0;
    for (int p = 1; p < 8 && ok5; p++) {
      Search sp(I, 1 << (p - 1), 2, p); sp.run(); totnodes += sp.nodes;
      int price = sp.best == INT_MAX ? I.cap[p] + 1 : sp.best;
      if (price > I.cap[p]) { ok5 = false; break; }
      int lower = max(0, price - u);
      lower_total += lower; lower_pad += max(0, lower - I.base[p]);
      if (lower_total > 27 - u || lower_pad > I.padding) ok5 = false;
      I.lp[p] = price;
    }
    string res = "local", wit, where;
    if (ok5) {
      res = "PASS";
      for (int k : sizes) {
        bool failed = false;
        for (int mask = 1; mask < 128 && !failed; mask++) {
          if (__builtin_popcount(mask) != k) continue;
          Search sf(I, mask, 0); bool ok = sf.run(); totnodes += sf.nodes;
          if (!ok) {
            failed = true; res = k == 7 ? "full" : "sub";
            ostringstream os; os << " points";
            for (int p = 1; p < 8; p++) if (mask >> (p - 1) & 1) os << " " << p;
            where = os.str();
          } else if (k == 7) {
            ostringstream os; os << " dims"; for (int p = 1; p < 8; p++) os << " " << sf.bestd[p];
            os << " PICKS"; for (int i : sf.bestS) os << " " << i;
            wit = os.str();
          }
        }
        if (failed) break;
      }
      if (res == "PASS" && wit.empty()) res = "open";  // sizes without 7
    }
    if (!wit.empty()) cout << "WITNESS " << instno << " " << desc << wit << "\n";
    cout << "INST " << instno << " " << t[0] << " " << t[1] << " " << t[2] << " " << t[3] << " " << desc
         << " N " << I.N << " n " << I.n << " lp";
    for (int p = 1; p < 8; p++) cout << " " << I.lp[p];
    cout << " -> " << res << where << "\n";
    cout.flush();
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    cerr << "time " << instno << " " << sec << " nodes " << totnodes - nodes0 << "\n";
  }
  cerr << "totalnodes " << totnodes << "\n";
  return 0;
}
