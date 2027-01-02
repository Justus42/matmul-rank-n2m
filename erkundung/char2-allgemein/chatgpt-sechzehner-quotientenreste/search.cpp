#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Elem{U z; uint32_t ids; bool operator<(const Elem&b)const{return z!=b.z?z<b.z:ids<b.ids;}};
struct Pt{int s,a; U w,z;};
int h,k,n,id;vector<Pt> P;vector<Elem> sets[4];set<vector<int>> circuits, unionset;long long pairs_checked=0,ext_checked=0;bool found=false;vector<int> answer;
int rankv(vector<U> V){U D[64]={};int r=0;for(U x:V){while(x){int i=63-__builtin_clzll(x);if(D[i])x^=D[i];else{D[i]=x;r++;break;}}}return r;}
vector<int> decode(uint32_t x,int t){vector<int> V;for(int j=0;j<t;j++){V.push_back(x&511);x>>=9;}return V;}
bool valid(const vector<int>& S){U B[7]={};U b[63][7]={};for(int i:S){int s=P[i].s;U z=P[i].z;while(s){int u=31-__builtin_clz(s);if(B[u]){z^=B[u];s=int(z>>45);}else{B[u]=z;break;}}if(!s&&z)return false;int a=P[i].a;s=P[i].s;while(s){int u=31-__builtin_clz(s);if(b[a][u])s^=b[a][u];else{b[a][u]=s;break;}}if(!s)return false;}return true;}
bool distinct(vector<int>& S){sort(S.begin(),S.end());return adjacent_find(S.begin(),S.end())==S.end();}
void circ(uint32_t u,int p,uint32_t v,int q){auto S=decode(u,p);auto T=decode(v,q);S.insert(S.end(),T.begin(),T.end());if(!distinct(S)||!valid(S))return;circuits.insert(S);}
void make_sets(){
 sets[0].push_back({0,0});for(int i=0;i<n;i++)sets[1].push_back({P[i].z,uint32_t(i)});
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(P[i].s==P[j].s)continue;sets[2].push_back({P[i].z^P[j].z,uint32_t(i|(j<<9))});}
 // every triple in solution has distinct masks and is graph compatible, and no within-label dependency
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(P[i].s==P[j].s)continue;for(int l=j+1;l<n;l++){
  if(P[l].s==P[i].s||P[l].s==P[j].s)continue;
  if((P[i].s^P[j].s)==P[l].s){if((P[i].z^P[j].z)!=P[l].z)continue;assert(!valid({i,j,l}));continue;}
  sets[3].push_back({P[i].z^P[j].z^P[l].z,uint32_t(i|(j<<9)|(l<<18))});
 }}
 for(int j=1;j<=3;j++)sort(sets[j].begin(),sets[j].end());
}
pair<vector<Elem>::iterator,vector<Elem>::iterator> matching(int j,U z){Elem lo{z,0},hi{z,UINT32_MAX};return {lower_bound(sets[j].begin(),sets[j].end(),lo),upper_bound(sets[j].begin(),sets[j].end(),hi)};}
void first_circuits(){
 for(int t=4;t<=(k==8?5:6);t++){int p=t/2,q=t-p;long long c0=circuits.size();
  for(auto a:sets[p]){auto [l,r]=matching(q,a.z);for(auto b=l;b!=r;b++){if(p==q&&a.ids>=b->ids)continue;circ(a.ids,p,b->ids,q);}}
  cerr<<" first "<<t<<" "<<circuits.size()-c0<<endl;
 }
}
void try_union(const vector<int>&S,vector<int>T){pairs_checked++; // S first circuit, T outside S
 for(int i:T)if(binary_search(S.begin(),S.end(),i))return;
 T.insert(T.end(),S.begin(),S.end());if(!distinct(T)||!valid(T))return;
 if(!unionset.insert(T).second)return;
 found=true;answer=T;
}
void second(const vector<int>& S){
 int w=S.size();int maxT=k-w;
 // find outside lists T of size >=1. Second independent relation after optionally adding first has at most floor(w/2) terms in S.
 set<U> targets;for(int s=0;s<(1<<w);s++)if(__builtin_popcount(s)<=w/2){U z=0;for(int j=0;j<w;j++)if(s>>j&1)z^=P[S[j]].z;targets.insert(z);}
 for(U z:targets){
  for(int t=1;t<=maxT;t++){
   // second relation must have weight at least four. A target zero from empty X is allowed.
   if(t+w/2<4)continue;
   if(t<=3){auto [a,b]=matching(t,z);for(;a!=b;a++){try_union(S,decode(a->ids,t));if(found)return;}}
   else{int p=t-3,q=3;for(auto a:sets[p]){auto [l,r]=matching(q,z^a.z);for(auto b=l;b!=r;b++){auto T=decode(a.ids,p);auto V=decode(b->ids,q);T.insert(T.end(),V.begin(),V.end());if(!distinct(T))continue;try_union(S,T);if(found)return;}}}
  }
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 1;ifstream f(argv[1]);f>>id>>h>>k>>n;P.resize(n);for(auto &p:P){f>>p.s>>p.w>>p.a;p.z=(U(p.s)<<45)|p.w;}
 assert(h<=7&&n<512);set<U> distinctPts;for(auto p:P){assert(p.s>0&&p.s<(1<<h)&&p.w<(1ULL<<45)&&p.a>=0&&p.a<63);assert(distinctPts.insert(p.z).second);}make_sets();first_circuits();cerr<<"total circuits "<<circuits.size()<<" case "<<id<<endl;
 for(auto&S:circuits){second(S);if(found)break;}
 cout<<id<<" h "<<h<<" target "<<k<<" circuits "<<circuits.size()<<" union "<<unionset.size()<<" pairs "<<pairs_checked<<" "<<(found?"TWO_RELATIONS":"EXCLUDED")<<endl;
 if(found){for(int i:answer)cout<<P[i].s<<" "<<P[i].w<<" "<<P[i].a<<endl;}
}
