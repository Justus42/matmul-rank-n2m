#include <iostream>
#include <map>
#include <vector>
#include <cassert>
#include <array>
using namespace std;
using Word=long long;
// Nine columns, each collecting five binary components.
Word spread(int x){
    if(x<0)return -1;
    Word y=0;
    for(int i=0;i<9;i++)if(x>>i&1)y|=1LL<<(5*i);
    return y;
}
struct Record{
    int normal;
    Word initial,values[32][2];
};
int main(){
    int n,m;
    int cases=0;
    while(cin>>n){
        assert(n==(cases ? 16 : 28));
        cases++;
        unsigned groups[8];
        for(auto& g:groups)cin>>g;
        cin>>m;
        vector<Record> records(m);
        for(auto& r:records){
            int p,q,x;cin>>p>>q>>x;
            r.normal=0;
            for(int i=0;i<3;i++)for(int j=0;j<3;j++)
                if(i!=j && (p>>i&1) && (q>>j&1))r.normal^=1<<(5*(3-i-j));
            r.initial=spread(x)<<4;
            for(int i=0;i<n;i++)for(auto& w:r.values[i]){cin>>x;w=spread(x);}
        }
        map<int,int> hist;
        for(int a=0;a<n;a++)for(int b=0;b<n;b++)
        for(int c=0;c<n;c++)for(int d=0;d<n;d++){
            int basis[15]{},rank=0;
            array<unsigned long long,15> transpose{};
            int cols=0;
            for(auto& r:records){
                for(auto u:r.values[a])if(u>=0)
                for(auto v:r.values[b])if(v>=0)
                for(auto w:r.values[c])if(w>=0)
                for(auto z:r.values[d])if(z>=0){
                    Word y=r.initial|u|(v<<1)|(w<<2)|(z<<3);
                    int i=0;
                    while(i<8 && (groups[i]>>(y&31)&1)){i++;y>>=5;}
                    if(i!=8)continue;
                    int x=r.normal*y;
                    // Independent transpose check with explicit 3 by 5 entries.
                    assert(cols<64);
                    for(int j=0;j<3;j++)if(r.normal>>(5*j)&1)
                        for(int k=0;k<5;k++)if(y>>k&1)
                            transpose[3*k+j]|=1ULL<<cols;
                    cols++;
                    while(x){
                        int j=__builtin_ctz(x);
                        if(!basis[j]){basis[j]=x;rank++;break;}
                        x^=basis[j];
                    }
                }
            }
            int check=0;
            for(int j=0;j<cols;j++){
                int i=check;
                while(i<15 && !(transpose[i]>>j&1))i++;
                if(i==15)continue;
                swap(transpose[i],transpose[check]);
                for(int k=check+1;k<15;k++)
                    if(transpose[k]>>j&1)transpose[k]^=transpose[check];
                check++;
            }
            assert(rank==check);
            hist[rank]++;
        }
        assert(hist.rbegin()->first==12);
        cout<<"case "<<cases<<" lifts "<<n;
        for(auto [k,v]:hist)cout<<" "<<k<<"="<<v;
        cout<<endl;
    }
    assert(cases==7);
}
