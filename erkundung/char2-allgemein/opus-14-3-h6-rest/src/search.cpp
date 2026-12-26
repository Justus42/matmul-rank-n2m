// Search over closed label masks L (one per colour) for the binary H6 rows.
// A row is excluded iff no joint-feasible L that contains the native Y slots
// carries at least N_act active Omega keys (<=2 classes per left matrix) whose
// classes, together with the Y classes, span D.  Feasibility is monotone
// decreasing in L, so infeasible masks are not extended.
#include "core.hpp"
struct Row{int id,u,theta,O,ny;int P[2];vector<int>cm;array<int,3>nat,D,gap,trans,pb;};
bool readrow(istream&f,Row&r){
 if(!(f>>r.id>>r.u>>r.theta>>r.O>>r.ny))return false;
 for(int i=0;i<r.ny;i++)f>>r.P[i];
 r.cm.resize(4);for(auto&x:r.cm)f>>x;
 for(auto&x:r.nat)f>>x;
 for(int c=0;c<3;c++)f>>r.D[c]>>r.gap[c]>>r.trans[c]>>r.pb[c];
 return bool(f);
}
struct Key{int p,q,d,mat;array<int,3>sl;};
int pointmode=0,nopoints=0;
long long jcalls=0,nodes=0;
bool pointsok(const array<int,3>&L,const Row&r){
 if(nopoints)return true;
 for(int c=0;c<3;c++)for(int l=1;l<4;l++){
  int n=0;for(int p=0;p<7;p++)n+=(L[c]>>(3*p+l-1))&1;
  int b=(r.trans[c]>>l&1)?1:r.pb[c];
  if(n>b)return false;
 }
 return true;
}
vector<array<int,8>> GL;
uint32_t TB[168][3][512];
void initgl(){
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){
  if(b==a||c==a||c==b||c==(a^b))continue;
  array<int,8> g{};for(int v=0;v<8;v++){int w=0;if(v&1)w^=a;if(v&2)w^=b;if(v&4)w^=c;g[v]=w;}
  GL.push_back(g);
 }
 for(int i=0;i<(int)GL.size();i++)for(int ch=0;ch<3;ch++){
  int np=ch<2?3:1;
  for(int v=0;v<(1<<(3*np));v++){uint32_t o=0;for(int j=0;j<np;j++){int p=3*ch+j+1;int m=(v>>(3*j))&7;o|=(uint32_t)m<<(3*(GL[i][p]-1));}TB[i][ch][v]=o;}
 }
}
static inline uint32_t act(int i,uint32_t m){return TB[i][0][m&511]|TB[i][1][(m>>9)&511]|TB[i][2][(m>>18)&7];}
static inline uint64_t pack(const array<int,3>&L){return (uint64_t)L[0]|((uint64_t)L[1]<<21)|((uint64_t)L[2]<<42);}
int main(int argc,char**argv){
 initpure();initgl();if(getenv("PRINTEXTRA"))printExtra();
 if(argc>1)pointmode=atoi(argv[1]);
 if(argc>2)nopoints=atoi(argv[2]);
 if(argc>3)b2mode=atoi(argv[3]);
 Row r;long long excl=0,surv=0;
 while(readrow(cin,r)){
  vector<Key> keys;
  for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int d=1;d<4;d++){
   Key k{p,q,d,p*8+q,{}};int pts[3]={p,q,p^q};
   for(int c=0;c<3;c++){int l=(r.cm[d]>>(2*c))&3;k.sl[c]=slot(pts[c],l);}
   keys.push_back(k);
  }
  vector<pair<array<int,3>,int>> variants;
  array<int,3> base{};for(int c=0;c<3;c++)base[c]=r.D[c]>=15?2:0;
  variants.push_back({base,r.O-12});
  // rho = 1: a full pure relation needs gap >= 2 and u_c >= 11.  For dim D_c <= 12
  // it excludes every label comparison in its colour (mode 1, H6 sec. 2); for
  // dim D_c = 13, 14 only kappa_c <= D_c - 11 is used (mode 3).
  // R1STRICT: treat a full pure relation in a colour with dim D_c = 13, 14 like
  // dim D_c <= 12 (mode 1: only cheap label relations, kappa_c <= D_c - 11).
  // Lemma R of opus-14-3-h6-rest.md (section 3) derives this; run.sh sets it.
  // Without R1STRICT the weaker mode 3 of opus-14-3-h6-theta-zwei is used.
  static const bool strict=getenv("R1STRICT")!=nullptr;
  auto puremode=[&](int c){return (r.D[c]<=12||(strict&&r.D[c]<=14))?1:r.D[c]<=14?3:2;};
  for(int c=0;c<3;c++)if(r.gap[c]>=2&&r.D[c]>=11){auto m=base;m[c]=puremode(c);variants.push_back({m,r.O-14});}
  // rho = 2: Delta = 13, Griesmer gives kappa_0 <= 15.  Two colours with one
  // pure relation each, or one colour with gap >= 4 (modelled as free).
  for(int c=0;c<3;c++)if(r.gap[c]>=4&&r.D[c]>=11){auto m=base;m[c]=2;variants.push_back({m,r.O-15});}
  for(int c=0;c<3;c++)for(int e=c+1;e<3;e++)if(r.gap[c]>=2&&r.D[c]>=11&&r.gap[e]>=2&&r.D[e]>=11){
   auto m=base;m[c]=puremode(c);m[e]=puremode(e);variants.push_back({m,r.O-15});}
  bool found=false;string wit;long long rownodes=0;
  for(auto &[md,need]:variants){
   if(found)break;
   unordered_map<uint64_t,int> jc; // 0 infeasible, 1/2 feasible
   unordered_set<uint64_t> visited;
   auto feas=[&](const array<int,3>&CL)->JRes{
     ++jcalls;return joint(CL,r.D,r.gap,md,r.theta,r.O,r.cm,pointmode);
   };
   function<bool(array<int,3>)> dfs=[&](array<int,3> L)->bool{
    array<int,3> CL;for(int c=0;c<3;c++)CL[c]=closemask(L[c]);
    uint64_t h=pack(CL);
    {int bi=-1;for(int i=0;i<(int)GL.size();i++){array<int,3> T{(int)act(i,CL[0]),(int)act(i,CL[1]),(int)act(i,CL[2])};uint64_t x=pack(T);if(x<h){h=x;bi=i;}}
     if(bi>=0)for(int c=0;c<3;c++)CL[c]=act(bi,CL[c]);}
    if(!visited.insert(h).second)return false;
    ++nodes;++rownodes;
    if(!pointsok(CL,r))return false;
    JRes j=feas(CL);
    if(j.r==0)return false;
    // supported keys
    int cnt=0,cls=0;map<int,int> per;
    vector<int> sup;
    for(int i=0;i<(int)keys.size();i++){auto&k=keys[i];bool ok=true;for(int c=0;c<3;c++)if((k.sl[c]&CL[c])!=k.sl[c])ok=false;
      if(ok){if(per[k.mat]<2){per[k.mat]++;cnt++;cls|=1<<k.d;sup.push_back(i);}}}
    int s=cls;for(int i=0;i<r.ny;i++)s|=1<<(i+1);
    int nz=0;for(int a=1;a<4;a++)nz+=(s>>a&1);
    if(cnt>=need&&nz>=2){
      ostringstream o;o<<"variant";for(int x:md)o<<x;o<<" need "<<need<<" support "<<cnt<<" keys";for(int i:sup)o<<" ("<<keys[i].p<<","<<keys[i].q<<";"<<keys[i].d<<")";
      o<<" L "<<CL[0]<<" "<<CL[1]<<" "<<CL[2]<<" joint "<<j.r<<" ksum "<<j.ksum<<" graphs";
      for(auto&g:j.g)for(U x:g)o<<" "<<x;
      wit=o.str();return true;
    }
    for(auto&k:keys){
     bool news=false;for(int c=0;c<3;c++)if(k.sl[c]&~CL[c])news=true;
     if(!news)continue;
     array<int,3> NL=CL;for(int c=0;c<3;c++)NL[c]|=k.sl[c];
     if(dfs(NL))return true;
    }
    return false;
   };
   array<int,3> L0=r.nat;
   if(dfs(L0))found=true;
  }
  if(found){surv++;cout<<r.id<<" SURV "<<wit<<"\n";}
  else {excl++;cout<<r.id<<" EXCL "<<rownodes<<"\n";}
  cout.flush();
 }
 cerr<<"excluded "<<excl<<" survivors "<<surv<<" jcalls "<<jcalls<<" nodes "<<nodes<<" localtypes "<<localgen<<" b2calls "<<b2calls<<" b2ext "<<b2ext<<"\n";
}
