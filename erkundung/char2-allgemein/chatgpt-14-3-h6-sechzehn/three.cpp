#include <bits/stdc++.h>
using namespace std;
// masks for nonzero coefficient vectors of F2^3, indexed BY SUBSPACE IDs.
using V=array<int,7>;
int dim[16],mask[16],id[128],normp[8][8],sqr[8],inter[16][16];
int ten(int n,int a){int r=0;for(int i=0;i<6;i++)if(n>>i&1)r|=a<<(3*i);return r;}
struct Rank{int b[18]{},r=0;int red(int x)const{for(int i=17;i>=0;i--)if(x>>i&1)x^=b[i];return x;}void add(int x){for(int i=17;i>=0;i--)if(x>>i&1){if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}};
vector<V> reps;vector<uint8_t> seen(1<<25);
vector<array<int,8>> G;
vector<array<int,16>> H;
long long configs=0,covered=0;
int enc(const V&v){int z=0;for(int i=0;i<7;i++)z|=v[i]<<(4*i);return z;}
void gen(V &v,int i,int d){
 if(i<7){for(int x=0;x<16;x++)if(dim[x]<=d&&d-dim[x]<=3*(6-i)){v[i]=x;gen(v,i+1,d-dim[x]);}return;}if(d)return;
 configs++;int z=enc(v);if(seen[z>>3]>>(z&7)&1)return;
 reps.push_back(v);
 for(auto &g:G)for(auto &h:H){V y{};for(int p=1;p<=7;p++)y[g[p]-1]=h[v[p-1]];int i=enc(y);if(!(seen[i>>3]>>(i&7)&1)){seen[i>>3]|=1<<(i&7);covered++;}}
}
long long pairs=0,pass=0,examined=0,good=0,split=0,bad=0;
array<long long,8> hist{};
bool check(const V&X,const V&Y,const V&Z){
 Rank U,N;int O=0;Rank local[3][7];
 for(int c=0;c<3;c++){auto &v=c==0?X:c==1?Y:Z;for(int p=1;p<=7;p++)for(int a=1;a<=7;a++)if(mask[v[p-1]]>>(a-1)&1)U.add(ten(sqr[p],a));}
 if(U.r!=18)return false;
 for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q){int r=p^q,m=inter[inter[X[p-1]][Y[q-1]]][Z[r-1]],n=normp[p][q];O+=dim[m];for(int a=1;a<=7;a++)if(mask[m]>>(a-1)&1){int u=ten(n,a);N.add(u);local[0][p-1].add(u);local[1][q-1].add(u);local[2][r-1].add(u);}}
 if(N.r!=9||O!=12)return false;
 for(int c=0;c<3;c++){auto &v=c==0?X:c==1?Y:Z;for(int i=0;i<7;i++)if(local[c][i].r!=2*dim[v[i]])return false;}
 return true;
}
void third(const V &X,const V &Y,const array<vector<int>,7>&Max,V &Z,int i,int d){
 if(i<7){for(int m:Max[i])if(dim[m]<=d&&d-dim[m]<=3*(6-i)){Z[i]=m;third(X,Y,Max,Z,i+1,d-dim[m]);}return;}
 if(d)return;examined++;if(!check(X,Y,Z))return;
 good++;vector<int> lines;
 for(int a=1;a<=7;a++){int n=0;for(auto *v:{&X,&Y,(const V*)&Z})for(int m:*v)if(mask[m]>>(a-1)&1)n++;if(n==6)lines.push_back(a);}
 hist[lines.size()]++;Rank R;for(int a:lines)R.add(a);
 if(R.r==3)split++;else{bad++;if(bad<=2){cerr<<"nonsplit";for(auto *v:{&X,&Y,(const V*)&Z}){cerr<<" [";for(int m:*v)cerr<<mask[m]<<",";cerr<<"]";}cerr<<"\n";}}
}
int maxspace(const Rank&r,int p){int m=0;for(int a=1;a<=7;a++){bool ok=1;for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)&&r.red(ten(n,a)))ok=0;if(ok)m|=1<<(a-1);}assert(id[m]>=0);return m;}
void second(const V&X,const array<vector<int>,7>&max2,V&Y,int i,int d){
 if(i<7){for(int m:max2[i])if(dim[m]<=d&&d-dim[m]<=3*(6-i)){Y[i]=m;second(X,max2,Y,i+1,d-dim[m]);}return;}
 if(d)return;
 pairs++;Rank r[7],rr[7],U;
 for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q){int m=mask[inter[X[p-1]][Y[q-1]]];for(int a=1;a<=7;a++)if(m>>(a-1)&1){int t=ten(normp[p][q],a);r[(p^q)-1].add(t);rr[p-1].add(t);}}
 for(int p=1;p<=7;p++)if(rr[p-1].r<2*dim[X[p-1]])return;
 for(auto*v:{&X,(const V*)&Y})for(int p=1;p<=7;p++)for(int a=1;a<=7;a++)if(mask[(*v)[p-1]]>>(a-1)&1)U.add(ten(sqr[p],a));
 if(U.r!=12)return;
 array<vector<int>,7> max3;int d3=0;
 for(int p=1;p<=7;p++){int m=maxspace(r[p-1],p);int mx=0;for(int j=0;j<16;j++)if((mask[j]&m)==mask[j]&&!(mask[j]&(mask[X[p-1]]|mask[Y[p-1]]))){max3[p-1].push_back(j);mx=max(mx,dim[j]);}d3+=mx;}
 if(d3<6)return;pass++;V z{};third(X,Y,max3,z,0,6);
}
int main(){
 fill(id,id+128,-1);int ns=0;for(int m=0;m<128;m++){bool ok=1;for(int a=1;a<=7;a++)for(int b=1;b<=7;b++)if(a!=b&&(m>>(a-1)&1)&&(m>>(b-1)&1)&&!(m>>((a^b)-1)&1))ok=0;if(ok){id[m]=ns;mask[ns]=m;dim[ns]=__builtin_ctz(1+__builtin_popcount(m));ns++;}}assert(ns==16&&id[0]==0);
 for(int i=0;i<16;i++)for(int j=0;j<16;j++)inter[i][j]=id[mask[i]&mask[j]];
 for(int p=1;p<=7;p++){int i=0;for(int j=0;j<3;j++)for(int k=j;k<3;k++,i++)if((p>>j&1)&&(p>>k&1))sqr[p]|=1<<i;for(int q=1;q<=7;q++)if(p!=q)for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)&&!__builtin_parity(n&q))normp[p][q]=n;}
 for(int a=1;a<=7;a++)for(int b=1;b<=7;b++)if(a!=b)for(int c=1;c<=7;c++)if(c!=a&&c!=b&&c!=(a^b)){array<int,8> f{};for(int i=1;i<=7;i++)f[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0);G.push_back(f);array<int,16> h{};for(int j=0;j<16;j++){int m=0;for(int v=1;v<=7;v++)if(mask[j]>>(v-1)&1)m|=1<<(f[v]-1);h[j]=id[m];}H.push_back(h);}
 assert(G.size()==168&&H.size()==168);V a{};gen(a,0,6);
 cout<<"one colour "<<configs<<" orbits "<<reps.size()<<" covered "<<covered<<endl;assert(configs==covered);
 int kk=0;for(auto&x:reps){
  array<vector<int>,7> max2;int d=0;
  for(int q=1;q<=7;q++){Rank rr;for(int p=1;p<=7;p++)if(p!=q)for(int a=1;a<=7;a++)if(mask[x[p-1]]>>(a-1)&1)rr.add(ten(normp[p][q],a));
   int m=maxspace(rr,q),mx=0;for(int j=0;j<16;j++)if((mask[j]&m)==mask[j]&&!(mask[j]&mask[x[q-1]])){max2[q-1].push_back(j);mx=max(mx,dim[j]);}d+=mx;}
  if(d>=6){V y{};second(x,max2,y,0,6);}
  if(++kk%100==0)cerr<<"progress "<<kk<<" pairs "<<pairs<<" good "<<good<<"\n";
 }
 cout<<"two-colour pairs "<<pairs<<" third max pass "<<pass<<" triples tested "<<examined<<"\n";
 cout<<"saturated "<<good<<" split "<<split<<" non-split "<<bad<<" multiplicity6";
 for(int i=0;i<=7;i++)cout<<" "<<i<<":"<<hist[i];cout<<"\n";
 assert(good>0&&bad==0&&split==good);return 0;
}
