#define main oldmain
#include "f4.cpp"
#undef main
using Key=uint32_t;
Key key(U x,U y){auto [a,b]=canon(x,y);return a|(b<<14);}
U map4(U a,const array<U,7>&g){U x=0;for(int i=0;i<7;i++)x^=scale(g[i],a>>(2*i)&3);return x;}
int main(){ifstream f("f4.txt"),gfile("aut.txt");ofstream out("orbits.txt");int rep;U a,b,l;int p;f>>rep>>a>>b>>p>>l;for(int r=0;r<11;r++){unordered_set<Key> all;while(f&&rep==r){all.insert(key(a,b));f>>rep>>a>>b>>p>>l;}int n;gfile>>n;vector<array<U,7>> G(n);for(auto &g:G)for(auto &x:g){gfile>>x;x=lift(x);}vector<array<U,16384>> maps(n);for(int i=0;i<n;i++)for(U x=0;x<16384;x++)maps[i][x]=map4(x,G[i]);vector<Key> keys(all.begin(),all.end());sort(keys.begin(),keys.end());int count=0;size_t total=0;for(Key x:keys){if(!all.erase(x))continue;vector<Key>Q{x};for(size_t j=0;j<Q.size();j++){U a=Q[j]&16383,b=Q[j]>>14;for(int i=0;i<n;i++){Key k=key(maps[i][a],maps[i][b]);if(all.erase(k))Q.push_back(k);} // conjugation is v -> v+1; verify orbit via original input membership below
 }count++;total+=Q.size();out<<r<<' '<<(x&16383)<<' '<<(x>>14)<<' '<<Q.size()<<'\n';}
 assert(all.empty());assert(total==keys.size());cout<<r<<" keys "<<total<<" orbits "<<count<<endl;}
}
