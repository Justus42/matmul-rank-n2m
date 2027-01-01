#include <array>
#include <vector>
#include <set>
#include <map>
#include <iostream>
#include <fstream>
#include <algorithm>
#include <string>
#include <sstream>
#include <cassert>
using namespace std;
bool baseonly=false;
int tm[8]={263,312,2188,1098,2145,674,1169,596};int nt[26]={9,18,36,192,320,384,513,520,1028,1056,2050,2064,3840,1,2,4,8,16,32,64,128,256,512,1024,2048,0};int cl[8]={0,0,2,3,2,1,3,1};int pc(int x){return __builtin_popcount((unsigned)x);}int mask(int i){return i<8?tm[i]:nt[i-8];}
// candidates: a marker 0..11 or a unique generic true-line/side slot or
// an arbitrary new point on a coincident ordinary side. Count projected ranks only.
struct State{
 int active,actmask,Kmask,best=99; int kproject=0; array<int,3> sides{}; array<int,8> usable{};long long leaves=0;
 array<int,60> mark{},corner{};
 vector<vector<vector<int>>> opts;vector<int> cls;
 int rk(int p){int r=min(2,pc(mark[p]));if(p<12&&(actmask>>p&1)){if(mark[p]==(1<<cl[active]))return 2;return max(1,r);}return r;}
 bool has(int p,int c){if(rk(p)==2||(mark[p]>>c&1))return true;if(p<12&&(actmask>>p&1)&&!mark[p]&&c!=cl[active])return true;return false;}
 int extra(){
  int gap[3]={};
  for(int j=0;j<3;j++){
   int l=sides[j],a=0;
   if(l<8){
    a=usable[l];for(int p=0;p<12;p++)if((tm[l]>>p&1)&&!(Kmask>>p&1)&&has(p,cl[l]))a++;
    for(int q=0;q<3;q++)if(mark[36+3*l+q]>>cl[l]&1)a++;
    gap[j]=max(0,(j==0?2:4)-a);
   }else{
    int sm=mask(l);a=min(2,pc(sm&Kmask)+(5-pc(Kmask)));
    for(int p=0;p<12;p++)if((sm>>p&1)&&rk(p))a++;
    for(int t=0;t<8;t++)if(mark[12+8*j+t])a++;
    // optimistic generic corners: an active-side generic pure direction,
    // or a generic mark on the other nontrue side, may sit at a shared corner.
    for(int i=0;i<3;i++)if(i!=j && !(sm&mask(sides[i]))){
      if(sides[i]<8){bool any=false;for(int u=0;u<3;u++)if(mark[36+3*sides[i]+u])any=true;if(any)a++;}
      else{bool any=false;for(int t=0;t<8;t++)if(mark[12+8*i+t])any=true;if(any)a++;}
    }
    int nb=pc(sm&255);int minN=(nb>=2?5:nb==1?6:7);gap[j]=max(0,minN-a);
   }
  }
  // S = nonlocal sides. A local side contributes one independent pure
  // middle direction in addition to the three localized corner directions.
  // Added projected dimensions can supply at most two deficits (corner).
  int out=3;for(int S=0;S<8;S++){int sum=0,mx=0;for(int j=0;j<3;j++)if(S>>j&1){sum+=gap[j];mx=max(mx,gap[j]);}out=min(out,3-pc(S)+max(mx,(sum+1)/2));}
  return out;
 }
 void dfs(int i){
  int lower=0;for(int p=0;p<60;p++)lower+=rk(p);
  if(lower>=best)return;
  if(i==(int)opts.size()){
   int cost=lower+(baseonly?0:extra());if(cost<best){best=cost;leaves++;}return;
  }
  int bit=1<<cls[i];for(auto const&o:opts[i]){
   bool ok=true;for(int p:o){if(!corner[p]&&mark[p]&&mark[p]!=bit)ok=false;if(p<12&&(actmask>>p&1)&&bit==(1<<cl[active])&&!corner[p])ok=false;}
   if(!ok)continue;
   vector<int> old;for(int p:o){old.push_back(mark[p]);mark[p]|=bit;}dfs(i+1);for(int j=0;j<(int)o.size();j++)mark[o[j]]=old[j];
  }
 }
};
void choose(vector<int>const&a,int n,int pos,vector<int>&v,vector<vector<int>>&out){if(n==0){out.push_back(v);return;}for(int i=pos;i+n<=(int)a.size();i++){v.push_back(a[i]);choose(a,n-1,i+1,v,out);v.pop_back();}}
struct K{int B,active,mark;array<int,8> cnt; int type;};
int main(int argc,char**argv){baseonly=argc>1;
 ifstream in("b3.ref");string line;vector<K> KS;set<array<int,11>> seen;
 while(getline(in,line)){
  if(line.rfind("pattern3 ",0)==0||line.rfind("pattern4 ",0)==0){istringstream ss(line);string p;int B,A,l1=-1,l2=-1;ss>>p>>B>>A;if(p=="pattern3")ss>>l1>>l2;
   // Each extra point generic on prescribed true line or its pair-marker. For b4 also unconstrained generic outside all true lines.
   vector<pair<int,int>> U,V;
   if(l1>=0){for(int l:{l1,l2}){vector<pair<int,int>>&o=(l==l1?U:V);o.push_back({l,-1});int bit=__builtin_ctz((unsigned)(tm[l]&3840));o.push_back({-1,bit});}}
   else{U.push_back({-1,-1});for(int l=0;l<8;l++)U.push_back({l,-1});for(int d=8;d<12;d++)U.push_back({-1,d});V.push_back({-1,-1});}
   for(auto u:U)for(auto v:V){int Kmask=B;bool ok=true;array<int,8> cnt{};for(auto q:{u,v})if(q.second>=0){if(Kmask>>q.second&1)ok=false;Kmask|=1<<q.second;}
    for(int l=0;l<8;l++)cnt[l]=pc(tm[l]&Kmask)+(u.first==l)+(v.first==l);
    if(cnt[A])ok=false;for(int l=0;l<8;l++)if(cnt[l]>2)ok=false;
    if(!ok)continue;array<int,11> hash{};hash[0]=B;hash[1]=A;hash[2]=Kmask;copy(cnt.begin(),cnt.end(),hash.begin()+3);if(!seen.insert(hash).second)continue;KS.push_back({B,A,Kmask,cnt,pc(B)});
   }
  }
 }
 cout<<"profiles "<<KS.size()<<"\n";
 map<pair<int,int>,int> hist;int best[5]={99,99,99,99,99};long long combos=0,feas=0;
 for(auto K:KS)for(int r1=-1;r1<8;r1++){if(r1>=0&&(K.type!=4||!(K.B>>r1&1)))continue;for(int rclass=0;rclass<(r1<0?1:4);rclass++){int a=K.active;int act=tm[a]&255;assert(!(act&K.mark));for(int b=0;b<34;b++)for(int c=b;c<34;c++){
  if(b==a||c==a||(c==b&&(b<8||pc(mask(b))>=2)))continue;
  array<int,3>S={a,b,c};int sm[3]={mask(a),mask(b),mask(c)};
  if(pc(sm[0]&sm[1])>1||pc(sm[0]&sm[2])>1||pc(sm[1]&sm[2])>1||(sm[0]&sm[1]&sm[2]))continue;
  State t;t.active=a;t.actmask=act;t.Kmask=K.mark;t.sides=S;t.usable=K.cnt;t.kproject=K.type+5-(r1>=0);if(r1>=0)for(int l=0;l<8;l++)if((tm[l]>>r1&1)&&cl[l]!=rclass)t.usable[l]--;for(int j=0;j<3;j++){int q=sm[(j+1)%3]&sm[(j+2)%3];if(q)t.corner[__builtin_ctz((unsigned)q)]=1;}
  bool valid=true;for(int l=0;l<8;l++)if(l!=a){int need=3-t.usable[l];set<int> cand;
   if(find(S.begin(),S.end(),l)!=S.end()){
    // any points on coincident inactive side, generic new points never shared with another true line
    for(int p=0;p<12;p++)if(tm[l]>>p&1 && !(K.mark>>p&1))cand.insert(p);
    for(int j=0;j<3;j++)cand.insert(36+3*l+j);
   }else for(int j=0;j<3;j++){
    int q=tm[l]&sm[j];assert(pc(q)<=1);if(q){int p=__builtin_ctz((unsigned)q);if(!(K.mark>>p&1))cand.insert(p);}else cand.insert(12+8*j+l);
   }
   vector<int> cv(cand.begin(),cand.end()),w;vector<vector<int>> opts;choose(cv,need,0,w,opts);if(opts.empty()){valid=false;break;}t.opts.push_back(opts);t.cls.push_back(cl[l]);
  }
  if(!valid)continue;
  vector<vector<int>> ap;ap.push_back({36+3*a});for(int p=0;p<12;p++)if((tm[a]>>p&1)&&(!(act>>p&1)||t.corner[p]))ap.push_back({p});t.opts.push_back(ap);t.cls.push_back(cl[a]);
  combos++;t.dfs(0);if(t.best==99)continue;feas++;hist[{t.kproject,t.best}]++;if(t.best<best[K.type]){best[K.type]=t.best;cout<<"new min B="<<K.type<<" Kproject="<<t.kproject<<" cost="<<t.best<<" K="<<K.B<<","<<K.mark<<" sides="<<a<<","<<b<<","<<c<<"\n";}
 }}}
 cout<<"triangles "<<combos<<" feasible "<<feas<<"\n";for(auto x:hist){cout<<"B="<<x.first.first<<" price="<<x.first.second<<" count="<<x.second<<"\n";assert(x.first.second>=(baseonly?15:17)-x.first.first);}
}
