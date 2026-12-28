#ifndef CURVE_INCLUDED
#define main curve_main
#include "curve.cpp"
#undef main
#endif
using Bit=array<uint64_t,3>; bool CONT=false;
bool nz(Bit x){return x[0]||x[1]||x[2];}
Bit bx(Bit a,Bit b){for(int i=0;i<3;i++)a[i]^=b[i];return a;}
int high(Bit a){for(int i=2;i>=0;i--)if(a[i])return 64*i+63-__builtin_clzll(a[i]);return -1;}
void put(Bit&x,U a,int k){x[k/64]^=uint64_t(a)<<(k%64);if(k%64>32&&k/64+1<3)x[k/64+1]^=uint64_t(a)>>(64-k%64);}
Bit reduce(Bit x,const Big&B){for(int k=high(x);k>=0;k--)if((x[k/64]>>(k%64)&1)&&B.d[k][k/64])x=bx(x,B.d[k]);return x;}
vector<Bit> vectors(const Big&B){vector<Bit>x;for(auto a:B.d)if(nz(a))x.push_back(a);return x;}
Bit raw(int a,U b){Bit x{};for(int i=0;i<3;i++){if(a>>i&1){put(x,b&32767,15*i);put(x,b>>15,45+15*i);}if(a>>(i+3)&1){put(x,b&32767,45+15*i);put(x,b>>15,90+15*i);}}return x;}
vector<Bit> targs(){vector<Bit>x;for(int i=0;i<3;i++)for(int j=0;j<15;j++)x.push_back(bx(prod(1<<i,1<<(j+15)),prod(1<<(i+3),1<<j)));return x;}
int remp(int a,int b){assert(b);while(a&&lead(a)>=lead(b))a^=b<<(lead(a)-lead(b));return a;}
int gcdp(int a,int b){while(b){int r=remp(a,b);a=b;b=r;}return a;}
int divp(int a,int b){assert(b);int q=0;while(a&&lead(a)>=lead(b)){int k=lead(a)-lead(b);a^=b<<k;q^=1<<k;}return a?-1:q;}
int rank4(vector<array<int,6>> A){int r=0;for(int j=0;j<6;j++){int k=r;while(k<(int)A.size()&&!A[k][j])k++;if(k==(int)A.size())continue;swap(A[k],A[r]);int d=fi[A[r][j]];for(int k=0;k<6;k++)A[r][k]=fm[d][A[r][k]];for(int i=r+1;i<(int)A.size();i++)if(A[i][j]){int s=A[i][j];for(int k=j;k<6;k++)A[i][k]^=fm[s][A[r][k]];}r++;}return r;}
int det5(vector<array<int,6>> A,int omit){int D[64]={};D[0]=1;for(int i=0;i<5;i++){int E[64]={};for(int m=0;m<64;m++)if(D[m])for(int j=0;j<6;j++)if(j!=omit&&!(m>>j&1))E[m|(1<<j)]^=pmul(D[m],A[i][j]);memcpy(D,E,sizeof D);}return D[63^(1<<omit)];}
vector<int> relation(U P,U Q){vector<array<int,6>> rows,A,Ev;field(4,7);for(U R:{P,Q})for(int i=0;i<3;i++){array<int,6>x{},y{};for(int j=0;j<6;j++)for(int k=0;k<7;k++)if(T[j][i]>>k&1)x[j]^=R>>(3*k)&7;for(int j=0;j<6;j++)y[j]=remp(x[j],7);rows.push_back(x);auto tmp=Ev;tmp.push_back(y);if(rank4(tmp)>(int)Ev.size()){Ev=tmp;A.push_back(x);}}
 assert(A.size()==5);vector<int> L(6);int g=0;for(int j=0;j<6;j++){L[j]=det5(A,j);g=gcdp(g,L[j]);}assert(g);for(auto row:rows){int z=0;for(int j=0;j<6;j++)z^=pmul(row[j],L[j]);if(z)return {};}
 for(int &x:L)x=divp(x,g);return L;}
