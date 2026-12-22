#include <bits/stdc++.h>
using namespace std;
constexpr int NW=37;
using B=array<uint64_t,NW>;
int nw;
B intersect(const B&a,const B&b){B x{};for(int i=0;i<nw;i++)x[i]=a[i]&b[i];return x;}
bool same(const B&a,const B&b){for(int i=0;i<nw;i++)if(a[i]!=b[i])return false;return true;}
bool atleast8(const B&a){int s=0;for(int i=0;i<nw;i++){s+=__builtin_popcountll(a[i]);if(s>=8)return true;}return false;}
struct Hash { size_t operator()(B const&x)const{uint64_t h=0x9e3779b97f4a7c15ULL;for(int i=0;i<nw;i++)h^=x[i]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);return h;}};
struct Basis{vector<pair<int,B>> v;void add(B x){if(v.size()>=8)return;for(auto &[i,y]:v)if((x[i/64]>>(i%64))&1)for(int j=0;j<nw;j++)x[j]^=y[j];for(int j=nw-1;j>=0;j--)if(x[j]){int i=j*64+63-__builtin_clzll(x[j]);v.push_back({i,x});return;}}int rank(){return v.size();}};
vector<B> C,V;B p[2],features[6];int N,K;unordered_set<B,Hash> seen;long long nodes=0;int maxr=0;long long hist[9]={};vector<int> stackC;
bool search(B const&T){
    if(!seen.insert(T).second)return false;
    nodes++;if(nodes%100000==0)cerr<<"nodes "<<nodes<<" max "<<maxr<<" depth "<<stackC.size()<<endl;
    Basis bf;for(int i=0;i<2;i++)bf.add(intersect(p[i],T));for(auto&f:features)bf.add(intersect(f,T));if(bf.rank()<8)return false;
    Basis bc,bu;for(int i=0;i<2;i++)bc.add(intersect(p[i],T));bu=bc;
    vector<int> common;vector<pair<int,B>> children;children.reserve(K);
    for(int k=0;k<K;k++){
        B U=intersect(T,C[k]);
        if(same(T,U)){common.push_back(k);bc.add(intersect(T,V[k]));bu.add(intersect(T,V[k]));}
        else if(atleast8(U)){children.push_back({k,U});bu.add(intersect(T,V[k]));}
    }
    int r=bc.rank();hist[r]++;maxr=max(maxr,r);
    if(r>=8&&common.size()>=8){cout<<"WITNESS nodes "<<nodes<<" common "<<common.size()<<"\n";for(int k:common)cout<<k<<" ";cout<<"\n";for(int i=0;i<N;i++)if(T[i/64]>>(i%64)&1)cout<<i<<" ";cout<<"\n";return true;}
    if(bu.rank()<8||children.size()+common.size()<8)return false;
    for(auto &[k,U]:children)if(!seen.count(U)){stackC.push_back(k);if(search(U))return true;stackC.pop_back();}
    return false;
}
int main(){cin>>N>>K;nw=(N+63)/64;assert(nw<=NW);C.resize(K);V.resize(K);B T{};for(int t=0;t<N;t++){int R,S,bits;string mask,z;int feat;cin>>R>>S>>bits>>mask>>z>>feat;for(int i=0;i<6;i++)if(feat>>i&1)features[i][t/64]|=1ULL<<(t%64);assert((int)z.size()==K);T[t/64]|=1ULL<<(t%64);for(int i=0;i<2;i++)if(mask[i]=='1')p[i][t/64]|=1ULL<<(t%64);for(int k=0;k<K;k++){if(z[k]!='.')C[k][t/64]|=1ULL<<(t%64);if(z[k]=='1')V[k][t/64]|=1ULL<<(t%64);}}
    bool w=search(T);cout<<"nodes "<<nodes<<" max_capped "<<maxr<<" witness "<<w<<" hist";for(auto h:hist)cout<<" "<<h;cout<<"\n";
}
