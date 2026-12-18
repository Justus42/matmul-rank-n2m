#include <bits/stdc++.h>
using namespace std;
using P=bitset<729>;
int addt[729][729],neg[729];
int k3(int a,int b,int c){int p=1,z=0;for(int i=0;i<6;i++){z+=((a%3+c*(b%3))%3)*p;a/=3;b/=3;p*=3;}return z;}
int main(){
for(int i=0;i<729;i++)for(int j=0;j<729;j++)addt[i][j]=k3(i,j,1);
for(int i=0;i<729;i++)neg[i]=k3(0,i,2);
int A[3][9]={{2,1,0,2,1,0,0,0,0},{1,0,2,0,0,2,1,0,0},{0,2,1,0,0,0,0,2,1}};
vector<int> free0;for(int j=0;j<9;j++){if(j==0||j==1||j==2)continue;free0.push_back(j);}
 // 6 independent coordinates: choose free columns by pivoting Q.
 free0.clear();int d=0;for(int j=0;j<9;j++){int k=d;while(k<3&&!A[k][j])k++;if(k==3){free0.push_back(j);continue;}for(int h=0;h<9;h++)swap(A[k][h],A[d][h]);int x=A[d][j];for(int& z:A[d])z=z*x%3;for(int i=0;i<3;i++)if(i!=d){int c=A[i][j];for(int h=0;h<9;h++)A[i][h]=(A[i][h]+(3-c)*A[d][h])%3;}d++;}
 assert(free0.size()==6);
 map<pair<int,int>,P> edge;set<int> G[729];
 int a,b,c,f,n;while(cin>>a>>b>>c>>f>>n){vector<int> S{0};while(n--){string w;cin>>w;int v=0,p=1;for(int i:free0){v+=p*(w[i]-'0');p*=3;}int s=S.size();for(int j=0;j<s;j++){S.push_back(addt[S[j]][v]);S.push_back(addt[S[j]][neg[v]]);}}int v[4]={a,b,c,f};for(auto i:v)for(auto j:v)if(i!=j){G[i].insert(j);for(int x:S)edge[{i,j}].set(x);}}
 map<string,array<int,8>> seen;vector<pair<P,array<int,8>>> stored;long counts[8]{};bool dis=false;
 vector<int> U, W;
 function<void(vector<int>,vector<int>,P)> dfs=[&](vector<int> J,vector<int> S,P m){
 counts[U.size()]++;
 if(U.size()==4){auto k=m.to_string();if(!seen.count(k)){array<int,8> x;for(int i=0;i<4;i++){x[i]=U[i];x[i+4]=W[i];}seen[k]=x;P p=m;p.reset(0);for(auto& [q,y]:stored)if(!(p&q).any()){dis=true;cout<<"disjoint ";for(int z:x)cout<<z<<" ";cout<<"; ";for(int z:y)cout<<z<<" ";cout<<endl;break;}stored.emplace_back(p,x);}return;}
 for(int j=0;j<(int)J.size()&&!dis;j++){int u=J[j];P opts=edge.at({U[0],u})&~m;for(size_t v=opts._Find_first();v<729&&!dis;v=opts._Find_next(v)){bool ok=true;for(int i=1;i<(int)U.size();i++)if(!edge.at({U[i],u})[addt[v][neg[W[i]]]]){ok=false;break;}if(!ok)continue;vector<int> N=S;P pn=m;for(int w:S){N.push_back(addt[w][v]);pn.set(N.back());N.push_back(addt[w][neg[v]]);pn.set(N.back());}vector<int> K;for(int l=j+1;l<(int)J.size();l++)if(G[u].count(J[l]))K.push_back(J[l]);U.push_back(u);W.push_back(v);dfs(K,N,pn);U.pop_back();W.pop_back();}}
 };
 for(int z=1;z<729&&!dis;z++)if(!G[z].empty()){U={z};W={0};P m;m.set(0);vector<int> K;for(int x:G[z])if(x>z)K.push_back(x);dfs(K,{0},m);}
 cout<<"dimension3_spaces "<<seen.size()<<" disjoint "<<dis<<" counts ";for(long x:counts)cout<<x<<" ";cout<<endl;
}