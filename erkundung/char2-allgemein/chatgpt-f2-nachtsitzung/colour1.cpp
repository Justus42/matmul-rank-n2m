#include <bits/stdc++.h>
using namespace std;
using u32=uint32_t;using u64=uint64_t;
struct Gauss {u64 b[45]{};int n=0;void add(u64 x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;++n;return;}}}};
u64 ten(int p,u64 v,int d){u64 z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=v<<(a*d);return z;}
vector<int> elems(u32 m){vector<int>v;while(m){int x=__builtin_ctz(m);m&=m-1;v.push_back(x);}return v;}
u32 addv(u32 m,int v){if(m>>v&1)return m;u32 r=m;while(m){int x=__builtin_ctz(m);m&=m-1;r|=u32(1)<<(x^v);}return r;}
int dim(u32 m){return __builtin_ctz(__builtin_popcount(m));}
struct Tabs{vector<u32>S;map<u32,int>ind;vector<array<unsigned char,32>> add;vector<vector<unsigned char>>join;vector<unsigned char>dims;
Tabs(){} Tabs(u32 M){S={1};ind[1]=0;for(size_t i=0;i<S.size();i++)for(int x:elems(M)){auto r=addv(S[i],x);if(!ind.count(r)){ind[r]=S.size();S.push_back(r);}}assert(S.size()<=256);dims.resize(S.size());add.resize(S.size());join.assign(S.size(),vector<unsigned char>(S.size()));for(size_t i=0;i<S.size();i++){dims[i]=dim(S[i]);for(int x:elems(M))add[i][x]=ind.at(addv(S[i],x));for(size_t j=0;j<S.size();j++){u32 r=S[i];for(int x:elems(S[j]))r=addv(r,x);join[i][j]=ind.at(r);}}}};
struct Key {int p,q,l;u64 e;array<array<int,7>,3>de;vector<int>opts;};
struct Fib{int a,rho,j,BI,cap;array<u32,7>F;};
struct O{array<unsigned char,21>v;u64 e;};
using State=array<unsigned char,21>;
int k,nu,ng,jdim,nb,JA,JB; vector<int>J;array<u32,7>M;array<Tabs,7>T;vector<Key>K;vector<Fib>FS;
int yp[2],yq[2],yc[2],yP[2]; 
vector<array<int,3>> yr[2]; // c0/c1/c2 shifts
struct Tot {u64 yp=0,cap=0,nodes=0,complete=0,irank=0,pass=0,limit=0;}tot;
u64 limit_nodes=0;
int rankpts(unsigned m){int B[3]={};int r=0;for(int p=1;p<8;p++)if(m>>(p-1)&1){int x=p;while(x){int t=31-__builtin_clz(x);if(B[t])x^=B[t];else{B[t]=x;r++;break;}}}return r;}
int overlap(const State&s,int tmax){int z=0;unsigned points=0;for(int p=0;p<7;p++){auto &a=T[p];int i=s[3*p],j=s[3*p+1],k2=s[3*p+2];int o=a.dims[i]+a.dims[j]+a.dims[k2]-a.dims[a.join[a.join[i][j]][k2]];if(o>k)return -1;z+=o;if(z>tmax)return -1;if(o)points|=1u<<p;}if(k==1&&rankpts(points)!=(int)__builtin_popcount(points))return -1;return z;}
State append(State s,const O&o){for(int p=0;p<7;p++)for(int c=0;c<3;c++)s[p*3+c]=T[p].add[s[p*3+c]][o.v[p*3+c]];return s;}
struct IOpt{O o;};
vector<O>inact;
Gauss BB;
vector<vector<O>> Olist;
int target,tmax;
vector<pair<int,int>> selected;
vector<u64>chosen;
int purepoint(const Key&key,int cc) {int p=cc==0?key.p:cc==1?key.q:key.p^key.q;for(int j=0;j<2;j++)if((key.l>>j&1)&&yc[j]!=cc&&yP[j]!=p)return 0;return p;}
u64 ye(int j,const array<int,3>&y){return ten(yq[j],ten(yP[j],y[2],5),15);}
bool testleaf(const State&s){
    ++tot.complete;
    Gauss g=BB;for(u64 e:chosen)g.add(e);
    // All compatible inactives are allowed simultaneously in this relaxation.
    for(const O&o:inact) {if(overlap(append(s,o),tmax)>=0)g.add(o.e);if(g.n==nu){++tot.pass;return true;}}
    ++tot.irank;return false;
}
bool dfs(const State&s,int ix,int n){
    ++tot.nodes;if(limit_nodes&&tot.nodes>=limit_nodes){++tot.limit;return true;}
    if(n==target)return testleaf(s);
    if((int)Olist.size()-ix<target-n)return false;
    for(int j=0;j<(int)Olist[ix].size();j++){
        auto &o=Olist[ix][j];auto ns=append(s,o);if(overlap(ns,tmax)<0)continue;
        chosen.push_back(o.e);selected.push_back({ix,j});
        if(dfs(ns,ix+1,n+1))return true;
        selected.pop_back();chosen.pop_back();
    }
    if(dfs(s,ix+1,n))return true;
    return false;
}
vector<O> opts(const Fib&f,const Key&key,const array<int,3>&a,const array<int,3>&b){
    vector<O>out;int pp[]={key.p,key.q,key.p^key.q};auto y0=ye(0,a),y1=ye(1,b);
    for(int v:key.opts){
        auto D=key.de;u64 e=key.e^ten(key.q,ten(key.p^key.q,v,5),15);
        for(int c=0;c<3;c++){D[c][pp[c]-1]^=v;if(key.l&1)D[c][yP[0]-1]^=a[c];if(key.l&2)D[c][yP[1]-1]^=b[c];}
        if(key.l&1)e^=y0;if(key.l&2)e^=y1;
        vector<array<int,7>>F[3];
        for(int c=0;c<3;c++){
            int pure=purepoint(key,c);
            for(int j:J){
                auto d=D[c];bool valid=true;
                for(int p=0;p<7;p++){d[p]^=j;if(!(f.F[p]>>d[p]&1)|| (pure&&p!=pure-1&&d[p])){valid=false;break;}}
                if(valid)F[c].push_back(d);
            }
            if(F[c].empty())break;
        }
        for(auto A:F[0])for(auto B:F[1])for(auto C:F[2]){O o{};o.e=e;for(int p=0;p<7;p++){o.v[3*p]=A[p];o.v[3*p+1]=B[p];o.v[3*p+2]=C[p];}out.push_back(o);}
    }
    sort(out.begin(),out.end(),[](auto&a,auto&b){return tie(a.v,a.e)<tie(b.v,b.e);});
    out.erase(unique(out.begin(),out.end(),[](auto&a,auto&b){return a.v==b.v&&a.e==b.e;}),out.end());
    return out;
}
bool scan(const Fib&f){
    tmax=f.a+f.rho-f.j;BB=Gauss();inact.clear();
    for(int p=1;p<8;p++)for(int v:elems(f.F[p-1]))BB.add(ten(p,ten(p,v,5),15));
    assert(BB.n==25-f.a);
    for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int v:elems(f.F[p-1]&f.F[q-1]&f.F[(p^q)-1])){
        if(!v)continue;O o{};o.v[3*(p-1)]=v;o.v[3*(q-1)+1]=v;o.v[3*((p^q)-1)+2]=v;o.e=ten(q,ten(p,v,5),15);inact.push_back(o);}
    // For rho=1 the common diagonal relation has nonzero image J, and one colour.
    vector<State> initial;
    if(f.rho){assert(J.size()==2);for(int c=0;c<3;c++){State s{};for(int p=0;p<7;p++)s[p*3+c]=T[p].add[0][J[1]];initial.push_back(s);}}
    else initial.push_back(State{});
    for(auto a:yr[0])for(auto b:yr[1]){
        ++tot.yp;Olist.clear();int valid=0;
        for(auto &key:K){auto O=opts(f,key,a,b);if(!O.empty()){Olist.push_back(move(O));++valid;}}
        int mn=f.rho?7:6;if(valid<mn){++tot.cap;continue;}
        // sorted lists only; new cores have distinct frames.
        sort(Olist.begin(),Olist.end(),[](auto&a,auto&b){return a.size()<b.size();});
        for(target=mn;target<=min(7,valid);target++)for(auto s:initial){
            chosen.clear();selected.clear();
            if(dfs(s,0,0))return true;
        }
    }
    return false;
}
int main(int argc,char**argv){
    if(argc>1)limit_nodes=stoull(argv[1]);int end=argc>2?stoi(argv[2]):-1;
    cin>>k>>nu>>ng>>jdim>>nb;for(int j=0;j<jdim;j++){int x;cin>>x;J.push_back(x);}
    for(int p=0;p<7;p++){cin>>M[p];T[p]=Tabs(M[p]);}
    for(int j=0;j<2;j++){u64 x,y;cin>>yp[j]>>yq[j]>>x>>y;yP[j]=yp[j]?yp[j]:yq[j];yc[j]=yp[j]==0?0:yq[j]==0?1:2;auto W=elems(M[yP[j]-1]);for(int u:W)for(int v:W){array<int,3>a{};a[(yc[j]+1)%3]=u;a[(yc[j]+2)%3]=v;yr[j].push_back(a);}}
    for(int i=0;i<ng;i++){Key key;int n;cin>>key.p>>key.q>>key.l>>n>>key.e;for(int c=0;c<3;c++)for(int p=0;p<7;p++)cin>>key.de[c][p];while(n--){int v;cin>>v;key.opts.push_back(v);}K.push_back(key);}
    set<pair<int,int>>frames;for(auto&key:K)frames.insert({key.p,key.q});assert((int)frames.size()==ng);
    for(int i=0;i<nb;i++){Fib f;cin>>f.a>>f.rho>>f.j>>f.BI>>f.cap;for(auto &x:f.F)cin>>x;FS.push_back(f);}
    int keep=0,lim=0;map<tuple<int,int,int>,array<int,3>>hist;
    for(int i=0;i<nb;i++){if(end>=0&&i>=end)break;auto&f=FS[i];tot=Tot{};bool yes=scan(f);auto &h=hist[{f.a,f.rho,f.j}];h[0]++;if(yes){keep++;h[1]++;}if(tot.limit){++lim;h[2]++;}
        cout<<"F "<<i<<" "<<f.a<<" "<<f.rho<<" "<<f.j<<" "<<yes<<" Y "<<tot.yp<<" cap "<<tot.cap<<" nodes "<<tot.nodes<<" leaves "<<tot.complete<<" irank "<<tot.irank<<" pass "<<tot.pass<<" limit "<<tot.limit<<"\n"<<flush;
    }
    for(auto&[z,h]:hist){auto[a,r,j]=z;cout<<"H "<<a<<" "<<r<<" "<<j<<" "<<h[0]<<" "<<h[1]<<" "<<h[2]<<"\n";}
    cout<<"TOTAL "<<nb<<" "<<keep<<" "<<lim<<"\n";
}
