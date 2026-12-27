struct Model {int g,e,t;vector<array<int,3>> slots;vector<int>db;};
vector<Model> models;vector<int> modlist[1024];vector<Scalar::Graph> graphs;
map<int,int> graphmap;
int ep(int v){int x=0;for(int a=0;a<3;a++)if(__builtin_parity(v>>(5*a)&3))x|=1<<a;return x;}
int proj(int v){int x=0;for(int a=0;a<3;a++)if(v>>(5*a+1)&1)x|=1<<a;return x;}
int tc(int t,int def){if(def==4)return 0;if(def&&(t&(1<<(31-__builtin_clz(def)))))t^=def;return t;}
void initModels(){
 ifstream f("symkeys.txt");int m,id,n0;
 while(f>>m){assert(m==1);Scalar::Graph G;f>>G.id;G.e=0;
 for(int i=0;i<6;i++){int x;f>>x;int e=ep(x);assert(!e||e==4);G.e|=(!!e)<<i;G.nat[i]=proj(x);}
 f>>n0;for(int j=0;j<n0;j++){int c;f>>c;for(int p=1;p<8;p++){int pp,x,t;f>>pp>>x>>t;assert(pp==p);if(x||t){int e=ep(x);assert(!e||e==4);G.rows.push_back({c,p,proj(x),e,t});}}}
 f>>n0;for(int j=0;j<n0;j++){int key,p,q,t,u,x,y,z;f>>key>>p>>q>>t>>u>>x>>y>>z;int alpha=-1;for(int a=0;a<2;a++){int E=ep(x)^(a*p),F=ep(y)^(a*q);if((!E||E==4)&&(!F||F==4)){assert(alpha<0);alpha=a;}}assert(alpha>=0);
 G.e|=(!!(ep(x)^(alpha*p)))<<(6+2*j);G.e|=(!!(ep(y)^(alpha*q)))<<(7+2*j);G.keys.push_back({p,q,t,u,proj(x),proj(y)});}
 graphmap[G.id]=graphs.size();graphs.push_back(G);
 }
 ifstream f2("models.txt");int s,ns;
 while(f2>>s>>ns){Model m;m.g=graphmap.at(shapes[s][1]);m.slots.resize(ns);for(auto&v:m.slots)for(int&x:v)f2>>x;int k;f2>>m.e>>m.t>>k;m.db.resize(k);for(int&x:m.db)f2>>x;assert(m.e==graphs[m.g].e);modlist[s].push_back(models.size());models.push_back(m);}
}
long long tested=0,positive=0,large=0,rawleaves=0,rawtrials=0,rawlocal=0,rawsys=0;
unordered_map<U,bool> memo;
bool scalarModel(U ori,int mi,int h,int def){
 U key=ori|(U(mi)<<42)|(U(def)<<59)|(U(h)<<62);
 auto it=memo.find(key);if(it!=memo.end())return it->second;
 tested++;auto&m=models[mi];auto&g=graphs[m.g];using namespace Scalar;
 B W0;array<B,3>C0;B Base0;set<pair<int,int>>gs;
 for(int i=0;i<42;i++)if(ori>>i&1){int p=pn[i][0],q=pn[i][1],x=p|(tc(1,def)<<3),y=q|(tc(2,def)<<3);W0.add(x);W0.add(y);Base0.add(prod(p,q,x,y));gs.insert({0,p});gs.insert({1,q});gs.insert({2,p^q});}
 B er;for(V w:W0.b)if(w)er.add(w&7);
 if(er.r<(m.slots.size()==4?2:3))return memo[key]=false;
 for(auto[c,p]:gs){int x=p|(tc(c+1,def)<<3);pure(Base0,c,p,x);C0[c].add(tn(p,x));}
 vector<int> order;int first=-1,second=-1;
 for(int i=0;i<(int)m.slots.size();i++)if(m.slots[i][1]){first=i;break;}assert(first>=0);order.push_back(first);
 if(m.slots.size()==4){int a=m.slots[first][1]+2*m.slots[first][2];for(int i=0;i<4;i++){int b=m.slots[i][1]+2*m.slots[i][2];if(b&&a!=b){second=i;break;}}assert(second>=0);order.push_back(second);}
 for(int i=0;i<(int)m.slots.size();i++)if(i!=first&&i!=second)order.push_back(i);
 function<bool(int,B,array<B,3>,B)> rec=[&](int i,B W,array<B,3>C,B Base){
  if(i==(int)order.size()){B E;for(V w:W.b)if(w)E.add(w&7);if(E.r!=3)return false;int st=status(g,W,C,Base,0,h,def,m.t,m.db);if(st>=3){positive++;large+=st==4;return true;}return false;}
  int k=order[i],c=m.slots[k][0]/7,p=m.slots[k][0]%7+1,eta=m.slots[k][1],d=m.slots[k][2];bool anchor=(k==first||k==second);
  for(int a=0;a<2;a++)for(int t=0;t<4;t++){if(tc(t,def)!=t||(anchor&&t))continue;int x=(p*a)|(t<<3)|(eta<<5)|(d<<6);auto W1=W;if(anchor){if(!W1.add(x))continue;}else if(W.red(x))continue;auto C1=C;auto B1=Base;C1[c].add(tn(p,x));pure(B1,c,p,x);if(rec(i+1,W1,C1,B1))return true;}
  return false;
 };
 return memo[key]=rec(0,W0,C0,Base0);
}
bool scalarShape(U ori,int s,int h,int def){
 for(int i:modlist[s]){
  if(models[i].slots.size()==4){if(!scalarModel(ori,i,h,4))continue;bool ok=1;for(int d=1;d<=3;d++)if(!scalarModel(ori,i,h,d)){ok=0;break;}if(!ok)continue;}
  if(scalarModel(ori,i,h,def))return true;
 }return false;
}
