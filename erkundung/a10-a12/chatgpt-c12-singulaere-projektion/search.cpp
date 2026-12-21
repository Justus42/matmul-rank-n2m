#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Basis {
 U row[48]={}; int n=0;
 U reduce(U x)const{
   for(int i=47;i>=0;i--) if(x>>i&1)x^=row[i];
   return x;
 }
 bool add(U x){
   while(x){
     int i=63-__builtin_clzll(x);
     if(!row[i]){row[i]=x;n++;return true;}
     x^=row[i];
   }
   return false;
 }
};
int applyM(int m,int p){
 int x=0;
 for(int i=0;i<3;i++)if(p>>i&1)x^=m>>(3*i);
 return x&7;
}
int cross(int a,int b){
 return ((a&1)*((b>>1&1)*4+(b>>2)*2)) ^
 ((a>>1&1)*((b&1)*4+(b>>2))) ^ ((a>>2)*((b&1)*2+(b>>1&1)));
}
int det(int a,int b,int c){return __builtin_parity(cross(a,b)&c);}
bool regular(int a,int b,int c){
 int f=0,m[]={a,b,c};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
 f^=det(m[i]&7,m[j]>>3&7,m[k]>>6)<<(i+j+k);
 return f;
}
bool ranktwo(int a,int b,int c){
 if(regular(a,b,c))return false;
 int m[]={a,b,c};
 for(int j=0;j<3;j++)for(int k=j+1;k<3;k++){
   int pol[5]={};
   for(int i=0;i<3;i++)for(int l=0;l<3;l++)pol[i+l]^=cross((m[i]>>(3*j))&7,(m[l]>>(3*k))&7);
   for(auto x:pol)if(x)return true;
 }
 return false;
}
U outer(int p,U x){
 return (p&1?x:0)^(p&2?x<<15:0)^(p&4?x<<30:0);
}
int point(int p,int x){return (p&1?x:0)^(p&2?x<<5:0)^(p&4?x<<10:0);}
int M[32],N,h;
struct Frame {int a,b,d;};
vector<Frame> frames[2][64];
struct Test {int e,f,g;};
vector<Test> tests[2];
void prepare(){
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
   frames[0][cross(a,b)].push_back({a,b,0});
   for(int d=1;d<8;d++)frames[1][cross(a,d)+8*cross(b,d)].push_back({a,b,d});
 }
 for(int e:{0,1})for(int f=1;f<(e?64:8);f++)for(int g=f+1;g<(e?64:8);g++)if(g<(f^g)){
   if(e && !(cross(f&7,g&7)|cross(f>>3,g>>3)|(cross(f&7,g>>3)^cross(f>>3,g&7))))continue;
   // A common linear factor would contradict primitivity.
   if(e && ((!(f&7)&&!(g&7))||(!(f>>3)&&!(g>>3))||((f&7)==(f>>3)&&(g&7)==(g>>3))))continue;
   tests[e].push_back({e,f,g});
 }
}
long long spaces,reg[2],trials[2],pass[2],compatible[2];
Basis B,freeRows;
struct Item {array<U,3> path; U value;};
void test(int e,int x,int y,int z){
 reg[e]++;
 vector<Item> options[64];
 for(int f=1;f<(e?64:8);f++)for(auto [a,b,d]:frames[e][f]){
   int q0=e?point(d,x):point(b,x);
   int p0=e?point(d,y):point(b,y)^point(a,z);
   for(int t=0;t<N;t++){
     int q=q0^point(a,t),p=p0^point(b,t);
     auto ok=[](int w){return !(applyM(M[w&31],1)^applyM(M[w>>5&31],2)^applyM(M[w>>10],4));};
     if(!ok(q)||!ok(p))continue;
     options[f].push_back({{B.reduce(outer(a,q)),B.reduce(outer(b,p)),B.reduce(outer(a^b,q^p))},freeRows.reduce(outer(a,p))});
     break;
   }
 }
 for(auto [unused,f,g]:tests[e]){
   int ids[]={f,g,f^g};
   Basis all;
   int target=9*h-9-freeRows.n+2;
   for(int i=0;i<3;i++)for(auto &u:options[ids[i]])all.add(u.value^(U(i+1)<<45));
   trials[e]++;
   if(all.n<target)continue;
   pass[e]++;
   bool possible=false;
   for(int i=0;i<3;i++)for(auto &u:options[ids[i]])for(auto &v:options[ids[(i+1)%3]]){
     Basis sub;
     for(int j=0;j<3;j++)for(auto &w:options[ids[(i+j)%3]]){
       bool match=true;
       for(int k=0;k<3;k++)match&=w.path[k]==((j!=1?u.path[k]:0)^(j!=0?v.path[k]:0));
       if(match)sub.add(w.value^(U(j+1)<<45));
     }
     if(sub.n>=target)possible=true;
   }
   if(possible){
     compatible[e]++;
     cout<<"survivor "<<h<<" "<<e<<" "<<M[x]<<" "<<M[y]<<" "<<M[z]<<" "<<f<<" "<<g<<" need "<<target<<" space "<<spaces<<endl;
   }
 }
}
void search(){
 B={}; Basis X;
 int sum=0;
 for(int p=1;p<8;p++){
   Basis D;
   for(int t=1;t<N;t++)if(!applyM(M[t],p)){
     D.add(t);X.add(point(p,t));B.add(outer(p,point(p,t)));
   }
   sum+=D.n+5-h;
 }
 if(sum<21||X.n!=3*h-3)return;
 spaces++;
 freeRows=B;
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int t=1;t<N;t++)if(!(applyM(M[t],a)|applyM(M[t],b)))freeRows.add(outer(a,point(b,t)));
 cout<<"space "<<spaces<<" h "<<h<<" sum "<<sum<<" need "<<9*h-9-freeRows.n+2<<" matrices";
 for(int i=1;i<N;i*=2)cout<<" "<<M[i];
 cout<<endl;
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){
   if(ranktwo(M[x],M[y],0))test(1,x,y,0);
   for(int z=0;z<N;z++)if(ranktwo(M[x],M[y],M[z]))test(0,x,y,z);
 }
}
int movesM[4][512];
U key(int *a,int length){
 int rows[9]={};
 for(int i=0;i<length;i++){
   int v=a[i];
   while(v){
     int j=31-__builtin_clz(v);
     if(!rows[j]){rows[j]=v;break;}
     v^=rows[j];
   }
 }
 U k=0;
 for(int i=0;i<9;i++)if(rows[i]){
   for(int j=i+1;j<9;j++)if(rows[j]>>i&1)rows[j]^=rows[i];
   k=(k<<9)|rows[i];
 }
 return k;
}
int main(){
 prepare();
 for(int m=0;m<512;m++){
   movesM[0][m]=((m<<3)|(m>>6))&511;
   movesM[1][m]=m^((m&7)<<3);
   movesM[2][m]=((m&219)<<1)|((m&292)>>2);
   movesM[3][m]=m^((m&73)<<1);
 }
 vector<U> prev={0};
 for(h=1;h<=5;h++){
   N=1<<h;
   unordered_set<U> seen;
   vector<U> reps;
   for(U r:prev)for(int m=1;m<512;m++){
     int a[5]={m};
     for(int i=1;i<h;i++)a[i]=(r>>(9*(i-1)))&511;
     U k=key(a,h);
     if(!(k>>(9*(h-1)))||!seen.insert(k).second)continue;
     reps.push_back(k);
     vector<U> orbit={k};
     for(size_t j=0;j<orbit.size();j++)for(auto &move:movesM){
       for(int i=0;i<h;i++)a[i]=move[(orbit[j]>>(9*i))&511];
       U next=key(a,h);
       if(seen.insert(next).second)orbit.push_back(next);
     }
     if(h==1)continue;
     for(int i=1;i<N;i++)M[i]=M[i&(i-1)]^((k>>(9*__builtin_ctz(i)))&511);
     search();
   }
   cout<<"h "<<h<<" spaces "<<seen.size()<<" orbits "<<reps.size()<<endl;
   prev=reps;
 }
 for(int e:{0,1})cout<<"e "<<e<<" regular "<<reg[e]<<" trials "<<trials[e]<<" rank "<<pass[e]<<" compatible "<<compatible[e]<<endl;
}

