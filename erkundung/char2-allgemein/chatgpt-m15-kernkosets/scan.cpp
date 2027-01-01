#include <array>
#include <vector>
#include <set>
#include <map>
#include <tuple>
#include <algorithm>
#include <iostream>
#include <cassert>
using namespace std;
using P=array<int,8>;
struct Basis {array<int,32>b{};int r=0;void add(int x){while(x){int i=31-__builtin_clz((unsigned)x);if(b[i])x^=b[i];else{b[i]=x;r++;break;}}}};
struct Pal{P a{};int d=0; array<int,3> nr{}; int mask=0; vector<array<int,3>> maps; int ncoll=0, maxocc=0;};
vector<array<int,8>> G;
vector<Pal> all[3],rep[3];
void gen(){
 for(int x=1;x<8;x++)for(int y=1;y<8;y++)for(int z=1;z<8;z++){Basis b;b.add(x);b.add(y);b.add(z);if(b.r==3){P g{};for(int a=1;a<8;a++)g[a]=((a&1)?x:0)^((a&2)?y:0)^((a&4)?z:0);G.push_back(g);}}
 for(int d=0;d<=2;d++){
  int end=1;for(int i=0;i<7;i++)end*=d+1;
  set<P> seen;
  for(int n=0;n<end;n++){Pal t;t.d=d;int v=n;for(int i=1;i<8;i++){t.a[i]=v%(d+1);v/=d+1;t.nr[t.a[i]]++;if(t.a[i])t.mask|=1<<i;}
   if((d>=1&&!t.nr[1])||(d==2&&!t.nr[2]))continue;
   t.ncoll=(t.nr[1]>1)+(t.nr[2]>1);t.maxocc=max(t.nr[1],t.nr[2]);
   // all maps by quotient basis symmetry; exact zero or equal or independent values.
   for(int a=0;a<=(d>=1&&t.nr[1]==1?1:0);a++)for(int b=0;b<=(d==2&&t.nr[2]==1?2:0);b++){
    if(!a&&b==2)continue;
    t.maps.push_back({0,a,b});}
   all[d].push_back(t);if(seen.count(t.a))continue;
   rep[d].push_back(t);for(auto g:G){P b{};for(int i=1;i<8;i++)b[i]=t.a[g[i]];seen.insert(b);if(d==2){for(int i=1;i<8;i++)if(b[i])b[i]=3-b[i];seen.insert(b);}}
  }
 }
}
bool stabilizes(const Pal&a,const P&g){bool same=true,flip=a.d==2;for(int p=1;p<8;p++){same&=a.a[p]==a.a[g[p]];flip&=a.a[p]==(a.a[g[p]]?3-a.a[g[p]]:0);}return same||flip;}
vector<Pal> reps(const vector<Pal>&v,const vector<P>&gs){set<P>seen;vector<Pal>r;for(const auto&a:v){if(seen.count(a.a))continue;r.push_back(a);for(const auto&g:gs){P b{};for(int p=1;p<8;p++)b[p]=a.a[g[p]];seen.insert(b);if(a.d==2){for(int p=1;p<8;p++)if(b[p])b[p]=3-b[p];seen.insert(b);}}}return r;}
struct Case{int pi,u,d,q;};
vector<Case> cases={{1,0,1,0},{1,1,1,0},{2,0,1,0},{2,0,1,1},{2,1,1,1},{2,2,1,1},{3,0,1,1},{3,1,1,1},{4,0,1,1}};
struct Info {int pi=0,dy=0,aY=0,trip=0,cap=0;array<int,3>yc{};vector<array<int,4>> keys; vector<array<int,4>> ys;};
Info info(array<const Pal*,3> a){Info I;int sh[3]={0,a[0]->d,a[0]->d+a[1]->d};I.pi=sh[2]+a[2]->d-1;Basis dy,yr[3];for(int p=1;p<8;p++){
 int n=0;for(int c=0;c<3;c++)n+=a[c]->a[p]!=0;if(n==3)I.trip++;
 for(int c=0;c<3;c++){int d=(c+1)%3,e=(c+2)%3;int x=a[d]->a[p],y=a[e]->a[p];if(!x||!y)continue;int key=(x<<sh[d])^(y<<sh[e]);dy.add(key);yr[c].add(key);I.ys.push_back({p,c,key,0});}
 }
 I.dy=dy.r;for(int c=0;c<3;c++){I.yc[c]=yr[c].r;I.aY+=I.yc[c];}
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){int f[3]={p,q,p^q};int n=0;for(int c=0;c<3;c++)n+=a[c]->a[f[c]]!=0;I.cap+=max(0,n-1);for(int c=0;c<3;c++){int d=(c+1)%3,e=(c+2)%3;int x=a[d]->a[f[d]],y=a[e]->a[f[e]];if(x&&y)I.keys.push_back({p,q,c,(x<<sh[d])^(y<<sh[e])});}}
 return I;}
