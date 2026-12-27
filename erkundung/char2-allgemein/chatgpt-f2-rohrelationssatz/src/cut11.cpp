#include "base.h"
int main(int argc,char**argv){int nr=atoi(argv[1]),r=atoi(argv[2]),mode=atoi(argv[3]),u=nr==17?2:1,epsilon=nr==17?3:4;ifstream f(argv[4]);string line;int mark=0;long long nAll=0,nRel=0,nTest=0,nKeep=0;int Bwant=r==15?25:24;
 while(getline(f,line)){if(line.empty())continue;mark++;Mark C=parse(line,r,u,epsilon);U I=~0ull;int sum=0,cost=0;for(int p=1;p<8;p++){I&=C.L[p];sum+=dim(C.L[p]);cost+=dim(C.wp[p]);}assert(sum-dim(I)==C.B&&cost<=epsilon);int loss=sum-Bwant;bool reachable=true;for(int p=1;p<8;p++){Bin W(3);for(U b:C.right[p]){}for(U b:localquot(C,p,1))W.add(ylabel(p,b));if(W.rank()!=dim(C.wp[p]))reachable=false;}if(!reachable){cout<<"MARK "<<mark<<" unreachable 1\n";continue;}
 if(r!=15){cout<<"mark "<<mark<<" held-width14\n";continue;} // only full-width actual block count used here
 Tester test;test.S=C.S;Rel R=rel(C.T);Bin X(18);for(U t:C.T)X.add(t);for(int i=0;i<3;i++)for(U x:X.ker())test.goals.push_back(target(i,x));
 for(int a=1;a<64;a++)if(cross(a&7,a>>3))for(U b:elems(local(a,C.T)))if(b){int s=xi(a,b,R);if(binary_search(C.S.begin(),C.S.end(),s))test.OM.push_back({prod(a,b),eps(a,b),s});}
 array<FSpan,8> others;FSpan full;for(int p=1;p<8;p++)for(U b:localquot(C,p,1)){FV v=evpath(p,b);full.add(v);for(int q=1;q<8;q++)if(q!=p)others[q].add(v);}assert(full.rank>=29-u);int global=29-u;
 // All input Nr17/B26 and Nr17/B25 may have full rank > actual; in that case
 // local substitution only needs >= global, not equality (actual rank checked terminal).
 int slack=epsilon-cost; array<U,8> choice{};array<int,8> es{};long long cuts=0,localconfigs=0,rankpass=0,signpass=0,pricepass=0;set<vector<V>> seen;bool cap=false;long long LIMIT=300000;array<map<pair<U,int>,vector<Local>>,8> optcache;
 auto eval=[&](){cuts++;array<const vector<Local>*,8> opt;for(int p=1;p<8;p++){auto key=make_pair(choice[p],es[p]);if(!optcache[p].count(key))optcache[p][key]=options(C,p,choice[p],es[p],mode==0,others[p],global);opt[p]=&optcache[p][key];if(opt[p]->empty())return;}array<vector<U>,8> rs;auto go=[&](auto&&self,int p,Big Y,Big E,int sr,FSpan paths)->void{if(cap)return;if(p==8){localconfigs++;if(paths.rank!=global)return;if(sr<=E.rank)return; // at least one cross-point raw relation required
  rankpass++;if(Y.rank-E.rank<26)return;pricepass++;vector<V> key=vecs(Y); // exact Y determines raw E (and hence signature test)
  seen.insert(key);if(mode==3||test(Y,E,u)){signpass++;cout<<"KEEP "<<mark<<" cut";for(int k=1;k<8;k++)cout<<' '<<choice[k];cout<<" exc";for(int k=1;k<8;k++)cout<<' '<<es[k];cout<<" rank "<<sr<<' '<<E.rank<<" reps";for(int k=1;k<8;k++){cout<<" |";for(U b:rs[k])cout<<' '<<b;}cout<<"\n";}
  if(test.tests>=LIMIT)cap=true;return;}
 for(auto &o:*opt[p]){rs[p]=o.reps;Big YY=Y,EE=E;add(YY,o.Y);add(EE,o.E);FSpan pp=paths;for(auto v:o.paths)pp.add(v);self(self,p+1,YY,EE,sr+o.E.size(),pp);if(cap)return;}};go(go,1,Big{},Big{},0,FSpan{});};
 auto alloc=[&](auto&&self,int p,int s)->void{if(cap)return;if(p==8){if(!s)eval();return;}for(int k=0;k<=s;k++){es[p]=dim(C.wp[p])+k;self(self,p+1,s-k);if(cap)return;}};
 auto rec=[&](auto&&self,int p,int d,U inter)->void{if(cap)return;if(p==8){if(!d&&inter==1)alloc(alloc,1,slack);return;}for(int z=0;z<=min(d,dim(C.L[p]));z++)for(U L:subspaces(C.L[p],z)){choice[p]=L;self(self,p+1,d-z,inter&L);if(cap)return;}};
 rec(rec,1,loss,~0ull);cout<<"MARK "<<mark<<" cuts "<<cuts<<" local "<<localconfigs<<" rank "<<rankpass<<" price "<<pricepass<<" unique "<<seen.size()<<" sign "<<signpass<<" tests "<<test.tests<<" CAP "<<cap<<"\n"<<flush;nAll+=localconfigs;nRel+=rankpass;nTest+=test.tests;nKeep+=signpass;
 }
 cerr<<"nr "<<nr<<" r "<<r<<" marks "<<mark<<" local "<<nAll<<" rank "<<nRel<<" tests "<<nTest<<" kept "<<nKeep<<"\n";
 return 0;
}
