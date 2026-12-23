#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=array<U,3>;
struct Lin{int n;vector<U>b;int rk=0;Lin(int n):n(n),b(n){}void add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;rk++;return;}}}vector<U> ker(){vector<U>r;for(int j=0;j<n;j++)if(!b[j]){U x=1ull<<j;for(int i=0;i<n;i++)if(b[i]&&(__builtin_popcountll(b[i]&x)&1))x|=1ull<<i;r.push_back(x);}return r;}};
struct Big{array<V,168>b{};int rk=0;void add(V x){for(int i=2;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])for(int j=0;j<=i;j++)x[j]^=b[k][j];else{b[k]=x;rk++;return;}}}bool has(V x)const{for(int i=2;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!b[k][i])return false;for(int j=0;j<=i;j++)x[j]^=b[k][j];}return true;}};
V ten(int a,U b){V x{};for(int i=0;i<6;i++)if(a>>i&1){int q=28*i/64,r=28*i%64;x[q]^=b<<r;if(r>36)x[q+1]^=b>>(64-r);}return x;}
V xo(V x,V y){for(int i=0;i<3;i++)x[i]^=y[i];return x;}
int mul(int a,int b){int x=0;while(b){if(b&1)x^=a;b>>=1;a<<=1;}return x;}
int fmul(int a,int b){int x=mul(a,b);if(x&4)x^=7;return x;}
U fm(int a,U x){U mask=0x5555555555555555ULL,lo=x&mask,hi=(x>>1)&mask;return (a&1?x:0)^(a&2?(hi|((hi^lo)<<1)):0);}
int ev(int a){int r=0;for(int k=0;k<8;k++)if(a>>k&1)r^=(k%3==0?1:k%3==1?2:3);return r;}
struct GF{U b[32]={};U tag[32]={};int rk=0;U add(U x,U t=0){while(x){int i=(63-__builtin_clzll(x))/2,k=(x>>(2*i))&3;if(b[i]){x^=fm(k,b[i]);t^=fm(k,tag[i]);}else{int v=k==1?1:5-k;b[i]=fm(v,x);tag[i]=fm(v,t);rk++;return 0;}}return t;}};
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
int main(int argc,char**argv){ifstream f("pencil.in");int nm;f>>nm;for(int model=0;model<nm;model++){string name;int cases;f>>name>>cases;U G[7][3];for(auto& r:G)for(auto &a:r)f>>a;bool only3=false;if(only3&&name.substr(0,2)!="D3"){U q,x,z;int p;for(int i=0;i<cases;i++)f>>p>>q>>x>>z;continue;}
 Big Ypure, Btau;for(int p=1;p<8;p++){Lin L(14);for(auto& g:G)for(int j=0;j<3;j++){U w=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>j&1)w^=g[i];L.add(w);}for(U x:L.ker()){Btau.add(xo(ten(p,x<<14),ten(p<<3,x)));for(int a:{p,p<<3,p|(p<<3)}){Ypure.add(ten(a,x));Ypure.add(ten(a,x<<14));}}}
 cout<<"MODEL "<<name<<" Bstar "<<Btau.rk<<" cases "<<cases<<endl;
 U E[64][7][3][3]={};for(int a=1;a<64;a++){int a0=a&7,a1=a>>3;for(int g=0;g<7;g++)for(int j=0;j<3;j++)for(int i=0;i<3;i++){
  if(cross(a0,1<<i)>>j&1){E[a][g][j][0]^=G[g][i];E[a][g][j][1]^=G[g][i]<<14;}
  if(cross(a1,1<<i)>>j&1){E[a][g][j][1]^=G[g][i];E[a][g][j][2]^=G[g][i]<<14;}
 }}
 int cnt[6]={};for(int id=0;id<cases;id++){int p;U M,x0,x1;f>>p>>M>>x0>>x1;if(Btau.rk!=23)continue;cnt[0]++;
 int q[2][7];for(int i=0;i<2;i++)for(int j=0;j<7;j++)q[i][j]=(M>>(7*i+j)&1)|((M>>(14+7*i+j)&1)<<1);
 auto det=[&](int a,int b){return mul(q[0][a],q[1][b])^mul(q[1][a],q[0][b]);};int i0=-1,i1=-1;for(int i=0;i<7&&i0<0;i++)for(int j=i+1;j<7;j++)if(ev(det(i,j))){i0=i;i1=j;break;}assert(i0>=0);
 int syz[5][7]={};vector<int> others;for(int i=0;i<7;i++)if(i!=i0&&i!=i1)others.push_back(i);Lin W(7);for(int k=0;k<5;k++){int i=others[k];syz[k][i]=det(i0,i1);syz[k][i0]=det(i,i1);syz[k][i1]=det(i0,i);for(int l=0;l<3;l++){U v=0;for(int j=0;j<7;j++)if(syz[k][j]>>l&1)v|=1ull<<j;W.add(v);}}
 if(W.rk<7)continue;cnt[1]++;
 // F4 rank of 15 H rows and rank of unique relation
 GF ff;U rel=0;int sz=0;for(int k=0;k<5;k++)for(int j=0;j<3;j++){U v=0;for(int g=0;g<7;g++){U zz=0;for(int a=0;a<14;a++)if(G[g][j]>>a&1)zz^=1ull<<(2*a);v^=fm(ev(syz[k][g]),zz);}U t=ff.add(v,1ull<<(2*sz));if(t){assert(rel==0||ff.rk<=13);rel=t;}sz++;}
 if(ff.rk!=14)continue;GF fr;for(int j=0;j<3;j++){U w=0;for(int k=0;k<5;k++)w|=((rel>>(2*(3*k+j)))&3)<<(2*k);fr.add(w);}if(fr.rk!=3)continue;cnt[2]++;
 vector<pair<int,vector<U>>> rows;Big O=Ypure;U b=(x0|(x1<<14));O.add(ten(p,b));O.add(ten(p<<3,b));int bad=0;
 for(int a=1;a<64;a++)if(cross(a&7,a>>3)){Lin L(28);for(int k=0;k<5;k++)for(int j=0;j<3;j++){U c[5]={};for(int g=0;g<7;g++)if(syz[k][g])for(int l=0;l<3;l++)if(syz[k][g]>>l&1)for(int t=0;t<3;t++)c[l+t]^=E[a][g][j][t];for(U v:c)L.add(v);}auto K=L.ker();for(U z:K)O.add(ten(a,z));rows.push_back({a,K});}
 // rho order, matrix multiplication target uses swapped inner.
 for(int i=0;i<3;i++)for(int j=0;j<14;j++)if(!O.has(xo(ten(1<<i,1ull<<(14+j)),ten(1<<(i+3),1ull<<j))))bad++;
 if(bad)continue;cnt[3]++;
 using Key=array<U,4>;auto xk=[](Key a,Key b){for(int i=0;i<4;i++)a[i]^=b[i];return a;};
 auto error=[&](int a,U b){U w=0;for(int g=0;g<7;g++)for(int j=0;j<3;j++)for(int t=0;t<3;t++)if(__builtin_popcountll(E[a][g][j][t]&b)&1)w|=1ull<<(9*g+3*j+t);return w;};
 auto expand=[](vector<U>K){vector<U> r{0};for(U z:K){int n=r.size();for(int i=0;i<n;i++)r.push_back(r[i]^z);}return r;};
 auto reduce=[](const Big& B,V x){for(int i=167;i>=0;i--)if((x[i/64]>>(i%64)&1)&&B.b[i][i/64])x=xo(x,B.b[i]);return x;};
 int survivors=0;
 for(int side=0;side<4;side++){
  vector<int> left=side==3?vector<int>{p,p<<3}:vector<int>{(side==0?p:side==1?p<<3:p|(p<<3))};
  Big Y=Ypure;Lin Er(63);for(int a:left){Y.add(ten(a,b));Er.add(error(a,b));}
  if(Er.rk!=int(left.size()))continue;
  Big T;U idx[168]={};for(int i=0;i<3;i++)for(int j=0;j<14;j++){V v=reduce(Y,xo(ten(1<<i,1ull<<(14+j)),ten(1<<(i+3),1ull<<j)));for(int k=167;k>=0;k--)if(v[k/64]>>(k%64)&1){if(T.b[k][k/64])v=xo(v,T.b[k]);else{T.b[k]=v;idx[k]=1ull<<T.rk++;break;}}}assert(T.rk==19);
  map<Key,vector<U>> tmp;for(auto [a,K]:rows)for(U x:expand(K))if(x){V v=reduce(Y,ten(a,x));U nn=0;for(int k=167;k>=0;k--)if((v[k/64]>>(k%64)&1)&&T.b[k][k/64]){v=xo(v,T.b[k]);nn^=idx[k];}U er=error(a,x);for(int k=62;k>=0;k--)if((er>>k&1)&&Er.b[k])er^=Er.b[k];tmp[{v[0],v[1],v[2],er}].push_back(nn);}
  map<Key,vector<U>> Gp;vector<Key> nz;for(auto &[k,R]:tmp){Lin L(19);for(U n:R)L.add(n);vector<U> z;for(U y:L.b)if(y)z.push_back(y);Gp[k]=z;if(k!=Key{})nz.push_back(k);}
  Lin all(19);for(auto &[k,R]:Gp)for(U n:R)all.add(n);if(all.rk<19)continue;
  auto tryS=[&](vector<Key> S){vector<Key> vals{Key{}};for(auto k:S){int n=vals.size();for(int i=0;i<n;i++)vals.push_back(xk(vals[i],k));}Lin L(22),K(3);for(int i=0;i<(int)vals.size();i++){auto it=tmp.find(vals[i]);if(it!=tmp.end()){K.add(i);for(U n:it->second)L.add(n|(U(i)<<19));}}return L.rk-K.rk>=19;};
  bool OK=tryS({});if(!OK)for(int i=0;i<(int)nz.size()&&!OK;i++){if(tryS({nz[i]})){OK=true;break;}for(int j=i+1;j<(int)nz.size()&&!OK;j++){if(tryS({nz[i],nz[j]})){OK=true;break;}for(int k=j+1;k<(int)nz.size()&&!OK;k++){if(nz[k]==xk(nz[i],nz[j]))continue;if(tryS({nz[i],nz[j],nz[k]})){OK=true;break;}}}}
  if(OK){survivors++;cout<<"LIFT PASS "<<name<<" "<<id<<" "<<p<<" "<<M<<" "<<x0<<" "<<x1<<" side "<<side<<" groups "<<Gp.size()<<endl;}
 }
 if(survivors)cnt[4]++;

 }
 cout<<"SUMMARY "<<name;for(int a:cnt)cout<<" "<<a;cout<<endl;
 }}
