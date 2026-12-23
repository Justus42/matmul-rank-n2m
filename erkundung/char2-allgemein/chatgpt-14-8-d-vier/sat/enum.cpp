#include <bits/stdc++.h>
using namespace std; using U=__uint128_t;
U readu(istream &f){string s;f>>s;U x=0;for(char c:s)x=x*10+(c-'0');return x;}
const U MASK=((U)0x5555555555555555ULL<<64)|0x5555555555555555ULL;
U mul(int a,U x){U b=(x>>1)&MASK,c=x&MASK;return ((a&1)?x:0)^((a&2)?(b|((b^c)<<1)):0);}
int par(U x){return __builtin_parityll((uint64_t)x)^__builtin_parityll((uint64_t)(x>>64));}
int dot(U f,U x){return par(f&x)+2*par(f&(x>>1));}
int inv[]={0,1,3,2};
int add(vector<int>&b,int x){for(int i=4;i>=0;i--)if(int v=(x>>(2*i))&3){if(b[i])x^=(int)mul(v,b[i]);else{b[i]=mul(inv[v],x);return 1;}}return 0;}
vector<int> canon(vector<int>b){for(int i=0;i<5;i++)if(b[i])for(int j=i+1;j<5;j++)if(b[j])b[j]^=mul((b[j]>>(2*i))&3,b[i]);return b;}
int pack(int x){int a=0;for(int i=0;i<5;i++)if(x>>i&1)a|=1<<(2*i);return a;}
U forms[7][2][5];
struct ArrHash{size_t operator()(const array<uint32_t,7>&x)const{size_t s=0;for(auto a:x)s=(s*1000003)^a;return s;}};
unordered_set<array<uint32_t,7>,ArrHash> patterns;
struct UHash{size_t operator()(U x)const{return (uint64_t)x^(size_t)((uint64_t)(x>>64)*1000000007);}};
unordered_set<U,UHash> visited;
long long nums[27]={};
void test(U x){
 int i=(x>>64)?(127-__builtin_clzll((uint64_t)(x>>64)))/2:(63-__builtin_clzll((uint64_t)x))/2; x=mul(inv[(x>>(2*i))&3],x); if(!visited.insert(x).second)return;
 int loss=0; vector<int> all(5);array<uint32_t,7> out{};
 for(int p=0;p<7;p++){
  vector<int>b(5);add(b,pack(p+1));
  for(int j=0;j<2;j++){int r=0;for(int i=0;i<5;i++)r|=dot(forms[p][j][i],x)<<(2*i);loss+=add(b,r);}
  if(loss>5)return;
  b=canon(b);uint32_t key=0;int ct=0;
  for(int a:b)if(a){add(all,a);key|=uint32_t(a)<<(ct++*10);}
  out[p]=key;
 }
 int I=5-count_if(all.begin(),all.end(),[](int a){return a;});
 int B=28-loss-I;
 nums[B]++;
 if(B>=23)patterns.insert(out);
}
int main(){
 ifstream f("forms.txt");for(auto &p:forms)for(auto &v:p)for(auto &l:v)l=readu(f);
 ifstream s("cells.txt");int d,k=0;while(s>>d){vector<U>b(d);for(U &x:b)x=readu(s);
  // bases have pivot 1, projective representatives by last nonzero coeff 1
  vector<U> vs{0};
  for(U x:b){int n=vs.size();for(int i=0;i<n;i++)test(vs[i]^x);
   for(int a=1;a<4;a++)for(int i=0;i<n;i++)vs.push_back(vs[i]^mul(a,x));}
  if(++k%1000==0)cerr<<k<<" visited "<<visited.size()<<" patterns "<<patterns.size()<<endl;
 }
 cout<<"unique projective "<<visited.size()<<"\n";
 for(int i=0;i<27;i++)if(nums[i])cout<<i<<" "<<nums[i]<<"\n";
 cout<<"patterns "<<patterns.size()<<"\n";
 ofstream o("patterns.txt");vector<array<uint32_t,7>> v(patterns.begin(),patterns.end());sort(v.begin(),v.end());
 for(auto a:v){for(auto x:a)o<<x<<" ";o<<"\n";} return 0;
}
