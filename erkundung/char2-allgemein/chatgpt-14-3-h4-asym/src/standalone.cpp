#include <bits/stdc++.h>
using namespace std;
struct B {int b[12]={},r=0;bool add(int x){while(x){int j=31-__builtin_clz(x);if(b[j])x^=b[j];else{b[j]=x;r++;return 1;}}return 0;}};
struct DS {int p[9];DS(){iota(p,p+9,0);}int root(int x){while(p[x]!=x)x=p[x];return x;}bool join(int a,int b){a=root(a);b=root(b);if(a==b)return 0;p[b]=a;return 1;}void word(int x){int i=__builtin_ctz(x);while(x){int j=__builtin_ctz(x);x&=x-1;join(i,j);}}vector<int>groups(int n){int a[9]={};for(int i=0;i<n;i++)a[root(i)]|=1<<i;vector<int>v;for(int x:a)if(x)v.push_back(x);return v;}};
struct C{vector<int>w;DS d;array<int,512>dim{};};
int n=9;int nu[9],dco[512],vals[512];
C code(vector<int>w){C c;c.w=w;for(int x:w)if(x){bool min=1;for(int y:w)if(y&&x!=y&&(x&y)==y)min=0;if(min)c.d.word(x);}for(int s=0;s<(1<<n);s++){int z=0;for(int x:w)if(!(x&~s))z++;c.dim[s]=31-__builtin_clz(z);}return c;}
bool inter(const C&a,const C&b){for(int x:a.w)if(x&&find(b.w.begin(),b.w.end(),x)!=b.w.end())return 1;return 0;}
bool onegroup(int x,DS d){int i=__builtin_ctz(x);while(x){int j=__builtin_ctz(x);x&=x-1;if(d.root(i)!=d.root(j))return false;}return true;}
bool bad2(const C&a,const C&b){for(int x:a.w)if(x&&onegroup(x,b.d))return 1;for(int x:b.w)if(x&&onegroup(x,a.d))return 1;return 0;}
vector<int> cuts;

#include "standalone.h"

int main(int argc,char**argv){
 initA();scalarinit();n=8;int lo=atoi(argv[1]),hi=atoi(argv[2]),limit=atoi(argv[3]);
 map<int,vector<array<int,8>>> autos;{ifstream f("rep-autos.txt");int i,k;while(f>>i>>k){auto &v=autos[i];v.resize(k);for(auto &pi:v)for(int &x:pi)f>>x;}}
 ifstream in("asym-code-rest.txt");int id,old,idx=0;long long dc=0,cp=0,ps=0;
 while(in>>id>>sk>>gm>>old){for(int&i:nu){if(&i==&nu[8])break;in>>i;}C C0[3];for(int c=0;c<3;c++){int n;in>>n;vector<int>w(n);for(int&x:w)in>>x;C0[c]=code(w);CC[c]=&C0[c];}
 int k=idx++;if(k<lo||k>=hi||!autos.count(k))continue;aut=autos[k];currow=k;gj=0;while(GG[gj].id!=id)gj++;
 for(int S=1;S<256;S++){B b;int x=0;for(int j=0;j<8;j++)if(S>>j&1){b.add(nu[j]);x^=nu[j];}dco[S]=b.r;vals[S]=x;}
 DS D[3]={C0[0].d,C0[1].d,C0[2].d};DD=D;bool ch=true;while(ch){ch=false;for(int i=0;i<8;i++)for(int j=0;j<i;j++){int z=0;for(int c=0;c<3;c++)z+=(D[c].root(i)==D[c].root(j));if(z>=2)for(int c=0;c<3;c++)ch|=D[c].join(i,j);}}
 cut.clear();cutH.clear();for(int f=1;f<16;f++){vector<int>S;for(int j=0;j<8;j++)if(__builtin_parity(f&nu[j]))S.push_back(j);if(S.size()<=4){cut.push_back(S);cutH.push_back(__builtin_parity(f&gm));}}
 vector<int>rep;for(int S=1;S<256;S++)if(vals[S]==gm&&dco[S]==__builtin_popcount((unsigned)S)){int C=S;for(int T:D[2].groups(8))if(T&S)C|=T;rep.push_back(C);}
 sort(rep.begin(),rep.end());rep.erase(unique(rep.begin(),rep.end()),rep.end());
 auto[s0,s1,w]=slots[sk];int exception=(w==3?s0:w==1?s1:s0);vector<int>req;for(int z:GG[gj].req)if(z!=exception){assert(z/7==2);req.push_back(z%7+1);}
 wit.clear();assert(wrec(0,req,rep,0,Wits{}));fill(ori,ori+8,-1);int done=0;
 for(int j=0;j<8;j++){int best=-1,score=-1;for(int i=0;i<8;i++)if(!(done>>i&1)){int s=0;for(auto&S:cut)if(find(S.begin(),S.end(),i)!=S.end()){int v=0;for(int z:S)v+=(done>>z&1);s+=20*(1+v*v);}for(auto&W:wit)if(W.p[i])s++;for(int z=0;z<8;z++)if(done>>z&1)for(int c=0;c<3;c++)if(D[c].root(z)==D[c].root(i))s+=35;if(s>score){best=i;score=s;}}order[j]=best;done|=1<<best;}

 vector<int>wi(wit.size());iota(wi.begin(),wi.end(),0);prepRawPrefix();budget=limit;long long start=visits,lf=leafs,loc=rawlocal,sy=rawsys;
 bool ok=dfsA(0,wi);int r=ok?2:budget<=0?1:0;
 dc+=r==0;cp+=r==1;ps+=r==2;
 cout<<k<<" "<<r<<" "<<visits-start<<" "<<leafs-lf<<" "<<rawlocal-loc<<" "<<rawsys-sy<<"\n";cout.flush();
 if((dc+cp+ps)%25==0)cerr<<"progress "<<dc+cp+ps<<" rows "<<dc<<" "<<cp<<" "<<ps<<" visits "<<visits<<" scalar "<<Scalar::tested<<" "<<Scalar::pos<<" "<<scalkill<<" sym "<<symkill<<"\n";

 }
 ofstream cm("scalar-cache.txt");for(auto &[k,ok]:Scalar::cache){auto [mask,gg,p,eta,h]=k;cm<<mask<<" "<<gg<<" "<<p<<" "<<eta<<" "<<h<<" "<<ok<<"\n";}
 cerr<<"scalar-final "<<Scalar::tested<<" "<<Scalar::pos<<" "<<Scalar::large<<" rejected "<<scalkill<<" symmetry "<<symkill<<"\n";
 cerr<<"kernel-target";for(auto x:ekernel)cerr<<" "<<x;cerr<<" eta-target";for(auto x:etarget)cerr<<" "<<x;cerr<<"\n";cerr<<"rows "<<dc<<" "<<cp<<" "<<ps<<" visits "<<visits<<" leaves "<<leafs<<" relaxed "<<relaxed<<" image "<<exact<<" rawlocal "<<rawlocal<<" rawsys "<<rawsys<<" rawupper "<<rawupper<<" erfail "<<erfail<<" exfail "<<exfail<<" mrfail "<<mrfail<<" k4fail "<<k4fail<<" prefixE "<<prefixE<<" prefixK "<<prefixK<<" slotempty "<<slotempty<<" slotcand "<<slotcand<<" prefixbad "<<prefixbad<<" rawcap "<<rawcap<<"\n";
}
