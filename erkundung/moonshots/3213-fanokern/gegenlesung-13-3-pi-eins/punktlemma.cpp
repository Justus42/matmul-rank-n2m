// Independent check of the point lemma (chatgpt-13-3-pi-eins.md, section 5).
// Model: point blocks U_T (dim d_T in {0,1,2}) at the seven Fano points T,
// formal sum F = (+)_T U_T, right space W = F / <k> with k_T != 0 exactly on S
// (h = 1), or W = F (h = 0). B = sum_T T (x) U_T inside A (x) W.
// For every nonzero class eta in (A (x) W)/B count the points P with a
// representative P (x) rho, rho in W. Report the maximum per |S|.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
struct Basis { u64 p[64]={0}; int n=0;
  u64 red(u64 x) const { for(int i=63;i>=0;--i) if((x>>i&1)&&p[i]) x^=p[i]; return x; }
  bool add(u64 x){ x=red(x); if(!x) return false; int h=63-__builtin_clzll(x); p[h]=x; ++n;
    for(int i=0;i<64;++i) if(i!=h&&p[i]&&(p[i]>>h&1)) p[i]^=x; return true; } };
int main(){
  map<int,int> best; map<int,map<int,long>> hist;
  // per point: 0 = empty, 1 = dim1 not in S, 2 = dim1 in S, 3 = dim2 not in S, 4 = dim2 in S
  int cfg[8];
  long total=0;
  for(int code=0;code<78125;++code){
    int c=code; int dim=0;
    for(int T=1;T<8;++T){cfg[T]=c%5;c/=5; dim+= (cfg[T]==0?0:(cfg[T]<=2?1:2));}
    int s=0; for(int T=1;T<8;++T) if(cfg[T]==2||cfg[T]==4) ++s;
    if(s==1) continue;            // a single support block cannot carry a kernel vector
    int w = dim - (s?1:0);        // right width
    if(w<=0||w>9) continue;
    // formal coordinates: block T occupies offsets; build W = F/<k> by eliminating
    // one coordinate: choose the first support coordinate as dependent.
    vector<vector<int>> blk(8); int off=0;
    for(int T=1;T<8;++T){int d=(cfg[T]==0?0:(cfg[T]<=2?1:2)); for(int i=0;i<d;++i) blk[T].push_back(off++);}
    // k = sum of first coordinates of support blocks
    u64 k=0; for(int T=1;T<8;++T) if(cfg[T]==2||cfg[T]==4) k|=1ULL<<blk[T][0];
    // projection F -> W: express via quotient basis; eliminate highest bit of k
    int hk = k? 63-__builtin_clzll(k) : -1;
    auto proj=[&](u64 x)->u64{ if(hk>=0 && (x>>hk&1)) x^=k; if(hk<0) return x;
      u64 lo=x&((1ULL<<hk)-1), hi=x>>(hk+1); return lo|(hi<<hk); };
    auto ten=[&](int P,u64 r)->u64{ u64 z=0; for(int i=0;i<3;++i) if(P>>i&1) z|=r<<(w*i); return z; };
    Basis B;
    for(int T=1;T<8;++T) for(int i:blk[T]) B.add(ten(T,proj(1ULL<<i)));
    unordered_map<u64,int> pts;
    for(int P=1;P<8;++P) for(u64 r=1;r<(1ULL<<w);++r){ u64 z=B.red(ten(P,r)); if(z) pts[z]|=1<<P; }
    int mx=0; for(auto&kv:pts){int q=__builtin_popcount(kv.second); mx=max(mx,q); hist[s][q]++;}
    best[s]=max(best[s],mx); ++total;
  }
  printf("Konfigurationen %ld\n",total);
  for(auto&kv:best){ printf("Traeger %d: Punktmaximum %d  Histogramm:",kv.first,kv.second);
    for(auto&h:hist[kv.first]) printf(" %d:%ld",h.first,h.second); printf("\n"); }
}
