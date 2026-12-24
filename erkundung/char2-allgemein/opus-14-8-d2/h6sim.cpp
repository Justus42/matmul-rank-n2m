// Stages 5 and 6 of opus-14-8-d2 for the linear h=6 branch.  Reads the
// instances of h6inst.py (one per table, u, block set and output space of
// the port of codex-14-8-schluss/linear.py) and decides for each:
//   stage 5: per-point price, exact (single-point search, no search limit),
//            with the bookkeeping of linear.py point_prices;
//   stage 6a: two-point relaxations of the simultaneous selection;
//   stage 6b: the simultaneous selection at all seven points.
// Usage: h6sim [-nopair] [-limit=nodes] [-part=r/K] [-fault=..] < instances.txt
//   -limit: node limit of every stage-6 search; an aborted full search is
//   reported as UNDECIDED, an aborted pair search does not exclude.
//   Identical instances are decided once (same part, same answer).
//   With H6DEBUG set in the environment, node counts go to stderr.
#include "search.hpp"

string FAULT;
struct Cached { string res, wit; int lp[8]; };
static unordered_map<string, Cached> CACHE; static long HITS = 0;

int main(int argc, char** argv) {
  bool nopair = false; long nodelimit = LONG_MAX; int part = 0, parts = 1;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    if (a.rfind("-fault=", 0) == 0) FAULT = a.substr(7);
    else if (a == "-nopair") nopair = true;
    else if (a.rfind("-limit=", 0) == 0) nodelimit = stol(a.substr(7));
    else if (a.rfind("-part=", 0) == 0) { part = stoi(a.substr(6)); parts = stoi(a.substr(a.find('/') + 1)); }
    else { cerr << "unknown flag " << a << "\n"; return 2; }
  }
  string tag;
  // per (table, u): instances, after stage 5, after stage 6a, after stage 6b
  map<string, array<long, 5>> per;
  vector<string> order; set<string> seen;
  long totnodes = 0, instno = 0;
  while (cin >> tag) {
    if (tag == "STAT") {
      string rest; getline(cin, rest);
      istringstream is(rest); int u; U t[4]; is >> u >> t[0] >> t[1] >> t[2] >> t[3];
      ostringstream k; k << u << " " << t[0] << " " << t[1] << " " << t[2] << " " << t[3];
      if (!seen.count(k.str())) { seen.insert(k.str()); order.push_back(k.str()); }
      continue;
    }
    assert(tag == "INST");
    instno++;
    U t[4]; int u; string desc; Inst I;
    cin >> t[0] >> t[1] >> t[2] >> t[3] >> u >> desc >> I.N >> I.padding;
    I.u = u;
    string w; cin >> w; assert(w == "CAP"); for (int p = 1; p < 8; p++) cin >> I.cap[p];
    cin >> w; assert(w == "BASE"); for (int p = 1; p < 8; p++) cin >> I.base[p];
    cin >> I.n;
    I.v.resize(I.n); I.row.assign(I.n, R8{}); I.a.assign(I.n, 0); I.B.assign(I.n, 0);
    ostringstream content; content << u << " " << I.N << " " << I.padding;
    for (int p = 1; p < 8; p++) content << " " << I.cap[p] << "," << I.base[p];
    for (int i = 0; i < I.n; i++) {
      cin >> I.v[i]; content << ";" << I.v[i];
      for (int p = 1; p < 8; p++) { U x; cin >> x; assert(x < (1ull << 32)); I.row[i][p] = (uint32_t)x; content << "," << x; }
    }
    ostringstream k; k << u << " " << t[0] << " " << t[1] << " " << t[2] << " " << t[3];
    // identical instances go to the same part (FNV-1a of the content) and
    // are decided once
    string ckey = content.str();
    uint64_t hsh = 1469598103934665603ull; for (unsigned char ch : ckey) { hsh ^= ch; hsh *= 1099511628211ull; }
    if (long(hsh % parts) != part) continue;
    auto& cnt = per[k.str()];
    cnt[0]++;
    auto t0 = chrono::steady_clock::now(); long nodes0 = totnodes;
    auto emit = [&](const string& res, const string& wit) {
      if (!wit.empty()) cout << "WITNESS " << instno << " u" << u << " " << k.str() << " " << desc << wit << "\n";
      cout << "INST " << instno << " u" << u << " " << t[0] << " " << t[1] << " " << t[2] << " " << t[3] << " " << desc << " N " << I.N << " n " << I.n
           << " lp"; for (int p = 1; p < 8; p++) cout << " " << I.lp[p];
      cout << " cap"; for (int p = 1; p < 8; p++) cout << " " << I.cap[p];
      cout << " -> " << res << "\n";
      if (res != "local") cnt[1]++;
      if (res == "full" || res == "PASS" || res == "UNDECIDED") cnt[2]++;
      if (res == "PASS") cnt[3]++;
      if (res == "UNDECIDED") cnt[4]++;
      double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
      cerr << "time " << instno << " " << sec << " nodes " << totnodes - nodes0 << "\n";
    };
    auto cit = CACHE.find(ckey);
    if (cit != CACHE.end()) { HITS++; memcpy(I.lp, cit->second.lp, sizeof I.lp); emit(cit->second.res, cit->second.wit); continue; }
    // stage 5
    bool ok5 = true; int lower_total = 0, lower_pad = 0;
    for (int p = 1; p < 8 && ok5; p++) {
      Search sp(I, 1 << (p - 1), 2, p); sp.run(); totnodes += sp.nodes;
      if (getenv("H6DEBUG")) cerr << "stage5 p" << p << " price " << sp.best << " nodes " << sp.nodes << endl;
      int price = sp.best == INT_MAX ? I.cap[p] + 1 : sp.best;
      if (price > I.cap[p]) { ok5 = false; break; }
      int lower = max(0, price - u);
      lower_total += lower; lower_pad += max(0, lower - I.base[p]);
      if (lower_total > 27 - u || lower_pad > I.padding) ok5 = false;
      I.lp[p] = price;
    }
    string res = "local", wit;
    if (ok5) {
      bool okp = true;
      if (!nopair)
        for (int p = 1; p < 8 && okp; p++) for (int q = p + 1; q < 8 && okp; q++) {
          Search sp(I, (1 << (p - 1)) | (1 << (q - 1)), 0); sp.nodelimit = nodelimit; bool r = sp.run(); totnodes += sp.nodes;
          if (getenv("H6DEBUG")) cerr << "pair " << p << q << " ok " << r << " nodes " << sp.nodes << " aborted " << sp.aborted << endl;
          if (!r && !sp.aborted) okp = false;
        }
      if (!okp) res = "pair";
      else {
        Search sf(I, 127, 0); sf.nodelimit = nodelimit; bool ok = sf.run(); totnodes += sf.nodes;
        if (getenv("H6DEBUG")) cerr << "full nodes " << sf.nodes << " aborted " << sf.aborted << endl;
        if (sf.aborted) res = "UNDECIDED";
        else if (!ok) res = "full";
        else {
          res = "PASS";
          ostringstream os; os << " dims"; for (int p = 1; p < 8; p++) os << " " << sf.bestd[p];
          os << " PICKS"; for (int i : sf.bestS) os << " " << i;
          wit = os.str();
        }
      }
    }
    Cached ce; ce.res = res; ce.wit = wit; memcpy(ce.lp, I.lp, sizeof I.lp); CACHE[ckey] = ce;
    emit(res, wit);
  }
  for (auto& k : order) {
    if (!per.count(k)) continue;
    auto& c = per[k];
    cout << "TABLE u" << k << " instances " << c[0] << " after-local " << c[1] << " after-pair " << c[2] << " pass " << c[3] << " undecided " << c[4] << "\n";
  }
  cerr << "totalnodes " << totnodes << " cache " << CACHE.size() << " hits " << HITS << "\n";
  return 0;
}
