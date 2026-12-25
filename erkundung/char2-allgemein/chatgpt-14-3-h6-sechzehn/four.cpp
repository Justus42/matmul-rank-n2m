#include <bits/stdc++.h>
using namespace std;
constexpr int A=4,MAXD=67;
using V=array<int,7>;
int join[MAXD][MAXD],qgroup[7][3][2];
int dim[MAXD],mask[MAXD],id[32768],normp[8][8],sqr[8],inter[MAXD][MAXD];
int ten(int n,int a){int r=0;for(int i=0;i<6;i++)if(n>>i&1)r|=a<<(4*i);return r;}
struct Rank{int b[24]{},r=0;int red(int x)const{for(int i=23;i>=0;i--)if(x>>i&1)x^=b[i];return x;}void add(int x){while(x){int i=31-__builtin_clz((unsigned)x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}};
vector<array<int,8>> G;
vector<array<uint8_t,MAXD>> H;
vector<int> bydim[5];
long long pairs=0,pass=0,examined=0,good=0,split=0,bad=0;
array<long long,16> hist{};
long long xcount=0, xpass=0, dcount=0; unsigned long long weighted=0;
bool check(const V&X,const V&Y,const V&Z){
 Rank U,N;int O=0;Rank local[3][7];
 for(int c=0;c<3;c++){auto &v=c==0?X:c==1?Y:Z;for(int p=1;p<=7;p++)for(int a=1;a<=15;a++)if(mask[v[p-1]]>>(a-1)&1)U.add(ten(sqr[p],a));}
 if(U.r!=24)return false;
 for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q){int r=p^q,m=inter[inter[X[p-1]][Y[q-1]]][Z[r-1]],n=normp[p][q];O+=dim[m];for(int a=1;a<=15;a++)if(mask[m]>>(a-1)&1){int u=ten(n,a);N.add(u);local[0][p-1].add(u);local[1][q-1].add(u);local[2][r-1].add(u);}}
 if(N.r!=12||O!=16)return false;
 for(int c=0;c<3;c++){auto &v=c==0?X:c==1?Y:Z;for(int i=0;i<7;i++)if(local[c][i].r!=2*dim[v[i]])return false;}
 return true;
}
void third(const V &X,const V &Y,const array<vector<int>,7>&Max,V &Z,int i,int d){
 if(i<7){for(int m:Max[i])if(dim[m]<=d&&d-dim[m]<=4*(6-i)){Z[i]=m;third(X,Y,Max,Z,i+1,d-dim[m]);}return;}if(d)return;examined++;if(!check(X,Y,Z))return;
 good++;vector<int> lines;
 for(int a=1;a<=15;a++){int n=0;for(auto *v:{&X,&Y,(const V*)&Z})for(int m:*v)if(mask[m]>>(a-1)&1)n++;if(n==6)lines.push_back(a);}
 hist[lines.size()]++;Rank R;for(int a:lines)R.add(a);
 if(R.r==4){
  vector<int> bas;Rank r;for(int a:lines){int old=r.r;r.add(a);if(r.r>old)bas.push_back(a);}
  assert(bas.size()==4);
  for(auto *v:{&X,&Y,(const V*)&Z})for(int m:*v){
   int reconstructed=1;for(int a:bas)if(mask[m]>>(a-1)&1){int copy=reconstructed;for(int i=0;i<16;i++)if(copy>>i&1)reconstructed|=1<<(i^a);}
   assert((reconstructed>>1)==mask[m]);
  }
  for(int a:bas){int cs[3]{},edges=0;for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q && ((mask[X[p-1]]&mask[Y[q-1]]&mask[Z[(p^q)-1]])>>(a-1)&1))edges++;
   for(int c=0;c<3;c++){auto&v=c==0?X:c==1?Y:Z;for(int m:v)cs[c]+=mask[m]>>(a-1)&1;}
   assert(cs[0]==2&&cs[1]==2&&cs[2]==2&&edges==4);
  }
  split++;
 }else{bad++;if(bad<=20){cerr<<"nonsplit";for(auto *v:{&X,&Y,(const V*)&Z}){cerr<<" [";for(int m:*v)cerr<<mask[m]<<",";cerr<<"]";}cerr<<"\n";}}
}
int maxspace(const Rank&r,int p){int m=0;for(int a=1;a<=15;a++){bool ok=1;for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)&&r.red(ten(n,a)))ok=0;if(ok)m|=1<<(a-1);}assert(id[m]>=0);return m;}
void second(const V&X,const array<vector<int>,7>&max2,const array<int,8>&tail,V&Y,int i,int d){
 if(i<7){if(d>tail[i])return;for(int m:max2[i])if(dim[m]<=d&&d-dim[m]<=tail[i+1]){Y[i]=m;second(X,max2,tail,Y,i+1,d-dim[m]);}return;}if(d)return;
 pairs++;
 for(int p=0;p<7;p++)if(dim[X[p]]){
  int t[3];
  for(int n=0;n<3;n++)t[n]=join[inter[X[p]][Y[qgroup[p][n][0]]]][inter[X[p]][Y[qgroup[p][n][1]]]];
  if(dim[t[0]]+dim[t[1]]+dim[t[2]]-dim[inter[inter[t[0]][t[1]]][t[2]]]!=2*dim[X[p]])return;
 }
 Rank r[7],U;
 for(int p=1;p<=7;p++)for(int q=1;q<=7;q++)if(p!=q){int mm=mask[inter[X[p-1]][Y[q-1]]];while(mm){int a=__builtin_ctz((unsigned)mm)+1;mm&=mm-1;int t=ten(normp[p][q],a);r[(p^q)-1].add(t);}}

 for(auto*v:{&X,(const V*)&Y})for(int p=1;p<=7;p++)for(int a=1;a<=15;a++)if(mask[(*v)[p-1]]>>(a-1)&1)U.add(ten(sqr[p],a));
 if(U.r!=16)return;
 array<vector<int>,7> max3;int d3=0;
 for(int p=1;p<=7;p++){int m=maxspace(r[p-1],p);int mx=0;for(int j=0;j<MAXD;j++)if((mask[j]&m)==mask[j]&&!(mask[j]&(mask[X[p-1]]|mask[Y[p-1]]))){max3[p-1].push_back(j);mx=max(mx,dim[j]);}d3+=mx;}
 if(d3<8)return;pass++;V z{};third(X,Y,max3,z,0,8);
}
void processX(const V&x){
 xcount++;
 if(xcount%1000==0)cerr<<"progress X "<<xcount<<" pass "<<xpass<<" pairs "<<pairs<<" good "<<good<<"\n";
 array<vector<int>,7> max2;array<int,8> tail{};
 for(int q=7;q>=1;q--){Rank rr;for(int p=1;p<=7;p++)if(p!=q)for(int a=1;a<=15;a++)if(mask[x[p-1]]>>(a-1)&1)rr.add(ten(normp[p][q],a));
  int m=maxspace(rr,q),mx=0;for(int j=0;j<MAXD;j++)if((mask[j]&m)==mask[j]&&!(mask[j]&mask[x[q-1]])){max2[q-1].push_back(j);mx=max(mx,dim[j]);}tail[q-1]=tail[q]+mx;
 }
 if(tail[0]>=8){xpass++;V y{};second(x,max2,tail,y,0,8);}
}
vector<array<int,8>> Gstab;
vector<int> dest[MAXD]; // transformations sending a subspace to minimum ID for that dimension
int canonical(const V&d,const V&order,const V&x){
 int equiv=0;
 for(auto&g:Gstab){
  V y{};for(int p=1;p<=7;p++)y[g[p]-1]=x[p-1];
  if(y==x){equiv++;continue;}
  // lex order of genX, not numerical point order.
  int j=0;while(j<7&&(d[order[j]]==0||d[order[j]]==4))j++;
  if(j==7){equiv++;continue;}
  vector<int> cur=dest[y[order[j]]];
  bool smaller=false,larger=false;
  for(int i=j+1;i<7;i++){
   int p=order[i];if(d[p]==0||d[p]==4)continue;
   int mn=MAXD;for(int h:cur)mn=min(mn,(int)H[h][y[p]]);
   if(mn<x[p]){smaller=true;break;}
   if(mn>x[p]){larger=true;break;}
   size_t n=0;for(int h:cur)if(H[h][y[p]]==mn)cur[n++]=h;
   cur.resize(n);
  }
  if(smaller&&!larger)return 0;
  if(!larger&&!smaller)equiv++;
 }
 return equiv;
}
void genX(const V&d,const V&order,V&x,int i,const vector<int>&stab){
 if(i==7){int e=canonical(d,order,x);if(e){auto stabsize=stab.size()*e;assert(3386880%stabsize==0);weighted+=3386880/stabsize;processX(x);}return;}
 int p=order[i];if(d[p]==0||d[p]==4){x[p]=bydim[d[p]][0];genX(d,order,x,i+1,stab);return;}
 bool seen[MAXD]{};
 for(int m:bydim[d[p]])if(!seen[m]){vector<int> sub;for(int j:stab){int v=H[j][m];seen[v]=1;if(v==m)sub.push_back(j);}x[p]=m;genX(d,order,x,i+1,sub);}
}
void genD(V&d,int i,int rem,const vector<int>&stab){
 if(i<7){for(int v=0;v<=min(4,rem);v++)if(rem-v<=4*(6-i)){d[i]=v;genD(d,i+1,rem-v,stab);}return;}if(rem)return;
 for(auto&g:G){V dd{};for(int p=1;p<=7;p++)dd[g[p]-1]=d[p-1];if(dd<d)return;}
 dcount++;Gstab.clear();for(auto&g:G){V dd{};for(int p=1;p<=7;p++)dd[g[p]-1]=d[p-1];if(dd==d)Gstab.push_back(g);}V order{0,1,2,3,4,5,6};stable_sort(order.begin(),order.end(),[&](int a,int b){return d[a]>d[b];});V x{};genX(d,order,x,0,stab);
}
int main(){
 fill(id,id+32768,-1);int ns=0;for(int m=0;m<32768;m++){bool ok=1;for(int a=1;a<=15;a++)for(int b=1;b<=15;b++)if(a!=b&&(m>>(a-1)&1)&&(m>>(b-1)&1)&&!(m>>((a^b)-1)&1))ok=0;if(ok){id[m]=ns;mask[ns]=m;dim[ns]=__builtin_ctz(1+__builtin_popcount(m));bydim[dim[ns]].push_back(ns);ns++;}}assert(ns==MAXD&&id[0]==0);
 for(int i=0;i<MAXD;i++)for(int j=0;j<MAXD;j++){
   inter[i][j]=id[mask[i]&mask[j]];
   int m=mask[i]|mask[j];for(int a=1;a<=15;a++)if(mask[i]>>(a-1)&1)for(int b=1;b<=15;b++)if(mask[j]>>(b-1)&1&&a!=b)m|=1<<((a^b)-1);
   join[i][j]=id[m];assert(join[i][j]>=0);
 }
 for(int p=1;p<=7;p++){int i=0;for(int j=0;j<3;j++)for(int k=j;k<3;k++,i++)if((p>>j&1)&&(p>>k&1))sqr[p]|=1<<i;for(int q=1;q<=7;q++)if(p!=q)for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)&&!__builtin_parity(n&q))normp[p][q]=n;}
 for(int p=1;p<=7;p++){int i=0;for(int n=1;n<=7;n++)if(!__builtin_parity(n&p)){int j=0;for(int q=1;q<=7;q++)if(q!=p&&!__builtin_parity(n&q))qgroup[p-1][i][j++]=q-1;assert(j==2);i++;}assert(i==3);}
 for(int a=1;a<=7;a++)for(int b=1;b<=7;b++)if(a!=b)for(int c=1;c<=7;c++)if(c!=a&&c!=b&&c!=(a^b)){array<int,8> f{};for(int i=1;i<=7;i++)f[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0);G.push_back(f);}
 for(int a=1;a<=15;a++)for(int b=1;b<=15;b++)if(a!=b)for(int c=1;c<=15;c++)if(c!=a&&c!=b&&c!=(a^b))for(int d=1;d<=15;d++)if(d!=a&&d!=b&&d!=c&&d!=(a^b)&&d!=(a^c)&&d!=(b^c)&&d!=(a^b^c)){
  array<int,16> f{};for(int i=1;i<=15;i++)f[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0)^((i&8)?d:0);
  array<uint8_t,MAXD> h{};for(int j=0;j<MAXD;j++){int m=0;for(int v=1;v<=15;v++)if(mask[j]>>(v-1)&1)m|=1<<(f[v]-1);h[j]=id[m];}H.push_back(h);
 }
 assert(G.size()==168&&H.size()==20160);
 for(int m=0;m<MAXD;m++)for(int j=0;j<(int)H.size();j++)if(H[j][m]==bydim[dim[m]][0])dest[m].push_back(j);
 vector<int> stab(H.size());iota(stab.begin(),stab.end(),0);V d{};genD(d,0,8,stab);
 unsigned long long coeff[9]={1};for(int i=0;i<7;i++){unsigned long long next[9]{};for(int j=0;j<=8;j++)for(int k=0;k<=4&&j+k<=8;k++)next[j+k]+=coeff[j]*bydim[k].size();copy(next,next+9,coeff);}
 cout<<"weighted orbit cover "<<weighted<<" expected "<<coeff[8]<<"\n";
 assert(weighted==coeff[8]);
 cout<<"dimension patterns "<<dcount<<" X representatives "<<xcount<<" pass "<<xpass<<"\n";
 cout<<"two-colour pairs "<<pairs<<" third max pass "<<pass<<" triples tested "<<examined<<"\n";
 cout<<"saturated "<<good<<" split "<<split<<" non-split "<<bad<<" multiplicity6";
 for(int i=0;i<=15;i++)cout<<" "<<i<<":"<<hist[i];cout<<"\n";
 assert(good>0&&bad==0&&split==good);
 // Explicit four coincident scalar cycles (full coefficient space at six slots).
 V av{},bv{},cv{};for(int p:{1,7})av[p-1]=id[32767];for(int p:{2,4})bv[p-1]=id[32767];for(int p:{3,5})cv[p-1]=id[32767];
 assert(check(av,bv,cv));
 // Deliberately corrupt one point slot: deletes a necessary coefficient dimension.
 cv[2]=bydim[3][0];assert(!check(av,bv,cv));
 cout<<"positive four-cycle model and falsified missing dimension detected\n";
 return 0;
}
