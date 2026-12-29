#include <bits/stdc++.h>
using namespace std;
using ll=long long;
int dot(int a,int b){return __builtin_parity(a&b);}
int cross(int a,int b){int a0=a&1,a1=a>>1&1,a2=a>>2&1,b0=b&1,b1=b>>1&1,b2=b>>2&1;return ((a1*b2)^(a2*b1))|(((a2*b0)^(a0*b2))<<1)|(((a0*b1)^(a1*b0))<<2);}
int ten(int p,int x,int d){int r=0;for(int a=0;a<3;a++)if(p>>a&1)r|=x<<(a*d);return r;}
struct Small {int b[32]{},r=0;int red(int x)const{for(int j=31;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(int x){x=red(x);if(!x)return false;b[31-__builtin_clz(x)]=x;r++;return true;}vector<int> bas()const{vector<int>v;for(int x:b)if(x)v.push_back(x);return v;}};
vector<int> nul(const vector<int>&R,int d){
 Small B;for(int x:R)B.add(x);vector<int> v;
 for(int j=0;j<d;j++)if(!B.b[j]){int x=1<<j;for(int i=0;i<d;i++)if(B.b[i]&&dot(B.b[i],x))x^=1<<i;v.push_back(x);}return v;
}
struct Z{uint64_t w[3]{};void add(int a){w[a/64]^=1ull<<(a%64);}void addbits(int v,int sh){while(v){int k=__builtin_ctz(v);add(sh+k);v&=v-1;}}bool get(int a)const{return w[a/64]>>(a%64)&1;}bool zero()const{return!(w[0]|w[1]|w[2]);}int top()const{for(int j=2;j>=0;j--)if(w[j])return 64*j+63-__builtin_clzll(w[j]);return -1;}Z& operator^=(const Z&b){for(int j=0;j<3;j++)w[j]^=b.w[j];return *this;}};
struct Big {Z b[192];int r=0;void add(Z z){for(int j=z.top();j>=0;j=z.top()){if(b[j].zero()){b[j]=z;r++;return;}z^=b[j];}}bool contains(Z z)const{for(int j=z.top();j>=0;j=z.top()){if(b[j].zero())return false;z^=b[j];}return true;}};
Z prod(int p,int q,int x,int y,int w,int t=0){Z z;int l=p|(q<<3),r=x|(y<<w);for(int j=0;j<6;j++)if(l>>j&1)z.addbits(r,2*w*j);z.addbits(t,12*w);return z;}
Z out(int a,int x,int w){auto z=prod(a,0,0,x,w);z^=prod(0,a,x,0,w);return z;}
struct Key{int p,q,t,N;};
int EPS[]={1,2,3};
int c1,c2,alpha,t,g,L[6],G[18],qmax=3;
vector<Key> keys;vector<array<int,3>> W;
long long tables[3][4][4][8]{}; // colors=same/different, t, q, counts
long long passanchors[3][4][4][4]{};
int maxcap[3][4][4][4]{};
using U128=unsigned __int128; set<tuple<int,int,int,int,int,int,U128>> PASS;
bool found[3][4][4]{};
map<tuple<int,int,int,int,int,int,int>,long long> HIST;
map<tuple<int,int,int,int,int,int,int>,tuple<int,int,vector<int>,int>> WIT;
void initkeys(){
 W.clear();W.push_back({0,0,0});array<int,3>a,b;for(int c=0;c<3;c++){a[c]=c==c1?0:1;b[c]=c==c2?0:2;}
 W.push_back(a);W.push_back(b);W.push_back({a[0]^b[0],a[1]^b[1],a[2]^b[2]});
 keys.clear();for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int tt=1;tt<4;tt++)for(int N=0;N<8;N++)if(cross(p,N)==W[tt][0]&&cross(q,N)==W[tt][1]&&cross(p^q,N)==W[tt][2])keys.push_back({p,q,tt,N});
}
int yright(int P,int norm,int color,int d,const vector<int>&L1){
 int Q=1;while(cross(P,Q)!=norm)Q++;
 int z0=ten(Q,EPS[color],d);
 for(int n=0;n<1<<d;n++){int z=z0^ten(P,n,d);bool ok=true;for(int a:L1)if(dot(z,a)){ok=false;break;}if(ok)return z;}
 return -1;
}
bool yref(Big& R,int P,int norm,int c,int d,const vector<int>&L1,int label){
 int w=3*d;int x=0,y=0,z=0;
 if(c!=0){x=yright(P,norm,0,d,L1);if(x<0)return false;}
 if(c!=1){y=yright(P,norm,1,d,L1);if(y<0)return false;}
 if(c!=2){z=yright(P,norm,2,d,L1);if(z<0)return false;}
 if(c==0){x=y^z;R.add(prod(0,P,x,y,w,label));}
 if(c==1){y=x^z;R.add(prod(P,0,x,y,w,label));}
 if(c==2){R.add(prod(P,P,x,y,w,label));}
 return true;
}
void test(const vector<int>&B){
 int q=B.size(),d=2+q,w=3*d,col=c1==c2?0:1;
 auto&stat=tables[col][t][q];stat[0]++;
 vector<int> LL;
 for(int i=0;i<t;i++){
  int z=0;
  for(int a=0;a<3;a++){
   int c=(L[i]>>(2*a))&3;
   for(int j=0;j<q;j++)if(B[j]>>(3*i+a)&1)c|=1<<(2+j);
   z|=c<<(d*a);
  }
  LL.push_back(z);
 }
 int sL=0;Small CS;for(int z:LL)for(int a=0;a<3;a++)CS.add((z>>(d*a))&((1<<d)-1));sL=CS.r;
 int lp[8]{},sumlp=0;vector<int> M[8];
 for(int P=1;P<8;P++){
  Small S;
  for(int z:LL){int x=0;for(int a=0;a<3;a++)if(P>>a&1)x^=(z>>(d*a))&((1<<d)-1);S.add(x);}
  lp[P]=S.r;sumlp+=S.r;
 }
 int bU=30-sumlp+sL,k2=t-1;
 if(bU<25-3*k2||bU>= (k2==1?24:22))return; // only genuinely new shapes
 int dn[8]{},DN=0;for(int n=1;n<8;n++){
  dn[n]=-t-sL;for(int P=1;P<8;P++)if(dot(n,P))dn[n]+=lp[P];
  if(dn[n]<0)return;DN+=dn[n];
 }
 if(DN>6)return;
 int ps0[2]={2,4},qs0[2]={1,4};bool anchor=false;
 for(int p:ps0)for(int r:qs0){bool ok=true;for(int n=1;n<8;n++)if(dn[n]>dot(n,p)+dot(n,r))ok=false;anchor|=ok;}
 if(!anchor)return;
 stat[1]++;
 vector<int>U=nul(LL,w);
 Small pure,coeff,VV;
 for(int P=1;P<8;P++){
  vector<int> rows;
  for(int z:LL){int x=0;for(int j=0;j<3;j++)if(P>>j&1)x^=z>>(d*j)&((1<<d)-1);rows.push_back(x);}
  M[P]=nul(rows,d);
  for(int x:M[P]){pure.add(ten(P,x,d));coeff.add(x);for(int a:{1,2,4})VV.add(ten(cross(P,a),x,d));}
 }
 if(pure.r!=(int)U.size()||coeff.r!=d)return;
 int l=3*d-VV.r,delta=6*5-3*t+l-bU;
 if(l>1||delta<0||DN!=5*t-3*sL-4*l+4*delta)return;
 stat[2]++;
 Big R;
 for(int P=1;P<8;P++)for(int n:M[P]){
   int X=ten(P,n,d);
   for(auto [p,r]:vector<pair<int,int>>{{P,0},{0,P},{P,P}}){R.add(prod(p,r,X,0,w));R.add(prod(p,r,0,X,w));}
 }
 // inactive Omegas
 for(int p=1;p<8;p++)for(int r=1;r<8;r++)if(p!=r){
  for(int n=1;n<1<<d;n++){
   int x=ten(p,n,d),y=ten(r,n,d);bool ok=true;for(int a:LL)if(dot(a,x)||dot(a,y)){ok=false;break;}
   if(ok)R.add(prod(p,r,x,y,w));
  }
 }
 int cap[8][8]{};U128 ma=0;
 for(auto K:keys){
  for(int n=0;n<1<<d;n++){
   int x=ten(K.p,n,d)^ten(K.N,1,d),y=ten(K.q,n,d)^ten(K.N,2,d);bool ok=true;
   for(int a:LL)if(dot(a,x)||dot(a,y)){ok=false;break;}
   if(ok){R.add(prod(K.p,K.q,x,y,w,K.t));cap[K.p][K.q]|=1<<(K.t-1);int idx=0;for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){if(a==K.p&&b==K.q)ma|=U128(1)<<(idx+K.t-1);idx+=3;}break;}
  }
 }
 int ccap=0;for(int p=1;p<8;p++)for(int r=1;r<8;r++)ccap+=min(2,__builtin_popcount((unsigned)cap[p][r]));
 if(ccap<5)return;stat[3]++;
 // test four normalized anchor choices. c1,c2 normalized, P1 in ker(1), P2 in ker(2)
 int ps[2]={2,4},qs[2]={1,4};
 bool some=false,hasY=false;
 for(int i=0;i<2;i++)for(int j=0;j<2;j++){
  bool fit=true;for(int n=1;n<8;n++)if(dn[n]>dot(n,ps[i])+dot(n,qs[j]))fit=false;if(!fit)continue;
  Big T=R;
  if(!yref(T,ps[i],1,c1,d,LL,1)||!yref(T,qs[j],2,c2,d,LL,2))continue;hasY=true;
  bool ok=true;for(int x:U)for(int a:{1,2,4})if(!T.contains(out(a,x,w))){ok=false;break;}
  if(ok){
   passanchors[col][t][q][2*i+j]++;maxcap[col][t][q][2*i+j]=max(maxcap[col][t][q][2*i+j],ccap);some=true;
   auto key=make_tuple(k2,col,l,delta,sL,DN,ccap);
   HIST[key]++;
   cout<<"MODEL "<<k2<<" "<<col<<" "<<ps[i]<<" "<<qs[j]<<" "<<d<<" "<<l<<" "<<delta<<" "<<sL<<" "<<DN<<" "<<ccap<<" "<<bU;for(int z:LL)cout<<" "<<z;cout<<"\n";
   WIT.emplace(key,make_tuple(ps[i],qs[j],LL,d));

  }
 }
 if(hasY)stat[4]++;
 if(some)stat[5]++;
}
void enumq(int q){
 if(q==0){test({});return;}
 vector<int> piv;
 function<void(int)> f=[&](int a){
  if((int)piv.size()==q){
   int mask=0;for(int p:piv)mask|=1<<p;vector<int>B(q);
   function<void(int)> rec=[&](int i){
    if(i==q){test(B);return;}
    int p=piv[i],free=((1<<p)-1)&~mask;
    for(int s=free;;s=(s-1)&free){
     int z=s|(1<<p),v=0;for(int j=0;j<g;j++)if(z>>j&1)v^=G[j];B[i]=v;rec(i+1);if(!s)break;
    }
   };rec(0);return;
  }
  for(int j=a;j<g;j++){piv.push_back(j);f(j+1);piv.pop_back();}
 };f(0);
}
int main(int argc,char**argv){
 int filter=argc>1?atoi(argv[1]):-1;
 while(cin>>c1>>c2>>alpha>>t>>g){for(int i=0;i<t;i++)cin>>L[i];for(int i=0;i<g;i++)cin>>G[i];
  if(filter>=0&&filter!=(c1==c2?0:1))continue;
  initkeys();for(int q=0;q<=min(qmax,g);q++)enumq(q);
 }
 for(int c=0;c<2;c++)for(int t=1;t<=3;t++)for(int q=0;q<=3;q++)if(tables[c][t][q][0]){
  cout<<"colors "<<c<<" t "<<t<<" q "<<q;
  for(int j=0;j<6;j++)cout<<" "<<tables[c][t][q][j];
  cout<<" anchors";for(auto x:passanchors[c][t][q])cout<<" "<<x;cout<<" maxcap";for(auto x:maxcap[c][t][q])cout<<" "<<x;cout<<"\n";
 }
 for(auto &[key,cnt]:HIST){
  auto [k2,col,l,delta,s,DN,cap]=key;
  auto [P,Q,L,d]=WIT[key];
  cout<<"H5 "<<k2<<" "<<col<<" "<<l<<" "<<delta<<" "<<s<<" "<<DN<<" "<<cap<<" "<<cnt<<" witness "<<P<<" "<<Q<<" "<<d;for(int z:L)cout<<" "<<z;cout<<"\n";
 }
}
