// Exact UC1 + D1 (+ optional UC23 fixpoint) check for H6 u = 0, n = 2, dim J = 0
// (d = 4, C = F2^4, A x C = F2^12, h = 6, v = 2, dim U_C = 8 - k in {6, 7, 8}).
//
// Uses the exact decomposition along f0 minimizing dim(Delta_{f0}):
//   W = f0(U_C) <= C has dim(W) <= 3 whenever dim(Delta_{f0}) <= 3 (holds on all 72 D1 masks).
//   U_C <= H := { x in A x C : f0(x) in W } (dim H = 8 + dim W),
//   and A x W <= U_C + (Delta_{f0} cap A x W),
//   so codim_{A x W}(U_C cap A x W) <= dim(Delta_{f0} cap A x W) <= dim(Delta_{f0}).
//
// Flags:
//   --no-d1        disable D1 (mandatory plane)
//   --max-rho R    restrict profiles to rho' <= R (default 2)
//   --max-exam N   per-(mask, sel) UC exam limit (default 0 = unlimited)
//   --no-uc23      only check UC1 + D1 (skip UC23)
//   --verbose      print per-mask details to stderr
#include "../../antigravity-14-3-h6-n-eins/src/satzp_h6.hpp"

struct Basis12 {
  int r=0; uint32_t piv[12]; int pbit[12];
  void clear(){ r=0; }
  void add(uint32_t v){
    for(int i=0;i<r;i++) if(v&(1u<<pbit[i])) v^=piv[i];
    if(!v) return; int b=31-__builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i]&(1u<<b)) piv[i]^=v;
    piv[r]=v; pbit[r]=b; r++;
  }
  uint32_t red(uint32_t v) const { for(int i=0;i<r;i++) if(v&(1u<<pbit[i])) v^=piv[i]; return v; }
  bool contains(uint32_t v) const { return red(v)==0; }
};
struct Basis24 {
  int r=0; uint32_t piv[24]; int pbit[24];
  void clear(){ r=0; }
  void add(uint32_t v){
    for(int i=0;i<r;i++) if(v&(1u<<pbit[i])) v^=piv[i];
    if(!v) return; int b=31-__builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i]&(1u<<b)) piv[i]^=v;
    piv[r]=v; pbit[r]=b; r++;
  }
};
static inline Basis12 intersect_sub(const Basis12& A, const Basis12& B){
  Basis24 Z; Z.clear();
  for(int i=0;i<A.r;i++){ uint32_t x=A.piv[i]; Z.add((x<<12)|x); }
  for(int i=0;i<B.r;i++){ uint32_t x=B.piv[i]; Z.add(x<<12); }
  Basis12 out; out.clear();
  for(int i=0;i<Z.r;i++) if(Z.pbit[i]<12) out.add(Z.piv[i]&4095u);
  return out;
}
static inline uint32_t tens4(int a, uint32_t v){ uint32_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=v<<(4*j); return r; }
static inline uint32_t fc4(int f, uint32_t x){ uint32_t r=0; for(int j=0;j<3;j++) if(f>>j&1) r^=(x>>(4*j))&15u; return r; }
static inline int dot3(int a, int b){ return __builtin_popcount(a&b)&1; }

struct KeyQ { uint8_t p,q,b,is_ref; uint32_t eq[3]; };
static inline void build_Dq(const vector<KeyQ>& ks, Mask128 mask, Basis12& Dq, Basis12 Dfq[8]){
  Dq.clear(); for(int f=1;f<=7;f++) Dfq[f].clear();
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& k=ks[i]; for(int c=0;c<3;c++) Dq.add(k.eq[c]);
    int l[3]={k.p,k.q,k.p^k.q};
    for(int f=1;f<=7;f++){ int inn=-1,cnt=0; for(int c=0;c<3;c++) if(!dot3(f,l[c])){ inn=c; cnt++; } if(cnt==1) Dfq[f].add(k.eq[inn]); }
  }
}

