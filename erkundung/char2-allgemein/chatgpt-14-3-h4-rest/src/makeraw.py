# Derived from refine.cpp: exact common kernel bit, not an image-only exclusion.
from pathlib import Path
src=Path(__file__).resolve().parent
s=(src/'refine.cpp').read_text()
s=s.replace('vector<Fit> fits;', 'vector<Fit> fits;vector<pair<int,array<array<int,3>,7>>> br;')
s=s.replace('int v=(x>>(5*__builtin_ctz((unsigned)p)))&31;assert(tn(p,v,5)==x);','int v=(x>>(5*__builtin_ctz((unsigned)p)))&31;assert(tn(p,v,5)==(x&32767));')
s=s.replace('D.add(x|(d<<15))','D.add(x|(d<<16))')
s=s.replace('dd>9-P.g+k','dd>9-P.g').replace('defect(S,&P)>P.t-P.g+k','defect(S,&P)>P.t-P.g')
s=s.replace('T.add(tn(p,x,15))','T.add(tn(p,x,16))')
s=s.replace('pd-R.n>beta[c]-w[c]+k','pd-R.n>beta[c]-w[c]').replace('x|(U(y)<<15)','x|(U(y)<<16)').replace('A.n-R.n>k','A.n>R.n').replace('all-T.n>3*k','all!=T.n').replace('if(!k){vector<const B*>','{vector<const B*>')
s=s.replace('if(S.R.n>14-k){','B RI;for(U x:S.R.rows())RI.add(x&32767);if(S.R.n>14||RI.n>13){')
s=s.replace('for(U x:S.R.rows()){int u=part(x,false),v=part(x,true);','for(U x:RI.rows()){int u=part(x,false),v=part(x,true);')
s=s.replace('auto kk=S.R.rows();','auto kk=RI.rows();').replace('if(fitR(S.R,F))','if(fitR(RI,F))')
s=s.replace('const Key&v,int nu){','const Key&v,int nu,int xx,int yy){').replace('^v.z};for(int c=0;c<3;c++){insert','^v.z};x[0]|=xx<<15;x[1]|=yy<<15;x[2]|=(xx^yy)<<15;for(int c=0;c<3;c++){insert')
s=s.replace('State T=S;int l[3]={p,q,p^q};for(int c=0;c<3;c++){int x=tn(l[c],nu,5);','for(int xx=0;xx<2;xx++)for(int yy=0;yy<2;yy++){int z0[3]={xx,yy,xx^yy};State T=S;int l[3]={p,q,p^q};for(int c=0;c<3;c++){int x=tn(l[c],nu,5)|(z0[c]<<15);')
s=s.replace('vector<tuple<int,int,int,vector<int>>> cand;','vector<tuple<int,int,int,int,int,vector<int>>> cand;')
s=s.replace('cand.emplace_back(p,q,nu,move(z));','cand.emplace_back(p,q,nu,xx,yy,move(z));}')
s=s.replace('pt.add(tn(p,x,15))','pt.add(tn(p,x,16))')
s=s.replace('for(auto &[p,q,nu,z]:cand)','for(auto &[p,q,nu,xx,yy,z]:cand)')
s=s.replace('int l[3]={p,q,p^q};for(int c=0;c<3;c++){U x=tn(l[c],nu,5);','int l[3]={p,q,p^q},z0[3]={xx,yy,xx^yy};for(int c=0;c<3;c++){U x=tn(l[c],nu,5)|(z0[c]<<15);')
s=s.replace('CT.add(tn(q,tn(p,nu,5),15))','CT.add(tn(q,tn(p,nu,5)|(xx<<15),16))')
s=s.replace('bc+3*k<beta[c]-sc','bc<beta[c]-sc').replace('b+3*k<P.b()||R.n+k<P.j()||CT.n-pt.n+3*k<kap','b<P.b()||R.n<P.j()||CT.n-pt.n<kap')
# projected normal checks still on low fifteen bits; high bit could contaminate part? con() masks proper.
s=s.replace('for(int nu:choices){auto T=active(S,keys[i],nu);auto Q=pp;if(valid(T,Q))O.emplace_back(move(T),move(Q));}',
'''for(int nu:choices){auto v=keys[i];B RI;for(U x:S.R.rows())RI.add(x&32767);int x=tn(v.p,nu,5)^v.x,y=tn(v.q,nu,5)^v.y;bool nx=RI.add(x),ny=RI.add(y);for(int xx=0;xx<(nx?1:2);xx++)for(int yy=0;yy<(ny?1:2);yy++){auto T=active(S,v,nu,xx,yy);auto Q=pp;if(valid(T,Q))O.emplace_back(move(T),move(Q));}}''')
# graph lift: every 4-bit affine card in raw kernel; normalize once on projected independence.
start=s.index(' int run(State&S,int cap0)')
end=s.index('\n};',start)
s=s[:start]+''' int graph(State&S,int z,vector<int>pp,vector<int>rem){
   if(++nodes>cap)return 2;
   if(z==(int)br.size())return dfs(S,rem,pp,true);
   auto [c,row]=br[z];
   for(int a=0;a<16;a++){
    State T=S;B RI;for(U x:S.R.rows())RI.add(x&32767);bool ok=true;
    for(auto pv:row){int p=pv[0],x=pv[1],t=pv[2],kk=par(a&(p|8));if(RI.add(x)&&kk){ok=false;break;}int y=x|(kk<<15);insert(T,c,p,t,y);T.R.add(y);}
    if(!ok)continue;auto Q=pp;if(!valid(T,Q))continue;int ans=graph(T,z+1,Q,rem);if(ans)return ans;
   }return 0;
 }
 int run(State&S,int cap0){cap=cap0;fits=makefits(k,keys);if(fits.empty()){fail["UC"]++;return 0;}vector<int>pp(pats.size());iota(pp.begin(),pp.end(),0);if(!valid(S,pp))return 0;vector<int>rem(nact);iota(rem.begin(),rem.end(),0);return graph(S,0,pp,rem);}
'''+s[end:]
s=s.replace('while(m--){int c,p,t,v;cin>>c>>p>>t>>v;s.insert(T,c,p,t,v);T.R.add(v);}', 'while(m--){int c;cin>>c;array<array<int,3>,7> row;for(auto&pv:row)for(int &v:pv)cin>>v;s.br.emplace_back(c,row);}')
(src/'raw.cpp').write_text(s)
