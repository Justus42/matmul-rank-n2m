#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Lin {int n; vector<U>b;Lin(int n):n(n),b(n){}void add(U x){while(x){int k=63-__builtin_clzll(x);if(b[k])x^=b[k];else{b[k]=x;return;}}}vector<U> ker(){vector<U>out;for(int i=0;i<n;i++)if(!b[i]){U x=1ull<<i;for(int j=0;j<n;j++)if(b[j]&&(__builtin_parityll(b[j]&x)))x|=1ull<<j;out.push_back(x);}return out;}};
using V=array<U,4>;
V xx(V a,V b){for(int i=0;i<4;i++)a[i]^=b[i];return a;}
bool zero(V a){return !(a[0]|a[1]|a[2]|a[3]);}
struct BB {array<V,256>b{};int rk=0;void add(V x){for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])x=xx(x,b[k]);else{b[k]=x;rk++;return;}}}
V red(V x)const{for(int k=255;k>=0;k--)if((x[k/64]>>(k%64)&1)&&!zero(b[k]))x=xx(x,b[k]);return x;}
bool has(V x)const{return zero(red(x));}};
V tens(int a,U x){V y{};for(int i=0;i<6;i++)if(a>>i&1){int q=34*i/64,r=34*i%64;y[q]^=x<<r;if(r>30)y[q+1]^=x>>(64-r);}return y;}
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
int aval(U x,int g,int a,int b){if(g<5)return (x>>(3*g))&7;return (x>>(15+g-5)&1)?(g==5?a:b):0;}
int pv(int a0,int a1,U x0,U x1,int A,int B){int ret=0;for(int g=0;g<7;g++){
 int c0=cross(a0,aval(x0,g,A,B)),c1=cross(a0,aval(x1,g,A,B))^cross(a1,aval(x0,g,A,B)),c2=cross(a1,aval(x1,g,A,B));
 int N=cross(a0,a1);assert((c0==0||c0==N)&&(c1==0||c1==N)&&(c2==0||c2==N));
 ret|=((c0!=0)|((c1!=0)<<1)|((c2!=0)<<2))<<(3*g);
 }return ret;}
struct Row{V prod;int N;};

