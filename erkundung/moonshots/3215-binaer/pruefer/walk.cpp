#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <set>
#include <vector>
using namespace std;
using V=uint64_t;
using T=array<V,3>;
using S=array<T,75>;
unsigned ranku(S &P,V u) {
    array<V,30> M={};
    for(auto &t:P) if(t[0]==u) for(V z=t[1];z;z&=z-1)
        M[__builtin_ctzll(z)] ^= t[2];
    array<V,45>B={};unsigned r=0;
    for(V z:M) while(z) {
        auto i=63-__builtin_clzll(z);
        if(!B[i]) { B[i]=z;++r;break; }
        z^=B[i];
    }
    return r;
}
int main(int argc,char**argv){
    unsigned long long steps=argc>1?stoull(argv[1]):1000000;
    ifstream f("starts.txt");int n;f>>n;vector<S> starts(n);
    for(auto &P:starts) for(auto &t:P) for(auto &x:t) f>>x;
    mt19937_64 g(20261220); S P; long long checked=0;
    for(unsigned long long it=0;it<steps;++it){
        if(it%512==0) P=starts[g()%n];
        unsigned a,b,k;
        do {a=g()%75;b=g()%75;k=g()%3;}while(a==b || P[a][k]!=P[b][k]);
        unsigned x=(k+1)%3,y=(k+2)%3;
        if(g()&1) swap(x,y);
        P[a][x]^=P[b][x]; P[b][y]^=P[a][y];
        auto out=[&](){ofstream h("walkhit.txt");for(auto t:P)h<<t[0]<<" "<<t[1]<<" "<<t[2]<<"\n";
                      cout<<"candidate at "<<it+1<<"\n";};
        for(auto i:{a,b}) {
          if(!P[i][0]||!P[i][1]||!P[i][2]) {out();return 0;}
          for(unsigned j=0;j<75;++j) if(i!=j && ((P[i][0]==P[j][0])+(P[i][1]==P[j][1])+(P[i][2]==P[j][2]))>=2) {out();return 0;}
        }
        if(k!=0) for(auto i:{a,b}) {
          unsigned cnt=0;for(auto t:P) cnt+=t[0]==P[i][0];
          if(cnt>=3){++checked;if(ranku(P,P[i][0])<cnt){out();return 0;}}
        }
    }
    cout<<"starts "<<n<<", accepted flips "<<steps<<", U-rank checks "<<checked<<", no shortening\n";
}
