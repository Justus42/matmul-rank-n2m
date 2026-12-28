#include <bits/stdc++.h>
using namespace std; using U=uint32_t;using V=__uint128_t;
int lead(U x){return 31-__builtin_clz(x);}
int pmul(int a,int b){int x=0;while(b){if(b&1)x^=a;b>>=1;a<<=1;}return x;}
int fm[16][16],fi[16],F; bool DELTA=false,DROPPED=false;
void field(int n,int poly){static bool init[17]={};static int cache[17][16][16],iv[17][16];F=n;if(init[n]){memcpy(fm,cache[n],sizeof fm);memcpy(fi,iv[n],sizeof fi);return;}for(int a=0;a<n;a++)for(int b=0;b<n;b++){int v=pmul(a,b);while(v>=n)v^=poly<<(lead(v)-lead(n));fm[a][b]=v;}for(int a=1;a<n;a++)for(int b=1;b<n;b++)if(fm[a][b]==1)fi[a]=b;memcpy(cache[n],fm,sizeof fm);memcpy(iv[n],fi,sizeof fi);init[n]=true;}
int cross3(int a,int b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
template<int N>struct B{array<U,N>d{};int r=0;void add(U x){while(x){int k=lead(x);if(d[k])x^=d[k];else{d[k]=x;r++;return;}}}U red(U x)const{for(int k=N-1;k>=0;k--)if((x>>k&1)&&d[k])x^=d[k];return x;}vector<U> ker()const{vector<U>o;for(int i=0;i<N;i++)if(!d[i]){U x=1<<i;for(int j=i+1;j<N;j++)if(d[j]&&__builtin_parity(d[j]&x))x|=1<<j;o.push_back(x);}return o;}};
struct Big{array<array<uint64_t,3>,192>d{};int r=0;void add(array<uint64_t,3>x){for(int j=2;j>=0;j--)while(x[j]){int k=j*64+63-__builtin_clzll(x[j]);if(d[k][j])for(int i=0;i<=j;i++)x[i]^=d[k][i];else{d[k]=x;r++;return;}}}bool has(array<uint64_t,3>x)const{for(int j=2;j>=0;j--)while(x[j]){int k=j*64+63-__builtin_clzll(x[j]);if(!d[k][j])return false;for(int i=0;i<=j;i++)x[i]^=d[k][i];}return true;}};
array<uint64_t,3> prod(int a,U b){array<uint64_t,3>x{};for(int j=0;j<6;j++)if(a>>j&1){int k=j*30;x[k/64]^=uint64_t(b)<<(k%64);if(k%64>34)x[k/64+1]^=uint64_t(b)>>(64-k%64);}return x;}
array<array<U,30>,64*3> Wmap;array<array<U,3>,6> T;vector<U>X;Big pure;
bool rank2(int a){return (a&7)&&(a>>3)&&((a&7)!=(a>>3));}int kap(int a){return (a>>3)==0?1:((a&7)==0?2:3);}
U pm(U a,int k){return k==1?a:k==2?a<<1:a^(a<<1);}
void setup(){B<21>b;for(auto t:T)b.add(t[0]|(t[1]<<7)|(t[2]<<14));X=b.ker();assert(X.size()==15);pure=Big{};
 for(int a=1;a<64;a++){B<30>C;array<U,63>eq{};for(int k=0;k<30;k++){U w[3]={};U v=X[k%15];for(int j=0;j<7;j++){int c=((v>>j)&1)|(((v>>(j+7))&1)<<1)|(((v>>(j+14))&1)<<2);int s0=cross3(a&7,c),s1=cross3(a>>3,c);for(int i=0;i<3;i++)w[i]|=((s0>>i&1)<<((k<15?0:1)+j*3))|((s1>>i&1)<<((k<15?1:2)+j*3));}for(int i=0;i<3;i++){Wmap[a*3+i][k]=w[i];U x=w[i];while(x){int j=__builtin_ctz(x);x&=x-1;eq[i*21+j]|=1u<<k;}}}if(!rank2(a)){for(U x:eq)C.add(x);for(U x:C.ker())pure.add(prod(a,x));}}
}
vector<U> allowed(int a,const B<21>&S){array<U,63>eq{};for(int k=0;k<30;k++)for(int i=0;i<3;i++){U x=S.red(Wmap[a*3+i][k]);while(x){int j=__builtin_ctz(x);x&=x-1;eq[i*21+j]|=1u<<k;}}B<30>R;for(U x:eq)if(x)R.add(x);return R.ker();}
bool reach(U Q){B<21>S;S.add(Q);for(int a=1;a<8;a++)for(U b:allowed(a,S)){ U W[3]={};for(int k=0;k<30;k++)if(b>>k&1)for(int i=0;i<3;i++)W[i]^=Wmap[a*3+i][k];if(W[0]||W[1]||W[2])return true;}return false;}
bool target(const Big&B){for(int i=0;i<3;i++)for(int j=0;j<15;j++){auto a=prod(1<<i,1<<(j+15)),b=prod(1<<(i+3),1<<j);for(int k=0;k<3;k++)a[k]^=b[k];if(!B.has(a))return false;}return true;}
bool test(U P,U Q,bool quadratic){B<21>S;S.add(P);S.add(Q);S.add(Q<<1);if(!quadratic)S.add(P<<1);Big A=pure;for(int a=1;a<64;a++){B<21>Y;if(!rank2(a)){Y.add(pm(Q,kap(a)));if(!quadratic)Y.add(pm(P,kap(a)));}for(U b:allowed(a,rank2(a)?S:Y))A.add(prod(a,b));}return target(A);}
U to3(U a){U r=0;for(int j=0;j<7;j++)r|=(a>>(2*j)&3)<<(3*j);return r;}
U scale4(U a,int k){U x=0;for(int j=0;j<7;j++){int c=a>>(2*j)&3;x|=uint32_t((k&1?c:0)^((k&2)?((c<<1)^((c&2)?7:0)):0))<<(2*j);}return x;}
vector<U> members(U a,U b){vector<U>v;for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(x||y)v.push_back(scale4(a,x)^scale4(b,y));sort(v.begin(),v.end());return v;}
bool independent(U a,U b){return a&&b&&b!=a&&b!=scale4(a,2)&&b!=scale4(a,3);}
int val(int x,int v){return (x&1)^((x&2)?v:0)^((x&4)?fm[v][v]:0);}
array<int,7> evaluate(U P,int v){array<int,7> a{};for(int j=0;j<7;j++)a[j]=val(P>>(3*j)&7,v);return a;}
int dot(array<int,7>a,U b){int x=0;for(int j=0;j<7;j++)if(b>>j&1)x^=a[j];return x;}
bool inspan(const array<int,7>&A,const array<int,7>&B,U x){for(int i=0;i<F;i++)for(int j=0;j<F;j++){bool ok=true;for(int k=0;k<7;k++)if((fm[i][A[k]]^fm[j][B[k]])!=int(x>>k&1)){ok=false;break;}if(ok)return true;}return false;}
// Returns unique relation coefficients and the pure right kernel point. All rank conditions exact at evaluated fields.
bool sample(U P,U Q,int v,B<6>&C,int &p0, vector<U>&constant){auto A=evaluate(P,v),Bv=evaluate(Q,v);int M[6][6]={};for(int i=0;i<3;i++)for(int j=0;j<6;j++){M[i][j]=dot(A,T[j][i]);M[i+3][j]=dot(Bv,T[j][i]);}
 int pn=0;for(int p=1;p<8;p++){array<int,6>x{},y{};for(int i=0;i<3;i++)if(p>>i&1)for(int j=0;j<6;j++){x[j]^=M[i][j];y[j]^=M[i+3][j];}bool dep=false;for(int k=0;k<F;k++){bool ok=true;for(int j=0;j<6;j++)if(x[j]!=fm[k][y[j]]){ok=false;break;}if(ok){dep=true;break;}}if(all_of(y.begin(),y.end(),[](int a){return a==0;}))dep=true;if(dep){if(pn)return false;pn=p;}}
 if(!pn||(p0&&pn!=p0))return false;p0=pn;int piv[6];fill(piv,piv+6,-1);int r=0;for(int j=0;j<6;j++){int k=r;while(k<6&&!M[k][j])k++;if(k==6)continue;for(int w=0;w<6;w++)swap(M[k][w],M[r][w]);int d=fi[M[r][j]];for(int w=0;w<6;w++)M[r][w]=fm[d][M[r][w]];for(int i=0;i<6;i++)if(i!=r&&M[i][j]){int s=M[i][j];for(int w=0;w<6;w++)M[i][w]^=fm[s][M[r][w]];}piv[j]=r++;}
 if(r!=5)return false;int free=0;while(piv[free]>=0)free++;int w[6]={};w[free]=1;for(int j=0;j<6;j++)if(piv[j]>=0)w[j]=M[piv[j]][free];int R[3][7]={};for(int i=0;i<3;i++)for(int k=0;k<7;k++)for(int j=0;j<6;j++)if(T[j][i]>>k&1)R[i][k]^=w[j];int rr=0;for(int j=0;j<7;j++){int i=rr;while(i<3&&!R[i][j])i++;if(i==3)continue;for(int k=0;k<7;k++)swap(R[i][k],R[rr][k]);int d=fi[R[rr][j]];for(int k=j;k<7;k++)R[rr][k]=fm[R[rr][k]][d];for(int h=rr+1;h<3;h++)if(R[h][j]){int s=R[h][j];for(int k=j;k<7;k++)R[h][k]^=fm[s][R[rr][k]];}rr++;if(rr==3)break;}if(rr!=3){if(F==4||!DELTA)return false;DROPPED=true;}
 for(int i=0;(1<<i)<F;i++){U x=0;for(int j=0;j<6;j++)if(w[j]>>i&1)x|=1<<j;C.add(x);}vector<U>next;for(U x:constant)if(inspan(A,Bv,x))next.push_back(x);constant=move(next);return true;}
bool u1linear(U P,U Q){B<12>b;for(U R:{P,Q})for(int h=0;h<3;h++)for(int deg=0;deg<4;deg++){U row=0;for(int j=0;j<6;j++){int c=0;for(int i=0;i<7;i++)if(T[j][h]>>i&1)c^=R>>(3*i)&7;if(c>>deg&1)row|=1<<j;if(deg&&(c>>(deg-1)&1))row|=1<<(6+j);}b.add(row);}return b.r<12;}
int filter(U P,U Q,bool quad){DROPPED=false;B<6>C;int p=0;vector<U>constant; // constant N intersection, initial F4 membership
 for(U x=1;x<128;x++)constant.push_back(x);
 field(4,7);if(!sample(P,Q,2,C,p,constant))return 0;field(8,11);if(!sample(P,Q,2,C,p,constant)||!sample(P,Q,3,C,p,constant))return 0;field(16,19);if(!sample(P,Q,2,C,p,constant)||!sample(P,Q,3,C,p,constant))return 0;
 if(!constant.empty()||(DELTA&&!DROPPED))return 0;int mask=4;if(!quad&&C.r<=4)mask|=2;if(!quad&&C.r<=2&&u1linear(P,Q))mask|=1;return mask;}
int main(int argc,char**argv){bool doq=argc>1&&string(argv[1])=="quad";DELTA=argc>2&&string(argv[2])=="delta";int targetrep=argc>2&&!DELTA?atoi(argv[2]):-1;ifstream f("input/tables.txt"),g("orbits.txt");ofstream out(DELTA?(doq?"Qdelta.txt":"Ldelta.txt"):(doq?"Qrest.txt":"Lrest.txt"));int rep;U a,b;int siz;g>>rep>>a>>b>>siz;for(int r=0;r<11;r++){for(auto&t:T){U z;f>>z;for(int h=0;h<3;h++)t[h]=(z>>(7*h))&127;}setup();long long count=0,passed=0,keep=0;array<long long,3> masks{};while(g&&rep==r){if(targetrep<0||targetrep==r){auto N=members(a,b);if(!doq){if(r!=8)for(U x:N)for(U y:N)if(x<y&&y<(x^y)&&independent(x,y)){U P=to3(x),Q=to3(y);count++;int m=filter(P,Q,false);if(m){passed++;if(test(P,Q,false)){keep++;for(int i=0;i<3;i++)if(m>>i&1)masks[i]++;out<<r<<' '<<P<<' '<<Q<<' '<<m<<'\n';}}}}else{for(U x:N){U Q=to3(x);if(!reach(Q))continue;B<21>C;C.add(Q);C.add(Q<<1);set<U>p;for(U y:N)if(independent(x,y))for(int z=0;z<128;z++){U P=to3(y);for(int j=0;j<7;j++)if(z>>j&1)P^=7u<<(3*j);p.insert(C.red(P));}assert(p.size()==384);for(U P:p){count++;int m=filter(P,Q,true);if(m){passed++;if(test(P,Q,true)){keep++;out<<r<<' '<<P<<' '<<Q<<' '<<m<<'\n';}}}}}}g>>rep>>a>>b>>siz;}
 cout<<r<<" pure-rank "<<pure.r<<" candidates "<<count<<" curves "<<passed<<" universal "<<keep<<" masks "<<masks[0]<<','<<masks[1]<<','<<masks[2]<<endl;}
return 0;
}
