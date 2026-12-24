#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Space{int k; array<int,4>b{}; void canonical(){int a[9]={};for(int i=0;i<k;i++){int x=b[i];while(x){int p=31-__builtin_clz(x);if(a[p])x^=a[p];else{a[p]=x;break;}}}int n=0;for(int p=0;p<9;p++)if(a[p]){for(int j=p+1;j<9;j++)if(a[j]>>p&1)a[j]^=a[p];b[n++]=a[p];}assert(n==k);} U key(){U x=0;for(int i=0;i<k;i++)x|=(U)b[i]<<(9*i);return x;}};
int k,piv[4],r[4];unordered_set<U> seen;long total=0;int orbs=0;
int mapx[12][512];
void visit(){total++;Space S{k};for(int i=0;i<k;i++)S.b[i]=r[i];S.canonical();U key=S.key();if(seen.count(key))return;vector<Space> q={S};seen.insert(key);for(unsigned i=0;i<q.size();i++){auto cur=q[i];for(int g=0;g<12;g++){Space b{k};for(int j=0;j<k;j++)b.b[j]=mapx[g][cur.b[j]];b.canonical();if(seen.insert(b.key()).second)q.push_back(b);}}orbs++;for(int i=0;i<k;i++)cout<<S.b[i]<<' ';cout<<q.size()<<'\n';}
void fill(int i,int j){if(i==k){visit();return;}if(j==9){fill(i+1,i+1==k?9:piv[i+1]+1);return;}bool isp=false;for(int a=0;a<k;a++)if(piv[a]==j)isp=true;fill(i,j+1);if(!isp){r[i]^=1<<j;fill(i,j+1);r[i]^=1<<j;}}
void choose(int i,int start){if(i==k){for(int a=0;a<k;a++)r[a]=1<<piv[a];fill(0,piv[0]+1);return;}for(int p=start;p<=9-(k-i);p++){piv[i]=p;choose(i+1,p+1);}}
int main(int argc,char**argv){k=atoi(argv[1]);int g=0;for(int side=0;side<2;side++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j){for(int x=0;x<512;x++){int y=x;for(int a=0;a<3;a++)if(x>>(side?3*j+a:3*a+j)&1)y^=1<<(side?3*i+a:3*a+i);mapx[g][x]=y;}g++;}choose(0,0);cerr<<total<<" orbits "<<orbs<<" elements "<<seen.size()<<"\n";assert(seen.size()==total);}
