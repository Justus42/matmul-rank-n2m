// z-test with s slots (model independent), s <= 2. See zslots.py (same logic).
#include <bits/stdc++.h>
using namespace std;
int S;
int yr(int nc,int c){ if(c==nc) return 0; if(nc==2) return c==0?1:2; if(nc==0) return c==1?2:3; return c==0?1:3; }
int ten(int a,int z){int t=0; for(int k=0;k<S;k++) if(z>>k&1) t|=a<<(3*k); return t;}
struct Ech{int p[16]; int r; Ech(){memset(p,0,sizeof p); r=0;} int red(int v)const{for(int b=15;b>=0;b--) if((v>>b&1)&&p[b]) v^=p[b]; return v;} bool add(int v){v=red(v); if(!v) return false; p[31-__builtin_clz(v)]=v; r++; return true;}};
bool passes(const int PP[2],const int yt[2],const vector<pair<int,int>>&sl,int fals){
  Ech Bc[3]; for(int k=0;k<S;k++) Bc[sl[k].first].add(ten(sl[k].second,1<<k));
  int target=2*S-fals;
  for(int ub=0;ub<(1<<(4*S));ub++){
    int u[2][2]; for(int kk=0;kk<2;kk++) for(int ab=0;ab<2;ab++) u[kk][ab]=(ub>>(S*(2*kk+ab)))&((1<<S)-1);
    Ech Sp; for(int k=0;k<S;k++) Sp.add(ten(sl[k].second,1<<k));
    for(int p=1;p<8;p++) for(int q=1;q<8;q++){ if(p==q) continue; int l[3]={p,q,p^q};
      for(int t=1;t<=3;t++) for(int xb=0;xb<(1<<S);xb++) for(int yb=0;yb<(1<<S);yb++){
        int v[3]={xb,yb,xb^yb}; bool good=true;
        for(int c=0;c<3&&good;c++){ int val=ten(l[c],v[c]);
          for(int kk=0;kk<2;kk++) if(t>>kk&1){int m=yr(yt[kk],c); int w=0; if(m&1) w^=u[kk][0]; if(m&2) w^=u[kk][1]; val^=ten(PP[kk],w);}
          if(Bc[c].red(val)) good=false; }
        if(!good) continue;
        int e=ten(q,xb^yb); for(int kk=0;kk<2;kk++) if((t>>kk&1)&&yt[kk]!=1) e^=ten(PP[kk],u[kk][0]^u[kk][1]);
        Sp.add(e);
      }
    }
    if(Sp.r-S>=target) return true;
  }
  return false;
}
int main(int argc,char**argv){
  S=atoi(argv[1]); string mode=argv[2]; int fals=argc>3?atoi(argv[3]):0;
  vector<pair<int,int>> pos; for(int c=0;c<3;c++) for(int p=1;p<8;p++) pos.push_back({c,p});
  vector<vector<pair<int,int>>> sls;
  if(S==1) for(auto&a:pos) sls.push_back({a}); else for(size_t i=0;i<pos.size();i++) for(size_t j=i;j<pos.size();j++) sls.push_back({pos[i],pos[j]});
  vector<pair<array<int,2>,array<int,2>>> ys;
  if(mode=="same"){int T[6][2]={{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}}; for(int P=1;P<8;P++) for(int a=0;a<6;a++) ys.push_back({{P,P},{T[a][0],T[a][1]}});}
  else for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++) ys.push_back({{P,Q},{a,b}});
  long long tot=0,np=0;
  for(auto&y:ys) for(auto&sl:sls){ int PP[2]={y.first[0],y.first[1]}; int yt[2]={y.second[0],y.second[1]};
    bool ok=passes(PP,yt,sl,fals); tot++; np+=ok;
    if(ok){printf("pass PQ=%d%d yt=%d%d slots",PP[0],PP[1],yt[0],yt[1]); for(auto&s:sl) printf(" %d:%d",s.first,s.second); printf("\n");} }
  printf("s=%d mode=%s target=2s-%d passing %lld of %lld\n",S,mode.c_str(),fals,np,tot);
}
