#include <bits/stdc++.h>
using namespace std;using U=uint32_t;
U key(int x,int y){int a=min({x,y,x^y});int b=max({x,y,x^y}); // canonical RREF 2D: smallest nonzero and smallest independent (second-smallest)
 int c=x^y;int q=x+y+c-a-b;return U(a)|(U(q)<<14);}
int par(int a){return __builtin_parity((unsigned)a);}
int main(int argc,char**argv){
 ifstream F(argv[1]);vector<array<int,128>>G;int a;
 while(F>>a){array<int,7>M{};M[0]=a;for(int i=1;i<7;i++)F>>M[i];array<int,128>A{};for(int v=0;v<128;v++)for(int i=0;i<7;i++)A[v]|=par(v&M[i])<<i;G.push_back(A);}
 assert(G.size()==10);
 unordered_map<U,int> data;ifstream I(argv[2]);int b,c,d,deg;
 while(I>>a>>b>>c>>d>>deg){U k=key(a|(b<<7),c|(d<<7));auto p=data.emplace(k,deg);assert(p.first->second==deg);}
 cerr<<"unique input "<<data.size()<<'\n';
 unordered_set<U>seen;vector<pair<U,int>>R;
 for(auto [k,dg]:data){
  if(seen.count(k))continue;
  vector<U>Q{k};seen.insert(k);U minK=k;int marked=0;
  for(size_t j=0;j<Q.size();j++){
   U v=Q[j];int x=v&16383,y=v>>14;minK=min(minK,v);
   auto it=data.find(v);if(it!=data.end()){assert(it->second==dg);marked++;}
   auto add=[&](U w){if(seen.insert(w).second)Q.push_back(w);};
   for(auto &g:G){
    auto f=[&](int w){return g[w&127]|(g[w>>7]<<7);};
    add(key(f(x),f(y)));
   }
   auto swap=[](int w){return (w>>7)|((w&127)<<7);};
   auto trans=[](int w){return w^(w>>7);};
   add(key(swap(x),swap(y)));add(key(trans(x),trans(y)));
  }
  assert(marked);R.push_back({minK,dg});
 }
 sort(R.begin(),R.end());map<int,int>C;ofstream O(argv[3]);
 for(auto [k,dg]:R){int x=k&16383,y=k>>14;O<<(x&127)<<' '<<(x>>7)<<' '<<(y&127)<<' '<<(y>>7)<<' '<<dg<<'\n';C[dg]++;}
 cout<<"unique "<<data.size()<<" orbit closure "<<seen.size()<<" representatives "<<R.size()<<'\n';
 for(auto [d,n]:C)cout<<d<<' '<<n<<'\n';
}
