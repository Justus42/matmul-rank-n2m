#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
struct Basis{U b[48]{};int r=0;void add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=b[j];return x;}};
int w(int a,int b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
int keil(int p,int v){return w(p,v&7)|(w(p,v>>3)<<3);}
int eps(int c,int v){return c==0?v:c==1?v<<3:v^(v<<3);}
int vec(int p,int a){int r=0;for(int j=0;j<5;j++)if(a>>j&1)r^=p<<(3*j);return r;}
U ten(int p,int x){U r=0;for(int j=0;j<3;j++)if(p>>j&1)r^=U(x)<<(16*j);return r;}
int norm(int p,int x){int r=0;for(int j=0;j<5;j++)r^=w(p,(x>>(3*j))&7)<<(3*j);return r;}
int quad(int p,int q){int r=0,k=0;for(int i=0;i<3;i++)for(int j=i;j<3;j++,k++)if((p>>i&1)&&(q>>j&1))r^=1<<k;return r;}
int par(unsigned x){return __builtin_parity(x);}
struct Key{int p,q,k;vector<pair<int,int>> vv;};
struct Model{int id,s,t,minD;vector<Key>K;vector<int>M[3];vector<pair<int,int>>req;vector<array<int,3>>bud;};
struct Cform{int m[3];int f[8][8][8];};
int main(int argc,char**argv){
 map<int,Model>mods;ifstream mi(argv[1]);int id;
 while(mi>>id){Model m;m.id=id;mi>>m.s>>m.t>>m.minD;int n;mi>>n;while(n--){Key k;mi>>k.p>>k.q>>k.k;int aa[3]={k.k&1,k.k>>1&1,(k.k&1)^(k.k>>1&1)},b=k.k>>2;
 int g[3];for(int c=0;c<3;c++)g[c]=eps(c,(aa[c]?m.s:0)^((b&&c!=2)?m.t:0));
 for(int v=0;v<64;v++)if(keil(k.p,v)==g[0])for(int w=0;w<64;w++)if(keil(k.q,w)==g[1]&&keil(k.p^k.q,v^w)==g[2])k.vv.emplace_back(v,w);
 m.K.push_back(k);}
 for(int c=0;c<3;c++){mi>>n;while(n--){int v;mi>>v;m.M[c].push_back(v);}}
 mi>>n;while(n--){int p,z;mi>>p>>z;m.req.emplace_back(p,z);}
 mi>>n;while(n--){array<int,3>a;for(int&v:a)mi>>v;m.bud.push_back(a);}
 mods[id]=m;
 }
 vector<Cform> forms;
 auto add=[&](int a,int b,int c){Cform f{};f.m[0]=a;f.m[1]=b;f.m[2]=c;for(int p=1;p<8;p++)for(int q=1;q<8;q++)for(int alpha=0;alpha<8;alpha++)f.f[p][q][alpha]=par(quad(p,q)&(((alpha&1)?a:0)^((alpha&2)?b:0)^((alpha&4)?c:0)));forms.push_back(f);};
 add(0,0,0);for(int r=1;r<=3;r++)for(int piv=1;piv<64;piv++)if(__builtin_popcount(unsigned(piv))==r){
  int pp[3]{},ii=0;for(int i=0;i<6;i++)if(piv>>i&1)pp[ii++]=i;vector<pair<int,int>>fr;for(int i=0;i<r;i++)for(int j=0;j<pp[i];j++)if(!(piv>>j&1))fr.emplace_back(i,j);int vs[3]={};for(int i=0;i<r;i++)vs[i]=1<<pp[i];for(int k=0;k<(1<<(int)fr.size());k++){if(k){int j=__builtin_ctz(k);vs[fr[j].first]^=1<<fr[j].second;}add(vs[0],vs[1],vs[2]);}}
 assert(forms.size()==2110);
 ifstream in(argv[2]);string l;int ci=0;
 while(getline(in,l)){if(l.rfind("witness ",0)!=0)continue;istringstream ss(l);string a;int id,d;ss>>a>>id>>d>>a;assert(a=="Z");if(argc>3&&atoi(argv[3])!=id)continue;
 vector<int>Z(d);for(int&v:Z)ss>>v;ss>>a;int m0,m1,m2;ss>>m0>>m1>>m2;assert(a=="maps"&&m0==0&&m1==0&&m2==0);auto&m=mods[id];
 int kdim=4-d;
 int zval[16]{},zind[128];fill(zind,zind+128,-1);
 // hidden kernel bit in bit 6 of moving right value (becomes bit 15).
 for(int k=0;k<16;k++){for(int k2=0;k2<d;k2++)if(k>>k2&1)zval[k]^=Z[k2];if(kdim&&(k>>d&1))zval[k]^=64;zind[zval[k]]=k;}
 struct KP{int p,q,k;vector<pair<int,int>>xy;};vector<KP>keys;for(auto&K:m.K){KP k{K.p,K.q,K.k,{}};for(auto [x,y]:K.vv)for(int a=0;a<(1<<kdim);a++)for(int b=0;b<(1<<kdim);b++)if(zind[x|(a<<6)]>=0&&zind[y|(b<<6)]>=0)k.xy.emplace_back(zind[x|(a<<6)],zind[y|(b<<6)]);keys.push_back(k);}
 int A[4]{};for(int delta=0;delta<4;delta++)for(int p=1;p<8;p++)if(zind[vec(p,delta)]>=0)A[delta]|=1<<p;
 // Moving norm row span, as covectors on A tensor (Z + hidden kernel).
 Basis NM;for(int j=0;j<6;j++){int row=0;for(int p=0;p<3;p++)for(int k=0;k<4;k++)if(keil(1<<p,zval[1<<k]&63)>>j&1)row^=1<<(4*p+k);NM.add(row);}
 int target=9+NM.r+1;assert(target==15);
 long long count=0,allkey=0,inrank=0,dsrank=0,nrank=0,pass=0;
 set<int>restrictions;
 for(int fm=0;fm<4096;fm++){
  int f[8][16]{};for(int p=1;p<8;p++)for(int z=0;z<16;z++){int a=0;for(int k=0;k<3;k++)if(p>>k&1)a^=par((fm>>(4*k))&z);f[p][z]=a;}
  // Every recorded single-slot point carrier has a simultaneous lift with hidden bit zero
  // (three independent image vectors and their chosen actual lifts).
  bool pointok=true;for(auto [p,z]:m.req){assert(zind[z]>=0);if(f[p][zind[z]])pointok=false;}if(!pointok)continue;
  int mf=NM.red(fm);
  vector<int>pat(keys.size());for(int i=0;i<(int)keys.size();i++){auto&K=keys[i];for(auto [x,y]:K.xy){int p=K.p,q=K.q;pat[i]|=1<<(f[p][x]|(f[q][y]<<1)|(f[p^q][x^y]<<2));}}
  for(int fi=0;fi<(int)forms.size();fi++){auto &F=forms[fi];if(!mf&&fi==0)continue;count++;
   vector<int>kk;map<pair<int,int>,Basis>G;
   for(int i=0;i<(int)keys.size();i++){auto &K=keys[i];int p=K.p,q=K.q,r=p^q;int all=0;for(int alp=0;alp<8;alp++)all|=1<<(F.f[p][p][alp]|(F.f[q][q][alp]<<1)|(F.f[r][r][alp]<<2));if(all&pat[i]){kk.push_back(i);G[{p,q}].add(K.k);}}
   int cap=0;for(auto &z:G)cap+=z.second.r;
   bool good=false;for(auto z:m.bud)if(cap>=16-z[0])good=true;if(!good)continue;allkey++;
   Basis IN,IP,IC,NI;
   for(int alp=0;alp<8;alp++)for(int delta=0;delta<4;delta++){
    int h=alp|(delta<<3);int mask=A[delta];if(__builtin_popcount(unsigned(mask))<3)continue;
    for(int p=1;p<8;p++)if(mask>>p&1)for(int q=p+1;q<8;q++)if((mask>>q&1)&&(mask>>(p^q)&1)){
     int r=p^q;for(int a=0;a<(1<<kdim);a++)for(int b=0;b<(1<<kdim);b++){
      int xz=zind[vec(p,delta)|(a<<6)],yz=zind[vec(q,delta)|(b<<6)];assert(xz>=0&&yz>=0);
      if((F.f[p][p][alp]^f[p][xz])||(F.f[q][q][alp]^f[q][yz])||(F.f[r][r][alp]^f[r][xz^yz]))continue;
      int x=vec(p,h)|(a<<15),y=vec(q,h)|(b<<15);
      IN.add(x);IN.add(y);IP.add(ten(p,x));IP.add(ten(q,y));IP.add(ten(r,x^y));IC.add(ten(p,x));IC.add(ten(q,y));IC.add(ten(r,x^y));IC.add(ten(q,x));
      NI.add(norm(q,x)|((F.f[q][p][alp]^f[q][xz])<<15));
     }
    }
   }
   vector<array<int,3>>bb;for(auto z:m.bud)if(cap>=16-z[0]&&z[1]<=IN.r&&z[2]<=IP.r&&z[2]+z[0]<=IC.r)bb.push_back(z);
   if(bb.empty())continue;inrank++;
   Basis DS;
   for(int c=0;c<3;c++)for(int ll=0;ll<(int)m.M[c].size();ll++)for(int p=1;p<8;p++)if(m.M[c][ll]>>p&1){
    int g=eps(c,((ll&1)?m.s:0)^((ll&2)?m.t:0));for(int zz=0;zz<16;zz++)if(keil(p,zval[zz]&63)==g)for(int alp=0;alp<8;alp++)if((F.f[p][p][alp]^f[p][zz])==0)DS.add(ten(p,vec(p,alp)|(zval[zz]<<9)));
   }
   if(DS.r<m.minD)continue;dsrank++;
   Basis NP=NI,active;
   for(int k:kk){auto&K=keys[k];int p=K.p,q=K.q,r=p^q;
    for(auto [x,y]:K.xy)for(int alp=0;alp<8;alp++)if((F.f[p][p][alp]^f[p][x])==0&&(F.f[q][q][alp]^f[q][y])==0&&(F.f[r][r][alp]^f[r][x^y])==0){
     int nx=vec(p,alp)|(zval[x]<<9);int nxn=norm(q,nx)^((K.k&2)?(m.s<<9):0)^((K.k&4)?(m.t<<9):0);int fbit=F.f[q][p][alp]^f[q][x];nxn|=(fbit<<15);NP.add(nxn);active.add(nxn);
    }}
   if(NP.r<target)continue;nrank++;
   vector<array<int,3>>remain;for(auto z:bb)if(active.r+z[0]>=target&&NI.r+16-z[0]>=target)remain.push_back(z);
   if(remain.empty())continue;pass++;
   if(pass==1){cout<<"hyper-witness "<<id<<" "<<d<<" Z";for(int z:Z)cout<<" "<<z;cout<<" quad "<<F.m[0]<<" "<<F.m[1]<<" "<<F.m[2]<<" fm "<<fm<<" res "<<mf<<" budgets "<<remain.size();for(auto z:remain)for(int x:z)cout<<" "<<x;cout<<"\n";}
  }
 }
 cout<<"hyper "<<id<<" "<<d<<" Z";for(int z:Z)cout<<" "<<z;cout<<" total "<<count<<" key "<<allkey<<" in "<<inrank<<" ds "<<dsrank<<" norm "<<nrank<<" pass "<<pass<<"\n"<<flush;
 }
}
