#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
int tn(int p,int k){int t=0;for(int j=0;j<3;j++)if(p>>j&1)t^=k<<(2*j);return t;}
vector<int> span(const vector<int>& a){vector<int>s{0};for(int v:a){int m=s.size();for(int i=0;i<m;i++)s.push_back(s[i]^v);sort(s.begin(),s.end());s.erase(unique(s.begin(),s.end()),s.end());}return s;}
int rk(const vector<int>& a){int b[18]={},n=0;for(int v:a)while(v){int j=31-__builtin_clz(v);if(b[j])v^=b[j];else{b[j]=v;n++;break;}}return n;}
bool contains(const vector<int>& a,int v){return binary_search(a.begin(),a.end(),v);}
struct O{array<int,4>rep;int elig;int mask;};
int maskpoint(int P,int t){return 1<<(3*(P-1)+(t-1));}
int getmask(int P,int Q,const vector<int>& B,const array<int,4>& rep,int elig){
 int M[8]={};
 M[P]|=1<<1;M[Q]|=1<<2;
 for(int R=1;R<=7;R++)for(int t=1;t<=3;t++)if(elig>>t&1){
  for(int k=1;k<=3;k++)if(contains(B,rep[t]^tn(R,k))){M[R]|=1<<t;break;}
 }
 int out=0;
 for(int R=1;R<=7;R++){if(__builtin_popcount((unsigned)M[R])>=2)M[R]=14;for(int t=1;t<=3;t++)if(M[R]>>t&1)out|=maskpoint(R,t);}
 return out;
}
vector<O> opts(int P,int Q,const vector<int>& B,bool high){
 if(high)return {{{0,0,0,0},1,(1<<21)-1}};
 vector<O> out;set<array<int,6>> seen;
 auto add=[&](array<int,4>r,int elig){
  for(int t=1;t<=3;t++)if((elig>>t&1)&&contains(B,r[t]))return;
  // Canonical representative in coset B for each eligible label.
  for(int t=1;t<=3;t++)if(elig>>t&1){int m=r[t];for(int b:B)m=min(m,r[t]^b);r[t]=m;}
  int mask=getmask(P,Q,B,r,elig);
  array<int,6> id{r[0],r[1],r[2],r[3],elig,mask};
  if(seen.insert(id).second)out.push_back({r,elig,mask});
 };
 add({0,0,0,0},1);
 if(P==Q){
  for(int t=1;t<=3;t++)for(int k=1;k<=3;k++){array<int,4>r{};r[t]=tn(P,k);add(r,1|(1<<t));}
 }else{
  for(int k=1;k<=3;k++){add({0,tn(P,k),0,0},3);add({0,0,tn(Q,k),0},5);}
 }
 for(int a=1;a<=3;a++)for(int b=1;b<=3;b++)add({0,tn(P,a),tn(Q,b),tn(P,a)^tn(Q,b)},15);
 return out;
}
// enumerate exact pure K assignments, one possible slot for each nonzero k;
// impose closure under addition at a slot.
void run(int P,int Q,int high){
 set<array<int,3>> masks;
 long long patterns=0,tuples=0,pass=0;
 for(int x=0;x<22;x++)for(int y=0;y<22;y++)for(int z=0;z<22;z++){
   int s[4]={0,x,y,z}; bool ok=true;
   for(int a=1;a<=3;a++)for(int b=a+1;b<=3;b++)if(s[a]&&s[a]==s[b]&&s[a^b]!=s[a])ok=false;
   if(!ok)continue;
   vector<int> g[3];vector<int> pure;
   for(int k=1;k<=3;k++)if(s[k]){
      int c=(s[k]-1)/7,p=(s[k]-1)%7+1;int v=tn(p,k);
      g[c].push_back(v);pure.push_back(v<<(6*c));
   }
   int br=rk(pure); if(br>3)continue;
   vector<int>B[3];vector<O> os[3];
   for(int c=0;c<3;c++){B[c]=span(g[c]);os[c]=opts(P,Q,B[c],c==high);}
   patterns++;
   for(auto &a:os[0])for(auto &b:os[1])for(auto &d:os[2]){
     tuples++;
     vector<int> v=pure;
     for(int t0=0;t0<4;t0++)if(a.elig>>t0&1)for(int t1=0;t1<4;t1++)if(b.elig>>t1&1){
        int t2=t0^t1;if(!(d.elig>>t2&1))continue;
        v.push_back(a.rep[t0]^(b.rep[t1]<<6)^(d.rep[t2]<<12));
     }
     if(rk(v)>3)continue;
     auto vv=span(v);bool good=true;
     // Exact f1 test on this necessary V_K subspace.
     for(int k=1;k<=3;k++){int n=0;for(int w:vv){bool yes=true;for(int c=0;c<3;c++){
          int t=(w>>(6*c))&63;
          bool found=false;for(int p=0;p<8;p++)if(t==tn(p,k)){found=true;break;}
          if(!found){yes=false;break;}
       } if(yes)n++;}if(n>2){good=false;break;}}
     if(!good)continue;
     pass++; masks.insert({a.mask,b.mask,d.mask});
   }
 }
 cerr<<P<<" "<<Q<<" high="<<high<<" pure "<<patterns<<" tuples "<<tuples<<" pass "<<pass<<" masks "<<masks.size()<<"\n";
 for(auto m:masks)cout<<P<<" "<<Q<<" "<<high<<" "<<m[0]<<" "<<m[1]<<" "<<m[2]<<"\n";
}
int main(){for(int Q=1;Q<=2;Q++)for(int h:{-1,2})run(1,Q,h);}