int tensor(int p,int x){int v=0;for(int j=0;j<3;j++)if(p>>j&1)v^=x<<(2*j);return v;}
int qr(const array<const Pal*,3>&a,const Info&I,int c,array<int,3> mp){Basis b;int d=(c+1)%3;for(auto k:I.keys){int f[3]={k[0],k[1],k[0]^k[1]};int x=(k[2]==c?0:mp[a[c]->a[f[c]]]);b.add(k[3]^(tensor(f[d],x)<<6));}for(auto y:I.ys)if(y[1]!=c){int x=mp[a[c]->a[y[0]]];b.add(y[2]^(tensor(y[1]==d?0:y[0],x)<<6));}return b.r;}
int capGr(int D,int om){int r=0;for(int k=0;k<=om;k++){if(k<=D){r=k;continue;}int b=k-D,g=0;for(int j=0;j<b;j++)g+=(9+(1<<j)-1)>>j;if(k>=g)r=k;}return r;}
// options store beta, ell, K lower, full or not, transverse dim.
struct Opt{int b,l,k,full,t;};
vector<Opt> opts(const array<const Pal*,3>&a,const Info&I,Case C,int m,int c,bool twist,bool weak){
 vector<Opt> ans;map<tuple<int,int,int,int,int>,Opt> best;int beta=2*m-1-C.pi;int sd=3*m-beta;int maxb=beta;const Pal&t=*a[c];int kr=twist?0:m-12;
 int yc=min(I.yc[c],2*C.pi-C.u-C.d-C.q-2*(C.pi-1-C.q));
 for(auto mp:t.maps){Basis bm;bm.add(mp[1]);bm.add(mp[2]);int tr=bm.r;int qrank=qr(a,I,c,mp);
  for(int b=0;b<=maxb;b++)for(int l=0;l<=b;l++){
   if(!twist&&b+t.d<6)continue;
   if(weak){if(sd-yc>2*b-3*l+3*tr)continue;}
   else if(C.pi+max(0,sd+b-3*(b-l))>qrank+yc)continue;
   auto push=[&](int k,int U){if(k>2*kr||b+t.d-k<U)return;Opt o{b,l,k,U,tr};auto key=make_tuple(b,k,U,tr,(m==14&&C.q==0)?l:(l==0?0:1));auto it=best.find(key);if(it==best.end()||it->second.l<l)best[key]=o;};
   if(!t.ncoll){push(0,twist?0:6);continue;}
   if(twist){if(l||t.maxocc<=2)push(0,0);continue;}
   if(!l&&t.maxocc>2)continue;
   int k=0;for(int j=1;j<=t.d;j++)if(t.nr[j]>1)k+=t.nr[j]>=3?4:2;
   // For two labels, retain safe common lower 4, not sum of individual bounds.
   if(t.ncoll==2)k=4;
   push(k,6);
   if(l>=1){int low=(t.ncoll>1||t.maxocc>=3)?2:0;push(low,11);if(low)push(0,15);}
  }
 }
 for(auto&kv:best)ans.push_back(kv.second);
 return ans;
}
struct Counts{long long geom=0, cross=0, budget=0, gr=0, direct=0;};
// output witness compact.
void show(const array<const Pal*,3>&a,Case C,int m,const array<Opt,3>&o){cout<<"WIT "<<m<<" "<<C.pi<<C.u<<C.d<<C.q<<" ";for(int c=0;c<3;c++){for(int p=1;p<8;p++)cout<<a[c]->a[p];cout<<":"<<o[c].b<<","<<o[c].l<<","<<o[c].k<<","<<o[c].full<<","<<o[c].t<<" ";}cout<<"\n";}
int tricap(int e){int r=0;for(int a=0;a<=e;a++)for(int b=0;b<=e;b++)for(int c=0;c<=e;c++)if(a+b<=e&&a+c<=e&&b+c<=e)r=max(r,a+b+c);return r;}
// (forced tensor rank, right loss, inner relation dim, inner formal width, outer formal width, pure relation dim)
using TC=array<int,6>;
const vector<TC> tc[4]={{{0,0,0,0,0,0}},{{0,0,0,0,0,0}},{{1,0,0,1,0,0},{4,1,0,0,4,0},{5,1,0,1,4,0}},{{3,1,1,3,0,0},{5,2,0,1,4,0},{6,3,1,3,4,1},{7,2,0,3,4,0},{9,4,2,6,4,1},{10,4,0,2,8,0},{11,3,0,3,8,0},{11,5,1,4,8,1},{12,6,1,5,8,1},{13,5,1,6,8,1},{16,7,1,5,12,1},{17,6,1,6,12,1},{17,8,1,6,12,1}}};
bool twistcoll(const array<const Pal*,3>&a,const array<Opt,3>&v,int i,int e,int rho){for(auto x:tc[a[0]->maxocc])for(auto y:tc[a[1]->maxocc])for(auto z:tc[a[2]->maxocc]){array<TC,3>t{x,y,z};bool ok=true;for(int c=0;c<3;c++)if(t[c][0]>v[c].b||t[c][1]>v[c].l)ok=false;if(!ok)continue;if(x[2]+y[2]+z[2]>i-10)continue;if(x[3]+y[3]+z[3]>i)continue;if(x[4]+y[4]+z[4]>4*e)continue;if(x[5]+y[5]+z[5]>rho)continue;return true;}return false;}
// Exact universal zero-inner-relation lift for arbitrary L palettes with <=2
// places per label. In the e=0 twisted branch each collision has alpha=0.
struct Inner0 {
 array<const Pal*,3>a;array<int,3>tr;int req,nv=0;int id[3][3]{},slot[6]{},color[6]{};vector<int> normal[6];array<int,6> frees{};vector<vector<vector<int>>> choices;int eq[6][3]{};bool found=false;
 bool test(const vector<pair<int,int>>&sel){
  array<Basis,10> B;
  int loc[10]{};for(int s=0;s<10;s++)for(int j=0;j<nv;j++)if(slot[j]<0||slot[j]==s)loc[s]|=1<<j;
  for(auto [f,v]:sel)for(int s=0;s<10;s++)if(!(frees[f]>>s&1))B[s].add(v&loc[s]);
  int z[6][10]{};for(int s=0;s<10;s++)for(int j=0;j<nv;j++)if(loc[s]>>j&1){int r=1<<j;for(int i=nv-1;i>=0;i--)if((r>>i&1)&&B[s].b[i])r^=B[s].b[i];z[j][s]=r;}
  for(int j=0;j<nv;j++)if(slot[j]>=0&&!z[j][slot[j]])return false;
  for(int c=0;c<3;c++){// test quotient rank of native vectors outside the own pure inner color
    vector<int>v;for(int j=0;j<nv;j++)if(color[j]==c&&slot[j]<0)v.push_back(j);int n=v.size(),kernel=0;
    for(int b=0;b<(1<<n);b++){bool zero=true;for(int s=0;s<10;s++)if(s/3!=c){int x=0;for(int j=0;j<n;j++)if(b>>j&1)x^=z[v[j]][s];if(x)zero=false;}kernel+=zero;}
    if((n-__builtin_ctz((unsigned)kernel))<tr[c])return false;
  }
  return true;
 }
 void rec(int f,int n,vector<pair<int,int>>&sel){if(found)return;if(n>=req){if(test(sel))found=true;return;}if(f==6)return;int remaining=0;for(int j=f;j<6;j++)remaining+=int(normal[j].size())==3?2:int(!normal[j].empty());if(n+remaining<req)return;
  if(normal[f].size()==3){sel.emplace_back(f,normal[f][0]);sel.emplace_back(f,normal[f][1]);rec(f+1,n+2,sel);sel.pop_back();sel.pop_back();}
  for(int v:normal[f]){sel.emplace_back(f,v);rec(f+1,n+1,sel);sel.pop_back();}rec(f+1,n,sel);
 }
 bool run(){int ncoll=0,R=-1;bool same=true;for(int c=0;c<3;c++)for(int l=1;l<=a[c]->d;l++){vector<int>ps;for(int p=1;p<4;p++)if(a[c]->a[p]==l)ps.push_back(p);if(ps.size()>2)return false;id[c][l]=nv;color[nv]=c;slot[nv]=-1;if(ps.size()==2){int r=ps[0]^ps[1];slot[nv]=3*c+r-1;ncoll++;if(R<0)R=r;else if(R!=r)same=false;}nv++;}if(ncoll==3&&same)return false;int f=0;for(int p=1;p<4;p++)for(int q=1;q<4;q++)if(p!=q){int fr[3]={p,q,p^q};for(int c=0;c<3;c++)frees[f]|=1<<(3*c+fr[c]-1);for(int c=0;c<3;c++){int d=(c+1)%3,e=(c+2)%3;int x=a[d]->a[fr[d]],y=a[e]->a[fr[e]];if(x&&y)normal[f].push_back((1<<id[d][x])^(1<<id[e][y]));}f++;}vector<pair<int,int>>sel;rec(0,0,sel);return found;}
};
void twistcase(bool weak){
 // Fix the common plane to {1,2,3}, use all patterns on it, no group reduction needed.
 vector<Pal> sm[3];for(int d=0;d<=2;d++)for(auto&a:all[d])if((a.mask&~14)==0)sm[d].push_back(a);
 for(auto C:cases)for(auto dims:vector<array<int,3>>{{1,1,0},{1,1,1},{2,1,0},{2,1,1},{2,2,1}}){if(dims[0]+dims[1]+dims[2]!=C.pi+1)continue;long long geom=0,passed=0;bool print=false;int reqY=2*C.pi-C.u-C.d-C.q,t=C.pi-1-C.q;int m=15,beta=29-C.pi,om=16+C.u+C.d+C.q;
 for(auto&a0:sm[dims[0]])for(auto&a1:sm[dims[1]])for(auto&a2:sm[dims[2]]){array<const Pal*,3>a{&a0,&a1,&a2};Info I=info(a);if(I.dy!=C.pi-C.u||I.aY<reqY||I.trip<t)continue;
 if(C.pi==4){bool pkt=false;for(int p=1;p<4;p++)for(int q=p+1;q<4;q++)if(a0.a[p]&&a1.a[p]&&a2.a[p]&&a0.a[q]&&a1.a[q]&&a2.a[q]&&a0.a[p]!=a0.a[q]&&a1.a[p]!=a1.a[q])pkt=true;if(!pkt)continue;}
 geom++;array<vector<Opt>,3>v;for(int c=0;c<3;c++)v[c]=opts(a,I,C,m,c,true,weak);
 for(auto x:v[0])for(auto y:v[1]){int bz=beta-x.b-y.b;if(bz<0)continue;for(auto z:v[2])if(z.b==bz){array<Opt,3>o{x,y,z};int rhoMax=x.l/2+y.l/2+z.l/2;
 for(int rho=0;rho<=rhoMax;rho++){int kap=capGr(beta+rho-m,om);if(om-kap>I.cap)continue;
 for(int i=10;i<=beta+rho-15;i++){int e=beta+rho-i-15;bool direct=!x.l&&!y.l&&!z.l;int extra=direct?2*tricap(e):(e==0?0:e==1?2:e==2?6:9*e);
 // O2 when formal inner rights globally direct, and exterior same-color direct.
 if(direct&&i==10&&e==2)extra=4;
 int inner=i-10;int zero=(1<<inner)-1;int act=I.cap; // all potential active Omegas are on L
 if(i+extra+act+zero<om)continue;if(!twistcoll(a,o,i,e,rho))continue;
 if(i==10&&(e==0||direct)){Inner0 v{a,{x.t,y.t,z.t},om-i-extra};if(!v.run())continue;}
 if(C.pi==4&&direct&&x.t==2&&y.t==2&&a0.mask==a1.mask&&a1.mask==a2.mask&&__builtin_popcount((unsigned)a0.mask)==2)continue;
 if(!print){print=true;show(a,C,m,o);cout<<"TWIST-WIT i,e,rho "<<i<<","<<e<<","<<rho<<" cap "<<act<<"\n";}passed++;goto finishTwist;
 }}}
 }
 finishTwist:;
 }
 cout<<"TWIST "<<C.pi<<C.u<<C.d<<C.q<<" "<<dims[0]<<dims[1]<<dims[2]<<" "<<geom<<" "<<passed<<"\n";
 }
}
int main(int argc,char**argv){gen();bool weak=argc>1&&string(argv[1])=="weak";bool non2r=argc>1&&string(argv[1])=="no-n2r";if(argc>1&&string(argv[1])=="twist"){twistcase(false);return 0;}for(int d=0;d<=2;d++)cout<<"patterns "<<d<<" "<<all[d].size()<<" "<<rep[d].size()<<"\n";
 for(auto C:cases){for(auto dims:vector<array<int,3>>{{1,1,0},{1,1,1},{2,1,0},{2,1,1},{2,2,1}}){if(dims[0]+dims[1]+dims[2]!=C.pi+1)continue;
  // palette scan for aligned, twist separate later
  array<Counts,3> cc{};array<bool,3> printed{};set<vector<int>> sig14;int reqY=2*C.pi-C.u-C.d-C.q,t=C.pi-1-C.q;
  for(auto&a0:rep[dims[0]]){vector<P>g0;for(auto&g:G)if(stabilizes(a0,g))g0.push_back(g);
  for(auto&a1:reps(all[dims[1]],g0)){vector<P>g1;for(auto&g:g0)if(stabilizes(a1,g))g1.push_back(g);
  for(auto&a2:reps(all[dims[2]],g1)){
   array<const Pal*,3>a{&a0,&a1,&a2};
   // fast Y count masks
   int ycnt=__builtin_popcount((unsigned)(a0.mask&a1.mask))+__builtin_popcount((unsigned)(a0.mask&a2.mask))+__builtin_popcount((unsigned)(a1.mask&a2.mask));
   if(ycnt<reqY||__builtin_popcount((unsigned)(a0.mask&a1.mask&a2.mask))<t)continue;
   Info I=info(a);if(I.dy!=C.pi-C.u||I.aY<reqY)continue;
   if(C.pi==4){bool pkt=false;for(int p=1;p<8;p++)for(int q=p+1;q<8;q++)if(a0.a[p]&&a1.a[p]&&a2.a[p]&&a0.a[q]&&a1.a[q]&&a2.a[q]&&a0.a[p]!=a0.a[q]&&a1.a[p]!=a1.a[q])pkt=true;if(!pkt)continue;}
   // if no active Y requested, exact D_Y=0 is already checked. Need at least t triple choices.
   for(int m=15;m<=15;m++){auto &ct=cc[m-13];ct.geom++;
    int beta=2*m-1-C.pi,om=m+1+C.u+C.d+C.q,j=m-(C.pi>=3?1:0),k=m-12;
    array<vector<Opt>,3>v;bool ok=true;for(int c=0;c<3;c++){v[c]=opts(a,I,C,m,c,false,weak);if(v[c].empty())ok=false;}if(!ok)continue;
    ct.cross++;bool bud=false,gr=false,dir=false;
    for(auto x:v[0])for(auto y:v[1]){int bz=beta-x.b-y.b;if(bz<0)continue;for(auto z:v[2])if(z.b==bz){array<Opt,3>o{x,y,z};int kk=x.k+y.k+z.k;if(kk>2*k)continue;
      // NP and total kernel: require full image dim 24, and local K lower. Test exact feasible K dimensions.
      for(int k0=x.k;k0<=min(2*k,x.b+dims[0]-x.full);k0++)for(int k1=y.k;k1<=min(2*k-k0,y.b+dims[1]-y.full);k1++)for(int k2=z.k;k2<=min(2*k-k0-k1,z.b+dims[2]-z.full);k2++){
       bud=true;
       int U[3]={x.b+dims[0]-k0,y.b+dims[1]-k1,z.b+dims[2]-k2};int ks[3]={k0,k1,k2};int rmax[3]={},kernrho=0;
       for(int c=0;c<3;c++){int u=U[c];int l=o[c].l;int r=(u>=11)+(u>=15)+(u>=20)+(u>=24);if(a[c]->ncoll&&o[c].b+dims[c]<=12)r=0;rmax[c]=min(r,l/2);if(k==3&&ks[c]>=5&&l>=2){
        bool possible=true;
        if(argc>1&&string(argv[1])=="new"){
          int r0[8]={0,0,6,6,99,99,99,99},r1[8]={0,0,0,6,6,99,99,99};
          for(int lab=1;lab<=a[c]->d;lab++){
            int t=a[c]->nr[lab];if(t<2)continue;
            if(o[c].full==6&&ks[c]<r0[t])possible=false;
            else if(o[c].full>=11&&U[c]<=14&&ks[c]<min(r0[t],r1[t]))possible=false;
          }
        }
        if(possible)kernrho=1;
       }}
       for(int pm=0;pm<8;pm++){
       int rho=kernrho;int lower[3]={x.full,y.full,z.full};bool real=true;for(int c=0;c<3;c++)if(pm>>c&1){if(!rmax[c])real=false;rho+=rmax[c];lower[c]=max(11,lower[c]);}if(!real)continue;
       int kap=capGr(beta+rho-j,om);if(om-kap>I.cap)continue;gr=true;
       bool no=false;for(int f=0;f<3;f++)if(U[f]==11&&lower[f]==11){int b=(f+1)%3,c=(f+2)%3;if(min(U[b],U[c])==6||(min(U[b],U[c])<=7&&max(U[b],U[c])<=8))no=true;}if(no)continue;
       if(k0+k1+k2==2*k){int O=100;for(int c=0;c<3;c++)O=min(O,2*(U[c]+max(0,(2*U[c]-12)/9)));int nullcap=5*k-1;
        if(k0==0||k1==0||k2==0){int i0=k0==0?0:(k1==0?1:2);int r=min(ks[(i0+1)%3],ks[(i0+2)%3]);nullcap=r?1<<(r-1):0;int kkmin[3]={x.k,y.k,z.k};if((ks[(i0+1)%3]==2&&kkmin[(i0+1)%3]>=2)||(ks[(i0+2)%3]==2&&kkmin[(i0+2)%3]>=2))nullcap=0;}
        if(k0==2&&k1==2&&k2==2&&min({x.k,y.k,z.k})>=2)nullcap=0;
        if(O+nullcap<om)continue;
       }
       int du=2*m-24-k0-k1-k2;
       if(!non2r&&du<=2 && (k0==0||k1==0||k2==0)){
        int O=100;int low[3]={lower[0],lower[1],lower[2]};int kkmin[3]={x.k,y.k,z.k};
        for(int f=0;f<3;f++) if(U[f]==11&&low[f]==11)for(int b=0;b<3;b++)if(b!=f&&U[b]<=7)O=min(O,2*U[b]+du);
        int i0=k0==0?0:(k1==0?1:2),r=min(ks[(i0+1)%3],ks[(i0+2)%3]);int ncap=r?1<<(r-1):0;
        if((ks[(i0+1)%3]==2&&kkmin[(i0+1)%3]>=2)||(ks[(i0+2)%3]==2&&kkmin[(i0+2)%3]>=2))ncap=0;
        if(O+ncap<om)continue;
       }
       if(C.pi==4 && !x.l&&!y.l&&!z.l&&x.t==2&&y.t==2 && a0.mask==a1.mask&&a1.mask==a2.mask && __builtin_popcount((unsigned)a0.mask)==2  )continue;
       if(argc>1&&string(argv[1])=="new"){
        int q0[8]={0,0,2,4,6,99,99,99},q1[8]={0,0,0,2,4,6,99,99};
        bool valid=true;
        for(int c=0;c<3;c++)for(int l=1;l<=a[c]->d;l++){
          int t=a[c]->nr[l];if(t<2)continue;
          if(o[c].full==6){if(ks[c]<q0[t])valid=false;}
          else if(U[c]<=14&&ks[c]<min(q0[t],q1[t]))valid=false;
          if(t>=3 && a[c]->ncoll==1 && o[c].full==11 && U[c]<=14 && o[c].l<2)valid=false;
        }
        if(!valid)continue;
       }
       dir=true;if(C.pi==4&&m==15){cout<<"PAL15 ";for(int c=0;c<3;c++){for(int p=1;p<8;p++)cout<<a[c]->a[p];cout<<" ";}cout<<"\n";}if(!printed[m-13]){printed[m-13]=1;show(a,C,m,o);}if(m==14&&C.q==0){vector<int>sg;for(int c=0;c<3;c++){sg.push_back(o[c].b);sg.push_back(o[c].l);sg.push_back(o[c].t);sg.push_back(ks[c]);sg.push_back(a[c]->maxocc);sg.push_back(lower[c]);}sg.push_back(rho);sg.push_back(I.cap);sig14.insert(sg);}else goto finished;
       }
      }
    }}
    finished:ct.budget+=bud;ct.gr+=gr;ct.direct+=dir;
   }
  }}}
  for(int m=13;m<=15;m++){auto &a=cc[m-13];cout<<"CASE "<<m<<" "<<C.pi<<C.u<<C.d<<C.q<<" "<<dims[0]<<dims[1]<<dims[2]<<" "<<a.geom<<" "<<a.cross<<" "<<a.budget<<" "<<a.gr<<" "<<a.direct<<"\n";}for(const auto&v:sig14){cout<<"SIG14 "<<C.pi<<C.u<<C.d<<C.q;for(auto x:v)cout<<" "<<x;cout<<"\n";}cerr<<"done "<<C.pi<<C.u<<C.d<<C.q<<" "<<dims[0]<<dims[1]<<dims[2]<<"\n";
 }}
}

