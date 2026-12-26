#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct B {array<U,48>b{};int r=0; U red(U x)const{for(int i=47;i>=0;i--)if(x>>i&1)x^=b[i];return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;r++;return 1;}vector<U> rows()const{vector<U>v;for(U x:b)if(x)v.push_back(x);return v;}};
U tn(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
int rk(vector<U> V){B b;for(auto x:V)b.add(x);return b.r;}
vector<U> ker(const vector<U>&V){B b;array<U,48>p{};vector<U>K;
for(int j=0;j<(int)V.size();j++){U x=V[j],u=1ull<<j;while(x){int i=63-__builtin_clzll(x);if(!b.b[i]){b.b[i]=x;p[i]=u;break;}x^=b.b[i];u^=p[i];}if(!x)K.push_back(u);}return K;}
int p[9],q[9],nu[9],ss;
long long counts[10][20]={};long long pass=0;
vector<B> subM;
void genM(){set<vector<U>> seen;vector<vector<U>> Q{{}};seen.insert({});for(size_t i=0;i<Q.size();i++){B b;for(U v:Q[i])b.add(v);if(b.r&&b.r<=3)subM.push_back(b);if(b.r==3)continue;for(int x=1;x<16;x++){B t=b;if(!t.add(x))continue;for(int j=0;j<4;j++)if(t.b[j])for(int k=j+1;k<4;k++)if(t.b[k]>>j&1)t.b[k]^=t.b[j];auto v=t.rows();if(seen.insert(v).second)Q.push_back(v);}}assert(subM.size()==65);}
int bitpar(U x){return __builtin_parityll(x);}
void test(const B&L){
 counts[ss][0]++;
 vector<U>E,D;B er,ed;for(int i=0;i<9;i++){U x=tn(p[i],nu[i],4),y=tn(q[i],nu[i],4);E.push_back(x);E.push_back(y);D.push_back(nu[i]);D.push_back(nu[i]<<4);er.add(x);er.add(y);ed.add(x|(U(nu[i])<<12));ed.add(y|(U(nu[i])<<16));}
 if(er.r!=12){counts[ss][1]++;return;}if(ed.r>13){counts[ss][2]++;return;}
 auto K=ker(E);assert(K.size()==6);for(auto x:L.rows())assert(rk(vector<U>(K.begin(),K.end()))==6);
 // L is a five-dimensional subspace of ker(E), check inclusion and choose one complement.
 auto image=[&](U x,const vector<U>&v){U a=0;while(x){int i=__builtin_ctzll(x);x&=x-1;a^=v[i];}return a;};
 for(U x:L.rows())if(image(x,E)||image(x,D)){counts[ss][3]++;return;}
 B K0=L;U a=0;for(U x:K)if(K0.add(x)){a=x;break;}assert(a);
 // choose raw bit functional on F2^18 zero on L and one on a. Any choice differs by a shear on E.
 U f=0;for(int j=0;j<18;j++){if(!((a>>j)&1))continue; // solve using basis K0; instead eliminate equations and assign
 }
 B eq;array<int,48>rhs{};auto put=[&](U x,int y){while(x){int j=63-__builtin_clzll(x);if(eq.b[j]){x^=eq.b[j];y^=rhs[j];}else{eq.b[j]=x;rhs[j]=y;return;}}assert(!y);};
 for(U x:L.rows())put(x,0);put(a,1);
 for(int j=0;j<18;j++)if(eq.b[j]&&(bitpar(eq.b[j]&f)^rhs[j]))f|=1ull<<j;
 for(U x:L.rows())assert(!bitpar(x&f));assert(bitpar(a&f));
 vector<U>X;array<B,21>G;array<B,3>C;B XR,PT,NC;
 for(int i=0;i<9;i++){U x=E[2*i]|(U(f>>(2*i)&1)<<12),y=E[2*i+1]|(U(f>>(2*i+1)&1)<<12);X.push_back(x);X.push_back(y);int P[3]={p[i],q[i],p[i]^q[i]};U Y[3]={x,y,x^y};for(int c=0;c<3;c++){G[7*c+P[c]-1].add(Y[c]);C[c].add(Y[c]);XR.add(Y[c]);}}
 int bb[3]={};for(int i=0;i<21;i++){bb[i/7]+=G[i].r;for(U x:G[i].rows())PT.add(tn(i%7+1,x,13));}
 if(bb[0]!=6||bb[1]!=7||bb[2]!=9||C[0].r!=6||C[1].r!=7||C[2].r!=8||XR.r!=13||PT.r!=22){counts[ss][4]++;return;}
 for(int i=0;i<21;i++)for(int j=0;j<i;j++){B T=G[i];for(U x:G[j].rows())T.add(x);if(T.r!=G[i].r+G[j].r){counts[ss][5]++;return;}}
 for(int i=0;i<9;i++)if(!PT.add(tn(q[i],X[2*i],13))){counts[ss][6]++;return;}
 // Lemma S on the actual right span of all inactives in each coefficient cut.
 for(auto &M:subM){B R;for(int i=0;i<9;i++)if(!M.red(nu[i])){R.add(X[2*i]);R.add(X[2*i+1]);}if(!R.r)continue;int z=0;for(int i=0;i<21;i++){B T=R;for(U x:G[i].rows())T.add(x);z+=R.r+G[i].r-T.r;}if(R.r<=11&&z>2*R.r-1){counts[ss][7]++;return;}}
 // output exact local model, native and active constraints not claimed
 counts[ss][8]++;pass++;cout<<ss;for(int i=0;i<9;i++)cout<<" "<<p[i]<<" "<<q[i]<<" "<<nu[i]<<" "<<X[2*i]<<" "<<X[2*i+1];cout<<"\n";
}
void solve(int s,const vector<int>&e){
 ss=s;B L,C; for(int i=0;i<6;i++){} // S occupies exactly 3 x 2 cells, color0 side 3.
 int v=0;for(int j=0;j<6;j++)for(int t=0;t<e[j];t++){p[v]=4+j/2;q[v]=1<< (j%2);v++;}assert(v==s);
 for(int c=0;c<2;c++)for(int a=1;a<8;a++){U u=0;for(int i=0;i<s;i++)if((c?q[i]:p[i])==a)u|=1ull<<i;if(u){C.add(u);U w=0;for(int i=0;i<s;i++)if(u>>i&1)w|=1ull<<(2*i+c);L.add(w);}}
 assert(C.r==4&&L.r==5);
 vector<U> base;for(int i=0;i<9;i++){U x=C.red(1ull<<i);if(x){B b;for(U z:base)b.add(z);if(b.add(x))base.push_back(x);}}
 assert(base.size()==5);
 auto coord=[&](U x){for(int i=0;i<32;i++){U z=0;for(int j=0;j<5;j++)if(i>>j&1)z^=base[j];if(z==x)return i;}abort();};
 int val[9];for(int i=0;i<9;i++)val[i]=coord(C.red(1ull<<i));
 for(int k=1;k<32;k++){int h=31-__builtin_clz(k);bool ok=1;for(int i=0;i<9;i++){int x=val[i];if(x>>h&1)x^=k;nu[i]=(x&((1<<h)-1))|((x>>(h+1))<<h);if(!nu[i])ok=0;}if(!ok)continue;
 // outside all endpoints new relative to the group-code relations; enumerate all orientations.
 function<void(int)>rec=[&](int i){if(i==9){test(L);return;}for(p[i]=1;p[i]<8;p[i]++)for(q[i]=1;q[i]<8;q[i]++)if(p[i]!=q[i])rec(i+1);};rec(s);
 }
}
int main(){genM();for(int s=6;s<=9;s++){vector<int>e(6,1);function<void(int,int)> rec=[&](int i,int r){if(i==5){e[i]=1+r;solve(s,e);return;}for(int x=0;x<=r;x++){e[i]=1+x;rec(i+1,r-x);}};rec(0,s-6);cerr<<s;for(int i=0;i<=8;i++)cerr<<" "<<counts[s][i];cerr<<"\n";}cerr<<"PASS "<<pass<<"\n";}