bool enum_gr_12(const vector<uint32_t>& basis, int k, const function<bool(const uint32_t*, int)>& cb){
  int m=(int)basis.size(); if(k<0||k>m) return false; if(k==0) return cb(nullptr,0);
  int p[12];
  function<bool(int,int)> pick=[&](int idx, int start)->bool {
    if(idx==k){
      bool is_p[12]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[12][12], nf[12]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[12], out[12];
      function<bool(int)> fill=[&](int i)->bool {
        if(i==k){
          for(int r=0;r<k;r++){ uint32_t v=0; for(int b=0;b<m;b++) if(rows[r]>>b&1) v^=basis[b]; out[r]=v; }
          return cb(out, k);
        }
        int lim=1<<nf[i];
        for(int mask=0;mask<lim;mask++){
          uint32_t row=1u<<p[i]; for(int j=0;j<nf[i];j++) if(mask>>j&1) row|=1u<<fb[i][j];
          rows[i]=row; if(fill(i+1)) return true;
        }
        return false;
      };
      return fill(0);
    }
    for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; if(pick(idx+1,pos-1)) return true; }
    return false;
  };
  return pick(0, m-1);
}

static inline bool check_uc1_d4(const Basis12& U, const Basis12& Dq, const Basis12 Dfq[8], int p0, int p1, bool use_d1){
  Basis12 tmp=U; for(int i=0;i<Dq.r;i++) tmp.add(Dq.piv[i]); if(tmp.r<12) return false;
  for(int f=1;f<=7;f++){
    Basis12 T=U; for(int i=0;i<Dfq[f].r;i++) T.add(Dfq[f].piv[i]);
    if(use_d1 && !dot3(f,p0) && !dot3(f,p1) && T.r<12) return false;
    for(int i=0;i<U.r;i++){
      uint32_t c=fc4(f,U.piv[i]);
      if(c) for(int j=0;j<3;j++) if(!T.contains(tens4(1<<j,c))) return false;
    }
  }
  return true;
}

// Compute all 2-dim subspaces of C = F2^4? We only need W = f0(U_C) containing f0(Dq) mod what?
// Note: f0(Dq) does NOT have to be inside f0(U_C)! Wait: f0(U_C) must satisfy:
//   f0(U_C) + f0(Dq) = C (since U_C + Dq = A x C => f0(U_C) + f0(Dq) = C)!
//   So we pick a complement basis Wb of f0(U_C) cap comp, wait: easiest is to enumerate W <= C directly!
vector<vector<uint32_t>> ALL_W[5];
void build_all_W(){
  vector<uint32_t> C = {1,2,4,8};
  for(int d=0;d<=4;d++){
    enum_gr_12(C, d, [&](const uint32_t* wb, int k)->bool {
      ALL_W[d].push_back(vector<uint32_t>(wb, wb+k));
      return false;
    });
  }
}

