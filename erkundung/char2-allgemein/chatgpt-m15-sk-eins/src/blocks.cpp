#define COARSE_AS_LIBRARY
#include "coarse.cpp"
struct Choice{int p,w;vector<vector<pair<int,U>>>tags;};
Big PY,PE;
void setupPure(){PY=Big{};PE=Big{};for(int a=1;a<64;a++)if(!rank2(a))for(U b:allowed(a,B<21>{})){PY.add(prod(a,b));PE.add(raw(a,b));}assert(PY.r==100&&PE.r==75);}
int pa(int p,int k){return (k&1?p:0)|(k&2?p<<3:0);}
vector<Choice> choices(U P,U Q,bool quad){vector<Choice>out;
 for(int p=1;p<8;p++){array<map<int,U>,3>M;for(int k=1;k<=3;k++){int a=pa(p,k);B<21>S;S.add(pm(Q,k));if(!quad)S.add(pm(P,k));map<U,int>D;D[0]=0;if(quad)D[pm(Q,k)]=1;else{D[pm(P,k)]=1;D[pm(Q,k)]=2;D[pm(P,k)^pm(Q,k)]=3;}
 map<int,pair<int,U>>B;for(U b:allowed(a,S)){int w=0;for(int i=0;i<3;i++){U x=0;for(int j=0;j<30;j++)if(b>>j&1)x^=Wmap[a*3+i][j];assert(D.count(x));w|=D[x]<<(2*i);}U x=b;while(w){int j=lead(w);if(B.count(j)){w^=B[j].first;x^=B[j].second;}else{B[j]={w,x};break;}}}
 M[k-1][0]=0;for(auto [_,wx]:B){auto old=M[k-1];for(auto [w,b]:old)M[k-1][w^wx.first]=b^wx.second;}}
 set<int>ws;for(auto&Z:M)for(auto[w,b]:Z)if(w)ws.insert(w);for(int w:ws){Choice c{p,w,{}};for(int k=1;k<=3;k++)if(M[k-1].count(w))c.tags.push_back({{pa(p,k),M[k-1][w]}});
 if(M[0].count(w)&&M[1].count(w)&&M[2].count(w)){Bit s=bx(bx(prod(pa(p,1),M[0][w]),prod(pa(p,2),M[1][w])),prod(pa(p,3),M[2][w]));if(PY.has(s))c.tags.push_back({{pa(p,1),M[0][w]},{pa(p,2),M[1][w]}});}
 out.push_back(c);}}
 return out;}
struct Stat{long long marks=0,raw=0;int result=0;vector<pair<int,int>>hit;};
Stat blocks(U P,U Q,bool quad,int u){auto L=relation(P,Q);assert(!L.empty());array<array<int,15>,3>Xi{};for(int i=0;i<3;i++)for(int k=0;k<15;k++)for(int j=0;j<6;j++)if(__builtin_parity(T[j][i]&(X[k]>>(7*i)&127)))Xi[i][k]^=L[j];B<21>S;S.add(P);S.add(Q);S.add(Q<<1);if(!quad)S.add(P<<1);vector<Op>O;Big full=PY;
 for(int a=1;a<64;a++)if(rank2(a)){auto BB=allowed(a,S);vector<int>vs;for(U b:BB){int v=xival(a,b,Xi);assert(v>=0&&v<512);if(quad)v|=kzero(P,Q,a,b)<<9;vs.push_back(v);}if(u==1){array<U,12>eq{};for(int j=0;j<(int)vs.size();j++)for(int k=1;k<12;k++)if(vs[j]>>k&1)eq[k]|=1u<<j;B<30>g;for(U x:eq)g.add(x);vector<U>newB;vector<int>newV;for(U x:g.ker())if((x>>BB.size())==0){U b=0;int v=0;for(int j=0;j<(int)BB.size();j++)if(x>>j&1){b^=BB[j];v^=vs[j];}newB.push_back(b);newV.push_back(v);}BB=newB;vs=newV;}
 for(int k=0;k<(int)BB.size();k++){auto v=prod(a,BB[k]);put(v,vs[k],180);full.add(v);}O.push_back({a,BB,vs});}
 auto tg=targs();Big tgR;for(auto x:tg)tgR.add(reduce(x,full));auto tgV=vectors(tgR);auto ch=choices(P,Q,quad);int eps=4-u;vector<pair<int,U>> current;vector<pair<int,int>> marks;Stat st;
 function<void(int,B<6>)> dfs=[&](int pos,B<6>W){if(st.result)return;if((int)marks.size()==eps){if(++st.marks>(CONT?15000:5000)){st.result=2;return;}Big small;for(auto [a,b]:current)small.add(reduce(prod(a,b),full));for(auto x:tgV)if(!small.has(x))return;st.raw++;Big Y=PY,EY=PE;for(auto [a,b]:current){Y.add(prod(a,b));EY.add(raw(a,b));}int s=sigtest(Y,EY,O,u,tg,quad);if(s){st.result=s;st.hit=marks;}return;}for(int i=pos;i<(int)ch.size();i++){if(!W.red(ch[i].w))continue;B<6>W2=W;W2.add(ch[i].w);for(int j=0;j<(int)ch[i].tags.size();j++){auto&v=ch[i].tags[j];marks.push_back({i,j});current.insert(current.end(),v.begin(),v.end());dfs(i+1,W2);current.resize(current.size()-v.size());marks.pop_back();if(st.result)return;}}};dfs(0,B<6>{});return st;}
int blocks_run(int argc,char**argv){string mode=argv[1];bool quad=mode=="Q";ifstream f("input/tables.txt"),g(mode+"coarse-rest.txt");ofstream out(mode+"blocks-rest.txt");int r;U P,Q;int u,s;g>>r>>P>>Q>>u>>s;for(int rep=0;rep<11;rep++){for(auto&t:T){U z;f>>z;for(int h=0;h<3;h++)t[h]=(z>>(7*h))&127;}setup();setupPure();map<pair<int,int>,long long>cnt;long long marks=0,raws=0;while(g&&r==rep){auto z=blocks(P,Q,quad,u);cnt[{u,z.result}]++;marks+=z.marks;raws+=z.raw;if(z.result){out<<r<<' '<<P<<' '<<Q<<' '<<u<<' '<<z.result<<' '<<z.marks<<' '<<z.raw;for(auto [i,j]:z.hit)out<<' '<<i<<' '<<j;out<<'\n';}g>>r>>P>>Q>>u>>s;}cout<<rep<<" marks "<<marks<<" raw "<<raws;for(auto [k,v]:cnt)cout<<" ("<<k.first<<','<<k.second<<")="<<v;cout<<endl;}return 0;}
#ifndef BLOCKS_AS_LIBRARY
int main(int argc,char**argv){return blocks_run(argc,argv);}
#endif
