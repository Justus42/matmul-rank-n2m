// Each point where the local columns add nothing, even on the affordable
// superset, must spend one dimension on the second key.
if (mode == 0 && I.u == 2 && I.N == 19 && mask == 127) {
  int req[8] = {};
  for (int p = 1; p <= 7; ++p) {
    Lin graph(I.N + 32);
    for (int i = 0; i < I.n && graph.rk <= I.N; ++i)
      if (bit(s.C, i) || aff[i]) graph.add(I.v[i] | (U(I.row[i][p]) << I.N));
    req[p] = max(s.d[p], I.lp[p]) + (graph.rk <= I.N);
    if (req[p] > I.cap[p]) return;
  }
  bool ok;
  int lower = cost(req,ok);
  if (!ok || !within(lower)) return;
}
