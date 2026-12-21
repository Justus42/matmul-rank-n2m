#include <bits/stdc++.h>
using namespace std;
ofstream out;
int need[3]={5,4,0};
int L[7][3]={{1,2,3},{1,4,5},{1,6,7},{2,4,6},{2,5,7},{3,4,7},{3,5,6}};
int PP[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
int load[7], nc[3][8][7], cnt[7][6], qpc[3][8];
int cap[21], tot[21]; long long nf=0, nh=0, nq=0; bool hit;
vector<array<int,6>> parts[12];
void comps(int n,int k,array<int,6>&a,int ni){
 if(k==5){a[k]=n;parts[ni].push_back(a);return;}
 for(int j=0;j<=n;++j){a[k]=j;comps(n-j,k+1,a,ni);}
}
void qsearch(int k,int a,int b,int c){
 if(k==21){
   if(a||b||c)return;
   for(int l=0;l<7;++l)if(load[l]){
     int s=0;for(int u:L[l])for(int cc=0;cc<3;++cc)s+=min(qpc[cc][u],nc[cc][u][l]);
     if(s<2*load[l]-1)return;
   }
   int s=0;for(int p=0;p<21;++p){int cp=p/7,u=p%7+1;for(int l=0;l<7;++l)s+=min(qpc[cp][u],nc[cp][u][l]);}
   int active=0;for(int i:load)active+=(i>0);if(s<22-active)return;
   if(!hit && nh==0){ cout<<"erster farbiger Lastzeuge";for(int l=0;l<7;++l)if(load[l]){cout<<" ["<<l<<":";for(int z:cnt[l])cout<<z;cout<<"]";}cout<<" q:";for(int cc=0;cc<3;++cc){cout<<" ";for(int p=1;p<8;++p)cout<<qpc[cc][p];}cout<<"\n"; }
   if(out.is_open()){
     for(int l=0;l<7;++l)for(int z=0;z<6;++z)for(int t=0;t<cnt[l][z];++t)
       out<<6*l+z<<" ";
     for(int cc=0;cc<3;++cc)for(int p=1;p<8;++p)out<<qpc[cc][p]<<" ";
     out<<"\n";
   }
   hit=true; ++nq;return;
 }
 if(k==7&&a)return;if(k==14&&b)return;
 int col=k/7, p=k%7+1,u=0;
 for(int i=k+1;i<(col+1)*7;++i)u+=cap[i];
 for(int z=max(0,(col==0?a:col==1?b:c)-u);z<=min(cap[k],col==0?a:col==1?b:c);++z){
  qpc[col][p]=z;
  qsearch(k+1,a-(col==0?z:0),b-(col==1?z:0),c-(col==2?z:0));
 }
}
void rec(int l){
 if(l==7){
  ++nf;for(int cc=0;cc<3;++cc)for(int p=1;p<8;++p){
   int s=0,m=0;for(int x:nc[cc][p]){s+=x;m=max(m,x);}
   int t=7*cc+p-1;tot[t]=s;cap[t]=min(s/2,s-m);
  }
  for(int c=0;c<3;++c)if(accumulate(cap+7*c,cap+7*(c+1),0)<need[c])return;
  hit=false;qsearch(0,need[0],need[1],need[2]);if(hit)++nh;
  return;
 }
 if(!load[l]){fill(cnt[l],cnt[l]+6,0);rec(l+1);return;}
 for(auto a:parts[load[l]]){
  for(int z=0;z<6;++z)cnt[l][z]=a[z];
  for(int c=0;c<3;++c)for(int z=0;z<6;++z)
   nc[c][L[l][PP[z][c]]][l]+=a[z];
  rec(l+1);
  for(int c=0;c<3;++c)for(int z=0;z<6;++z)
   nc[c][L[l][PP[z][c]]][l]-=a[z];
 }
}
int main(int argc,char**argv){
 if(argc>=2)out.open(argv[1]);
 if(argc==5)for(int c=0;c<3;++c)need[c]=11-atoi(argv[c+2]);
 array<int,6>a;for(int i=1;i<=11;++i)comps(i,0,a,i);
 while(cin>>load[0]>>load[1]>>load[2]>>load[3]>>load[4]>>load[5]>>load[6]){
 nf=nh=nq=0;rec(0);
 cout<<"Last ";for(int i:load)cout<<i;cout<<": "<<nf<<" Rahmenmultimengen, "<<nh<<" mit "<<nq<<" q-Budgets\n"<<flush;
 }
}
