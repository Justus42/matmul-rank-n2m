struct RB{int b[18]={},r=0;
 int red(int x)const{while(x){int j=31-__builtin_clz(x);if(!b[j]){ // reduce all remaining pivots
 for(int k=j-1;k>=0;k--)if(x>>k&1)x^=b[k];return x;
 }x^=b[j];}return 0;}
 bool add(int x){x=red(x);if(!x)return 0;b[31-__builtin_clz(x)]=x;r++;return 1;}
 void merge(const RB&v){for(int x:v.b)if(x)add(x);}
};
// Lower bound on group intersections in every quotient with no loss inside groups.
int rawblock(const C&a,const C&b,const C&c,DS D[3],bool triples){
 RB L;for(int x:a.w)L.add(x);for(int x:b.w)L.add(x<<n);for(int x:c.w)L.add(x|(x<<n));
 vector<RB>W;vector<int>color;
 for(int k=0;k<3;k++)for(int s:D[k].groups(n)){
  RB G;for(int j=0;j<n;j++)if(s>>j&1)G.add(L.red((k==0?1:k==1?(1<<n):1|(1<<n))<<j));
  if(!G.r)continue;
  W.push_back(G);color.push_back(k);
 }
 for(int i=0;i<(int)W.size();i++)for(int j=0;j<i;j++)if(color[i]!=color[j]){RB R=W[i];R.merge(W[j]);if(R.r<W[i].r+W[j].r)return 1;}
 auto bad=[&](const RB&R){
  if(R.r==0||R.r>11)return false;
  int b=0;
  for(const RB&G:W){RB T=R;T.merge(G);b+=R.r+G.r-T.r;}
  return b>2*R.r-1;
 };
 for(int i=0;i<(int)W.size();i++){
  if(bad(W[i]))return 2;
  for(int j=0;j<i;j++){RB R=W[i];R.merge(W[j]);if(bad(R))return 2;
   if(triples)for(int k=0;k<j;k++){RB T=R;T.merge(W[k]);if(bad(T))return 3;}
  }
 }
 return 0;
}
