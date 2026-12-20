#include<bits/stdc++.h>
using namespace std;
using P=unsigned __int128;using U=unsigned long long;using B=array<P,128>;
int ix(P x){U w=x>>64;return w?127-__builtin_clzll(w):63-__builtin_clzll((U)x);}
bool add(B&b,P x){while(x){int k=ix(x);if(!b[k]){b[k]=x;return 1;}x^=b[k];}return 0;}
bool in(const B&b,P x){while(x){int k=ix(x);if(!b[k])return 0;x^=b[k];}return 1;}
P get(){U a,b;cin>>a>>b;return (P(a)<<64)|P(b);}
vector<vector<vector<P>>> Opt;
vector<B>Suf;
vector<P>T(39);
vector<int> choices;
int nodes=0;bool solved=false;
const int CAP=1000000;
bool contains(const B& b){for(P t:T)if(!in(b,t))return false;return true;}
void go(B b,int r,int i){
 if(solved||nodes>=CAP)return;
 ++nodes;
 if(contains(b)){solved=true;cout<<"HIT "<<r;for(int z:choices)cout<<" "<<z;cout<<endl;return;}
 B need=b;int lb=r;for(P t:T)if(add(need,t)&&++lb>64)return;
 if(i==Opt.size())return;
 B tmp=Suf[i];for(P x:b)if(x)add(tmp,x);if(!contains(tmp))return;
 for(int k=0;k<Opt[i].size();k++){
  B q=b;int n=r;for(P x:Opt[i][k])n+=add(q,x);
  if(n>64)continue;choices.push_back(k);go(q,n,i+1);if(solved)return;choices.pop_back();
 }
}
int main(){
 int id,n;while(cin>>id>>n){
  for(P& t:T)t=get();
  Opt.clear();Opt.resize(n);for(auto& O:Opt){
   int k;cin>>k;O.resize(k);
   for(auto& L:O){int z;cin>>z;L.resize(z);for(P& p:L)p=get();}
  }
  Suf.assign(n+1,B{});for(int i=n-1;i>=0;i--){Suf[i]=Suf[i+1];for(auto& l:Opt[i])for(P x:l)add(Suf[i],x);}
  nodes=0;choices.clear();go(B{},0,0);
  cout<<id<<" "<<nodes<<" "<<(solved?"found":nodes<CAP?"complete":"cap")<<endl;if(solved)break;
 }
}
