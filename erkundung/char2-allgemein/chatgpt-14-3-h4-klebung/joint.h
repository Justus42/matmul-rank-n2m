using Key=uint32_t;
unordered_map<Key,U> tab[2][2][5][5];
int Pnt[42][3],ori[9],Order[9],cutcnt[9];
vector<tuple<int,int,vector<int>>> Cut;
long long visits=0, caps=0, solved=0, dead=0, leafs=0, steps=0;
long long budget=0, TOTAL=0;
U foundmask=0,initmask=0;
int cm=0,cg=0; using BM=bitset<1024>; BM wm[9][8],fullwm;
DS* DD;
const C* CC[3];
int cutsIndex[9][15],nCuts[9];
vector<int> pureReq[23]; // group coordinates 0..20 that must contain gamma
Key keyset(vector<int>v){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());Key k=0;for(int a:v)k=(k<<6)|(a+1);return k;}
void initjoint(){
 int p=0;for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){Pnt[p][0]=a;Pnt[p][1]=b;Pnt[p][2]=a^b;p++;}
 ifstream f("plusrest.raw");string line;
 while(getline(f,line)){istringstream ss(line);int h,a,d,z;U mask;ss>>h>>mask>>a>>d;vector<int>V;while(ss>>z)V.push_back(z);
  for(int s=V.size();s<=4;s++)for(int sub=0;sub<(1<<(int)V.size());sub++){
   vector<int>v;for(int j=0;j<(int)V.size();j++)if(sub>>j&1)v.push_back(V[j]);
   int l=v.size();for(int k=l;k<=s-(int)V.size()+l;k++)if(k==0||l)tab[h][a][s][k][keyset(v)]|=mask;
  }
 }
 ifstream f2("purereq.txt");int i,k;while(f2>>i>>k){for(int j=0;j<k;j++){int z;f2>>z;pureReq[i].push_back(z);}}
}
U query(int ci,U hit){auto &[h,f,S]=Cut[ci];vector<int>V;for(int j:S)if(ori[j]>=0)V.push_back(ori[j]);auto &T=tab[h][__builtin_parity(cm&f)][S.size()][V.size()];auto it=T.find(keyset(V));return it==T.end()?0:(hit&it->second);}
int tns(int p,int x){int z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(4*a);return z;}
U leaf(U hit){
 leafs++;
 // All label words must induce raw coefficient group kernels, directness and E rank.
 B E;int gr[21]={};for(int i=0;i<9;i++){
  int *p=Pnt[ori[i]];E.add(tns(p[0],nu[i]));E.add(tns(p[1],nu[i]));
  for(int c=0;c<3;c++)gr[7*c+p[c]-1]|=1<<i;
 }
 if(E.r!=12)return 0;
 int extra=0;
 for(int c=0;c<3;c++)for(int p=0;p<7;p++)if(int S=gr[7*c+p]){
  extra+=__builtin_popcount(S)-dco[S]-CC[c]->dim[S];if(extra>1)return 0;
  for(int e=0;e<3;e++)if(e!=c&&CC[e]->dim[S])return 0;
 }
 // Scalar pure gamma requests are necessary at their actual groups.
 for(int i=0;i<23;i++)if(hit>>i&1){
  for(int g:pureReq[i]){int S=gr[g];B b;for(int j=0;j<9;j++)if(S>>j&1)b.add(nu[j]);if(b.add(cg)){hit&=~(1ull<<i);break;}}
 }
 if(hit)hit=Lift::go(nu,ori,Pnt,CC[0]->w,CC[1]->w,CC[2]->w,cg,cm,hit);
 return hit;
}
bool okori(int i,int v){
 for(int j=0;j<9;j++)if(ori[j]>=0){
  for(int c=0;c<3;c++)if(DD[c].root(i)==DD[c].root(j)&&Pnt[v][c]!=Pnt[ori[j]][c])return false;
  // Same coefficient and same orientation: both pairs differ by the unique kernel or vanish;
  // distinct inactives with equal all three group values violate independence, or kernel in two groups violates f1.
  if(nu[i]==nu[j]&&v==ori[j])return false;
 }
 return true;
}
void dfs(int pos,U hit,BM Wm){
 hit&=~foundmask;if(!hit||budget<=0||Wm.none())return;budget--;visits++;
 if(pos==9){U z=leaf(hit);foundmask|=z;return;}
 int i=Order[pos];
 for(int v=0;v<42;v++)if(okori(i,v)){
  BM wn=Wm&wm[i][Pnt[v][2]];if(wn.none())continue;ori[i]=v;U z=hit&~foundmask;
  for(int j=0;j<nCuts[i]&&z;j++)z=query(cutsIndex[i][j],z);
  if(z)dfs(pos+1,z,wn);ori[i]=-1;if(budget<=0||(foundmask&hit)==hit)return;
 }
}
// exact on completed calls; unknowns kept at caps
U joint(int g,int m, U hit, DS D[3], const C*C0[3]){
 cg=g;cm=m;DD=D;for(int c=0;c<3;c++)CC[c]=C0[c];Cut=low[g];fill(ori,ori+9,-1);fill(nCuts,nCuts+9,0);
 for(int j=0;j<(int)Cut.size();j++)for(int i:get<2>(Cut[j]))cutsIndex[i][nCuts[i]++]=j;
 // Greedy: favor indices in h=1 cuts, then join with already chosen.
 int done=0;
 for(int j=0;j<9;j++){int best=-1,score=-1;
  for(int i=0;i<9;i++)if(!(done>>i&1)){
   int s=0;for(int k=0;k<nCuts[i];k++){
    auto &[h,f,S]=Cut[cutsIndex[i][k]];int a=0;for(int z:S)a+=(done>>z&1);
    s+=(h?30:8)*(1+a*a);
   }
   for(int z=0;z<9;z++)if(done>>z&1)for(int c=0;c<3;c++)if(D[c].root(z)==D[c].root(i))s+=50;
   if(s>score){best=i;score=s;}
  }Order[j]=best;done|=1<<best;
 }
 // gamma must be in two distinct color-2 groups at points 5,6.
 vector<int> reps;
 for(int S=1;S<512;S++)if(vals[S]==cg&&dco[S]==__builtin_popcount((unsigned)S)){
  int C=S;for(int T:DD[2].groups(9))if(S&T)C|=T;reps.push_back(C);
 }
 sort(reps.begin(),reps.end());reps.erase(unique(reps.begin(),reps.end()),reps.end());
 for(auto &a:wm)for(auto &b:a)b.reset();fullwm.reset();int id=0;
 for(int a:reps)for(int b:reps)if(!(a&b)){
  assert(id<1024);fullwm[id]=1;
  for(int i=0;i<9;i++)for(int p=1;p<8;p++)if((!(a>>i&1)||p==5)&&(!(b>>i&1)||p==6))wm[i][p][id]=1;
  id++;
 }
 steps++;budget=20000;foundmask=0;dfs(0,hit,fullwm);
 if(budget<=0||foundmask){static ofstream out("joint-register.txt");out<<g<<" "<<m<<" "<<(budget<=0?hit:foundmask)<<" "<<foundmask<<" "<<(budget<=0);for(int i=0;i<9;i++)out<<" "<<nu[i];for(int c=0;c<3;c++){out<<" "<<C0[c]->w.size();for(int x:C0[c]->w)out<<" "<<x;}out<<"\n";}
 if(budget<=0){caps++;return hit;}if(foundmask)solved++;else dead++;
 return foundmask;
}
