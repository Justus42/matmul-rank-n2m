#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct Opt {U e[3],k,row;};
struct Basis {U v[64]{},c[64]{};int r=0;
 U ins(U x,U y=0){while(x){int i=63-__builtin_clzll(x);if(!v[i]){v[i]=x;c[i]=y;r++;return 0;}x^=v[i];y^=c[i];}return y;}
};
struct State{
 Basis E,all,aug;int p[42];int d=0;
 State(){iota(p,p+42,0);}
 int root(int i){while(i!=p[i])i=p[i];return i;}
};
bool adjcol(const vector<U>&ad,U todo,U used[3]){
 if(!todo)return true;
 int node=-1,score=-1;
 for(U t=todo;t;t&=t-1){int i=__builtin_ctzll(t);int s=0;for(int c=0;c<3;c++)if(ad[i]&used[c])s++;s=100*s+__builtin_popcountll(ad[i]);if(s>score){score=s;node=i;}}
 for(int c=0;c<3;c++)if(!(ad[node]&used[c])){used[c]^=1ull<<node;if(adjcol(ad,todo^(1ull<<node),used))return true;used[c]^=1ull<<node;}
 return false;
}
bool add(State &s,Opt O){
 int d=s.d;
 int r=s.aug.r;s.aug.ins(O.row);if(s.aug.r==r)return false;
 for(int j=0;j<3;j++){
  int i=3*d+j;U rel=s.E.ins(O.e[j],1ull<<i);s.all.ins(O.e[j]);
  while(rel){int k=__builtin_ctzll(rel);rel&=rel-1;int a=s.root(i),b=s.root(k);s.p[b]=a;}
 }
 s.all.ins(O.k);s.d++;
 if(s.E.r>25||s.all.r-s.E.r!=s.d)return false;
 vector<U>ad(42);U todo=0;
 for(int t=0;t<s.d;t++){int a=s.root(3*t),b=s.root(3*t+1),c=s.root(3*t+2);if(a==b||a==c||b==c)return false;ad[a]|=(1ull<<b)|(1ull<<c);ad[b]|=(1ull<<a)|(1ull<<c);ad[c]|=(1ull<<a)|(1ull<<b);todo|=(1ull<<a)|(1ull<<b)|(1ull<<c);}
 U used[3]={};return adjcol(ad,todo,used);
}
vector<Opt>O;U nodes=0;bool hit=false;vector<int>curr;
void rec(State s,int i){
 nodes++;
 if(s.d==14){hit=true;return;}
 if(hit||O.size()-i<14-s.d)return;
 for(int j=i;j<=(int)O.size()-(14-s.d);j++){
  State t=s;if(!add(t,O[j]))continue;
  curr.push_back(j);rec(t,j+1);if(hit)return;curr.pop_back();
 }
}
int main(){ifstream f("options4.txt");int n,idx=0;long long total=0;int hits=0;
 while(f>>n){vector<int>Q(n);for(int &x:Q)f>>x;int l;f>>l;O.resize(l);for(auto &o:O)f>>o.e[0]>>o.e[1]>>o.e[2]>>o.k>>o.row;
 // order by line not strictly necessary for coverage
 nodes=0;hit=false;curr.clear();rec(State(),0);total+=nodes;hits+=hit;
 cout<<++idx<<" n "<<n<<" options "<<l<<" nodes "<<nodes<<" hit "<<hit;
 if(hit){cout<<" Q";for(int q:Q)cout<<" "<<q;cout<<" I";for(int j:curr)cout<<" "<<j;}cout<<endl;
 }
 cout<<"TOTAL "<<idx<<" nodes "<<total<<" hits "<<hits<<endl;
}
