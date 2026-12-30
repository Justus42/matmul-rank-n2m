// Test whether a subset of this closure can carry the hidden key.
// Every point paying no extra dimension must realise the same column.
if (mode == 0 && I.u == 2 && I.N == 19 && mask == 127 && l.rk == need) {
  vector<int> all;
  for (int i=0; i<I.n; ++i) if(bit(s.C,i)) all.push_back(i);
  // List all linear columns on a point restricted to the closure.
  vector<int> pts;
  vector<BS> forms[8];
  for(int p=1;p<=7;++p) {
    pts.push_back(p);

    forms[p].push_back(BS{});
    for(int k=0;k<32;++k) {
      BS col{};
      for(int i:all) if((I.row[i][p]>>k)&1) setb(col,i);
      bool found=false;
      for(auto &x:forms[p]) if(x==col) {found=true; break;}
      if(found) continue;
      int n=forms[p].size();
      for(int j=0;j<n;++j) {
        BS x=forms[p][j];
        for(int b=0;b<8;++b) x[b]^=col[b];
        forms[p].push_back(x);
      }
    }
    assert(forms[p].size()==(1u<<s.d[p]));
  }
  sort(pts.begin(),pts.end(),[&](int a,int b){
    return make_pair(I.cap[a]-s.d[a],s.d[a])<make_pair(I.cap[b]-s.d[b],s.d[b]);
  });
  int dims[8]; memcpy(dims,s.d,sizeof dims);
  auto possible = [&](auto&& rec,int j,const vector<int>& pool,const BS* mu)->bool {
    if(j==7) return true;
    int p=pts[j];
    dims[p]++;
    bool ok;
    int budget=cost(dims,ok);
    bool pass=ok && within(budget) && rec(rec,j+1,pool,mu);
    dims[p]--;
    if(pass) return true;
    for(const BS& col:forms[p]) {
      FB aug;
      vector<int> keep;
      for(int i:pool) if(!mu || bit(*mu,i)==bit(col,i)) {
        keep.push_back(i);
        aug.add(I.v[i] | (U(bit(col,i))<<I.N));
      }
      if(aug.rk==I.N+1 && rec(rec,j+1,keep,&col)) return true;
    }
    return false;
  };
  if(!possible(possible,0,all,nullptr)) {
    // Every strictly larger closed selection contains some new candidate.
    vector<int> added;
    for(int i=0;i<I.n;++i) {
      if(bit(F,i)||bit(s.C,i)) continue;
      bool fits=true;
      for(int p=1;p<=7;++p) if(s.d[p]==I.cap[p] && s.res[i][p]) fits=false;
      if(!fits) continue;
      State next=child(s,i);
      if(meets(next.C,F)) continue;
      chosen.push_back(i);
      dfs(next,chosen);
      chosen.pop_back();
      if(best<=limit || aborted) break;
      setb(F,i);
      added.push_back(i);
    }
    for(int i:added) clrb(F,i);
    return;
  }
}
