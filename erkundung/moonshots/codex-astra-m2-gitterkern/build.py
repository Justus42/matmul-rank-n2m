"""Generate a local completion variant of the repository's Reye search."""
from pathlib import Path
src = Path('../../reye-42m/codex-astra-reye-127')
h = (src/'kernel.hpp').read_text()
s = (src/'search.cpp').read_text()
s = s[:s.index('  if (argc')] + '''
  if(argc!=6 || !set<string>{"13","20","33","38","43","48"}.count(argv[1])) return 2;
  L = atoi(argv[1]);
  E = L == 20 ? 4 : L == 13 ? 2 : (L-3)/5;
  M = (2*L-E)/3;
  extra = atoi(argv[4]);
  if(extra<1 || extra>4) return 2;
  D = 2*L-M+E-extra;
  dual = string(argv[5]) == "dual";
  prune = true;
  plant = dual;
''' + s[s.index('  gen.seed'):]
s = s[:s.index('  if (argc')] + s[s.index('  int best'):]
s = s.replace('if (!b.z)', 'if (!x)')
h = h.replace('struct Plan {','int extra; struct Plan { int local[4], coeff[4][48];')
h = h.replace('  if (2 * L - R.r != M)', '''
  if (2*L-R.r != M+extra) return 999;
  int deg[12]={}, mx[12]={}, count[16]={};
  for(int t=0;t<L;t++){
    int l=b.line[t];
    count[l]++;
    for(int c:stars[l]) deg[c]++, mx[c]=max(mx[c],count[l]);
  }
  for(int a=0;a<extra;a++){
    vector<int> pool;
    for(int c=0;c<12;c++)
      if(3*(b.k[c]+1)<=2*deg[c] && b.k[c]+1+mx[c]<=deg[c])
        pool.push_back(c);
    if(pool.empty()) return 999;
    int c=b.local[a]=pool[pick(pool.size())];
    b.k[c]++;
    int v[66]={};
    for(int t=0;t<L;t++){
      int *s=stars[b.line[t]];
      int x=b.coeff[a][t]=(s[0]==c||s[1]==c||s[2]==c)?pick(P):0;
      if(s[0]==c) v[2*t+1]=x;
      if(s[1]==c) v[2*t]=(P-x)%P;
      if(s[2]==c) v[2*t]=x,v[2*t+1]=(P-x)%P;
    }
    R.add(v,2*L);
  }
  if (2 * L - R.r != M)''')
h=h.replace('  return 4 * b.z', '  for(int a=0;a<extra;a++) b.k[b.local[a]]--;\n  return 4 * b.z')
h=h.replace('  cout << endl;', '''
  for(int a=0;a<extra;a++){
    cout<<" "<<b.local[a];
    for(int t=0;t<L;t++) cout<<" "<<b.coeff[a][t];
  }
  cout << endl;''')
for x,y in [('33]','48]'),('66','96'),('80','116'),('20]','29]'),('<20>','<29>'),('[6]','[9]'),('<6>','<9>')]:
    h=h.replace(x,y)
print(h.replace('#pragma once',''),s.split('\n',1)[1])
