#include <bits/stdc++.h>
using namespace std;
struct DSU{int p[14]; DSU(){iota(p,p+14,0);} int root(int a){return p[a]==a?a:p[a]=root(p[a]);} void join(int a,int b){p[root(a)]=root(b);}};
int l,n[3],r[3][8],d[3][8],rem[3][8],cap[3][8][8],a[14],b[14],c[14],v[14][3],off[3];
int best, target; long long leaves,nodes; bool special, budget_only;
vector<int> cls;
int pop(unsigned x){return __builtin_popcount(x);}
bool geom(vector<unsigned>& L){for(int t=0;t<l;t++) L.push_back((1u<<(off[0]+v[t][0]))|(1u<<(off[1]+v[t][1]))|(1u<<(off[2]+v[t][2]))); bool change=true;while(change){change=false;for(int i=0;i<(int)L.size()&&!change;i++)for(int j=i+1;j<(int)L.size();j++)if(pop(L[i]&L[j])>=2){L[i]|=L[j];L.erase(L.begin()+j);change=true;break;}}
for(int f=0;f<3;f++)for(int i=0;i<n[f];i++){int cnt=0;for(auto m:L)cnt+=bool(m&(1u<<(off[f]+i)));if(cnt<2)return false;}return true;}
bool budgetok(int mask){unsigned touched=0;for(int t=0;t<l;t++)if(mask>>t&1)for(int f=0;f<3;f++)touched|=1u<<(off[f]+v[t][f]);int k=pop(mask),budget=2*(pop(touched)-k)-3;if(budget<0)return false;
// each pair of distinct remaining terms sharing >=2 touched points gives one (or two) independent vectors on its support; select disjoint term pairs, max weighted matching.
int w[14][14]={};for(int t=0;t<l;t++)if(!(mask>>t&1))for(int u=t+1;u<l;u++)if(!(mask>>u&1)){int s=0;for(int f=0;f<3;f++)s+=v[t][f]==v[u][f]&&bool(touched>>(off[f]+v[t][f])&1);w[t][u]=max(0,s-1);}
int rest=((1<<l)-1)^mask;vector<int> memo(1<<l,-1);function<int(int)> rec=[&](int m){if(!m)return 0;int &z=memo[m];if(z>=0)return z;int t=__builtin_ctz(m),m0=m^(1<<t);z=rec(m0);for(int u=t+1;u<l;u++)if((m0>>u&1)&&w[t][u])z=max(z,w[t][u]+rec(m0^(1<<u)));return z;};return rec(rest)<=budget;}
void eval(){leaves++;best=max(best,1);if(target==1)return;DSU uf;for(int f=0;f<3;f++)for(int i=0;i<n[f];i++)if(r[f][i]==1){int s=-1;for(int t=0;t<l;t++)if(v[t][f]==i){if(s<0)s=t;else uf.join(s,t);}}
int adj[14]={},ms[14]={};for(int t=0;t<l;t++)ms[uf.root(t)]|=1<<t;
for(int t=0;t<l;t++)for(int u=t+1;u<l;u++){int eq=0;for(int f=0;f<3;f++)eq+=v[t][f]==v[u][f];if(eq>=2){int x=uf.root(t),y=uf.root(u);if(x==y)return;adj[x]|=1<<y;adj[y]|=1<<x;}}
for(int f=0;f<3;f++)for(int i=0;i<n[f];i++)if(r[f][i]==2){int s=0;for(int t=0;t<l;t++)if(v[t][f]==i)s|=1<<uf.root(t);if(pop(s)<2)return;}
best=max(best,2);if(target==2)return;vector<int> cm;for(int i=0;i<l;i++)if(ms[i]){if(pop(ms[i])>l-8)return;cm.push_back(ms[i]);}best=max(best,3);if(target==3){cls=cm;return;}
if(special){vector<unsigned> L;if(!geom(L))return;best=max(best,4);if(target==4)return; // enumerate direction partitions; only apply budget and B1 forced-lines to each class
 vector<int> good;for(int subset=1;subset<(1<<(int)cm.size());subset++){int m=0,roots=0;for(int i=0;i<(int)cm.size();i++)if(subset>>i&1){m|=cm[i];roots|=1<<uf.root(__builtin_ctz(cm[i]));}if(pop(m)>l-8)continue;bool ok=true;for(int i=0;i<l;i++)if((roots>>i&1)&&(roots&adj[i]))ok=false; if(!ok)continue;
 for(int f=0;f<3;f++)for(int i=0;i<n[f];i++)if(r[f][i]==2){int cnt=0;for(auto line:L){bool found=false;for(int t=0;t<l;t++)if(!(m>>t&1)&&v[t][f]==i){unsigned tm=0;for(int g=0;g<3;g++)tm|=1u<<(off[g]+v[t][g]);if((tm&line)==tm){found=true;break;}}cnt+=found;}if(cnt<2)ok=false;}if((ok||budget_only)&&budgetok(m)){bool compatible=true;for(int i=0;i<l;i++)if((roots>>i&1)&&(roots&adj[i]))compatible=false;if(compatible)good.push_back(subset);}}
 vector<int> cc;function<bool(int)> cover=[&](int m){if(!m)return true;int bit=m&-m;for(int s:good)if((s&bit)&&(s&m)==s){cc.push_back(s);if(cover(m^s))return true;cc.pop_back();}return false;};if(!cover((1<<cm.size())-1))return;cls.clear();for(int s:cc){int m=0;for(int i=0;i<(int)cm.size();i++)if(s>>i&1)m|=cm[i];cls.push_back(m);}
}else cls=cm;
best=5;}
// Fix first color point blocks; enumerate second and third point assignments with nondecreasing (B,C) within each A block. Equal rank/degree points in B,C first-used in index order.
bool partial(int t){
 int rr[3][8]={};for(int f=1;f<3;f++)for(int i=0;i<n[f];i++)rr[f][i]=rem[f][i];for(int u=t;u<l;u++)rr[0][a[u]]++;
 for(int f=0;f<3;f++)for(int g=f+1;g<3;g++){int h=f==0?g-1:2;for(int i=0;i<n[f];i++){int s=0;for(int j=0;j<n[g];j++)s+=min(rr[g][j],min(r[f][i],r[g][j])-cap[h][i][j]);if(s<rr[f][i])return false;}for(int j=0;j<n[g];j++){int s=0;for(int i=0;i<n[f];i++)s+=min(rr[f][i],min(r[f][i],r[g][j])-cap[h][i][j]);if(s<rr[g][j])return false;}}
 if(target<2)return true;
 DSU uf;for(int f=0;f<3;f++)for(int i=0;i<n[f];i++)if(r[f][i]==1){int s=-1;for(int u=0;u<t;u++)if(v[u][f]==i){if(s<0)s=u;else uf.join(s,u);}}
 for(int u=0;u<t;u++)for(int w=u+1;w<t;w++){int eq=0;for(int f=0;f<3;f++)eq+=v[u][f]==v[w][f];if(eq>=2&&uf.root(u)==uf.root(w))return false;}
 if(target>=3){int size[14]={};for(int u=0;u<t;u++)size[uf.root(u)]++;for(int u=0;u<t;u++)if(size[u]>l-8)return false;
 for(int f=0;f<3;f++)for(int i=0;i<n[f];i++)if(r[f][i]==1)for(int g=0;g<3;g++)if(g!=f){int z=d[f][i],need=d[f][i],unused[8],nn=0;for(int j=0;j<n[g];j++){int h=min(f,g)==0?max(f,g)-1:2;int used=f<g?cap[h][i][j]:cap[h][j][i];if(used){need--;if(r[g][j]==1)z+=d[g][j]-1;}else if(rr[g][j])unused[nn++]=r[g][j]==1?d[g][j]-1:0;}
 if(need>nn)return false;sort(unused,unused+nn);for(int j=0;j<need;j++)z+=unused[j];if(z>l-8)return false;}}
 return true;}
