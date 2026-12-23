#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Lin {int n; vector<U> b; Lin(int n):n(n),b(n){} void add(U x){while(x){int k=63-__builtin_clzll(x);if(b[k])x^=b[k];else{b[k]=x;return;}}} vector<U> ker(){vector<U> r; for(int j=0;j<n;j++)if(!b[j]){U x=1ull<<j;for(int k=0;k<n;k++)if(b[k]&&(__builtin_popcountll(b[k]&x)&1))x|=1ull<<k;r.push_back(x);}return r;}};
struct Bbig{using V=array<U,4>;array<V,216>b{};int rk=0;void add(V x){for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])for(int j=0;j<=i;j++)x[j]^=b[k][j];else{b[k]=x;rk++;return;}}}bool has(V x)const{for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!b[k][i])return false;for(int j=0;j<=i;j++)x[j]^=b[k][j];}return true;}};
Bbig::V tensor(int a,U x){Bbig::V y{};for(int i=0;i<6;i++)if(a>>i&1){int q=36*i/64,r=36*i%64;y[q]^=x<<r;if(r>28)y[q+1]^=x>>(64-r);}return y;}
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
int eval(U x,int g){int a=0;for(int i=0;i<3;i++)a|=((x>>(6*i+g))&1)<<i;return a;}
vector<U> pre[64];
// x0,x1 are rho coefficients (swapped B order!!)
U swaprows(U x){return ((x&((1ull<<18)-1))<<18)|(x>>18);}

