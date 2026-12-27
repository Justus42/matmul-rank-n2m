#define main cutmain
#include "cuts.cpp"
#undef main
// For an ordinary point choose a complement M to I: all three colors on M,
// only the common color on I. This is a relaxation of the exact color split.
struct CE {VV Y,E;U hyper;};
struct Decomp{array<U,3> sub;};map<int,vector<Decomp>> cache;
vector<Decomp>& decomps(int d){if(cache.count(d))return cache[d];set<U>ss{1};int N=1<<d;for(int k=1;k<N;k++){vector<U> v(ss.begin(),ss.end());for(U m:v)if(!(m>>k&1)){U t=m;for(int j=0;j<N;j++)if(m>>j&1)t|=1ull<<(j^k);ss.insert(t);}}vector<U>S(ss.begin(),ss.end());auto &out=cache[d];for(U a:S)for(U b:S)if((a&b)==1){int k=dim(a)+dim(b);if(k>d)continue;U ab=0;for(int x=0;x<N;x++)if(a>>x&1)for(int y=0;y<N;y++)if(b>>y&1)ab|=1ull<<(x^y);for(U c:S)if(dim(c)==d-k&&(ab&c)==1)out.push_back({{a,b,c}});}return out;}
vector<CE> comps(int p,U L,U i,int c){vector<CE> out;auto bs=maskbasis(L);auto lv=elems(bs);int ix=find(lv.begin(),lv.end(),i)-lv.begin();assert(ix<(int)lv.size());int idx=0;for(auto desc:decomps(bs.size())){idx++;if(!(desc.sub[c]>>ix&1))continue;Big Y,E;for(U l:bs){U x=emb(p,l);Y.add(prod(p,x<<18)^prod(p<<3,x));}for(int j=0;j<3;j++)for(U l:maskbasis(desc.sub[j])){U x=emb(p,lv[l]);int a=j==0?p:j==1?p:p<<3;U b=j==0?x<<18:x|(x<<18);Y.add(prod(a,b));E.add(eps(a,b));}out.push_back({vecs(Y),vecs(E),U(idx)});}return out;}

int main(int argc,char**argv){int nr=atoi(argv[1]),r=atoi(argv[2]),u=nr==17?2:1,epsilon=nr==17?3:4;int depth=atoi(argv[3]);ifstream f(argv[4]);string l;int mark=0,dead=0;long long tests=0;while(getline(f,l)){if(l.empty())continue;mark++;Mark C=parse(l,r,u,epsilon);U I=~0ull;int cost=0,sd=0,ordinary=0;bool valid=true;array<VV,8> Y,E;FSpan F;int sumrank=0;
 for(int p=1;p<8;p++){I&=C.L[p];sd+=dim(C.L[p]);cost+=dim(C.wp[p]);if(C.wp[p]==1)ordinary|=1<<p;Bin W(3);Big YY,EE;FSpan loc;for(U b:localquot(C,p,1)){W.add(ylabel(p,b));putpair(YY,EE,p,b);FV v=evpath(p,b);F.add(v);loc.add(v);}if(W.rank()!=dim(C.wp[p]))valid=false;Y[p]=vecs(YY);E[p]=vecs(EE);sumrank+=loc.rank;}
 if(!valid){dead++;cout<<"MARK "<<mark<<" unreachable 1\n";continue;}int glob=29-u;int req=25+epsilon;
 // Need one unique generic cross-point relation, pure I: requires full local sums saturated,
 // full generic rank glob, difference 1, dim I=1 and full width. Otherwise do not use.
 if(r!=15||sumrank!=req||F.rank!=glob||sumrank-F.rank!=1||dim(I)!=1){cout<<"MARK "<<mark<<" unsupported rank "<<sumrank<<' '<<F.rank<<" I "<<I<<"\n";continue;}
 U i=maskbasis(I)[0];int slack=epsilon-cost;Tester test;test.S=C.S;Rel R=rel(C.T);Bin X(18);for(U t:C.T)X.add(t);for(int j=0;j<3;j++)for(U x:X.ker())test.goals.push_back(target(j,x));for(int a=1;a<64;a++)if(cross(a&7,a>>3))for(U b:elems(local(a,C.T)))if(b){int s=xi(a,b,R);if(binary_search(C.S.begin(),C.S.end(),s))test.OM.push_back({prod(a,b),eps(a,b),s});}
 int supports=0,pass=0,cap=0;long long joins=0;for(int ex=0;ex<256;ex+=2)if(!(ex&~ordinary)&&__builtin_popcount(ex)==min(slack,__builtin_popcount(ordinary))){supports++;vector<int> ps;for(int p=1;p<8;p++)if((ordinary>>p&1)&&!(ex>>p&1))ps.push_back(p);sort(ps.begin(),ps.end(),[&](int a,int b){return make_pair(dim(C.L[a]),a)<make_pair(dim(C.L[b]),b);});while(!ps.empty()&&dim(C.L[ps.back()])>4)ps.pop_back();if((int)ps.size()>depth)ps.resize(depth);
 Big base,be;for(int p=1;p<8;p++)if(find(ps.begin(),ps.end(),p)==ps.end()){add(base,Y[p]);add(be,E[p]);}vector<pair<Big,Big>> suff(ps.size()+1);for(int j=(int)ps.size()-1;j>=0;j--){suff[j]=suff[j+1];add(suff[j].first,Y[ps[j]]);add(suff[j].second,E[ps[j]]);}
 for(int c=0;c<3;c++){vector<vector<CE>> choices;for(int p:ps)choices.push_back(comps(p,C.L[p],i,c));vector<U> ms(ps.size());bool found=false;auto rec=[&](auto&&self,int j,Big YY,Big EE)->void{if(found||cap)return;if(j==(int)ps.size()){found=true;pass++;cout<<"KEEP "<<mark<<" extra "<<ex<<" c "<<c<<" p";for(int p:ps)cout<<' '<<p;cout<<" complements";for(U m:ms)cout<<' '<<m;cout<<"\n";return;}for(auto x:choices[j]){Big A=YY,B=EE;add(A,x.Y);add(B,x.E);Big AA=A,BB=B;add(AA,vecs(suff[j+1].first));add(BB,vecs(suff[j+1].second));joins++;if(test.tests>=30000){cap=1;return;}if(test(AA,BB,u)){ms[j]=x.hyper;self(self,j+1,A,B);}if(found||cap)return;}};rec(rec,0,base,be);if(cap)break;}
 if(cap)break;}
 tests+=test.tests;dead+=!pass&&!cap;cout<<"MARK "<<mark<<" supports "<<supports<<" pass "<<pass<<" CAP "<<cap<<" tests "<<test.tests<<"\n"<<flush;}
 cerr<<"nr "<<nr<<" r "<<r<<" marks "<<mark<<" dead "<<dead<<" tests "<<tests<<"\n";
}
