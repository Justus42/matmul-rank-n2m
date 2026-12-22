#include <bits/stdc++.h>
using namespace std;
constexpr int NW=25;
using B=array<uint64_t,NW>;
int nw,N,K;
B inter(B const&a,B const&b){B x{};for(int i=0;i<nw;i++)x[i]=a[i]&b[i];return x;}
struct Basis{vector<pair<int,B>> v;void add(B x){if(v.size()>=8)return;for(auto &[i,y]:v)if((x[i/64]>>(i%64))&1)for(int j=0;j<nw;j++)x[j]^=y[j];for(int j=nw-1;j>=0;j--)if(x[j]){int i=j*64+63-__builtin_clzll(x[j]);v.push_back({i,x});return;}}int rank(){return v.size();}};
B F[8];vector<B>C;vector<int> coeff,cl,qs,ps;
bool good(B const&T){Basis b;for(auto &f:F)b.add(inter(f,T));return b.rank()==8;}
int rank6(vector<int>const&a){int b[6]={},r=0;for(int v:a){int x=coeff[v];while(x){int i=31-__builtin_clz(x);if(b[i])x^=b[i];else{b[i]=x;r++;break;}}}return r;}
long long basepairs=0,basegood=0,basecand=0,nodes[9]={};int max6=0;vector<int> sel;
bool find4(B const&T,vector<int>const&cand){
    int n=sel.size();nodes[n]++;int r=rank6(sel);max6=max(max6,r);
    if(n==8){if(r<6)return false;cout<<"WITNESS keys:";for(int k:sel)cout<<" "<<k;cout<<"\nrows:";for(int i=0;i<N;i++)if(T[i/64]>>(i%64)&1)cout<<" "<<i;cout<<"\n";return true;}
    if((int)cand.size()<8-n||r+8-n<6)return false;
    auto possible=sel;possible.insert(possible.end(),cand.begin(),cand.end());if(rank6(possible)<6)return false;
    for(int at=0;at<(int)cand.size()&&at+8-n<=(int)cand.size();at++){
        int k=cand[at];B U=inter(T,C[k]);if(!good(U))continue;
        vector<int> nc;for(int j=at+1;j<(int)cand.size();j++)if(good(inter(U,C[cand[j]])))nc.push_back(cand[j]);
        if(nc.size()<size_t(7-n))continue;
        sel.push_back(k);if(find4(U,nc))return true;sel.pop_back();
    }
    return false;
}
int main(){
    for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int a=0;a<4;a++)for(int b=0;b<4;b++)if(a||b){
        if(a!=0&&p!=1)continue;
        ps.push_back(p);qs.push_back(q);cl.push_back(a);
        coeff.push_back((a&1?q:0)^(b&1?1:0)^(((a&2?q:0)^(b&2?1:0))<<3));
    }
    cin>>N>>K;assert((int)coeff.size()==K);nw=(N+63)/64;assert(nw<=NW);C.resize(K);
    for(int i=0;i<N;i++){int R,S,bits,feat;string mask,z;cin>>R>>S>>bits>>mask>>z>>feat;
      for(int j=0;j<6;j++)if(feat>>j&1)F[j][i/64]|=1ULL<<(i%64);
      for(int j=0;j<2;j++)if(mask[j]=='1')F[6+j][i/64]|=1ULL<<(i%64);
      for(int k=0;k<K;k++)if(z[k]!='.')C[k][i/64]|=1ULL<<(i%64);
    }
    B all{};for(int i=0;i<N;i++)all[i/64]|=1ULL<<(i%64);
    vector<int> first;for(int k=0;k<K;k++)if(cl[k]&&good(inter(all,C[k])))first.push_back(k);
    auto off=[&](int k){int a=cl[k],q=qs[k]>>1;return (a&1?q:0)|((a&2?q:0)<<2);};
    auto offrank=[&](vector<int> const& K){int b[4]={},r=0;for(int k:K){int x=off(k);while(x){int i=31-__builtin_clz(x);if(b[i])x^=b[i];else{b[i]=x;r++;break;}}}return r;};
    long long depths[5]={};
    function<bool(B const&,vector<int> const&)> base=[&](B const&T,vector<int> const&cand){
        int n=sel.size();depths[n]++;
        if(n==4){basegood++;vector<int> more;for(int t=0;t<K;t++)if(find(sel.begin(),sel.end(),t)==sel.end()&&good(inter(T,C[t])))more.push_back(t);if(more.size()<4)return false;basecand++;return find4(T,more);}
        for(int at=0;at<(int)cand.size();at++){
            int k=cand[at];B U=inter(T,C[k]);if(!good(U))continue;
            sel.push_back(k);if(offrank(sel)!=n+1){sel.pop_back();continue;}
            vector<int> next;for(int j=at+1;j<(int)cand.size();j++)if(good(inter(U,C[cand[j]])))next.push_back(cand[j]);
            if(next.size()>=size_t(3-n)&&base(U,next))return true;sel.pop_back();
        }return false;
    };
    bool w=base(all,first);
    cout<<"first "<<first.size()<<" basegood "<<basegood<<" basecand "<<basecand<<" witness "<<w<<" maxcoef "<<max6<<" depths";for(auto x:depths)cout<<" "<<x;cout<<" nodes";for(auto x:nodes)cout<<" "<<x;cout<<"\n";
}