using V=Bbig::V;
V xorv(V a,V b){for(int i=0;i<4;i++)a[i]^=b[i];return a;}
bool zero(V a){return !(a[0]|a[1]|a[2]|a[3]);}
V reduce(const Bbig& S,V x){for(int i=215;i>=0;i--)if((x[i/64]>>(i%64)&1)&&S.b[i][i/64])for(int j=0;j<4;j++)x[j]^=S.b[i][j];return x;}
int rk(Lin& L){return L.n-L.ker().size();}
U mul(U a,U b){U s=0;while(b){if(b&1)s^=a;a<<=1;b>>=1;}return s;}
U lbl(int a,int g){U x=0;for(int i=0;i<3;i++)if(a>>i&1)x|=1ull<<(6*i+g);return x;}
int dot(U a,U b){return __builtin_popcountll(a&b)&1;}
int f4mul(int a,int b){return (b&1?a:0)^(b&2?((a<<1)^(a&2?7:0)):0);}
int r4(vector<vector<int>> B){int rk=0;for(int j=0;j<(int)B[0].size();j++){int i=rk;while(i<(int)B.size()&&!B[i][j])i++;if(i==(int)B.size())continue;swap(B[i],B[rk]);int c=B[rk][j];int inv=c==1?1:c==2?3:2;for(int& x:B[rk])x=f4mul(x,inv);for(i=rk+1;i<(int)B.size();i++){c=B[i][j];for(int k=j;k<(int)B[i].size();k++)B[i][k]^=f4mul(c,B[rk][k]);}rk++;}return rk;}
int ev4(int p){return (p&1)^((p&2)?2:0)^((p&4)?3:0);}
int main(int argc,char**argv){
 int c=atoi(argv[1]);int mv=6-c;vector<vector<int>> ps;for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
 if(mv==2){ // all independent quadratic forms, reject common factor: covered by linear case
  bool common=false;for(int v=0;v<3;v++){int e=v==0?1:v==1?4:7;if(!dot(a,e)&&!dot(b,e))common=true;}if(!common)ps.push_back({a,b});}
 else for(int d=1;d<8;d++)if(d!=a&&d!=b&&d!=(a^b))ps.push_back({a,b,d});
 }
 // For c=4, pairs with common linear factor already covered by linear case. Independent pair cannot share irreducible degree 2.
 ifstream f(c==3?"models3.txt":"models4.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
 set<vector<U>> selected; ifstream sf("quad3-rest.txt"); for(;;){vector<U> v(7);bool ok=true;for(auto &x:v)if(!(sf>>x)){ok=false;break;}if(!ok)break;U l0,b0;sf>>l0>>b0;selected.insert(v);} ofstream out("lift-rest.txt");ofstream cases(c==3?"quad3.cases":"quad4.cases");
 int count=0,special=0,brent=0,budget=0,surv=0,actcases=0;map<array<int,3>,int> hist;map<pair<int,int>,int> targethist;
 for(auto T:models){
  Lin R(18);for(U t:T)R.add(t);auto X=R.ker();assert(X.size()==14);
  Bbig Ypure,pureT;
  for(int p=1;p<8;p++){Lin LY(6);for(U t:T){U m=0;for(int i=0;i<3;i++)if(p>>i&1)m^=(t>>(6*i))&63;LY.add(m);}
    for(U la:LY.ker()){U y=0;for(int g=0;g<6;g++)if(la>>g&1)y^=lbl(p,g);pureT.add(xorv(tensor(p,y),tensor(p<<3,y<<18)));for(int a:{p,p<<3,p|(p<<3)}){Ypure.add(tensor(a,y));Ypure.add(tensor(a,y<<18));}}
  }
  assert(pureT.rk>=23);
  // l = rank Alt dual, F0 transports normal coordinates to target modulo W
  Lin A(18);array<V,18> F0{};vector<V> extra0;
  for(int p=0;p<3;p++)for(U y:X){U a=0;for(int g=0;g<6;g++){int no=cross(1<<p,eval(y,g));for(int i=0;i<3;i++)if(no>>i&1)a|=1ull<<(6*i+g);}
    V w=xorv(tensor(1<<p,y),tensor(1<<(p+3),y<<18));while(a){int k=63-__builtin_clzll(a);if(A.b[k]){a^=A.b[k];w=xorv(w,F0[k]);}else{A.b[k]=a;F0[k]=w;break;}}if(!a)extra0.push_back(w);}
  int l=rk(A);Bbig extra;for(V x:extra0)extra.add(reduce(Ypure,x));
  if(extra.rk>19-l)continue;
  Bbig Q=Ypure;for(V x:extra.b)if(!zero(x))Q.add(x);
  auto F=F0;for(auto& x:F)x=reduce(Q,x);
  for(auto p:ps){
   vector<U> sel(T.begin(),T.end());for(int x:p)sel.push_back(x);if(!selected.count(sel))continue;
   count++;
   // specialize relation on H(omega): T projection contracted with p_j(omega).
   vector<vector<int>> mat(4,vector<int>(3));
   for(int k=0;k<4;k++)for(int i=0;i<3;i++)for(int j=0;j<mv;j++)if(T[k]>>(6*i+c+j)&1)mat[k][i]^=ev4(p[j]);
   if(r4(mat)!=3)continue;
   vector<int> coeff;
   for(int s=1;s<256;s++){bool ok=true;for(int i=0;i<3;i++){int x=0;for(int k=0;k<4;k++)x^=f4mul((s>>(2*k))&3,mat[k][i]);if(x)ok=false;}if(ok){for(int k=0;k<4;k++)coeff.push_back((s>>(2*k))&3);break;}}
   assert(coeff.size()==4);vector<vector<int>> RR(3,vector<int>(6));for(int i=0;i<3;i++)for(int j=0;j<6;j++)for(int k=0;k<4;k++)if(T[k]>>(6*i+j)&1)RR[i][j]^=coeff[k];if(r4(RR)!=3)continue;special++;for(U t:T)cases<<t<<" ";for(int x:p)cases<<x<<" ";cases<<"\n";
   U polmat[3][4]={};
   for(int i=0;i<3;i++)for(int k=0;k<4;k++)for(int j=0;j<mv;j++)if(T[k]>>(6*i+c+j)&1)polmat[i][k]^=p[j];
   U cf[4]={},poly[18]={};
   for(int k=0;k<4;k++){vector<int> col;for(int j=0;j<4;j++)if(j!=k)col.push_back(j);do{U x=1;for(int i=0;i<3;i++)x=mul(x,polmat[i][col[i]]);cf[k]^=x;}while(next_permutation(col.begin(),col.end()));}
   for(int i=0;i<18;i++)for(int k=0;k<4;k++)if(T[k]>>i&1)poly[i]^=cf[k];
   assert(cf[0]||cf[1]||cf[2]||cf[3]);
   for(int i=0;i<3;i++){U z=0;for(int j=0;j<mv;j++)z^=mul(poly[6*i+c+j],p[j]);assert(z==0);}
   Bbig S=Ypure;map<V,vector<U>> groups;
   Bbig TA;array<U,216> aid{},nmap{};int rta=0;
   for(int i=0;i<3;i++)for(U y:X){V v=reduce(Ypure,xorv(tensor(1<<i,y),tensor(1<<(i+3),y<<18)));U n=0;for(int g=0;g<6;g++){int no=cross(1<<i,eval(y,g));for(int j=0;j<3;j++)if(no>>j&1)n|=1ull<<(6*j+g);}
    for(int k=215;k>=0;k--)if((v[k/64]>>(k%64))&1){if(!zero(TA.b[k])){v=xorv(v,TA.b[k]);n^=nmap[k];}else{TA.b[k]=v;aid[k]=1ull<<rta++;nmap[k]=n;break;}}
    if(zero(v))assert(!n);
   }assert(rta==19);
int active=0,normal=0;Lin NN(18);
   for(int a=1;a<64;a++){int a0=a&7,a1=a>>3,N=cross(a0,a1);if(!N)continue;
    for(int chi=0;chi<2;chi++)for(int lam=0;lam<64;lam++){
     U b0=0,b1=0;
     for(int g=0;g<6;g++){int x=lam>>g&1?a0:0,y=lam>>g&1?a1:0;
      if(chi&&g>=c){int q=p[g-c];x^=(q&2?a0:0)^(q&1?a1:0);y^=q&4?a0:0;}
      b0^=lbl(x,g);b1^=lbl(y,g);}
     if(!(b0|b1))continue;bool ok=true;for(U t:T)if(dot(b0,t)||dot(b1,t))ok=false;if(!ok)continue;
     V prod=tensor(a,swaprows(b0|(b1<<18)));S.add(prod);active+=chi;
     U n=lbl(N,0); // overwritten: normal N tensor lambda
     n=0;for(int i=0;i<3;i++)if(N>>i&1)n|=U(lam)<<(6*i);
     NN.add(n);
     U g[3]={};for(int i=0;i<3;i++)for(int j=0;j<6;j++){if(lam>>j&1)g[i]^=poly[6*i+j];if(chi&&j>=c){int v=p[j-c];g[i]^=mul(poly[6*i+j],(v>>1)&3);}}
     U xi=0,x0=0;for(int i=0;i<3;i++){if(a1>>i&1)xi^=g[i];if(a0>>i&1)x0^=g[i];}assert(x0==mul(xi,2));assert(xi<256);
     V z=reduce(Ypure,prod);U ar=0,ni=0;
     for(int k=215;k>=0;k--)if((z[k/64]>>(k%64)&1)&&!zero(TA.b[k])){z=xorv(z,TA.b[k]);ar^=aid[k];ni^=nmap[k];}
     z[3]|=(xi<<24)|(U(chi?N:0)<<32)|((n^ni)<<35);
     groups[z].push_back(ar);
    }
   }
   if(active)actcases++;
   int nt=0;for(int i=0;i<3;i++)for(U y:X)nt+=S.has(xorv(tensor(1<<i,y),tensor(1<<(i+3),y<<18)));
   targethist[{bool(active),nt}]++;
   if(!active || nt!=42)continue;brent++;
   if(rk(NN)<l)continue;
   // For each space K of <=3 dimensions generated by candidate keys: rank of normals on kernel must be >=l.
   vector<V> nonzero;for(auto &[z,ns]:groups)if(!zero(z))nonzero.push_back(z);
   // Exact necessary full-output test, all generated key spans <=4.
   auto tryspace=[&](vector<V> zs){for(int i=0;i<(int)zs.size();i++)for(int j=0;j<(int)zs.size();j++)assert(zs[i^j]==xorv(zs[i],zs[j]));Lin J(23),L(4);
    for(int i=0;i<(int)zs.size();i++){auto it=groups.find(zs[i]);if(it!=groups.end()){L.add(i);for(U n:it->second)J.add(n|(U(i)<<19));}}
    return rk(J)-rk(L)>=19;};
   long long tested=0;bool pass=false;
   // dedup by closure; bounds of number of key-space groups printed.
   cerr<<"GROUPS "<<groups.size()<<endl;set<vector<V>> seen;vector<vector<V>> queue{{V{}}};seen.insert(queue[0]);
   for(size_t q=0;q<queue.size()&&!pass;q++){
    auto zs=queue[q];tested++;if(tryspace(zs)){pass=true;break;}if(zs.size()>=16)continue;
    for(V k:nonzero)if(!binary_search(zs.begin(),zs.end(),k)){
      auto ns=zs;for(V x:zs)ns.push_back(xorv(k,x));sort(ns.begin(),ns.end());
      if(seen.insert(ns).second)queue.push_back(ns);
    }
   }
   cout<<"full19 groups "<<groups.size()<<" tested "<<tested<<" pass "<<pass<<endl;
   hist[{l,(int)groups.size(),pass}]++;budget++;
   if(pass){surv++;for(U t:T)out<<t<<" ";for(int x:p)out<<x<<" ";out<<l<<" "<<groups.size()<<"\n";}
  }
 }
 cout<<"c "<<c<<" models "<<models.size()<<" parametercases "<<count<<" F4 "<<special<<" active "<<actcases<<" Brent "<<brent<<" lift "<<budget<<" survivors "<<surv<<"\n";
 for(auto [k,v]:targethist)cout<<"TARGET "<<k.first<<" "<<k.second<<" : "<<v<<"\n";
 for(auto [k,v]:hist)cout<<k[0]<<" "<<k[1]<<" "<<k[2]<<" : "<<v<<"\n";
}