int xival(int a,U b,const array<array<int,15>,3>&Xi){int g=0;for(int i=0;i<3;i++){int l=(a>>i&1)|((a>>(i+3)&1)<<1);int v=0;for(int j=0;j<15;j++){if(b>>j&1)v^=Xi[i][j];if(b>>(j+15)&1)v^=(Xi[i][j]<<1);}if(!l){if(v)return -1;}else{int w=divp(v,l);if(w<0)return -1;if(a>>(i+3)&1)g^=w;}}return g;}
struct Op{int a;vector<U>B;vector<int>xi;};
// 0=excluded, 1=retained by actual shared signature space, 2=retained at cap, 3=coarse bound retained (not searched)
int sigtest(const Big&Y,const Big&EY,const vector<Op>&O,int u,const vector<Bit>&targets,bool quad){Big base=Y;map<Bit,vector<Bit>> A;
 for(auto&o:O){map<int,pair<Bit,Bit>> D;for(int i=0;i<(int)o.B.size();i++){U b=o.B[i];int v=o.xi[i];Bit s=reduce(raw(o.a,b),EY),p=prod(o.a,b);put(s,v,135);put(p,v,180);while(nz(s)){int k=high(s);if(D.count(k)){s=bx(s,D[k].first);p=bx(p,D[k].second);}else{D[k]={s,p};break;}}if(!nz(s))base.add(p);}
 if(D.size()>12)return 2;vector<pair<Bit,Bit>> vec{{Bit{},Bit{}}};for(auto &[_,q]:D){int n=vec.size();for(int i=0;i<n;i++)vec.push_back({bx(vec[i].first,q.first),bx(vec[i].second,q.second)});}for(auto [s,p]:vec)if(nz(s))A[s].push_back(p);}
 Big tg;for(auto x:targets)tg.add(reduce(x,base));vector<Bit>tgV=vectors(tg);map<Bit,vector<Bit>> C;vector<int>dim;vector<Bit> keys,xi;Big all;
 for(auto &[s,L]:A){Big B;for(auto x:L)B.add(reduce(x,base));C[s]=vectors(B);dim.push_back(B.r);keys.push_back(s);if((s[2]>>7)&511)xi.push_back(s);for(auto x:C[s])all.add(x);}
 if(xi.empty())return 0;for(auto x:tgV)if(!all.has(x))return 0;sort(dim.rbegin(),dim.rend());int bound=0;for(int i=0;i<min((int)dim.size(),(1<<u)-1);i++)bound+=dim[i];if(bound<tg.r)return 0;
 if(u==3&&keys.size()>(CONT?128:24))return 3; if(u==2&&keys.size()>(CONT?256:64))return 3;
 auto testspace=[&](vector<Bit>const&v){if(quad&&none_of(v.begin(),v.end(),[](Bit s){return (s[2]>>16)&7;}))return false;Big B;for(auto s:v)if(C.count(s))for(auto x:C[s])B.add(x);for(auto x:tgV)if(!B.has(x))return false;return true;};
 long long tests=0;set<vector<Bit>> seen;for(auto s:xi){if(testspace({s}))return 1;if(u==1)continue;for(auto t:keys)if(t!=s){vector<Bit>v{s,t,bx(s,t)};sort(v.begin(),v.end());if(!seen.insert(v).second)continue;if(++tests>(u==3?(CONT?8000:400):u==2?(CONT?5000:1000):20000))return 2;if(testspace(v))return 1;if(u==2)continue;for(auto w:keys)if(find(v.begin(),v.end(),w)==v.end()){vector<Bit>z=v;z.push_back(w);for(auto x:v)z.push_back(bx(x,w));sort(z.begin(),z.end());if(!seen.insert(z).second)continue;if(++tests>(u==3?(CONT?8000:400):u==2?(CONT?5000:1000):20000))return 2;if(testspace(z))return 1;}}}return 0;}
