// Uniform marker relaxation (not finite-field/Brent search).
// Every real triangle maps to a triple of masks. Off-line marks of a true
// noncoincident path are two distinct pure H' directions. Ignore generic
// coincidences and unrecorded intersections with C; this can only relax.
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <set>
#include <map>
#include <cassert>
using namespace std;
bool weak=false,tight=false;
int tm[8]={263,312,2188,1098,2145,674,1169,596};
int nt[26]={9,18,36,192,320,384,513,520,1028,1056,2050,2064,3840,1,2,4,8,16,32,64,128,256,512,1024,2048,0};
int cl[8]={0,0,2,3,2,1,3,1};
int pc(int a){return __builtin_popcount((unsigned)a);}
int mask(int i){return i<8?tm[i]:nt[i-8];}
struct State{
 int basic=0,cIn=0,cOut=0,ban=0,loss=0,best=99; long long leaves=0;
 array<int,36> mark{},corner{},poss{};
 vector<vector<array<int,2>>> choices; vector<int> cls;
 void dfs(int i){
  if(i==(int)choices.size()){
   int extra=0,mi=0,mo=0;
   for(int p=0;p<36;p++)if(mark[p]){
    int r=min(2,pc(mark[p]));
    if(poss[p]){mi+=r;if(pc(poss[p])==1&&(mark[p]&~poss[p]))extra++;}else mo+=r;
   }
   best=min(best,weak?mi+mo:max(basic+max(0,extra-loss),mi+cIn)+mo+cOut);leaves++;return;
  }
  int bit=1<<cls[i];
  for(auto o:choices[i]){
   int a=o[0],b=o[1];if((a<12&&(ban>>a&1))||(b<12&&(ban>>b&1)))continue;
   int x=mark[a],y=mark[b];if((!corner[a]&&x&&x!=bit)||(!corner[b]&&y&&y!=bit))continue;
   mark[a]|=bit;mark[b]|=bit;dfs(i+1);mark[a]=x;mark[b]=y;
  }
 }
};
struct Tally{
 long long masks=0,feas=0,leaves=0;int best=99;map<pair<int,int>,int> hist;
 void add(State const&t,int c){masks++;if(t.best==99)return;feas++;leaves+=t.leaves;best=min(best,t.best);hist[{c,t.best}]++;}
 void pr(int n){cout<<"  coincidences "<<n<<" masks "<<masks<<" feasible "<<feas<<" leaves "<<leaves<<" min "<<best<<"\n";for(auto x:hist)cout<<"    c="<<x.first.first<<" price="<<x.first.second<<" count="<<x.second<<"\n";}
};
bool valid(array<int,3>S){
 for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if(S[i]==S[j]&&(S[i]<8||pc(mask(S[i]))>=2))return false;
 int a=mask(S[0]),b=mask(S[1]),c=mask(S[2]);return pc(a&b)<=1&&pc(a&c)<=1&&pc(b&c)<=1&&!(a&b&c);
}
void prep(State&t,array<int,3>S,int C,int side,int kc){
 // C=-1 arbitrary non-Hesse C; otherwise specified true C, which is not a marked true path.
 // side=1 means S[2]=C or an arbitrary non-Hesse side C. kc indicates a single corner on C, else -1.
 int lim=side?2:3;int sm[3]={mask(S[0]),mask(S[1]),mask(S[2])};
 int co[3]={sm[1]&sm[2],sm[0]&sm[2],sm[0]&sm[1]};
 int nc=0,pair=-1;vector<int> tr;
 for(int j=0;j<lim;j++)if(S[j]<8){nc++;tr.push_back(S[j]);}
 for(int i=0;i<8;i++)if(C>=0&&i!=C&&cl[i]==cl[C])pair=i;
 if(pair>=0&&find(tr.begin(),tr.end(),pair)!=tr.end())t.loss=1;
 if(C>=0)t.ban|=tm[C];if(side)t.ban|=sm[2];if(kc>=0)t.ban|=co[kc];
 for(int p=0;p<12;p++)for(int j=0;j<lim;j++)if(S[j]<8&&(sm[j]>>p&1))t.poss[p]|=1<<cl[S[j]];
 for(int j=0;j<3;j++){
  if(side&&j!=2)continue;
  if(j==kc)continue;
  if(co[j])t.corner[__builtin_ctz((unsigned)co[j])]=1;
  int x=(j+1)%3,y=(j+2)%3;
  if((x<lim&&S[x]<8)||(y<lim&&S[y]<8))t.cIn++;else t.cOut++;
 }
 if(nc==1)t.basic=4;
 if(nc==2){int offcorner=-1;for(int j=0;j<3;j++)if(S[(j+1)%3]==tr[0]&&S[(j+2)%3]==tr[1]||S[(j+1)%3]==tr[1]&&S[(j+2)%3]==tr[0])offcorner=j;
  t.basic=(kc==offcorner&&kc>=0)?8:(cl[tr[0]]==cl[tr[1]]?6:7);}
 if(nc==3)t.basic=0; // no feasible two-mark chains even without a basic subspace price
 for(int l=0;l<8;l++)if(l!=C&&find(S.begin(),S.end(),l)==S.end()){
  set<int> pts;for(int j=0;j<lim;j++){
   int q=tm[l]&sm[j];assert(pc(q)<=1);pts.insert(q?__builtin_ctz((unsigned)q):12+8*j+l);
  }
  vector<int> p(pts.begin(),pts.end());vector<array<int,2>> opts;
  for(int i=0;i<(int)p.size();i++)for(int j=i+1;j<(int)p.size();j++)opts.push_back({p[i],p[j]});
  t.choices.push_back(opts);t.cls.push_back(cl[l]);
 }
}
void ordinary(int C,bool side){
 Tally A[4];int low=0;
 if(!side){for(int a=0;a<34;a++)for(int b=a;b<34;b++)for(int c=b;c<34;c++){
  array<int,3>S={a,b,c};if(!valid(S)||(C>=0&&find(S.begin(),S.end(),C)!=S.end()))continue;
  int sm[3]={mask(a),mask(b),mask(c)};int co[3]={sm[1]&sm[2],sm[0]&sm[2],sm[0]&sm[1]};int nc=(a<8)+(b<8)+(c<8);
  for(int k=-1;k<3;k++){
   if(C>=0&&any_of(co,co+3,[&](int m){return (m&tm[C])!=0;})&&(k<0||!(co[k]&tm[C])))continue;
   if(C>=0&&k>=0&&co[k]&&!(co[k]&tm[C]))continue;
   State t;prep(t,S,C,side,k);if(tight&&k<0&&nc<=2)t.basic+=nc;t.dfs(0);A[nc].add(t,k>=0);
   if(!weak&&!tight&&C<0&&nc<=1&&((t.best==14&&k<0)||t.best==13)){
    int id=find(sm,sm+3,3840)-sm;assert(id<3);if(t.best==13)assert(k>=0&&k!=id);low++;
   }
  }
 }}else{for(int a=0;a<34;a++)for(int b=a;b<34;b++)for(int c=0;c<34;c++){
   if(C<0&&(c<8||pc(mask(c)&255)>=2))continue;if(C>=0&&(c!=C||a==C||b==C))continue;
   array<int,3>S={a,b,c};if(!valid(S))continue;State t;prep(t,S,C,side,-1);t.dfs(0);A[(a<8)+(b<8)].add(t,0);
 }}
 cout<<"C="<<C<<" side="<<side<<" low Dline patterns="<<low<<"\n";
 for(int n=0;n<4;n++)A[n].pr(n);
 if(weak){assert(A[0].best<13);return;}
 if(tight){for(auto x:A[2].hist)if(!x.first.first)assert(x.first.second>=15);return;}
 if(C<0&&!side){assert(A[0].best==13&&A[1].best==13&&A[2].best==14&&A[3].best==99);assert(low==200);}
 if(C<0&&side){for(int n=0;n<4;n++)assert(A[n].best>=12);}
 if(C>=0&&!side){for(int n=0;n<4;n++)for(auto x:A[n].hist)assert(x.first.second>=(x.first.first?12:13));}
 if(C>=0&&side){for(int n=0;n<4;n++)assert(A[n].best>=10);}
}
int main(int argc,char**argv){if(argc>1){if(string(argv[1])=="tight")tight=true;else weak=true;ordinary(-1,0);return 0;}ordinary(-1,0);ordinary(-1,1);for(int C=0;C<8;C++){ordinary(C,0);ordinary(C,1);}}