int main(int argc, char** argv){
  bool use_d1=true, verbose=false;
  int max_rho=2; long long max_exam=200000;
  for(int i=1;i<argc;i++){
    string a=argv[i];
    if(a=="--no-d1") use_d1=false;
    else if(a=="--verbose") verbose=true;
    else if(a=="--max-rho" && i+1<argc) max_rho=atoi(argv[++i]);
    else if(a=="--max-exam" && i+1<argc) max_exam=atoll(argv[++i]);
  }
  build_all_W();
  int th=0,dstr=0,K[3]={0}; vector<CapProf> profs; string tok;
  map<array<int,2>, array<int,4>> stats; // (delta, sameY) -> (in, dj0_kmcf, surv, lim)
  int skipped=0;

  while(cin >> tok){
    if(tok=="JLIST"){ int n,nj; cin>>n>>nj; for(int i=0;i<nj;i++){ int d; cin>>d; for(int j=0;j<d;j++){ int x; cin>>x; } } }
    else if(tok=="TYPE"){
      int np; cin>>th>>dstr>>K[0]>>K[1]>>K[2]>>np; profs.resize(np);
      for(int i=0;i<np;i++){
        cin>>profs[i].need>>profs[i].rho; memset(profs[i].cap,0,sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv,qv,gv,lv1; cin>>tv>>qv>>gv>>lv1;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv; profs[i].gl1[c]=lv1;
          for(int lm=1;lm<4;lm++){ int v; cin>>v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok=="MASK"){
      int id,mth,mds,n,p0,p1,nr,nv,nk; cin>>id>>mth>>mds>>n>>p0>>p1>>nr>>nv>>nk;
      int sameY=(p0==p1)?1:0;
      vector<array<int,4>> refs(nr); for(int i=0;i<nr;i++) cin>>refs[i][0]>>refs[i][1]>>refs[i][2]>>refs[i][3];
      for(int i=0;i<nv;i++){ uint32_t d; cin>>d; }
      vector<RawKey> keys(nk); vector<KeyQ> kq(nk);
      for(int i=0;i<nk;i++){
        int p,q,b,ir; cin>>p>>q>>b>>ir>>keys[i].e[0]>>keys[i].e[1]>>keys[i].e[2];
        keys[i].p=p; keys[i].q=q; keys[i].b=b; keys[i].is_ref=ir;
        keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
        for(int c=0;c<3;c++){ keys[i].lm[c]=(K[c]>>b&1)?0:coset_k(K[c],b); kq[i].eq[c]=keys[i].e[c]; }
        kq[i].p=p; kq[i].q=q; kq[i].b=b; kq[i].is_ref=ir;
      }
      auto& st=stats[{mds,sameY}]; st[0]++;
      auto maxs=maximal_satzp_h6(K,refs,keys,profs,true,max_rho);
      if(maxs.empty()) continue;

      bool any_kmcf=false, ok_surv=false, any_lim=false;
      for(const auto& item : maxs){
        if(ok_surv) break;
        Basis12 Dq, Dfq[8]; build_Dq(kq, item.first, Dq, Dfq);
        if(12 - Dq.r > 8) continue;
        bool ok=true;
        for(int f=1;f<=7;f++){
          Basis12 Sf; Sf.clear(); for(int i=0;i<Dq.r;i++) Sf.add(fc4(f,Dq.piv[i]));
          Basis12 rhs=Dfq[f]; for(int i=0;i<Sf.r;i++) for(int j=0;j<3;j++) rhs.add(tens4(1<<j,Sf.piv[i]));
          if(12 - rhs.r > 8){ ok=false; break; }
          if(use_d1 && !dot3(f,p0) && !dot3(f,p1) && 12 - Dfq[f].r > 8){ ok=false; break; }
        }
        if(!ok) continue;
        any_kmcf=true;
        int f0=1; for(int f=2;f<=7;f++) if(Dfq[f].r < Dfq[f0].r) f0=f;
        int kf0[2], nkf=0; for(int a=1;a<8;a++) if(!dot3(f0,a)){ if(nkf==0) kf0[nkf++]=a; else if(a!=kf0[0]){ kf0[nkf++]=a; break; } }
        Basis12 f0Dq; f0Dq.clear(); for(int i=0;i<Dq.r;i++) f0Dq.add(fc4(f0,Dq.piv[i]));
        int min_dU = 12 - Dq.r;
        if(use_d1){
          for(int f=1;f<=7;f++) if(!dot3(f,p0)&&!dot3(f,p1)) min_dU=max(min_dU, 12-Dfq[f].r);
        }
        min_dU = max(min_dU, 6);
        long long exam=0; bool sel_lim=false;
        int max_dw = min(4, (8 + Dfq[f0].r) / 3);
        int mand_f=0; for(int f=1;f<=7;f++) if(!dot3(f,p0)&&!dot3(f,p1)){ mand_f=f; break; }
        for(int dW=max_dw; dW>=0 && !ok_surv && !sel_lim; dW--){
          for(const auto& Wb : ALL_W[dW]){
            if(ok_surv || sel_lim) break;
            Basis12 WD=f0Dq; for(uint32_t w : Wb) WD.add(w); if(WD.r<4) continue;
            Basis12 AW; AW.clear(); vector<uint32_t> AWb;
            for(uint32_t w : Wb) for(int j=0;j<3;j++){ uint32_t t=tens4(1<<j,w); AW.add(t); AWb.push_back(t); }
            Basis12 H=AW; for(int j=0;j<2;j++) for(int b=0;b<4;b++) H.add(tens4(kf0[j], 1u<<b));
            Basis12 DH=H; for(int i=0;i<Dq.r;i++) DH.add(Dq.piv[i]); if(DH.r<12) continue;
            if(use_d1){
              Basis12 M=H; for(int i=0;i<Dfq[mand_f].r;i++) M.add(Dfq[mand_f].piv[i]);
              if(M.r<12) continue;
            }
            Basis12 Df0_in_H=intersect_sub(Dfq[f0], H);
            int max_codim=Df0_in_H.r;
            if(AW.r - max_codim > 8) continue;
            int min_dK0=max(0, AW.r - max_codim), max_dK0=min(AW.r, 8);
            for(int dK0=max_dK0; dK0>=min_dK0 && !ok_surv && !sel_lim; dK0--){
              if(AW.r - dK0 > Dfq[f0].r) continue;
              enum_gr_12(AWb, dK0, [&](const uint32_t* K0b, int)->bool {
                Basis12 K0; K0.clear(); for(int i=0;i<dK0;i++) K0.add(K0b[i]);
                Basis12 tmp=K0; vector<uint32_t> comp;
                for(int i=0;i<H.r;i++){ uint32_t v=tmp.red(H.piv[i]); if(v){ tmp.add(v); comp.push_back(H.piv[i]); } }
                int cdim2=(int)comp.size();
                int lo_q=max(0, min_dU - dK0), hi_q=min(cdim2, 8 - dK0);
                if(lo_q > hi_q) return false;
                for(int dQ=hi_q; dQ>=lo_q && !ok_surv && !sel_lim; dQ--){
                  bool hit=enum_gr_12(comp, dQ, [&](const uint32_t* Qb, int)->bool {
                    exam++; if(max_exam>0 && exam>max_exam){ sel_lim=true; return true; }
                    Basis12 U=K0; for(int i=0;i<dQ;i++) U.add(Qb[i]);
                    if(check_uc1_d4(U, Dq, Dfq, p0, p1, use_d1)){ ok_surv=true; return true; }
                    return false;
                  });
                  if(hit) return true;
                }
                return false;
              });
            }
          }
        }
        if(sel_lim){ any_lim=true; skipped++; }
      }
      if(any_kmcf) st[1]++;
      if(ok_surv || any_lim) st[2]++;
      if(any_lim) st[3]++;
      if(verbose && any_kmcf) fprintf(stderr, "DJ0 id=%d delta=%03d sameY=%d surv=%d lim=%d\n", id, mds, sameY, (int)ok_surv, (int)any_lim);
    }
  }
  printf("U0_N2_DJ0_UC1 max_rho=%d d1=%d max_exam=%lld skipped=%d\n", max_rho, use_d1, max_exam, skipped);
  int T[4]={0,0,0,0};
  for(const auto& kv : stats){
    const auto& s=kv.second; for(int i=0;i<4;i++) T[i]+=s[i];
    printf("DJ0 delta=%03d sameY=%d in=%d kmcf=%d surv=%d lim=%d\n", kv.first[0], kv.first[1], s[0], s[1], s[2], s[3]);
  }
  printf("TOTAL in=%d kmcf=%d surv=%d lim=%d\n", T[0], T[1], T[2], T[3]);
  return 0;
}
