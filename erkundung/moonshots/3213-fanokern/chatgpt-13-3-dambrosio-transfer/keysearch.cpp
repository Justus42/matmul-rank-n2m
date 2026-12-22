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
        if(a!=0&&!(a==1&&p==1)&&!(a==2&&p==2))continue;
        ps.push_back(p);qs.push_back(q);cl.push_back(a);
        coeff.push_back((a==1?q:0)^(b&1?1:0)^(((a==2?q:0)^(b&2?2:0))<<3));
    }
    cin>>N>>K;assert((int)coeff.size()==K);nw=(N+63)/64;assert(nw<=NW);C.resize(K);
    for(int i=0;i<N;i++){int R,S,bits,feat;string mask,z;cin>>R>>S>>bits>>mask>>z>>feat;
      for(int j=0;j<6;j++)if(feat>>j&1)F[j][i/64]|=1ULL<<(i%64);
      for(int j=0;j<2;j++)if(mask[j]=='1')F[6+j][i/64]|=1ULL<<(i%64);
      for(int k=0;k<K;k++)if(z[k]!='.')C[k][i/64]|=1ULL<<(i%64);
    }
    vector<pair<int,int>> pairs[3];
    for(int i=0;i<K;i++)if(cl[i])for(int j=i+1;j<K;j++)if(cl[j]==cl[i]){
        int p=ps[i];if(qs[i]==qs[j]||(qs[i]^qs[j])==p)continue;
        if(good(inter(C[i],C[j])))pairs[cl[i]].push_back({i,j});
    }
    cout<<"valid pairs "<<pairs[1].size()<<" "<<pairs[2].size()<<endl;
    bool w=false;
    for(auto [i,j]:pairs[1]){B T=inter(C[i],C[j]);for(auto [k,l]:pairs[2]){
        basepairs++;B U=inter(inter(T,C[k]),C[l]);if(!good(U))continue;basegood++;
        sel={i,j,k,l};
        vector<int> cand;for(int t=0;t<K;t++)if(t!=i&&t!=j&&t!=k&&t!=l&&good(inter(U,C[t])))cand.push_back(t);
        if(cand.size()<4)continue;basecand++;
        if(find4(U,cand)){w=true;goto done;}
    }}
done:
    cout<<"basepairs "<<basepairs<<" basegood "<<basegood<<" basecand "<<basecand<<" witness "<<w<<" maxcoef "<<max6<<" nodes";for(auto x:nodes)cout<<" "<<x;cout<<"\n";
}
