#include <bits/stdc++.h>
using namespace std;
using u=uint64_t;
struct Row{
u p[8]{},n[8]{};
void put(int i,int v){if(v==1)p[i/64]|=1ull<<(i%64);if(v==2)n[i/64]|=1ull<<(i%64);}
};
struct Basis{
Row R[486]; bool has[486]{}; vector<int> used;
bool add(Row a){
 for(int i=0;i<8;i++)while(u m=a.p[i]|a.n[i]){
  int b=__builtin_ctzll(m),k=i*64+b;
  bool neg=(a.n[i]>>b)&1;
  if(!has[k]){if(neg)for(int j=i;j<8;j++)swap(a.p[j],a.n[j]);R[k]=a;has[k]=1;used.push_back(k);return true;}
  const Row &r=R[k];const u *cp=neg?r.p:r.n,*cn=neg?r.n:r.p;
  for(int j=i;j<8;j++){
    u A=a.p[j],B=a.n[j],C=cp[j],D=cn[j],za=~(A|B),zb=~(C|D);
    a.p[j]=(A&zb)|(za&C)|(B&D);
    a.n[j]=(B&zb)|(za&D)|(A&C);
  }
 }
 return false;
}
Row reduce(Row a)const {
for(int k=0;k<486;k++)if(has[k]){
int i=k/64,b=k%64; if(!(((a.p[i]|a.n[i])>>b)&1))continue;
bool neg=(a.n[i]>>b)&1;const Row&r=R[k];const u*cp=neg?r.p:r.n,*cn=neg?r.n:r.p;
for(int j=i;j<8;j++){u A=a.p[j],B=a.n[j],C=cp[j],D=cn[j],za=~(A|B),zb=~(C|D);a.p[j]=(A&zb)|(za&C)|(B&D);a.n[j]=(B&zb)|(za&D)|(A&C);}
}
return a;
}
void rollback(int d){while((int)used.size()>d){has[used.back()]=0;used.pop_back();}}
};

int X[486][6],Y[486][198], I[9],Q[3][9];
using D=array<int,6>;
int code(D d){int a=1;for(int x:d)if(x){a=x;break;}int s=0;for(int i=5;i>=0;i--)s=3*s+(d[i]*a)%3;return s;}
using V=array<int,9>;
struct B9{V bs[9]{};int rank=0;bool add(V v){for(int i=0;i<9;i++)if(v[i]){int c=v[i];if(!bs[i][i]){for(int j=i;j<9;j++)bs[i][j]=(v[j]*c)%3;rank++;return true;}for(int j=i;j<9;j++)v[j]=(v[j]+(3-c)*bs[i][j])%3;}return false;}};
int main(){
for(int i=0;i<486;i++){string a,b;cin>>a>>b;assert(a.size()==6&&b.size()==198);
for(int j=0;j<6;j++)X[i][j]=a[j]-'0';for(int j=0;j<198;j++)Y[i][j]=b[j]-'0';}
for(int& i:I)cin>>i;for(auto& r:Q){string s;cin>>s;for(int j=0;j<9;j++)r[j]=s[j]-'0';}
Row qr[3];for(int k=0;k<3;k++)for(int i=0;i<9;i++)qr[k].put(I[i],Q[k][i]);
B9 all;int hist[10]{},planes=0;vector<int> ids(729,-1);int nv=0;for(int v=1;v<729;v++){D d;int t=v;for(int&i:d){i=t%3;t/=3;}if(code(d)==v)ids[v]=nv++;}assert(nv==364);
 for(int p=0;p<6;p++)for(int q=p+1;q<6;q++){
 vector<array<array<Row,198>,9>> rows(6);
 for(int k=0;k<6;k++)if(k!=p&&k!=q)for(int a=0;a<3;a++)for(int b=0;b<3;b++)
 for(int i=0;i<486;i++){
 int x=(X[i][k]+(3-a)*X[i][p]+(3-b)*X[i][q])%3;
 if(x)for(int j=0;j<198;j++)rows[k][a+3*b][j].put(i,x*Y[i][j]%3);
 }
 D a{},b{};a[p]=b[q]=1;
 function<void(int)> f=[&](int k){
 if(k<6){
  if(k==p||k==q){f(k+1);return;}
  for(a[k]=0;a[k]<(k>p?3:1);a[k]++)for(b[k]=0;b[k]<(k>q?3:1);b[k]++)f(k+1);
  a[k]=b[k]=0;return;
 }
 planes++;Basis E;for(int r=0;r<6;r++)if(r!=p&&r!=q)for(const auto& l:rows[r][a[r]+3*b[r]])E.add(l);

 for(auto& q:qr)E.add(q);
 Row rr[9];for(int i=0;i<9;i++){Row r;r.put(I[i],1);rr[i]=E.reduce(r);}
 B9 span;for(int c=0;c<486;c++){V v{};for(int i=0;i<9;i++)v[i]=((rr[i].p[c/64]>>(c%64))&1)+2*((rr[i].n[c/64]>>(c%64))&1);
 if(span.add(v))all.add(v);}
 hist[span.rank]++;

 if(span.rank){
 D ab,ac;for(int i=0;i<6;i++)ab[i]=(a[i]+b[i])%3,ac[i]=(a[i]+2*b[i])%3;
 vector<int> free0;for(int i=0;i<486;i++)if(!E.has[i])free0.push_back(i);
 cout<<code(a)<<' '<<code(b)<<' '<<code(ab)<<' '<<code(ac)<<' '<<free0.size()<<'\n';
 for(int f:free0){
  int w[486]{};w[f]=1;
  for(int j=f-1;j>=0;j--)if(E.has[j]){int s=0;for(int k=j+1;k<=f;k++)if(w[k])s+=w[k]*(((E.R[j].p[k/64]>>(k%64))&1)+2*((E.R[j].n[k/64]>>(k%64))&1));w[j]=(3-s%3)%3;}
  for(int j:{p,q}){int row[198]{};for(int k=0;k<486;k++)if(w[k]&&X[k][j])for(int i=0;i<198;i++)row[i]+=w[k]*X[k][j]*Y[k][i];for(int c:row)cout<<c%3;cout<<" ";}
  for(int j:I)cout<<w[j];cout<<'\n';
 }
 }
  };f(0);}
 cerr<<"planes="<<planes<<" all_rank="<<all.rank<<" hist ";for(auto i:hist)cerr<<i<<" ";cerr<<endl;assert(planes==11011);}
