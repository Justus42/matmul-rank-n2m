bool dfsRank(int pos,int full){
 if(budget<=0)return false;budget--;visits++;
 if(pos==8){for(int c=0;c<3;c++)if(gr[c]!=bb[c])return false;leafs++;return true;}
 int i=order[pos];
 for(int v=0;v<42;v++){
  int p=Pnt[v][0],q=Pnt[v][1];
  if(pos==0&&(p!=1||q!=2))continue;
  if(pos&&!full&&((p>=4&&p!=4)||(p<4&&q>=4&&q!=4)))continue;
  bool ok=true;for(int j=0;j<8;j++)if(ori[j]>=0){for(int c=0;c<3;c++)if(DD[c].root(i)==DD[c].root(j)&&Pnt[v][c]!=Pnt[ori[j]][c])ok=false;if(nu[i]==nu[j]&&v==ori[j])ok=false;}
  if(!ok)continue;ori[i]=v;
  int ids[3],sz[3],ct=0;for(int c=0;c<3;c++){ids[c]=7*c+Pnt[v][c]-1;sz[c]=spans[ids[c]].size();if(!pushGroup(ids[c],RV[i][c])){ok=0;prefixbad++;break;}ct++;}
  if(ok){
   auto E=Eranks[pos],R=Rranks[pos];E.add(tn(p,nu[i],4));E.add(tn(q,nu[i],4));R.add(RV[i][0]);R.add(RV[i][1]);
   if(R.r-E.r>1){prefixE++;ok=false;}
   else{
    Eranks[pos+1]=E;Rranks[pos+1]=R;
    auto P=Pranks[pos],K=Kranks[pos];
    for(int c=0;c<3;c++){U z=tn(Pnt[v][c],RV[i][c],16);P.add(z);K.add(z);}
    K.add(tn(q,RV[i][0],16));
    if(P.r!=gr[0]+gr[1]+gr[2]||K.r!=P.r+pos+1){prefixK++;ok=false;}
    else{Pranks[pos+1]=P;Kranks[pos+1]=K;}
   }
  }
  bool pass=ok&&dfsRank(pos+1,full||p>=4||q>=4);
  for(int c=ct-1;c>=0;c--)undoGroup(ids[c],sz[c]);
  if(pass)return true;ori[i]=-1;if(budget<=0)return false;
 }
 return false;
}
