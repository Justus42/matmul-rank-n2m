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
int main(int argc,char**argv){
 int A=atoi(argv[1]),B=atoi(argv[2]),aa=atoi(argv[3]),bb=atoi(argv[4]); // aa,bb are binary row residual masks
 Lin X(17);for(int i=0;i<3;i++)X.add((1ull<<(4*i))^((aa>>i&1)?1ull<<15:0)^((bb>>i&1)?1ull<<16:0));auto Xb=X.ker();assert(Xb.size()==14);
 auto restrict=[&](int p,bool line){Lin L=X;
 for(int g=0;g<7;g++)for(int j=0;j<3;j++){U w=0;for(int i=0;i<17;i++){int v=aval(1ull<<i,g,A,B);if(line?(cross(p,v)>>j&1):(j==0&&__builtin_parity(p&v)))w|=1ull<<i;}L.add(w);}
 return L.ker();};
 BB W0,pureT;vector<vector<U>> planes(8);
 for(int p=1;p<8;p++){auto ys=restrict(p,true);for(U y:ys){pureT.add(xx(tens(p,y),tens(p<<3,y<<17)));for(int a:{p,p<<3,p|(p<<3)}){W0.add(tens(a,y));W0.add(tens(a,y<<17));}}planes[p]=restrict(p,false);}
 cout<<"model "<<A<<" "<<B<<" "<<aa<<" "<<bb<<" B "<<pureT.rk;
 if(pureT.rk!=23){cout<<" skipped\n";return 0;}
 map<int,vector<Row>> groups;
 for(int a=1;a<64;a++){int a0=a&7,a1=a>>3,N=cross(a0,a1);if(!N)continue;
 array<pair<int,V>,21> mat{};for(U y:planes[N])for(int j=0;j<2;j++){
  int p=pv(a0,a1,j?0:y,j?y:0,A,B);V w=tens(a,j?y:y<<17);
  while(p){int k=31-__builtin_clz(p);if(mat[k].first){p^=mat[k].first;w=xx(w,mat[k].second);}else{mat[k]={p,w};break;}}
  if(!p)W0.add(w);
 }
 vector<pair<int,V>> sp{{0,V{}}};for(auto [p,w]:mat)if(p){int n=sp.size();for(int i=0;i<n;i++)sp.push_back({sp[i].first^p,xx(sp[i].second,w)});}
 for(auto [p,w]:sp)if(p)groups[p].push_back({w,N});
 }
 vector<V> target;BB tar;for(int i=0;i<3;i++)for(U x:Xb){V t=W0.red(xx(tens(1<<i,x),tens(1<<(i+3),x<<17)));tar.add(t);}
 for(V t:tar.b)if(!zero(t))target.push_back(t);
 for(auto &[p,rs]:groups){for(auto &r:rs)r.prod=W0.red(r.prod);sort(rs.begin(),rs.end(),[](auto a,auto b){return tie(a.N,a.prod)<tie(b.N,b.prod);});rs.erase(unique(rs.begin(),rs.end(),[](auto a,auto b){return a.N==b.N&&a.prod==b.prod;}),rs.end());}
 cout<<" groups "<<groups.size()<<" W0 "<<W0.rk<<" target "<<target.size()<<endl;
 vector<int> gp[64];for(auto &[p,rs]:groups)if(p>>15)gp[p>>15].push_back(p);
 
 // each p1,p2 basis in allowed low-right code, add p3=p1+p2 if available.

 long long tested=0,passed=0;ofstream out(string("rest-")+argv[1]+"-"+argv[2]+"-"+argv[3]+"-"+argv[4]+".txt");
 auto polmul=[](int a,int b){int x=0;while(b){if(b&1)x^=a;a<<=1;b>>=1;}return x;};
 auto div=[](int q,int k){for(int b=0;b<4;b++){int r=(k&1?b:0)^((k&2)?(b<<1):0);if(r==q)return b;}return -1;};
 auto gm=[](int a,int b){return ((b&1)?a:0)^((b&2)?((a<<1)^((a&2)?7:0)):0);};
 auto ev=[](int p){return (p&1)^((p&2)?2:0)^((p&4)?3:0);};
 auto lowAllowed=[&](int q1,int q2){
  if(A!=B){int u=0,v=0;for(int q:{q1,q2,q1^q2}){if(!(q>>3))u=q&7;if(!(q&7))v=q>>3;}return (u==2||u==3||u==6)&&(v==2||v==3||v==6);}
  Lin L(8);for(int q:{q1,q2,q1^q2})for(int k=1;k<4;k++){int i=div(q&7,k),j=div(q>>3,k);if(i<0||j<0)continue;int b=(i>>1)|((j>>1)<<1)|((i&1)<<2)|((j&1)<<3);L.add((k&1?b:0)|((k&2)?(b<<4):0));}
  auto has=[&](int x){while(x){int k=31-__builtin_clz(x);if(!L.b[k])return false;x^=L.b[k];}return true;};
  return has(65)&&has(130);
 };
 long long ranks=0,pols=0,nq=0;
 // enumerate quotient subspaces dimension <=2 of F2^n, canonical basis
 vector<vector<vector<int>>> subs(5);
 for(int n=0;n<=4;n++){set<vector<int>> seen;seen.insert({});for(int i=1;i<(1<<n);i++){seen.insert({i});for(int j=i+1;j<(1<<n);j++){vector<int> s{i,j,i^j};sort(s.begin(),s.end());seen.insert({s[0],s[1]});}}subs[n]=vector<vector<int>>(seen.begin(),seen.end());}
 for(int q1=1;q1<64;q1++)for(int q2=q1+1;q2<64;q2++){
  int q3=q1^q2;if(q3<q2)continue;
  if((polmul(q1&7,q2>>3)^polmul(q2&7,q1>>3))==0||!lowAllowed(q1,q2))continue;
  // rank of low eval at omega must be two (H(omega) has no rank <=2 maps).
  int a=ev(q1&7),b=ev(q1>>3),c=ev(q2&7),d=ev(q2>>3);
  int det=gm(a,d)^gm(b,c);if(!det)continue;nq++;
  int r5=(q1&7)|((q2&7)<<3),r6=(q1>>3)|((q2>>3)<<3);
  // 6-bit row is first 3-bit polynomial, second 3-bit polynomial.
  int vv[3][64];for(int i=0;i<3;i++)for(int x=0;x<64;x++){
   int u=ev(x&7),v=ev(x>>3);
   int f=gm(gm(u,d)^gm(v,b),det==1?1:(det==2?3:2));
   int g=gm(gm(a,v)^gm(c,u),det==1?1:(det==2?3:2));
   vv[i][x]=( ((aa>>i)&1)^(((A>>i)&1)?f:0))|((((bb>>i)&1)^(((B>>i)&1)?g:0))<<2);
  }
  auto ind=[&](int x,int y){return (gm(x&3,y>>2)^gm(y&3,x>>2))!=0;};
  for(int x=0;x<64;x++)for(int y=0;y<64;y++)if(ind(vv[0][x],vv[1][y]))for(int z=0;z<64;z++)if(ind(vv[0][x],vv[2][z])&&ind(vv[1][y],vv[2][z])){
   ranks++;Lin L(6);for(int k:{r5,r6,x,y,z})L.add(k);
   vector<int> free;for(int j=0;j<6;j++)if(!L.b[j])free.push_back(1<<j);
   auto lift=[&](int k){int s=0;for(int j=0;j<(int)free.size();j++)if(k>>j&1)s^=free[j];return s;};
   for(auto &sp:subs[free.size()]){
    int w=sp.size()?lift(sp[0]):0,t=sp.size()>1?lift(sp[1]):0;
    int rows[7]={x,y,z,w,t,r5,r6};int p=0,q=0;for(int g=0;g<7;g++){p|=(rows[g]&7)<<(3*g);q|=(rows[g]>>3)<<(3*g);}
    pols++;int num=groups.count(p)+groups.count(q)+groups.count(p^q);if(num<2)continue;
    int sum=0;for(int k:{p,q,p^q})if(groups.count(k))sum+=groups[k].size();if(sum<(int)target.size())continue;
    BB S;int chi=0;for(int v:{p,q,p^q}){chi++;auto it=groups.find(v);if(it==groups.end())continue;for(auto rr:it->second){V w=rr.prod;for(int j=0;j<3;j++)if(rr.N>>j&1)w[3]|=U(chi)<<(12+2*j);S.add(w);}}
    tested++;bool ok=true;for(V t:target)if(!S.has(t)){ok=false;break;}if(ok){passed++;out<<p<<" "<<q<<"\n";}
   }
  }
  cerr<<"q "<<q1<<" "<<q2<<" cum "<<pols<<" tested "<<tested<<" pass "<<passed<<endl;
 }
 cout<<"lowspaces "<<nq<<" first3 "<<ranks<<" forms "<<pols<<" tested "<<tested<<" pass "<<passed<<endl;
}
