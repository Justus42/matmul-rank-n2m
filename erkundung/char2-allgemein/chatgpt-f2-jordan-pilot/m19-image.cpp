#include <bits/stdc++.h>
using namespace std;
using U=uint32_t;
int pc(U x){return __builtin_popcount(x);}
int cross(int a,int b){int c=0;for(int z=0;z<3;z++){int i=(z+1)%3,j=(z+2)%3;c|=(((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<z;}return c;}
int rankv(const vector<U>&V){U B[32]={};int r=0;for(U v:V){while(v){int i=31-__builtin_clz(v);if(!B[i]){B[i]=v;r++;break;}v^=B[i];}}return r;}
vector<array<int,3>> slots;
int ev(int q,int x,int y){int z=0;for(int i=0;i<15;i++)if(q>>i&1){auto [k,a,b]=slots[i];if((x>>a&1)&&(y>>b&1))z^=1<<k;}return z;}
int W[8][8]{},parval[8][8]{},wall=0;int C[8][32768],D[8][32768],Mix[32768];
vector<vector<int>> choices[2][8];
long long cases[2][7]{},withmixed[2][7]{},hist[2][7][24]{};
int mx[2][7]{};
int aug(const vector<int>&Q){
 int n=Q.size();U B[32]={};int result=0;
 for(int N=1;N<=7;N++){
  U E[9]={},V[9]={};
  for(int j=0;j<n;j++){
   int c=C[N][Q[j]];U w=(U(D[N][Q[j]])<<(3*n))|(U(N)<<(3*j));
   // c is restriction obstruction, w additive linear row functional
   while(c){int p=31-__builtin_clz(c);if(!E[p]){E[p]=c;V[p]=w;break;}c^=E[p];w^=V[p];}
   if(c==0){while(w){int k=31-__builtin_clz(w);if(!B[k]){B[k]=w;result++;break;}w^=B[k];}}
  }
 }
 return result;
}
void test(const vector<int>&Q,int e){
 int n=Q.size();cases[e][n]++;
 vector<U> m;for(int q:Q)m.push_back(Mix[q]);
 if(rankv(m)!=3)return;
 withmixed[e][n]++;
 int r=aug(Q);hist[e][n][r]++;mx[e][n]=max(mx[e][n],r);
 if(r>=3*n+3){cerr<<"COUNTEREXAMPLE "<<e<<" "<<n<<" "<<r<<"\n";for(int q:Q)cerr<<q<<" ";cerr<<endl;exit(1);}
}
void go(int p,int e,vector<int>&Q){
 if(p==8){test(Q,e);return;}
 for(auto &ss:choices[e][p]){
  if(Q.size()+ss.size()>6)continue;
  for(int q:ss)Q.push_back(q);
  go(p+1,e,Q);
  for(int q:ss)Q.pop_back();
 }
}
int main(){
 // Gauge Q_2: remove monomials containing X_2 in component 2, different from earlier program.
 for(int k=0;k<3;k++)for(int i=0;i<3;i++)for(int j=i;j<3;j++)if(!(k==2&&(i==2||j==2)))slots.push_back({k,i,j});
 assert(slots.size()==15);
 vector<int> rays[8],Wall;
 for(int q=0;q<32768;q++){
  int count=0,last=0;
  for(int p=1;p<=7;p++){int v=cross(p,ev(q,p,p));Mix[q]^=v;if(v){count++;last=p;}}
  if(count==0)Wall.push_back(q);
  if(count==1)rays[last].push_back(q);
  for(int N=1;N<=7;N++){
   vector<int> L;for(int p=1;p<=7;p++)if(!(pc(p&N)&1))L.push_back(p);int a=L[0],b=L[1];
   // Independent linear obstruction; check polynomial coefficients s^2,st,t^2, not just point values.
   int A=ev(q,a,a),B=ev(q,b,b),M=ev(q,a,b)^ev(q,b,a);
   int u=(A>>__builtin_ctz(a))&1,v=(B>>__builtin_ctz(b))&1;
   C[N][q]=(A^(u?a:0))|((B^(v?b:0))<<3)|((M^(v?a:0)^(u?b:0))<<6);
   D[N][q]=(u?b:0)^ev(q,b,a);
  }
 }
 assert(Wall.size()==2&&Wall[0]==0);wall=Wall[1];
 cout<<"wall dimension 1, nonzero mask "<<wall<<"\n";
 for(int p=1;p<=7;p++){
  assert(rays[p].size()==6);
  map<int,int> reps;
  for(int q:rays[p]){
   int v=cross(p,ev(q,p,p));assert(v&&!(pc(v&p)&1));
   if(!reps.count(v))reps[v]=q;
   else assert((reps[v]^q)==wall);
  }
  assert(reps.size()==3);
  vector<int> basis;for(auto [v,q]:reps)basis.push_back(q);
  // choose each point's image subspace in its 2-dimensional quotient; with/without global wall
  for(int e=0;e<2;e++){
   choices[e][p].push_back({});
   for(int q:basis){choices[e][p].push_back({q});if(!e)choices[e][p].push_back({q^wall});}
   if(e)choices[e][p].push_back({basis[0],basis[1]});
   else for(int i=0;i<2;i++)for(int j=0;j<2;j++)choices[e][p].push_back({basis[0]^(i?wall:0),basis[1]^(j?wall:0)});
   assert(choices[e][p].size()==(e?5:11));
  }
 }
 for(int e=0;e<2;e++){vector<int> Q;if(e)Q.push_back(wall);go(1,e,Q);}
 for(int e=0;e<2;e++)for(int n=0;n<=6;n++){
  if(cases[e][n]==0)continue;
  cout<<"wall "<<e<<" image "<<n<<" cases "<<cases[e][n]<<" mixed3 "<<withmixed[e][n]<<" max "<<mx[e][n]<<" hist";
  for(int r=0;r<24;r++)if(hist[e][n][r])cout<<" "<<r<<":"<<hist[e][n][r];cout<<"\n";
 }
 cout<<"NO FULL AUGMENTED RANK"<<endl;
}
