#include <bits/stdc++.h>
using namespace std;
using Row=vector<unsigned char>;
using Mat=vector<Row>;
const int Y=198;
bool insertRow(Mat &E,Row &v,int n){for(int i=0;i<n;i++)if(v[i]){int k=v[i];auto& r=E[i];if(r.empty()){if(k==2)for(int j=i;j<(int)v.size();j++)v[j]=v[j]*2%3;r=v;return true;}for(int j=i;j<(int)v.size();j++)v[j]=(v[j]+(3-k)*r[j])%3;}return false;}
Mat extend(const Mat&A,const Mat&B,int k){int n=2*Y+9*(k+1);Mat E(Y),F(Y);
for(auto& x:A){Row r(n);copy_n(x.begin(),Y,r.begin());copy(x.begin()+Y,x.end(),r.begin()+2*Y);assert(insertRow(E,r,Y));}
for(auto& x:B){Row r(n);
for(int i=0;i<Y;i++)r[i]=x[i],r[i+Y]=(3-x[i])%3;
for(int j=0;j<9;j++)r[2*Y+9*k+j]=(3-x[Y+j])%3;
if(!insertRow(E,r,Y)){Row v(r.begin()+Y,r.end());if(!insertRow(F,v,Y)){for(int i=Y;i<(int)v.size();i++)assert(!v[i]);}}
}
Mat g;for(auto&r:F)if(!r.empty())g.push_back(move(r));return g;}
bool ok_labels(const Mat&A,int k){
 Mat E(k*9),L;for(auto& x:A){Row v(x.begin()+Y,x.end());if(insertRow(E,v,k*9))L.push_back(v);}
 if(L.empty())return false;
 Row a(k*9); auto valid=[&](){Mat E(9);int j=0;for(;j<k;j++){Row r(a.begin()+j*9,a.begin()+j*9+9);if(!insertRow(E,r,9))break;}return j==k;};
 auto acc=[&](int i,int c){for(int j=0;j<(int)a.size();j++)a[j]=(a[j]+c*L[i][j])%3;};
 function<bool(int,int)> rec=[&](int s,int t){if(t&&valid())return true;if(t==k)return false;
 for(int i=s;i<(int)L.size();i++)for(int x=1;x<=(t?2:1);x++){acc(i,x);if(rec(i+1,t+1))return true;acc(i,3-x);}return false;};
 return rec(0,0);
}
int main(){
 map<pair<int,int>,Mat> edges;set<int> G[729];
 int a,b,c,d,k, np=0;int left[4][2]={{1,0},{0,1},{1,1},{1,2}};
 while(cin>>a>>b>>c>>d>>k){np++;int vv[4]={a,b,c,d};vector<array<string,3>> R(k);for(auto& r:R)cin>>r[0]>>r[1]>>r[2]; 
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j){
 int det=(left[i][0]*left[j][1]+3-left[i][1]*left[j][0])%3;assert(det);
 Mat E(Y);for(auto& r:R){Row w(Y+9);for(int h=0;h<Y;h++)w[h]=det*(left[j][1]*(r[0][h]-'0')+(3-left[j][0])*(r[1][h]-'0'))%3;for(int h=0;h<9;h++)w[Y+h]=r[2][h]-'0';
 if(!insertRow(E,w,Y))for(int h=Y;h<Y+9;h++)assert(!w[h]);}
 for(auto& row:E)if(!row.empty())edges[{vv[i],vv[j]}].push_back(move(row));G[vv[i]].insert(vv[j]);
 }}
 int tested[5]{}, pass[5]{}, ex[5][4]{};
 for(int a=1;a<729;a++)for(auto b:G[a])if(b>a){tested[2]++;auto& R=edges.at({a,b});if(!ok_labels(R,1))continue;pass[2]++;
 for(auto c:G[b])if(c>b&&G[a].count(c)){tested[3]++;Mat T=extend(R,edges.at({a,c}),1);if(!ok_labels(T,2))continue;pass[3]++;
 Mat EE(18),L;for(auto&r:T){Row w(r.begin()+Y,r.end());if(insertRow(EE,w,18))L.push_back(w);}
 cout<<"triple "<<a<<" "<<b<<" "<<c<<" labeldim "<<L.size();for(auto& w:L){cout<<" ";for(int x:w)cout<<x;}cout<<endl;
 ex[3][0]=a;ex[3][1]=b;ex[3][2]=c;
 for(auto d:G[c])if(d>c&&G[a].count(d)&&G[b].count(d)){tested[4]++;Mat U=extend(T,edges.at({a,d}),2);if(!ok_labels(U,3))continue;pass[4]++;ex[4][0]=a;ex[4][1]=b;ex[4][2]=c;ex[4][3]=d;}
 }}
 cout<<"planes "<<np<<"\n";for(int i=2;i<=4;i++){cout<<"size "<<i<<" tested "<<tested[i]<<" pass "<<pass[i]<<" witness dirs";for(int x:ex[i])cout<<" "<<x;cout<<endl;}
}