int pmul(int a,int b){int x=0;while(b){if(b&1)x^=a;a<<=1;b>>=1;}return x;}
int main(){
 int A=7,B=7;
 Lin X(17);for(int i=0;i<3;i++)X.add(1ull<<(4*i));auto Xb=X.ker();assert(Xb.size()==14);
 auto restrict=[&](int p){Lin L=X;for(int g=0;g<7;g++)for(int j=0;j<3;j++){U w=0;for(int i=0;i<17;i++)if(cross(p,aval(1ull<<i,g,A,B))>>j&1)w|=1ull<<i;L.add(w);}return L.ker();};
 BB Ypure,pureT;for(int p=1;p<8;p++)for(U y:restrict(p)){pureT.add(xx(tens(p,y),tens(p<<3,y<<17)));for(int a:{p,p<<3,p|(p<<3)}){Ypure.add(tens(a,y));Ypure.add(tens(a,y<<17));}}assert(pureT.rk==23);
 BB TA;array<U,256> aid{},nmap{};int rta=0;
 for(int i=0;i<3;i++)for(U y:Xb){V v=Ypure.red(xx(tens(1<<i,y),tens(1<<(i+3),y<<17)));U n=0;for(int g=0;g<7;g++){int no=cross(1<<i,aval(y,g,A,B));for(int j=0;j<3;j++)if(no>>j&1)n|=1ull<<(7*j+g);}
  for(int k=255;k>=0;k--)if((v[k/64]>>(k%64))&1){if(!zero(TA.b[k])){v=xx(v,TA.b[k]);n^=nmap[k];}else{TA.b[k]=v;aid[k]=1ull<<rta++;nmap[k]=n;break;}}
  if(zero(v))assert(!n);
 }assert(rta==19);
 ifstream f("rest-7-7-0-0.txt");int P,Q;int pass=0,cases=0,pointpass=0;ofstream out("lift-rest.txt");
 while(f>>P>>Q){
  int p[7],q[7];for(int i=0;i<7;i++){p[i]=P>>(3*i)&7;q[i]=Q>>(3*i)&7;}
  int D=pmul(p[5],q[6])^pmul(p[6],q[5]),t[3],s[3],gam[3];assert(D);
  for(int i=0;i<3;i++){t[i]=pmul(p[i],q[6])^pmul(q[i],p[6]);s[i]=pmul(p[5],q[i])^pmul(q[5],p[i]);}
  for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;gam[i]=pmul(t[j],s[k])^pmul(t[k],s[j]);assert(gam[i]);}
  map<V,vector<U>> groups; struct Cand{V prod,key; U ar;};vector<Cand> cs;
  for(int a=1;a<64;a++){int a0=a&7,a1=a>>3,N=cross(a0,a1);if(!N)continue;
   for(int chi=0;chi<4;chi++)for(int la=0;la<128;la++){
    U x0=0,x1=0;int b0[7],b1[7];
    for(int g=0;g<7;g++){int rr=((chi&1)?p[g]:0)^((chi&2)?q[g]:0);b0[g]=((la>>g&1)?a0:0)^((rr&2)?a0:0)^((rr&1)?a1:0);b1[g]=((la>>g&1)?a1:0)^((rr&4)?a0:0);}
    for(int i=0;i<5;i++){x0|=U(b0[i])<<(3*i);x1|=U(b1[i])<<(3*i);}
    bool ok=true;for(int g=5;g<7;g++){if((b0[g]&&b0[g]!=7)||(b1[g]&&b1[g]!=7))ok=false;else{x0|=U(b0[g]!=0)<<(15+g-5);x1|=U(b1[g]!=0)<<(15+g-5);}}
    if(!ok||!(x0|x1))continue;for(int i=0;i<3;i++)if((x0|x1)>>(4*i)&1)ok=false;if(!ok)continue;
    int g[3]={};for(int i=0;i<3;i++){int eta=((la>>i&1)?D:0)^((la>>5&1)?t[i]:0)^((la>>6&1)?s[i]:0);for(int u=0;u<2;u++)if(chi>>u&1){auto r=u?q:p;eta^=pmul(D,r[i]>>1)^pmul(t[i],r[5]>>1)^pmul(s[i],r[6]>>1);}g[i]=pmul(gam[i],eta);}
    int xi=0,xj=0;for(int i=0;i<3;i++){if(a1>>i&1)xi^=g[i];if(a0>>i&1)xj^=g[i];}assert(xj==pmul(xi,2));assert(xi<8192);
    U n=0;for(int i=0;i<3;i++)if(N>>i&1)n|=U(la)<<(7*i);
    V z=Ypure.red(tens(a,x1|(x0<<17)));U ar=0,ni=0;
    for(int k=255;k>=0;k--)if((z[k/64]>>(k%64)&1)&&!zero(TA.b[k])){z=xx(z,TA.b[k]);ar^=aid[k];ni^=nmap[k];}
    int key=0;for(int i=0;i<3;i++)if(N>>i&1)key|=chi<<(2*i);
    // product uses bits 0..203. append 6 visible key bits, 13 xi,21 normal deviation
    z[3]|=(U(key)<<12)|(U(xi)<<18)|((n^ni)<<31);
    groups[z].push_back(ar);cs.push_back({tens(a,x1|(x0<<17)),z,ar});
   }
  }
  map<int,vector<V>> K;for(auto &[z,ns]:groups){int b=(z[3]>>12)&63;if(b)K[b].push_back(z);}
  auto tryS=[&](const vector<V>& S){Lin J(23),L(4);
   for(int i=0;i<(int)S.size();i++){auto it=groups.find(S[i]);if(it!=groups.end()){L.add(i);for(U n:it->second)J.add(n|(U(i)<<19));}}
   return 23-int(J.ker().size())-(4-int(L.ker().size()))>=19;};
  // Canonical key span basis selection from candidates with independent nonzero visible keys.
  // Eliminate duplicates by sorted full space. Need dim 4, since coefficient U of K0 is 4.
  vector<V> nonzero;for(auto &[b,zs]:K)for(V z:zs)nonzero.push_back(z);
  set<vector<V>> seen;vector<vector<V>> queue{{V{}}};seen.insert(queue[0]);long long tested=0;bool found=false;
  vector<V> sol;for(size_t i=0;i<queue.size()&&!found;i++){
   auto S=queue[i];if(S.size()==16){tested++;if(tryS(S)){found=true;sol=S;}continue;}
   int mask=0; // 64 possible visible values, use uint64
   U bits=0;for(V z:S)bits|=1ull<<((z[3]>>12)&63);
   for(V z:nonzero)if(!(bits>>((z[3]>>12)&63)&1)){
    auto T=S;for(V x:S)T.push_back(xx(x,z));sort(T.begin(),T.end());if(seen.insert(T).second)queue.push_back(T);}
  }
  cout<<"P "<<P<<" Q "<<Q<<" groups "<<groups.size()<<" nonzero "<<nonzero.size()<<" tested "<<tested<<" pass "<<found<<endl;
  cases++;pass+=found;if(found){assert(tested==1);for(int i=0;i<16;i++)for(int j=0;j<16;j++)assert(sol[i^j]==xx(sol[i],sol[j]));for(auto &[z,ns]:groups)assert(binary_search(sol.begin(),sol.end(),z));out<<P<<" "<<Q<<"\n";
  auto path=[&](V x){V ret{};for(int a=0;a<6;a++)for(int b=0;b<34;b++)if(x[(34*a+b)/64]>>((34*a+b)%64)&1){int i=a%3,j=b%17,u=a/3,v=1-b/17;for(int c=0;c<3;c++)if((c==2||c==u)&&(c==2||c==v)){int k=51*c+17*i+j;ret[k/64]^=1ull<<(k%64);}}return ret;};
  map<V,int> keyidx;for(int i=0;i<(int)sol.size();i++)keyidx[sol[i]]=i;
  vector<pair<V,U>> cc;for(auto v:cs)if(keyidx.count(v.key))cc.push_back({path(v.prod),v.ar|(U(keyidx[v.key])<<19)});
  sort(cc.begin(),cc.end());cc.erase(unique(cc.begin(),cc.end()),cc.end());

  // Exact necessary common point-mask test. Each candidate has full output/key row.
  using Mask=vector<U>;
  auto rankmask=[&](const Mask &mask){Lin L(23);for(int i=0;i<(int)cc.size();i++)if(mask[i/64]>>(i%64)&1)L.add(cc[i].second);return 23-int(L.ker().size());};
  int nc=cc.size();Mask all((nc+63)/64,~0ull);if(nc%64)all.back()=(1ull<<(nc%64))-1;
  vector<pair<Mask,int>> lists[7];int maxcost[7],mincost[7];int ds=0;
  auto inter=[](Mask a,const Mask& b){for(int i=0;i<(int)a.size();i++)a[i]&=b[i];return a;};
  for(int p=1;p<8;p++){BB other,Pure;for(int q=1;q<8;q++)for(U y:restrict(q)){
   for(int c=0;c<3;c++){V z{};for(int i=0;i<3;i++)if(q>>i&1)for(int j=0;j<17;j++)if(y>>j&1){int k=51*c+17*i+j;z[k/64]^=1ull<<(k%64);}if(q!=p)other.add(z);}
   }
   for(U y:restrict(p)){V z{};for(int i=0;i<3;i++)if(p>>i&1)for(int j=0;j<17;j++)if(y>>j&1){int k=51*0+17*i+j;z[k/64]^=1ull<<(k%64);}Pure.add(other.red(z));}
   int lower=Pure.rk,upper=restrict(p).size();maxcost[p-1]=upper;ds+=upper;
   map<V,Mask> gg;for(int i=0;i<nc;i++){auto [v,k]=cc[i];V w=other.red(v);w[3]|=(k>>19);if(!gg.count(w))gg[w]=Mask(all.size());gg[w][i/64]|=1ull<<(i%64);}
   vector<V> gs;vector<Mask> gm;for(auto &[v,mask]:gg){gs.push_back(v);gm.push_back(mask);}int n=gs.size();assert(n<32);
   unsigned forced=0;for(int j=0;j<n;j++){auto m=all;for(int i=0;i<(int)m.size();i++)m[i]&=~gm[j][i];if(rankmask(m)<23)forced|=1u<<j;}
   auto closure=[&](unsigned mask,BB &B){for(int j=0;j<n;j++)if(mask>>j&1)B.add(gs[j]);unsigned z=0;for(int j=0;j<n;j++)if(B.has(gs[j]))z|=1u<<j;return z;};
   BB tmp;forced=closure(forced,tmp);vector<unsigned> qq{forced};set<unsigned> seen{forced};mincost[p-1]=99;
   for(size_t i=0;i<qq.size();i++){unsigned mask=qq[i];BB B;closure(mask,B);if(B.rk>upper+4)continue;Mask m(all.size());for(int j=0;j<n;j++)if(mask>>j&1)for(int k=0;k<(int)m.size();k++)m[k]|=gm[j][k];
    if(rankmask(m)==23){int cost=max(lower,B.rk-4);mincost[p-1]=min(mincost[p-1],cost);lists[p-1].push_back({m,cost});}
    if(B.rk==upper+4)continue;
    for(int j=0;j<n;j++)if(!(mask>>j&1)){BB C=B;C.add(gs[j]);unsigned nm=0;for(int k=0;k<n;k++)if(C.has(gs[k]))nm|=1u<<k;if(seen.insert(nm).second)qq.push_back(nm);}
   }
  }
  int sm=accumulate(mincost,mincost+7,0);cout<<"point minimum "<<sm<<" caps "<<ds<<" local lists";for(int p=0;p<7;p++)cout<<" "<<lists[p].size();cout<<endl;
  if(sm<=23){
   vector<int> order{0,1,2,3,4,5,6};sort(order.begin(),order.end(),[&](int a,int b){return lists[a].size()<lists[b].size();});
   map<Mask,int> states{{all,0}};int rem=sm;
   for(int p:order){rem-=mincost[p];map<Mask,int> next;for(auto &[a,ca]:states)for(auto &[b,cb]:lists[p])if(ca+cb+rem<=23){Mask c=inter(a,b);auto it=next.find(c);if(it!=next.end()&&it->second<=ca+cb)continue;if(rankmask(c)==23)next[c]=ca+cb;}states.swap(next);cout<<"join "<<p+1<<" "<<states.size()<<endl;if(states.empty())break;}
   if(!states.empty()){pointpass++;cout<<"POINT PASS "<<P<<" "<<Q<<endl;}
  }

 }
 }
 cout<<"lift cases "<<cases<<" pass "<<pass<<" point pass "<<pointpass<<endl;assert(cases==108&&pass==108&&pointpass==0);
}
