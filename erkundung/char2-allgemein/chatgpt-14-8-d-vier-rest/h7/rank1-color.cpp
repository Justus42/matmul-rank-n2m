#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=array<U,3>;
struct Lin{int n;vector<U>b;int rk=0;Lin(int n):n(n),b(n){}void add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;rk++;return;}}}vector<U> ker(){vector<U>r;for(int j=0;j<n;j++)if(!b[j]){U x=1ull<<j;for(int i=0;i<n;i++)if(b[i]&&(__builtin_popcountll(b[i]&x)&1))x|=1ull<<i;r.push_back(x);}return r;}};
struct Big{array<V,168>b{};int rk=0;void add(V x){for(int i=2;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])for(int j=0;j<=i;j++)x[j]^=b[k][j];else{b[k]=x;rk++;return;}}}bool has(V x)const{for(int i=2;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!b[k][i])return false;for(int j=0;j<=i;j++)x[j]^=b[k][j];}return true;}V red(V x)const{for(int i=167;i>=0;i--)if((x[i/64]>>(i%64)&1)&&b[i][i/64])for(int j=0;j<3;j++)x[j]^=b[i][j];return x;}};
V ten(int a,U b){V x{};for(int i=0;i<6;i++)if(a>>i&1){int q=28*i/64,r=28*i%64;x[q]^=b<<r;if(r>36)x[q+1]^=b>>(64-r);}return x;}
V xo(V x,V y){for(int i=0;i<3;i++)x[i]^=y[i];return x;}
int mul(int a,int b){int x=0;while(b){if(b&1)x^=a;b>>=1;a<<=1;}return x;}
int ev(int a){int r=0;for(int k=0;k<8;k++)if(a>>k&1)r^=(k%3==0?1:k%3==1?2:3);return r;}
U fm(int a,U x){U mask=0x5555555555555555ULL,lo=x&mask,hi=(x>>1)&mask;return (a&1?x:0)^(a&2?(hi|((hi^lo)<<1)):0);}
struct GF{U b[32]={};U tag[32]={};int rk=0;U add(U x,U t=0){while(x){int i=(63-__builtin_clzll(x))/2,k=(x>>(2*i))&3;if(b[i]){x^=fm(k,b[i]);t^=fm(k,tag[i]);}else{int v=k==1?1:5-k;b[i]=fm(v,x);tag[i]=fm(v,t);rk++;return 0;}}return t;}};
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
int dot(int a,int b){return __builtin_popcount((unsigned)(a&b))&1;}
struct Wmap{U v[63]={};uint32_t t[63]={};vector<U> K;pair<U,U> red(U x)const{U t0=0;for(int i=62;i>=0;i--)if((x>>i&1)&&v[i]){x^=v[i];t0^=t[i];}return {x,t0};}void add(U x,uint32_t y){auto [r,z]=red(x);if(!r){K.push_back(y^z);return;}int i=63-__builtin_clzll(r);v[i]=r;t[i]=z^y;}};
int main(int argc,char**argv){ifstream f("rank1.in");int nm;assert(bool(f>>nm));for(int model=0;model<nm;model++){string name;int r,ns;f>>name>>r>>ns;U G[7][3];for(auto& x:G)for(auto& a:x)f>>a;bool only3=argc==2&&string(argv[1])=="D3";if(only3&&name.substr(0,2)!="D3"){int p,d,L,x,y,P,mask,sides;for(int i=0;i<ns;i++)f>>p>>d>>L>>x>>y>>P>>mask>>sides;continue;}
 int k=7-r;Big Ypure, Btau;vector<U> wp[8];for(int p=1;p<8;p++){Lin L(14);for(auto& g:G)for(int j=0;j<3;j++){U w=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>j&1)w^=g[i];L.add(w);}wp[p]=L.ker();for(U x:wp[p]){Btau.add(xo(ten(p,x<<14),ten(p<<3,x)));for(int a:{p,p<<3,p|(p<<3)}){Ypure.add(ten(a,x));Ypure.add(ten(a,x<<14));}}}assert(Btau.rk==23);
 Wmap wm[64];vector<int> As;U colErr[64][21]={},colB[64][21]={};Big pure=Ypure;
 for(int a=1;a<64;a++){int a0=a&7,a1=a>>3,N=cross(a0,a1);if(!N)continue;As.push_back(a);
  for(int s=0;s<28;s++){U x0=s<14?1ull<<s:0,x1=s>=14?1ull<<(s-14):0,W=0;for(int g=0;g<7;g++){int y0=0,y1=0;for(int i=0;i<3;i++){if(__builtin_popcountll(G[g][i]&x0)&1)y0|=1<<i;if(__builtin_popcountll(G[g][i]&x1)&1)y1|=1<<i;}W|=U(cross(a0,y0)|((cross(a0,y1)^cross(a1,y0))<<3)|(cross(a1,y1)<<6))<<(9*g);}wm[a].add(W,1u<<s);}
  for(U b:wm[a].K)pure.add(ten(a,b));
  for(int g=0;g<7;g++)for(int t=0;t<3;t++){auto [v,b]=wm[a].red(U(N)<<(9*g+3*t));colErr[a][3*g+t]=v;colB[a][3*g+t]=b;}
 }
 vector<vector<pair<int,int>>> subs(5);for(int n=0;n<=4;n++){set<int> done{1};vector<int> q{1};for(size_t i=0;i<q.size();i++)for(int a=1;a<(1<<n);a++)if(!(q[i]>>a&1)){int z=q[i];for(int j=0;j<(1<<n);j++)if(q[i]>>j&1)z|=1<<(j^a);if(done.insert(z).second)q.push_back(z);}for(int z:q)subs[n].push_back({z,__builtin_ctz(__builtin_popcount(z))});}
 vector<V> target;for(int i=0;i<3;i++)for(int j=0;j<14;j++)target.push_back(xo(ten(1<<i,1ull<<(14+j)),ten(1<<(i+3),1ull<<j)));
 // specialization test and coefficient span for L&P kernel
 auto spec=[&](int L,int P){int LL[7],PP[7];for(int i=0;i<7;i++){LL[i]=(L>>i&1)|((L>>(7+i)&1)<<1);PP[i]=(P>>(3*i))&7;}
  auto det=[&](int a,int b){return mul(LL[a],PP[b])^mul(LL[b],PP[a]);};int i0=-1,i1=-1;for(int i=0;i<7&&i0<0;i++)for(int j=i+1;j<7;j++)if(ev(det(i,j))){i0=i;i1=j;break;}if(i0<0)return false;
  int syz[5][7]={};vector<int> others;for(int i=0;i<7;i++)if(i!=i0&&i!=i1)others.push_back(i);Lin W(7);for(int k=0;k<5;k++){int i=others[k];syz[k][i]=det(i0,i1);syz[k][i0]=det(i,i1);syz[k][i1]=det(i0,i);for(int l=0;l<4;l++){U v=0;for(int j=0;j<7;j++)if(syz[k][j]>>l&1)v|=1ull<<j;W.add(v);}}if(W.rk<7)return false;
  GF ff;U rel=0;int sz=0;for(int k=0;k<5;k++)for(int j=0;j<3;j++){U v=0;for(int g=0;g<7;g++){U zz=0;for(int a=0;a<14;a++)if(G[g][j]>>a&1)zz^=1ull<<(2*a);v^=fm(ev(syz[k][g]),zz);}U t=ff.add(v,1ull<<(2*sz));if(t)rel=t;sz++;}if(ff.rk!=14)return false;GF fr;for(int j=0;j<3;j++){U w=0;for(int k=0;k<5;k++)w|=((rel>>(2*(3*k+j)))&3)<<(2*k);fr.add(w);}return fr.rk==3;};
 map<int,set<int>> selected;map<pair<int,int>,int> ssides;{ifstream z("rank1-point.out");string line;while(getline(z,line)){istringstream iss(line);string a,b,c;int id,p,d,L,P,x,y,side;string dd;if(iss>>a>>b>>c>>id>>p>>d>>L>>P>>x>>y>>dd>>side && a=="LIFT"&&c==name){selected[id].insert(P);ssides[{id,P}]|=1<<side;}}}
 cout<<"MODEL "<<name<<" seeds "<<ns<<endl;long long cnt[6]={};
 for(int id=0;id<ns;id++){int p,d,L,x0,x1,PR,free,sides;f>>p>>d>>L>>x0>>x1>>PR>>free>>sides;if(!selected.count(id))continue;int b=(x0|(x1<<14));int l[7];for(int i=0;i<7;i++)l[i]=(L>>i&1)|((L>>(7+i)&1)<<1);
  struct Item{U rem;U b;int t;};vector<Item> tab[64];Big base=pure; // W=0 products from all Ω and pure Y
  base.add(ten(p,b));base.add(ten(p<<3,b)); // relaxed single/triple (all pure shifts)
  for(int a:As){int a0=a&7,a1=a>>3;for(int t0=0;t0<8;t0++)for(int t1=0;t1<8;t1++)if(!dot(a0,t0)&&!(dot(a0,t1)^dot(a1,t0))&&!dot(a1,t1)){
    U w=0;for(int g=0;g<7;g++){int y0=(l[g]&1)?t0:0,y2=(l[g]&2)?t1:0,y1=((l[g]&1)?t1:0)^((l[g]&2)?t0:0);w|=U(y0|(y1<<3)|(y2<<6))<<(9*g);}auto [rr,z]=wm[a].red(w);tab[a].push_back({rr,z,t0|(t1<<3)});if(!rr)base.add(ten(a,z));}}
  vector<V> need;for(V v:target){v=base.red(v);if(v!=V{})need.push_back(v);}Big nr;for(auto v:need)nr.add(v);int minrank=nr.rk;
  // Reduce each possible ten(A,B) linearly against base; Gray updates for P values.
  V rrprod[64][28];for(int a:As)for(int i=0;i<28;i++)rrprod[a][i]=base.red(ten(a,1ull<<i));
  auto prodRed=[&](int a,U b){V r{};while(b){int i=__builtin_ctzll(b);b&=b-1;r=xo(r,rrprod[a][i]);}return r;};
  vector<int> fs;for(int i=0;i<3*k;i++)if(free>>i&1)fs.push_back(i);int start=PR<<(3*k);U R[64]={},B[64]={};for(int a:As)for(int i=3*k;i<21;i++)if(start>>i&1){R[a]^=colErr[a][i];B[a]^=colB[a][i];}
  int P=start;
  for(int j=0;j<(1<<fs.size());j++){
   if(j){int kbit=fs[__builtin_ctz(j)];P^=1<<kbit;for(int a:As){R[a]^=colErr[a][kbit];B[a]^=colB[a][kbit];}}
   if(!selected[id].count(P))continue;cnt[0]++;
   // canonicalize the unrestrained trailing two/one generators' joint values modulo earlier values.
   // This optional check is not used: all quotient choices are enumerated.
   vector<pair<int,U>> active;int normals=0;for(int a:As){for(auto t:tab[a])if(t.rem==R[a]){U x=t.b^B[a];if(x){active.push_back({a,x});normals|=1<<cross(a&7,a>>3);}}}
   if(__builtin_popcount((unsigned)normals)<3||int(active.size())<minrank)continue;cnt[1]++;
   // no coloop in necessary support of k; remove normals with a separating functional.
   int nm=normals;while(true){int nn=nm;for(int q=1;q<8;q++)if(nm>>q&1){int cntn=0;for(int f=1;f<8;f++)if(dot(f,q)){int m=0;for(int z=1;z<8;z++)if((nm>>z&1)&&dot(f,z))m|=1<<z;if(m==(1<<q)){nn&=~(1<<q);break;}}}if(nn==nm)break;nm=nn;}if(__builtin_popcount((unsigned)nm)<3)continue;cnt[2]++;
   Big O;for(auto [a,b]:active)if(nm>>cross(a&7,a>>3)&1)O.add(prodRed(a,b));if(O.rk<minrank)continue;bool ok=true;for(V v:need)if(!O.has(v)){ok=false;break;}if(!ok)continue;cnt[3]++;
   if(!spec(L,P))continue;cnt[4]++;
   using Key=array<U,4>;auto xk=[](Key a,Key b){for(int i=0;i<4;i++)a[i]^=b[i];return a;};
   auto expand=[](vector<U>K){vector<U> r{0};for(U z:K){int n=r.size();for(int i=0;i<n;i++)r.push_back(r[i]^z);}return r;};
   struct Cand{int a;U b;int t,k;};vector<Cand>Cand0;
   for(int a:As){int N=cross(a&7,a>>3);auto ks=expand(wm[a].K);for(auto t:tab[a])for(int chi=0;chi<2;chi++)if((!chi&&!t.rem)||(chi&&t.rem==R[a]&&(nm>>N&1)))for(U z:ks){U y=z^t.b^(chi?B[a]:0);if(y)Cand0.push_back({a,y,t.t,chi*N});}}
   int survivors=0;
   for(int side=0;side<4;side++)if(ssides[{id,P}]>>side&1){
    vector<int> left=side==3?vector<int>{p,p<<3}:vector<int>{(side==0?p:side==1?p<<3:p|(p<<3))};
    Big Y=Ypure;Lin Er(6);for(int a:left){Y.add(ten(a,b));Er.add((a&7?d:0)|(a>>3?d<<3:0));}
    assert(Er.rk==int(left.size()));Big T;U idx[168]={};for(V t:target){V v=Y.red(t);for(int k=167;k>=0;k--)if(v[k/64]>>(k%64)&1){if(T.b[k][k/64])v=xo(v,T.b[k]);else{T.b[k]=v;idx[k]=1ull<<T.rk++;break;}}}assert(T.rk==19);
    map<Key,vector<U>> tmp;map<Key,vector<pair<U,V>>> actual;
    auto path=[&](V x){V r{};for(int a=0;a<6;a++)for(int b=0;b<28;b++)if(x[(28*a+b)/64]>>((28*a+b)%64)&1){int i=a%3,j=b%14,u=a/3,v=b/14;for(int c=0;c<3;c++)if((c==2||c==u)&&(c==2||c==v)){int k=42*c+14*i+j;r[k/64]^=1ull<<(k%64);}}return r;};
    auto purepath=[&](int p,U y,int c){V r{};for(int i=0;i<3;i++)if(p>>i&1)for(int j=0;j<14;j++)if(y>>j&1){int k=42*c+14*i+j;r[k/64]^=1ull<<(k%64);}return r;};
    for(auto c:Cand0){V v=Y.red(ten(c.a,c.b));U nn=0;for(int k=167;k>=0;k--)if((v[k/64]>>(k%64)&1)&&T.b[k][k/64]){v=xo(v,T.b[k]);nn^=idx[k];}U er=c.t;for(int k=5;k>=0;k--)if((er>>k&1)&&Er.b[k])er^=Er.b[k];Key kk={v[0],v[1],v[2],er|U(c.k)<<6};tmp[kk].push_back(nn);actual[kk].push_back({nn,path(ten(c.a,c.b))});}
    map<Key,vector<U>> Gp;vector<Key> nz;for(auto &[k,R]:tmp){Lin L(19);for(U n:R)L.add(n);vector<U> z;for(U y:L.b)if(y)z.push_back(y);Gp[k]=z;if(k!=Key{})nz.push_back(k);}
    Lin all(19);for(auto &[k,R]:Gp)for(U n:R)all.add(n);if(all.rk<19)continue;
    set<vector<Key>> seen;auto tryS=[&](vector<Key> S){vector<Key> vals{Key{}};for(auto k:S){int n=vals.size();for(int i=0;i<n;i++)vals.push_back(xk(vals[i],k));}auto canon=vals;sort(canon.begin(),canon.end());if(!seen.insert(canon).second)return false;Lin L(22),K(3);for(int i=0;i<(int)vals.size();i++){auto it=tmp.find(vals[i]);if(it!=tmp.end()){K.add(i);for(U n:it->second)L.add(n|(U(i)<<19));}}if(L.rk-K.rk<19)return false;
   int dimK=K.rk;cout<<"KEY "<<name<<" "<<id<<" "<<P<<" "<<side<<" "<<dimK<<endl;
   vector<pair<U,V>> cand;set<pair<U,V>> dd;for(int i=0;i<(int)vals.size();i++)if(actual.count(vals[i]))for(auto [n,v]:actual[vals[i]])dd.insert({n|(U(i)<<19),v});cand.assign(dd.begin(),dd.end());
   assert(side==3);
   // Complete omitted coordinates of U_r conservatively if necessary.
   if(dimK!=(int)S.size()){cout<<"SMALL KEY relaxed"<<endl;return true;}
   for(int ext=1;ext<(1<<(3-dimK));ext++){for(auto [n,v]:dd)cand.push_back({n|(U(ext)<<(19+dimK)),v});}
   using Mask=vector<U>;int nw=(cand.size()+63)/64;using C128=__uint128_t;using Choice=tuple<Mask,int,C128>;
   auto submask=[](const Mask&a,const Mask&b){for(size_t i=0;i<a.size();i++)if(a[i]&~b[i])return false;return true;};
   auto rankmask=[&](const Mask&m){Lin L(22);for(int j=0;j<(int)cand.size();j++)if(m[j/64]>>(j%64)&1)L.add(cand[j].first);return L.rk;};
   auto ins=[&](vector<Choice>& dst,Choice a){auto &[ms,cost,cap]=a;for(auto &[b,k,l]:dst)if(cost==k&&!(l&~cap)&&submask(ms,b))return;dst.erase(remove_if(dst.begin(),dst.end(),[&](const Choice&b){auto &[m,k,l]=b;return cost==k&&!(cap&~l)&&submask(m,ms);}),dst.end());dst.push_back(move(a));};
   vector<Choice> pchoices[8];C128 common=~C128(0);vector<int> plabels[8];
   for(int q=1;q<8;q++){C128 M=0;for(U y:expand(wp[q])){int ll=0;for(int g=0;g<7;g++)if(__builtin_popcountll(G[g][__builtin_ctz(q)]&y)&1)ll|=1<<g;plabels[q].push_back(ll);M|=C128(1)<<ll;}assert(__builtin_popcountll(U(M))+__builtin_popcountll(U(M>>64))==(1<<wp[q].size()));common&=M;}
   vector<int> order{p};for(int q=1;q<=7;q++)if(q!=p)order.push_back(q);
   for(int q:order){int d=wp[q].size();assert(d<=4);Big Z;for(int z=1;z<=7;z++)if(z!=q)for(U y:wp[z])for(int c=0;c<3;c++)Z.add(purepath(z,y,c));if(q!=p){Z.add(path(ten(p,b)));Z.add(path(ten(p<<3,b)));}
     vector<V> pp[3];for(int c=0;c<3;c++)for(U y:expand(wp[q]))pp[c].push_back(Z.red(purepath(q,y,c)));
     int n=0;Big Jan;array<int,168>tag{};
     auto enc=[&](V x){int k=0;for(int i=125;i>=0;i--)if(x[i/64]>>(i%64)&1)if(Jan.b[i][i/64]){x=xo(x,Jan.b[i]);k^=tag[i];}return make_pair(x,k);};
     auto intern=[&](V a){auto [rem,k]=enc(a);if(rem!=V{}){int i=125;while(!(rem[i/64]>>(i%64)&1))i--;Jan.b[i]=rem;tag[i]=1<<n;k^=1<<n;n++;assert(n<30);}return k;};
     vector<int> pc[3];for(int c=0;c<3;c++)for(V x:pp[c])pc[c].push_back(intern(x));int a0=0,b0=0;if(q==p){a0=intern(Z.red(path(ten(p,b))));b0=intern(Z.red(path(ten(p<<3,b))));}
     vector<pair<V,int>> cc;for(auto a:cand)cc.push_back(enc(Z.red(a.second)));
     auto sumspace=[](int a,int b){int r=0;for(int i=0;i<16;i++)if(a>>i&1)for(int j=0;j<16;j++)if(b>>j&1)r|=1<<(i^j);return r;};
     auto add=[](vector<int>& b,int v){while(v){int t=31-__builtin_clz(v);if(b[t])v^=b[t];else{b[t]=v;break;}}};
     set<tuple<vector<int>,int,C128>> test;int budget=d-(q==p);
     for(auto [x,dx]:subs[d])for(auto [y,dy]:subs[d]){if(dx+dy>budget||(x&y)!=1)continue;int xy=sumspace(x,y);for(auto [z,dz]:subs[d]){if(dx+dy+dz>budget||(xy&z)!=1)continue;int gs=sumspace(xy,z);vector<int> BB(n);for(int j=0;j<(1<<d);j++){if(x>>j&1)add(BB,pc[0][j]);if(y>>j&1)add(BB,pc[1][j]);if(z>>j&1)add(BB,pc[2][j]);}
       auto put=[&](vector<int> b,int ts){for(int j=0;j<n;j++)if(b[j])for(int k=j+1;k<n;k++)if(b[k]>>j&1)b[k]^=b[j];C128 cap=0;for(int a=0;a<(1<<d);a++)if(ts>>a&1)cap|=C128(1)<<plabels[q][a];test.insert({b,dx+dy+dz,cap&common});};
       if(q!=p)put(BB,gs);else for(int a=0;a<(1<<d);a++)for(int b=0;b<(1<<d);b++)for(int w=0;w<(1<<d);w++){int t=a^b^w;if(!t||(gs>>t&1))continue;auto D=BB;add(D,a0^pc[0][a]^pc[2][w]);add(D,b0^pc[1][b]^pc[2][w]);put(D,sumspace(gs,1|(1<<t)));}
     }}
     long tested=0,maps=0;for(auto [BB,cost,cap]:test){auto red=[&](int v){for(int j=n-1;j>=0;j--)if((v>>j&1)&&BB[j])v^=BB[j];return v;};using K=pair<V,int>;map<K,Mask> gr[8];for(int i=0;i<(int)cand.size();i++){auto [v,k]=cc[i];auto& mask=gr[cand[i].first>>19][{v,red(k)}];if(mask.empty())mask.resize(nw);mask[i/64]|=1ull<<(i%64);}Mask A0(nw);if(auto it=gr[0].find({V{},0});it!=gr[0].end())A0=it->second;
      int forced=0;for(int l=1;l<8;l++){Mask m=A0;for(int k=1;k<8;k++)if(k!=l)for(auto &[_,v]:gr[k])for(int w=0;w<nw;w++)m[w]|=v[w];if(rankmask(m)<22)forced|=1<<l;}
      vector<array<int,3>> bases;for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++)if((a^b)!=c)bases.push_back({a,b,c});if(__builtin_popcount(forced)>=3){for(auto b:bases)if((forced>>b[0]&1)&&(forced>>b[1]&1)&&(forced>>b[2]&1)){bases={b};break;}}
      tested++;for(auto [a,b,c]:bases){if(gr[a].empty()||gr[b].empty()||gr[c].empty())continue;for(auto &[va,ma]:gr[a])for(auto &[vb,mb]:gr[b])for(auto &[vc,mc]:gr[c]){maps++;Mask M=A0;bool ok=true;for(int i=1;i<8;i++){int j=0;K t{};if(i&1){j^=a;t.first=xo(t.first,va.first);t.second^=va.second;}if(i&2){j^=b;t.first=xo(t.first,vb.first);t.second^=vb.second;}if(i&4){j^=c;t.first=xo(t.first,vc.first);t.second^=vc.second;}auto it=gr[j].find(t);if(it==gr[j].end()){if(forced>>j&1){ok=false;break;}}else for(int w=0;w<nw;w++)M[w]|=it->second[w];}if(ok&&rankmask(M)>=22)ins(pchoices[q],{move(M),cost,cap});}}
     }
     cout<<"COLOR "<<q<<" tests "<<tested<<" maps "<<maps<<" choices "<<pchoices[q].size()<<endl;if(pchoices[q].empty())return false;
   }
   vector<Choice> cur;cur.push_back({Mask(nw,~0ull),0,common});sort(order.begin(),order.end(),[&](int p,int q){return pchoices[p].size()<pchoices[q].size();});int maxrest=0;for(int q:order)maxrest+=wp[q].size()-(q==p);
   for(int q:order){maxrest-=wp[q].size()-(q==p);vector<Choice> next;for(auto &[a,cost,cap]:cur)for(auto &[b,k,l]:pchoices[q]){if(cost+k>22||cost+k+maxrest<22)continue;Mask m(nw);for(int j=0;j<nw;j++)m[j]=a[j]&b[j];if(rankmask(m)>=22)ins(next,{move(m),cost+k,cap&l});}cur=move(next);cout<<"COMB "<<q<<" "<<cur.size()<<endl;if(cur.empty())return false;}
   int survivors=0;for(auto &[a,k,c]:cur)if(k==22&&c==1)survivors++;cout<<"FINAL "<<survivors<<endl;return survivors>0;

  };
    bool OK=tryS({});if(!OK)for(int i=0;i<(int)nz.size()&&!OK;i++){if(tryS({nz[i]})){OK=true;break;}for(int j=i+1;j<(int)nz.size()&&!OK;j++){if(tryS({nz[i],nz[j]})){OK=true;break;}for(int k=j+1;k<(int)nz.size()&&!OK;k++){if(nz[k]==xk(nz[i],nz[j]))continue;if(tryS({nz[i],nz[j],nz[k]})){OK=true;break;}}}}
    if(OK){survivors++;cout<<"LIFT PASS "<<name<<" "<<id<<" "<<p<<" "<<d<<" "<<L<<" "<<P<<" "<<x0<<" "<<x1<<" side "<<side<<" groups "<<Gp.size()<<endl;}
   }
   if(survivors)cnt[5]++;

  }
 }
 cout<<"SUMMARY "<<name;for(auto a:cnt)cout<<" "<<a;cout<<endl;
 }}
