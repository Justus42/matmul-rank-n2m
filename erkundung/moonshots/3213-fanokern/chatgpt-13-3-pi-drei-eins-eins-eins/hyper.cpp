#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
struct Basis{U b[45]{};int r=0;void add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}};
int w(int a,int b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
int keil(int p,int v){return w(p,v&7)|(w(p,v>>3)<<3);}
int eps(int c,int v){return c==0?v:c==1?v<<3:v^(v<<3);}
int vec(int p,int a){int r=0;for(int j=0;j<5;j++)if(a>>j&1)r^=p<<(3*j);return r;}
U ten(int p,int x){U r=0;for(int j=0;j<3;j++)if(p>>j&1)r^=U(x)<<(15*j);return r;}
int norm(int p,int x){int r=0;for(int j=0;j<5;j++)r^=w(p,(x>>(3*j))&7)<<(3*j);return r;}
int quad(int p,int q){int r=0,k=0;for(int i=0;i<3;i++)for(int j=i;j<3;j++,k++)if((p>>i&1)&&(q>>j&1))r^=1<<k;return r;}
int par(unsigned x){return __builtin_parity(x);}
struct Key{int p,q,k;vector<pair<int,int>> vv;};
struct Model{int id,P,s,t[3],ds[3],B[3],minD;vector<Key>K;vector<int>M[3];};
struct Cform{int m[3];int f[8][8][8];};
int main(int argc,char**argv){
 vector<Model>mods;ifstream mi(argv[1]);int id;
 while(mi>>id){Model m;m.id=id;mi>>m.P>>m.s>>m.t[0]>>m.t[1];m.t[2]=m.t[0]^m.t[1];for(int&v:m.ds)mi>>v;for(int&v:m.B)mi>>v;int n;mi>>m.minD>>n;while(n--){Key k;mi>>k.p>>k.q>>k.k;int aa[3]={k.k&1,k.k>>1&1,(k.k&1)^(k.k>>1&1)},b=k.k>>2;
 int g[3];for(int c=0;c<3;c++)g[c]=eps(c,(aa[c]?m.s:0)^(b?m.t[c]:0));
 for(int v=0;v<64;v++)if(keil(k.p,v)==g[0])for(int w=0;w<64;w++)if(keil(k.q,w)==g[1]&&keil(k.p^k.q,v^w)==g[2])k.vv.emplace_back(v,w);
 m.K.push_back(k);}
 for(int c=0;c<3;c++){mi>>n;while(n--){int v;mi>>v;m.M[c].push_back(v);}}mods.push_back(m);}
 bool pointfirst=argc>4 && string(argv[4])=="point-first";
 vector<Cform> forms;
 auto add=[&](int a,int b,int c){Cform f{};f.m[0]=a;f.m[1]=b;f.m[2]=c;for(int p=1;p<8;p++)for(int q=1;q<8;q++)for(int alpha=0;alpha<8;alpha++)f.f[p][q][alpha]=par(quad(p,q)&(((alpha&1)?a:0)^((alpha&2)?b:0)^((alpha&4)?c:0)));forms.push_back(f);};
 add(0,0,0);for(int r=1;r<=3;r++)for(int piv=1;piv<64;piv++)if(__builtin_popcount(unsigned(piv))==r){
  int pp[3]{},ii=0;for(int i=0;i<6;i++)if(piv>>i&1)pp[ii++]=i;vector<pair<int,int>>fr;for(int i=0;i<r;i++)for(int j=0;j<pp[i];j++)if(!(piv>>j&1))fr.emplace_back(i,j);int vs[3]={};for(int i=0;i<r;i++)vs[i]=1<<pp[i];for(int k=0;k<(1<<(int)fr.size());k++){if(k){int j=__builtin_ctz(k);vs[fr[j].first]^=1<<fr[j].second;}add(vs[0],vs[1],vs[2]);}}
 cerr<<"forms "<<forms.size()<<endl;
 ifstream in(argv[2]);string l;int ci=0;
 while(getline(in,l)){if(l.rfind("witness ",0)!=0)continue;istringstream ss(l);string a;int id,d,j,ip,ic;ss>>a>>id>>d>>j>>ip>>ic>>a;assert(d==4&&a=="Z");if(argc>3&&atoi(argv[3])!=id)continue;
 vector<int>Z(4);for(int&v:Z)ss>>v;ss>>a;int m0,m1,m2;ss>>m0>>m1>>m2;assert(a=="maps"&&m0==0&&m1==0&&m2==0);auto&m=mods[id];
 int zval[16]{},zind[64];fill(zind,zind+64,-1);for(int k=0;k<16;k++){for(int k2=0;k2<4;k2++)if(k>>k2&1)zval[k]^=Z[k2];zind[zval[k]]=k;}
 struct KP{int p,q,k;vector<pair<int,int>>xy;};vector<KP>keys;for(auto&K:m.K){KP k{K.p,K.q,K.k,{}};for(auto [x,y]:K.vv)if(zind[x]>=0&&zind[y]>=0)k.xy.emplace_back(zind[x],zind[y]);keys.push_back(k);}
 U required[2];
 for(int c=1;c<3;c++){
  int mask=m.M[c][1]^(1<<m.P);assert(__builtin_popcount(unsigned(mask))==1);
  int D=__builtin_ctz(unsigned(mask))^m.P;
  int zz=eps(c,D);assert(zind[zz]>=0);
  required[c-1]=ten(D,zz<<9);
 }
 int A[4]{};for(int delta=0;delta<4;delta++)for(int p=1;p<8;p++)if(zind[vec(p,delta)]>=0)A[delta]|=1<<p;
 long long count=0,allkey=0,inrank=0,prank=0,icrank=0,dsrank=0,nrank=0,matrank=0; long long carrierzero=0;int bestJ=0,bestIP=0,bestIC=0;bool got=false;int wi=-1,wfm=-1;set<array<int,3>>budgets;
 for(int fm=0;fm<4096;fm++){
  int f[8][16]{};for(int p=1;p<8;p++)for(int z=0;z<16;z++){int a=0;for(int k=0;k<3;k++)if(p>>k&1)a^=par((fm>>(4*k))&z);f[p][z]=a;}
  bool goodcar=true;
  for(int c=1;c<3;c++){int mask=m.M[c][1]^(1<<m.P);int D=__builtin_ctz(unsigned(mask))^m.P;if(f[D][zind[eps(c,D)]])goodcar=false;}
  if(pointfirst&&!goodcar)continue;
  bool movNonzero=false;for(int delta=1;delta<4;delta++)for(int p=1;p<8;p++)if(A[delta]>>p&1)movNonzero|=f[p][zind[vec(p,delta)]];
  vector<int> pat(keys.size());for(int i=0;i<(int)keys.size();i++){auto&K=keys[i];for(auto [x,y]:K.xy){int p=K.p,q=K.q;pat[i]|=1<<(f[p][x]|(f[q][y]<<1)|(f[p^q][x^y]<<2));}}
  for(int fi=0;fi<(int)forms.size();fi++){auto &F=forms[fi];if(!movNonzero&&fi==0)continue;count++;
   bool good=true;for(int i=0;i<(int)keys.size();i++){auto &K=keys[i];int p=K.p,q=K.q,r=p^q;int all=0;for(int alp=0;alp<8;alp++)all|=1<<(F.f[p][p][alp]|(F.f[q][q][alp]<<1)|(F.f[r][r][alp]<<2));if(!(all&pat[i])){good=false;break;}}
   if(!good)continue;allkey++;
   Basis IN,IP,IC,NI;

   for(int alp=0;alp<8;alp++)for(int delta=0;delta<4;delta++){
    int h=alp|(delta<<3);if(!h)continue;int mask=A[delta];for(int p=1;p<8;p++)if(mask>>p&1 && (F.f[p][p][alp]^f[p][zind[vec(p,delta)]]))mask^=1<<p;
    if(__builtin_popcount(unsigned(mask))<3)continue;
    int seen=0;for(int p=1;p<8;p++)if(mask>>p&1)for(int q=p+1;q<8;q++)if((mask>>q&1)&&(mask>>(p^q)&1)){
     int r=p^q;
     seen|=(1<<p)|(1<<q)|(1<<r);

     IC.add(ten(q,vec(p,h)));
     NI.add(norm(q,vec(p,h))|((F.f[q][p][alp]^f[q][zind[vec(p,delta)]])<<15));
    }
    for(int p=1;p<8;p++)if(seen>>p&1){IN.add(vec(p,h));IP.add(ten(p,vec(p,h)));IC.add(ten(p,vec(p,h)));}
   }
   bestJ=max(bestJ,IN.r);bestIP=max(bestIP,IP.r);bestIC=max(bestIC,IC.r);
   if(IN.r<12)continue;inrank++;if(IP.r<21)continue;prank++;if(IC.r<30)continue;icrank++;
   Basis DS;
   for(int c=0;c<3;c++)for(int ll=0;ll<4;ll++)for(int p=1;p<8;p++)if(m.M[c][ll]>>p&1){
    int g=eps(c,((ll&1)?m.s:0)^((ll&2)?m.t[c]:0));for(int zz=0;zz<16;zz++)if(keil(p,zval[zz])==g)for(int alp=0;alp<8;alp++)if((F.f[p][p][alp]^f[p][zz])==0)DS.add(ten(p,vec(p,alp)|(zval[zz]<<9)));
   }
   if(!pointfirst&&DS.r<m.minD)continue;dsrank++;
   Basis NP=NI;
   for(int k=0;k<(int)keys.size();k++){auto&K=keys[k];int p=K.p,q=K.q,r=p^q;
    for(auto [x,y]:K.xy)for(int alp=0;alp<8;alp++)if((F.f[p][p][alp]^f[p][x])==0&&(F.f[q][q][alp]^f[q][y])==0&&(F.f[r][r][alp]^f[r][x^y])==0){
     int nx=vec(p,alp)|(zval[x]<<9);int nxn=norm(q,nx)^((K.k&2)?(m.s<<9):0);int fbit=F.f[q][p][alp]^f[q][x];nxn|=(fbit<<15)|((K.k>>2)<<16);NP.add(nxn);
    }}
   // f|pure nonzero, so (normal,f) has rank16, plus b gives17.
   if(NP.r<17)continue;nrank++;
   if(goodcar){carrierzero++;cout<<"survives "<<id;for(int z:Z)cout<<" "<<z;cout<<" quad "<<F.m[0]<<" "<<F.m[1]<<" "<<F.m[2]<<" fm "<<fm<<"\n";} 
  }
 }
 cout<<"hyper "<<id;for(int z:Z)cout<<" "<<z;cout<<" total "<<count<<" key "<<allkey<<" in "<<inrank<<" ip "<<prank<<" ic "<<icrank<<" ds "<<dsrank<<" norm "<<nrank<<" carrierzero "<<carrierzero<<" best "<<bestJ<<","<<bestIP<<","<<bestIC<<endl;
 cerr<<"case "<<++ci<<" model "<<id<<" carrierzero "<<carrierzero<<endl;
 }
}