void dfs(int t){if(best>=target)return;nodes++;if(!partial(t))return;if(t==l){eval();return;}int i=a[t],start=t&&a[t-1]==i?b[t-1]*n[2]+c[t-1]:0;
for(int j=0;j<n[1];j++){if(!rem[1][j]||cap[0][i][j]>=min(r[0][i],r[1][j]))continue;if(rem[1][j]==d[1][j]&&j&&r[1][j]==r[1][j-1]&&d[1][j]==d[1][j-1]&&rem[1][j-1]==d[1][j-1])continue;
for(int k=0;k<n[2];k++){if(j*n[2]+k<start||!rem[2][k]||cap[1][i][k]>=min(r[0][i],r[2][k])||cap[2][j][k]>=min(r[1][j],r[2][k]))continue;if(rem[2][k]==d[2][k]&&k&&r[2][k]==r[2][k-1]&&d[2][k]==d[2][k-1]&&rem[2][k-1]==d[2][k-1])continue;
b[t]=j;c[t]=k;v[t][0]=i;v[t][1]=j;v[t][2]=k;rem[1][j]--;rem[2][k]--;cap[0][i][j]++;cap[1][i][k]++;cap[2][j][k]++;dfs(t+1);cap[0][i][j]--;cap[1][i][k]--;cap[2][j][k]--;rem[1][j]++;rem[2][k]++;if(best>=target)return;}}}
int main(int argc,char**argv){l=atoi(argv[1]);bool joint=(l==14);budget_only=(argc>2&&string(argv[2])=="--budget-only");int count[6]={},idx=0;while(cin>>n[0]){for(int f=0;f<3;f++){if(f)cin>>n[f];for(int i=0;i<n[f];i++){cin>>r[f][i]>>d[f][i];rem[f][i]=d[f][i];}}for(int f=0;f<3;f++)for(int g=f+1;g<3;g++)if(n[g]<n[f]){swap(n[f],n[g]);for(int i=0;i<8;i++){swap(r[f][i],r[g][i]);swap(d[f][i],d[g][i]);swap(rem[f][i],rem[g][i]);}}off[0]=0;off[1]=n[0];off[2]=n[0]+n[1];int t=0,sp=0;for(int i=0;i<n[0];i++)for(int j=0;j<d[0][i];j++)a[t++]=i;for(int f=0;f<3;f++)if(n[f]==3&&r[f][0]==2&&r[f][1]==2&&r[f][2]==1)sp++;special=sp>=2;best=0;leaves=nodes=0;for(target=(joint?3:1);target<=5;target++){if(!special&&target==4){if(best==3){best=5;break;}}dfs(0);if(best<target)break;}count[best]++;idx++;cerr<<l<<" "<<idx<<" "<<best<<" "<<nodes<<" "<<leaves<<"\n";if(best==5){cout<<"SURVIVOR "<<l<<" profile "<<idx<<" special="<<special<<"\n";for(int f=0;f<3;f++){for(int i=0;i<n[f];i++)cout<<r[f][i]<<":"<<d[f][i]<<" ";cout<<"\n";}for(int t=0;t<l;t++)cout<<t<<": "<<v[t][0]<<","<<v[t][1]<<","<<v[t][2]<<"\n";for(int m:cls){cout<<"class";for(int t=0;t<l;t++)if(m>>t&1)cout<<" "<<t;cout<<"\n";}cout<<flush;if(l<14)break;}}
if(joint)cout<<"JOINT "<<idx-count[5]<<" "<<count[5]<<"\n";else{cout<<"COUNT ";for(int x:count)cout<<x<<" ";cout<<"\n";}}
