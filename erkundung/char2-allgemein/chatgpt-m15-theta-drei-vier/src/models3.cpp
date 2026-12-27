#include <bits/stdc++.h>
using namespace std; using U=uint32_t;
int d,nb,cb,minB;vector<int> Q,H;int r[3],piv[3];long long tested=0,passed=0;
int rankins(int x,int *basis){while(x){int i=31-__builtin_clz(x);if(basis[i])x^=basis[i];else{basis[i]=x;return 1;}}return 0;}
int ev(U t,int p){int z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;return z;}
int lift(int x){int y=0;for(unsigned i=0;i<H.size();i++)if(x>>i&1)y^=H[i];return y;}
void visit(int k){
 tested++;int L[3]={};for(int i=0;i<k;i++)L[i]=lift(r[i]);
 U T[4]={};for(int a=0;a<d;a++)for(int i=0;i<3;i++){int row=0;for(int j=0;j<3;j++){row|=((L[j]>>(d*i+a))&1)<<j;row|=((Q[a]>>(3*j+i))&1)<<(3+j);}T[a]|=row<<(6*i);}
 int sum=0,all[6]={},dr=0;
 for(int p=1;p<8;p++){int bb[6]={},rank=0;for(int a=0;a<d;a++){int x=ev(T[a],p);rank+=rankins(x,bb);dr+=rankins(x,all);}if(rank<(d==4?2:1))return;sum+=rank;if(36-sum+6-(7-p)*(d==4?2:1)<minB)return;}
 int B=36-sum+dr;if(B<minB)return;
 passed++;cout<<B;for(int a=0;a<d;a++)cout<<' '<<T[a];cout<<'\n';
}
void fill(int k,int i,int j){if(i==k){visit(k);return;}if(j==nb){fill(k,i+1,i+1==k?nb:piv[i+1]+1);return;}bool isp=false;for(int a=0;a<k;a++)if(piv[a]==j)isp=true;fill(k,i,j+1);if(!isp){r[i]^=1<<j;fill(k,i,j+1);r[i]^=1<<j;}}
void choose(int k,int i,int start){if(i==k){for(int a=0;a<k;a++)r[a]=1<<piv[a];if(k)fill(k,0,piv[0]+1);else visit(0);return;}for(int p=start;p<=nb-(k-i);p++){piv[i]=p;choose(k,i+1,p+1);}}
int main(int argc,char**argv){d=atoi(argv[1]);minB=argc>2?atoi(argv[2]):(d==4?24:25);int n=0;Q.resize(d);int os;
 while(cin>>Q[0]){for(int j=1;j<d;j++)cin>>Q[j];cin>>os;n++;int qc[12]={},qr=0;for(int j=0;j<3;j++){int x=0;for(int i=0;i<3;i++)for(int a=0;a<d;a++)x|=((Q[a]>>(3*j+i))&1)<<(d*i+a);qr+=rankins(x,qc);}if(qr<2)continue;
 H.clear();for(int i=0;i<3*d;i++)if(!qc[i])H.push_back(1<<i);nb=H.size();long long prev=passed;for(int k=0;k<=3;k++)choose(k,0,0);cerr<<n<<" models "<<passed-prev<<" total "<<passed<<" tested "<<tested<<"\n";
 }
}
