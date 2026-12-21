// Sample checks of two filters in chatgpt-13-3-kappa-zehn/kappa.cpp against
// independent implementations: the rectangle test grid9 (report section 2)
// and the local kernel enumeration rr (report section 3).
#define main kappa_main
#include "../chatgpt-13-3-kappa-zehn/kappa.cpp"
#undef main
static const int LN[7][3]={{1,2,3},{1,4,5},{1,6,7},{2,4,6},{2,5,7},{3,4,7},{3,5,6}};
// independent: membership of x in span of a set of vectors (F2^5)
static bool inspan(vector<int> g,int x){
  int b[32]={0};
  for(int v:g){for(int i=4;i>=0;--i) if(v>>i&1){ if(b[i]) v^=b[i]; else {b[i]=v;break;} }}
  for(int i=4;i>=0;--i) if(x>>i&1){ if(!b[i]) return false; x^=b[i]; }
  return true;
}
static bool grid_indep(const int* f7,const int* f8,const int* Z){
  vector<int> E[8],F[8];
  for(int i=0;i<10;++i){E[f7[i]].push_back(Z[i]);F[f8[i]].push_back(Z[i]);}
  for(int p1=1;p1<8;++p1)for(int p2=p1+1;p2<8;++p2){
    int T=p1^p2;
    for(int x=1;x<32;++x){ if(!inspan(F[T],x)) continue;
      int cnt=0; bool hit=false;
      for(int q=1;q<8;++q){ bool ok=true;
        for(int P:{p1,p2}) if(P!=q){ vector<int> g=E[P^q]; for(int v:F[P]) g.push_back(v); if(!inspan(g,x)) ok=false; }
        if(ok){++cnt; if(q==p1||q==p2) hit=true;} }
      if(cnt>=3&&hit) return true; }
  }
  return false;
}
int main(){
  int i=0;for(auto&l:L){array<int,3>a={l[0],l[1],l[2]};do{fr2id[a[0]][a[1]]=i;copy(a.begin(),a.end(),frF[i++]);}while(next_permutation(a.begin(),a.end()));}
  mt19937 rng(12345);
  long agree=0,pos=0,dis=0;
  for(int it=0;it<300000;++it){
    int Z[10],f7[10],f8[10];
    int mode=it%3; int dimmask = 1+rng()%31; // three sampling modes to get both outcomes
    for(int j=0;j<10;++j){ fr[j]=rng()%42; f7[j]=frF[fr[j]][0]; f8[j]=frF[fr[j]][1];
      Z[j]= mode==0 ? (rng()%32 & dimmask) : mode==1 ? ((rng()%3==0)?(1<<(rng()%5)):0) : ((rng()%2)?(int)(rng()%32):0); }
    bool a=grid9(Z), b=grid_indep(f7,f8,Z);
    if(a==b) ++agree; else ++dis; if(b) ++pos;
  }
  printf("grid9: Uebereinstimmung %ld, Abweichung %ld, positive Faelle %ld\n",agree,dis,pos);
  // rr: compare with brute-force enumeration of subspaces
  long cmp=0,bad=0;
  for(int it=0;it<400;++it){
    int n=1+rng()%6; vector<int> I; for(int j=0;j<n;++j){ fr[j]=rng()%42; I.push_back(j);} 
    int d=rng()%(n/2+1);
    vector<vector<int>> D; rr(D,I,d,0);
    set<vector<int>> got; for(auto&R:D){ set<int> s; int m=R.size(); for(int u=0;u<(1<<m);++u){int x=0;for(int k=0;k<m;++k) if(u>>k&1) x^=R[k]; s.insert(x);} got.insert(vector<int>(s.begin(),s.end())); }
    if(got.size()!=D.size()) ++bad; // duplicates would show here
    // brute force: all d-dim subspaces of F2^n, no nonzero word inside one line
    int lm[7]={0}; for(int j=0;j<n;++j) lm[fr[j]/6]|=1<<j;
    set<vector<int>> want;
    function<void(int,vector<int>)> rec=[&](int start,vector<int> gens){
      if((int)gens.size()==d){ set<int> s; for(int u=0;u<(1<<d);++u){int x=0;for(int k=0;k<d;++k) if(u>>k&1) x^=gens[k]; s.insert(x);} if((int)s.size()!=(1<<d)) return;
        for(int x:s) if(x) for(int l=0;l<7;++l) if((x&~lm[l])==0) return;
        want.insert(vector<int>(s.begin(),s.end())); return; }
      for(int v=start;v<(1<<n);++v){ gens.push_back(v); rec(v+1,gens); gens.pop_back(); } };
    rec(1,{});
    ++cmp; if(got!=want) ++bad;
  }
  printf("rr: %ld Vergleiche, %ld Abweichungen\n",cmp,bad);
}
