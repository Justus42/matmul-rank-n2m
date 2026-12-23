#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct L{U v[36]={};int rk=0;void add(U x){while(x){int p=63-__builtin_clzll(x);if(v[p])x^=v[p];else{v[p]=x;rk++;return;}}}bool has(U x)const{while(x){int p=63-__builtin_clzll(x);if(!v[p])return false;x^=v[p];}return true;}void put(const L&b){for(U x:b.v)if(x)add(x);}};
int main(int argc,char**argv){assert(argc==2);int mode=atoi(argv[1]);ifstream f("cut"+to_string(mode)+".in");int n;assert(bool(f>>n));vector<int> rest;for(int z=0;z<n;z++){int side,p,m;f>>side>>p>>m;vector<U>T(m);for(auto&t:T)f>>t;int ng;f>>ng;map<int,L> G;for(int i=0;i<ng;i++){int w,l;f>>w>>l;for(int j=0;j<l;j++){U x;f>>x;G[w].add(x);}}
 vector<int>K;for(auto&[w,g]:G)if(w)K.push_back(w);L base; if(G.count(0))base=G[0];L all=base;for(auto&[w,g]:G)all.put(g);auto contains=[&](const L& b){for(U t:T)if(!b.has(t))return false;return true;};if(!contains(all)){cout<<z<<" "<<side<<" "<<p<<" ALL_FAIL\n";continue;}
 unordered_map<int,L> H(G.begin(),G.end());auto get=[&](L&b,int w){auto it=H.find(w);if(it!=H.end())b.put(it->second);};int tests=0;bool pass=contains(base);vector<int>witness;
 for(int i=0;i<(int)K.size()&&!pass;i++){int a=K[i];L A=base;get(A,a);tests++;if(contains(A)){pass=true;witness={a};break;}
  for(int j=i+1;j<(int)K.size()&&!pass;j++){int b=K[j];L B=A;get(B,b);get(B,a^b);tests++;if(contains(B)){pass=true;witness={a,b};break;}
   for(int k=j+1;k<(int)K.size()&&!pass;k++){int c=K[k];if(c==(a^b))continue;L C=B;get(C,c);get(C,a^c);get(C,b^c);get(C,a^b^c);tests++;if(contains(C)){pass=true;witness={a,b,c};break;}}
  }
 }
 cout<<z<<" "<<side<<" "<<p<<" "<<(pass?"PASS":"FAIL")<<" "<<tests<<" ";for(int w:witness)cout<<w<<",";cout<<"\n";if(pass)rest.push_back(z);
 }cout<<"summary "<<mode<<" "<<n<<" "<<rest.size()<<"\n";for(int z:rest)cout<<z<<" ";cout<<"\n";}