int kzero(U P,U Q,int a,U b){map<U,int>D;for(int z=0;z<8;z++)D[(z&1?P:0)^(z&2?Q:0)^(z&4?Q<<1:0)]=z;assert(D.size()==8);int k=0;for(int i=0;i<3;i++){U w=0;for(int j=0;j<30;j++)if(b>>j&1)w^=Wmap[a*3+i][j];assert(D.count(w));k|=(D[w]&1)<<i;}assert(!__builtin_parity(k&(a&7))&&!__builtin_parity(k&(a>>3)));return k;}
int process(U P,U Q,bool quad,int u){auto L=relation(P,Q);if(L.empty())return -1;B<6>C;int deg=0;for(int x:L)if(x)deg=max(deg,lead(x));for(int k=0;k<=deg;k++){U w=0;for(int j=0;j<6;j++)if(L[j]>>k&1)w|=1<<j;C.add(w);}if(C.r>2*u||(u==1&&deg>1))return -2;
 array<array<int,15>,3>Xi{};for(int i=0;i<3;i++)for(int k=0;k<15;k++)for(int j=0;j<6;j++)if(__builtin_parity(T[j][i]&(X[k]>>(7*i)&127)))Xi[i][k]^=L[j];
 B<21>S;S.add(P);S.add(Q);S.add(Q<<1);if(!quad)S.add(P<<1);Big Y, EY, all;vector<Op>O;B<6>Wspan;
 for(int a=1;a<64;a++){B<21>YS;int ka=kap(a);if(!rank2(a)){YS.add(pm(Q,ka));if(!quad)YS.add(pm(P,ka));}auto BB=allowed(a,rank2(a)?S:YS);vector<int>vs;
 if(!rank2(a)){map<U,int>D;D[0]=0;if(quad)D[pm(Q,ka)]=1;else{D[pm(P,ka)]=1;D[pm(Q,ka)]=2;D[pm(P,ka)^pm(Q,ka)]=3;}
 for(U b:BB){Y.add(prod(a,b));EY.add(raw(a,b));all.add(prod(a,b));U z=0;for(int i=0;i<3;i++){U w=0;for(int k=0;k<30;k++)if(b>>k&1)w^=Wmap[a*3+i][k];assert(D.count(w));z|=D[w]<<(2*i);}Wspan.add(z);}continue;}
 for(U b:BB){int v=xival(a,b,Xi);assert(v>=0&&v<512);if(quad)v|=kzero(P,Q,a,b)<<9;vs.push_back(v);}if(u==1){ // impose all positive coefficients zero
  array<U,12>eq{};for(int j=0;j<(int)vs.size();j++)for(int k=1;k<12;k++)if(vs[j]>>k&1)eq[k]|=1u<<j;
  B<30>g;for(U x:eq)g.add(x); // kernel only first BB.size variables
  vector<U>newB;vector<int>newV;for(U x:g.ker())if((x>>BB.size())==0){U b=0;int v=0;for(int j=0;j<(int)BB.size();j++)if(x>>j&1){b^=BB[j];v^=vs[j];}newB.push_back(b);newV.push_back(v);}BB=newB;vs=newV;}
 for(int k=0;k<(int)BB.size();k++){auto v=prod(a,BB[k]);put(v,vs[k],180);all.add(v);}O.push_back({a,BB,vs});}
 if(Wspan.r<4-u)return -3;auto tg=targs();for(auto v:tg)if(!all.has(v))return -4;
 return sigtest(Y,EY,O,u,tg,quad);
}
int coarse_run(int argc,char**argv){string mode=argv[1];bool quad=mode=="Q";ifstream f("input/tables.txt"),g(mode+"rest.txt");ofstream out(mode+"coarse-rest.txt");int r;U P,Q;int mask;g>>r>>P>>Q>>mask;for(int rep=0;rep<11;rep++){for(auto&t:T){U z;f>>z;for(int h=0;h<3;h++)t[h]=(z>>(7*h))&127;}setup();map<pair<int,int>,long long>cnt;while(g&&r==rep){for(int u=1;u<=3;u++)if(mask>>(u-1)&1){int s=process(P,Q,quad,u);cnt[{u,s}]++;if(s>0)out<<r<<' '<<P<<' '<<Q<<' '<<u<<' '<<s<<'\n';}g>>r>>P>>Q>>mask;}cout<<rep;for(auto [k,v]:cnt)cout<<" ("<<k.first<<','<<k.second<<")="<<v;cout<<endl;}return 0;}

#ifndef COARSE_AS_LIBRARY
int main(int argc,char**argv){return coarse_run(argc,argv);}
#endif
