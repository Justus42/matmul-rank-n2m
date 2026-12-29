// Independent enumeration of the small spalten-free M support types.
// Uses only Fano points, group cardinalities, raw K4 (no physical width).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using U=__uint128_t;
using T=array<int,2>;
vector<T> frames;
vector<array<int,8>> GL;
int cnt[3][8],ln[3][8]; int needmask[3];
vector<int> allowed,sel;
set<vector<int>> ans;
long long reps=0,leaves=0,rawpass=0; bool testK4=true,testC3=true;
int pop(int x){return __builtin_popcount((unsigned)x);}
int cross(int a,int b){int o=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;o|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return o;}
int P(int i,int c){auto t=frames[i];return c==0?t[0]:c==1?t[1]:t[0]^t[1];}
int id(int p,int q){return (p-1)*6+q-1-(q>p);}
U ten(int p,U x,int d){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z|=x<<(i*d);return z;}
struct Basis{array<U,72> a{};int r=0;void add(U x){while(x){int h=(x>>64)?64+63-__builtin_clzll((uint64_t)(x>>64)):63-__builtin_clzll((uint64_t)x);if(a[h])x^=a[h];else{a[h]=x;r++;return;}}}};
bool K4(){
 int w=sel.size(),d=2*w;U G[3][8]{};
 for(int i=0;i<w;i++){int a=P(sel[i],0),b=P(sel[i],1),c=a^b;G[0][a]|=U(1)<<i;G[1][b]|=U(1)<<(w+i);G[2][c]|=(U(1)<<i)|(U(1)<<(w+i));}
 Basis B;
 for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(int a:{1,2,4})B.add(ten(a,G[c][p],d));
 for(int i=0;i<w;i++){U x=U(1)<<i,y=U(1)<<(w+i);B.add(ten(P(sel[i],0),x,d));B.add(ten(P(sel[i],1),y,d));B.add(ten(P(sel[i],2),x^y,d));}
 int r=B.r;for(int i=0;i<w;i++)B.add(ten(P(sel[i],1),U(1)<<i,d));return B.r-r==w;
}
void canon(){
 vector<int> t=sel;sort(t.begin(),t.end());
 for(auto &g:GL){vector<int>x;for(int i:sel)x.push_back(id(g[P(i,0)],g[P(i,1)]));sort(x.begin(),x.end());if(x<t)t=x;}
 ans.insert(t);
}
void dfs(int i,int left){
 for(int c=0;c<3;c++){int miss=0;for(int p=1;p<8;p++)if(needmask[c]>>p&1){miss+=max(0,2-cnt[c][p]);if(cnt[c][p]<2){bool f=false;for(int j=i;j<(int)allowed.size();j++)if(P(allowed[j],c)==p){f=true;break;}if(!f)return;}}if(miss>left)return;}
 if(!left){for(int c=0;c<3;c++)for(int p=1;p<8;p++)if(needmask[c]>>p&1){if(cnt[c][p]<2||(testC3&&pop(ln[c][p])<2))return;}leaves++;if(!testK4||K4()){rawpass++;canon();}return;}
 if(i==(int)allowed.size())return;
 int t=allowed[i],a=frames[t][0],b=frames[t][1],n=cross(a,b),old[3];for(int c=0;c<3;c++)old[c]=ln[c][P(t,c)];
 for(int m=0;m<=left;m++){
   dfs(i+1,left-m);
   if(m==left)break;
   sel.push_back(t);for(int c=0;c<3;c++){cnt[c][P(t,c)]++;ln[c][P(t,c)]|=1<<n;}
 }
 for(int c=0;c<3;c++){cnt[c][P(t,c)]-=left;ln[c][P(t,c)]=old[c];}
 sel.resize(sel.size()-left);
}
int main(int argc,char**argv){
 for(int i=1;i<argc;i++){string s=argv[i];if(s=="--no-k4")testK4=false;else if(s=="--no-c3")testC3=false;else return 2;}
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){assert(id(p,q)==(int)frames.size());frames.push_back({p,q});}
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)for(int c=1;c<8;c++)if(c!=a&&c!=b&&c!=(a^b)){array<int,8>g{};for(int p=0;p<8;p++)g[p]=((p&1)?a:0)^((p&2)?b:0)^((p&4)?c:0);GL.push_back(g);}
 assert(GL.size()==168);
 vector<vector<int>> mp(GL.size(),vector<int>(256));for(size_t i=0;i<GL.size();i++)for(int s=0;s<256;s++)for(int p=1;p<8;p++)if(s>>p&1)mp[i][s]|=1<<GL[i][p];
 vector<bool> seen(1<<24);
 for(int a=2;a<256;a+=2)for(int b=2;b<256;b+=2)for(int c=2;c<256;c+=2){
   if(pop(a)+pop(b)+pop(c)>11)continue;int z=a|(b<<8)|(c<<16);if(seen[z])continue;
   reps++;for(size_t i=0;i<GL.size();i++)seen[mp[i][a]|(mp[i][b]<<8)|(mp[i][c]<<16)]=true;
   needmask[0]=a;needmask[1]=b;needmask[2]=c;allowed.clear();
   for(int i=0;i<42;i++)if((a>>P(i,0)&1)&&(b>>P(i,1)&1)&&(c>>P(i,2)&1))allowed.push_back(i);
   for(int w=9;w<=11;w++)dfs(0,w);
 }
 cout<<"reps "<<reps<<" leaves "<<leaves<<" raw "<<rawpass<<" classes "<<ans.size()<<"\n";
 for(auto &v:ans){cout<<"C ";for(size_t i=0;i<v.size();i++){if(i)cout<<",";cout<<frames[v[i]][0]<<frames[v[i]][1];}cout<<"\n";}
}
