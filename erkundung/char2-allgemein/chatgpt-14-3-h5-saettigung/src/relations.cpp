#include <array>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <iostream>
#include <functional>
#include <cassert>
using namespace std;
using U=__uint128_t;
struct Basis{array<U,128>b{};int r=0;U red(U x)const{for(int j=127;j>=0;--j)if((x>>j&1)&&b[j])x^=b[j];return x;}bool add(U x){for(int j=127;j>=0;--j)if(x>>j&1){if(b[j])x^=b[j];else{b[j]=x;r++;return true;}}return false;}};
U ten(int p,U x,int d){U z=0;for(int j=0;j<3;j++)if(p>>j&1)z|=x<<(j*d);return z;}
vector<array<int,3>> lines; vector<array<int,7>> maps; vector<array<int,3>> perms;
void init(){set<array<int,3>> s;for(int p=1;p<8;p++)for(int q=p+1;q<8;q++){array<int,3>a{p,q,p^q};sort(a.begin(),a.end());s.insert(a);}lines.assign(s.begin(),s.end());array<int,3>a{0,1,2};do{perms.push_back(a);}while(next_permutation(a.begin(),a.end()));for(int x=1;x<8;x++)for(int y=1;y<8;y++)if(x!=y)for(int z=1;z<8;z++)if(z!=x&&z!=y&&z!=(x^y)){array<int,7> m{};for(int i=0;i<7;i++){array<int,3>t;for(int j=0;j<3;j++){int p=lines[i][j];t[j]=((p&1)?x:0)^((p&2)?y:0)^((p&4)?z:0);}sort(t.begin(),t.end());m[i]=find(lines.begin(),lines.end(),t)-lines.begin();}maps.push_back(m);}assert(maps.size()==168);}
using Pattern=vector<array<int,3>>;
// universal raw-right rank, projected aligned-right rank, group-kernel d, pair kernel dim, inactive normal rank
array<int,8> calc(const Pattern&p,bool drop=false){int n=p.size();array<U,21>g{},graw{};for(int i=0;i<n;i++)for(int c=0;c<3;c++){int j=c*7+p[i][c]-1;g[j]^=U(1)<<i;graw[j]^=U(c==0?1:c==1?2:3)<<(2*i);}Basis S,R;for(auto a:g)if(!drop)S.add(a);for(auto a:graw)if(!drop)R.add(a);Basis E,F,N,P,rights,rawrights;vector<U>cs,cr;for(int i=0;i<n;i++){U v=S.red(U(1)<<i),x=ten(p[i][0],v,n),y=ten(p[i][1],v,n);for(int c=0;c<3;c++)E.add(ten(p[i][c],ten(p[i][c],v,n),3*n));cs.push_back(ten(p[i][1],x,3*n));P.add(x|(y<<(3*n)));rights.add(x);rights.add(y);N.add(ten(p[i][0],y,3*n)^ten(p[i][1],x,3*n));U a=R.red(U(1)<<(2*i)),b=R.red(U(2)<<(2*i));rawrights.add(a);rawrights.add(b);F.add(ten(p[i][0],a,2*n));F.add(ten(p[i][1],b,2*n));F.add(ten(p[i][2],a^b,2*n));cr.push_back(ten(p[i][1],a,2*n));}int rr=F.r,ss=E.r;for(U x:cr)F.add(x);for(U x:cs)E.add(x);return {F.r-rr,E.r-ss,n-S.r,P.r,N.r,rights.r,rawrights.r,ss};}
bool canonical(const vector<int>&ls){for(auto&m:maps){vector<int>t;for(int l:ls)t.push_back(m[l]);sort(t.begin(),t.end());if(t<ls)return false;}return true;}
int main(int argc,char**argv){init();int n=argc>1?stoi(argv[1]):9;map<array<int,8>,long long>hist;long long total=0;vector<int>ls(n);int maxr=-1;Pattern witness;function<void(int,int)> multi=[&](int i,int lo){if(i<n){for(int j=lo;j<7;j++){ls[i]=j;multi(i+1,j);}return;}set<int>s(ls.begin(),ls.end());if(s.size()<6||!canonical(ls))return;int rem[12][8]{};for(int j=n-1;j>=0;j--){copy(rem[j+1],rem[j+1]+8,rem[j]);for(int p:lines[ls[j]])rem[j][p]++;}int cnt[8][3]{};Pattern p(n);function<void(int,int)> rec=[&](int j,int prev){if(j==n){auto a=calc(p);hist[a]++;total++;if(a[0]==n){for(auto t:p)cerr<<t[0]<<t[1]<<t[2]<<" ";cerr<<"\n";}if(a[1]>maxr&&a[0]==n){maxr=a[1];witness=p;}return;}for(int o=(j&&ls[j]==ls[j-1])?prev:0;o<6;o++){auto l=lines[ls[j]];for(int c=0;c<3;c++){p[j][c]=l[perms[o][c]];cnt[p[j][c]][c]++;}bool ok=true;for(int x:l){int one=0;for(int c=0;c<3;c++)one+=cnt[x][c]==1;if(one>rem[j+1][x])ok=false;}if(ok)rec(j+1,o);for(int c=0;c<3;c++)cnt[p[j][c]][c]--;}};rec(0,0);};multi(0,0);cout<<"weight "<<n<<" orientations "<<total<<"\n";for(auto&[a,b]:hist){for(int i:a)cout<<i<<" ";cout<<b<<"\n";}cout<<"max aligned rank for raw-full "<<maxr<<" witness ";for(auto a:witness)cout<<a[0]<<a[1]<<a[2]<<" ";cout<<"\n";}
