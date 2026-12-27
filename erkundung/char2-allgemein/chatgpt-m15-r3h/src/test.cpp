#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Bin {
 vector<U> a; Bin(int n):a(n){}
 void add(U x){for(int i=(int)a.size()-1;i>=0;i--)if(x>>i&1){if(a[i])x^=a[i];else{a[i]=x;return;}}}
 vector<U> ker()const{vector<U> r;for(int j=0;j<(int)a.size();j++)if(!a[j]){U x=1ull<<j;for(int i=j+1;i<(int)a.size();i++)if(a[i]&&__builtin_parityll(a[i]&x))x|=1ull<<i;r.push_back(x);}return r;}
 int rank()const{return count_if(a.begin(),a.end(),[](U x){return x!=0;});}
};
using V=array<U,4>;
V operator^(V a,V b){for(int i=0;i<4;i++)a[i]^=b[i];return a;}
struct Big {array<V,256> a{};int rank=0;
 void add(V x){for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(a[k][i])x=x^a[k];else{a[k]=x;rank++;return;}}}
 bool has(V x)const{for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!a[k][i])return false;x=x^a[k];}return true;}
};
int cross(int a,int b){return (((((a>>1)&1)*((b>>2)&1))^(((a>>2)&1)*((b>>1)&1))))|(((((a>>2)&1)*(b&1))^((a&1)*((b>>2)&1)))<<1)|(((((a&1)*((b>>1)&1))^(((a>>1)&1)*(b&1))))<<2);}
int ev(U x,int g){int a=0;for(int i=0;i<3;i++)a|=((x>>(6*i+g))&1)<<i;return a;}
V prod(int a,U b,int sig=0){V x{};b=(b>>18)|((b&((1ull<<18)-1))<<18);for(int i=0;i<6;i++)if(a>>i&1){int q=36*i/64,r=36*i%64;x[q]^=b<<r;if(r>28)x[q+1]^=b>>(64-r);}x[3]^=U(sig)<<24;return x;}
V target(int p,U x){return prod(1<<p,x<<18)^prod(1<<(p+3),x);}
int pm(int a,int b){int x=0;for(;b;b>>=1,a<<=1)if(b&1)x^=a;return x;}
int pd(int a,int b,bool remainder=false){int q=0;while(a&&__builtin_clz((unsigned)a)<=__builtin_clz((unsigned)b)){int k=__builtin_clz((unsigned)b)-__builtin_clz((unsigned)a);a^=b<<k;q^=1<<k;}if(remainder)return a;assert(!a);return q;}
int gcdp(int a,int b){while(b){int r=pd(a,b,true);a=b;b=r;}return a;}
int det(vector<vector<int>> A){int d=A.size();if(d==0)return 1;int s=0;for(int i=0;i<d;i++){vector<vector<int>> B;for(int j=1;j<d;j++){vector<int> row;for(int k=0;k<d;k++)if(k!=i)row.push_back(A[j][k]);B.push_back(row);}s^=pm(A[0][i],det(B));}return s;}
int fmul(int a,int b,int deg){return pd(pm(a,b),deg==2?7:11,true);}
int fval(int a,int deg){int s=0,x=1;for(;a;a>>=1,x=fmul(x,2,deg))if(a&1)s^=x;return s;}
int finv(int a,int d){for(int b=1;b<(1<<d);b++)if(fmul(a,b,d)==1)return b;abort();}
struct Rel {vector<int> R; int scale[2];};
Rel rel(vector<U>T){
 int d=T.size();vector<vector<int>> A(3,vector<int>(d));for(int i=0;i<3;i++)for(int j=0;j<d;j++)A[i][j]=((T[j]>>(6*i+5))&1)|(((T[j]>>(6*i+4))&1)<<1);
 vector<int> cof(d);for(int m=1;m<8;m++)if(__builtin_popcount(m)==d-1){for(int j=0;j<d;j++){vector<vector<int>> B;for(int i=0;i<3;i++)if(m>>i&1){vector<int> row;for(int k=0;k<d;k++)if(k!=j)row.push_back(A[i][k]);B.push_back(row);}cof[j]=det(B);}if(any_of(cof.begin(),cof.end(),[](int x){return x;}))break;}
 int g=0;for(int x:cof)g=gcdp(g,x);if(!g)return {};for(int &x:cof)x=pd(x,g);
 for(auto row:A){int s=0;for(int j=0;j<d;j++)s^=pm(row[j],cof[j]);if(s)return {};}
 Rel out;out.R.resize(18);for(int k=0;k<18;k++)for(int j=0;j<d;j++)if(T[j]>>k&1)out.R[k]^=cof[j];
 for(int deg:{2,3}){int f=0;for(int j=0;j<d;j++)f|=fval(cof[j],deg)<<(deg*j);assert(f);
 // Original register chose first nonzero scalar multiple in integer order.
 int least=INT_MAX,scalar=0;for(int s=1;s<(1<<deg);s++){int x=0;for(int j=0;j<d;j++)x|=fmul(fval(cof[j],deg),s,deg)<<(deg*j);if(x<least){least=x;scalar=s;}}
 // sig = Delta * xi with primitive relation; project to old xi with chosen relation
 out.scale[deg-2]=fmul(scalar,finv(fval(6,deg),deg),deg);
 }
 return out;
}
vector<U> local(int a,const vector<U>&T){
 Bin L(36);for(U t:T){L.add(t);L.add(t<<18);}
 int a0=a&7,a1=a>>3;array<U,48> rows{};
 for(int bit=0;bit<36;bit++){U x=1ull<<bit,b0=x&((1ull<<18)-1),b1=x>>18;int n=0;auto add=[&](int w){for(int i=0;i<3;i++)if(w>>i&1)rows[n+i]|=x;n+=3;};
 for(int g=0;g<4;g++){add(cross(a0,ev(b0,g)));add(cross(a0,ev(b1,g))^cross(a1,ev(b0,g)));add(cross(a1,ev(b1,g)));}
 int x0=ev(b0,4),x1=ev(b1,4)^ev(b0,5),x2=ev(b1,5);
 add(cross(a0,x0));add(cross(a0,x1)^cross(a1,x0));add(cross(a0,x2)^cross(a1,x1));add(cross(a1,x2));
 }
 for(U x:rows)L.add(x);return L.ker();
}
int xi(int a,U x,const Rel &R){
 int a0=a&7,a1=a>>3;if(!cross(a0,a1))return 0;
 int k=0;while(!((a0|a1)>>k&1))k++;int ell=(a0>>k&1)|((a1>>k&1)<<1);int s=0;
 for(int g=0;g<6;g++){int r=0;for(int i=0;i<3;i++)if(a1>>i&1)r^=R.R[6*i+g];int b=(x>>(6*k+g)&1)|((x>>(18+6*k+g)&1)<<1);s^=pm(r,b);}
 int v=pd(pm(s,6),ell);assert(v<128);return v;
}
int pr(int s,const Rel&R){return fmul(fval(s,2),R.scale[0],2)|(fmul(fval(s,3),R.scale[1],3)<<2);}
int ylabel(int a,U b){int p=(a&7)?a&7:a>>3;return cross(p,ev(b>>18,4));}
vector<int> subspace(const vector<int>&xs){vector<int> out{0};for(int x:xs){int n=out.size();for(int i=0;i<n;i++)out.push_back(out[i]^x);}sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());return out;}
struct Lift {int a,s;U b;};
int main(int argc,char**argv){
 int r=atoi(argv[1]),u=atoi(argv[2]),d=18-r; string input=argv[3]; bool altered=argc>4; ifstream f(input);
 map<vector<U>,pair<int,set<unsigned>>> data;
 int B;unsigned mask;
 while(f>>B>>mask){vector<U>T(d);for(U&t:T)f>>t;data[T].first=B;data[T].second.insert(mask);}
 for(auto [T,dta]:data){
 int B=dta.first; auto old=dta.second;Rel R=rel(T);if(R.R.empty())continue;Bin X(18);for(U t:T)X.add(t);vector<V> goals;for(int p=0;p<3;p++)for(U x:X.ker())goals.push_back(target(p,x));
 Big base;vector<Lift> O,Y;set<int> sig;
 for(int a=1;a<64;a++){auto L=local(a,T);bool om=cross(a&7,a>>3);map<int,U> fb;for(U b:L){int s=om?xi(a,b,R):ylabel(a,b);
 while(s){int k=31-__builtin_clz(s);if(!fb.count(k)){fb[k]=b;break;}U v=fb[k];s^=om?xi(a,v,R):ylabel(a,v);b^=v;}if(!s){if(om)base.add(prod(a,b));else Y.push_back({a,0,b});}}
 vector<U> vs{0};for(auto [k,b]:fb){int n=vs.size();for(int i=0;i<n;i++)vs.push_back(vs[i]^b);}
 for(U b:vs)if(b){int s=om?xi(a,b,R):ylabel(a,b);if(om){O.push_back({a,s,b});sig.insert(s);}else Y.push_back({a,s,b});}
 }
 // all possible shared polynom feature subspaces generated by actual nonzero values
 set<vector<int>> spaces;for(int x:sig){spaces.insert({0,x});if(u>=2)for(int y:sig)if(x!=y){spaces.insert(subspace({x,y}));if(u==3)for(int z:sig)if(z!=x&&z!=y&&z!=(x^y))spaces.insert(subspace({x,y,z}));}}spaces.insert({0});
 for(auto S:spaces){unsigned pmask=0;for(int s:S)pmask|=1u<<pr(s,R);bool f4=false,f8=false;for(int s:S){f4|=bool(pr(s,R)&3);f8|=bool(pr(s,R)>>2);}if(!f4||!f8)continue; bool ok=false;for(auto m:old)if((pmask&m)==pmask){ok=true;break;}if(!ok)continue;
 Big omega=base;for(auto q:O)if(binary_search(S.begin(),S.end(),q.s))omega.add(prod(q.a,q.b,altered?0:q.s));
 // Require simultaneous decoding with zero raw xi at all formal coefficients.
 for(int l0=1;l0<=3;l0++){
 for(int p=1;p<8;p++){unsigned W=0;if(l0==3){if(p!=1)continue;W=255;}else if(l0==1)W=1u|(1u<<p);else for(int w=0;w<8;w++)if(!__builtin_parity(w&p))W|=1u<<w;
 Big total=omega,pure=omega;
 for(auto q:Y)if(W>>q.s&1){auto z=prod(q.a,q.b);total.add(z);if(q.s==0)pure.add(z);}
 // Proper goal containment tested by rank increase (not individually contained count).
 int fullrank=total.rank,purerank=pure.rank;for(V g:goals){total.add(g);pure.add(g);}int gap=total.rank-fullrank,pgap=pure.rank-purerank;
 if(gap==0){cout<<B<<' '<<l0<<' '<<W<<' '<<pgap<<' '<<S.size();for(int x:S)cout<<' '<<x;cout<<" |";for(U t:T)cout<<' '<<t;cout<<"\n";}
 }
 }
 }
 }
}
