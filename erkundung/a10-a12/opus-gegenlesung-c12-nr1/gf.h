// Exact arithmetic in GF(2^13) = F2[t]/(p), p = t^13+t^4+t^3+t+1.
// z is evaluated at alpha = class of t. Its minimal polynomial has degree 13,
// so a nonzero polynomial in F2[z] of degree <= 12 never vanishes at alpha.
// Every minor used below has degree <= 7, hence ranks at z=alpha equal ranks over F2(z).
#pragma once
#include <bits/stdc++.h>
typedef uint32_t G;
static const G PP = (1u<<13)|(1u<<4)|(1u<<3)|(1u<<1)|1u;
inline G gmul(G a, G b){ G r=0; while(b){ if(b&1) r^=a; b>>=1; a<<=1; if(a>>13&1) a^=PP; } return r; }
inline G gpow(G a, uint64_t e){ G r=1; while(e){ if(e&1) r=gmul(r,a); a=gmul(a,a); e>>=1;} return r; }
inline G ginv(G a){ assert(a); return gpow(a,(1u<<13)-2); }
static const G ALPHA = 2; // the class of t
inline G lin(int c0,int c1){ return (c0?1u:0u) ^ (c1?ALPHA:0u); } // c0 + c1*z at z=alpha
inline void check_field(){
  // p irreducible of prime degree 13 iff t^(2^13)=t mod p and p has no root in F2.
  G t=ALPHA, s=t; for(int i=0;i<13;i++) s=gmul(s,s); assert(s==t);
  assert((PP&1) && (__builtin_popcount(PP)%2==1));
}
// rank of a matrix (rows of G) by Gaussian elimination
inline int grank(std::vector<std::vector<G>> A){
  int r=0, m=A.empty()?0:A[0].size();
  for(int c=0;c<m && r<(int)A.size();c++){
    int p=-1; for(int i=r;i<(int)A.size();i++) if(A[i][c]){p=i;break;}
    if(p<0) continue; std::swap(A[p],A[r]); G iv=ginv(A[r][c]);
    for(auto&x:A[r]) x=gmul(x,iv);
    for(int i=0;i<(int)A.size();i++) if(i!=r && A[i][c]){ G f=A[i][c]; for(int k=c;k<m;k++) A[i][k]^=gmul(f,A[r][k]); }
    r++;
  }
  return r;
}
// basis of the right kernel {w : A w = 0}
inline std::vector<std::vector<G>> gkernel(std::vector<std::vector<G>> A, int m){
  std::vector<int> piv; int r=0;
  for(int c=0;c<m && r<(int)A.size();c++){
    int p=-1; for(int i=r;i<(int)A.size();i++) if(A[i][c]){p=i;break;}
    if(p<0) continue; std::swap(A[p],A[r]); G iv=ginv(A[r][c]);
    for(auto&x:A[r]) x=gmul(x,iv);
    for(int i=0;i<(int)A.size();i++) if(i!=r && A[i][c]){ G f=A[i][c]; for(int k=c;k<m;k++) A[i][k]^=gmul(f,A[r][k]); }
    piv.push_back(c); r++;
  }
  std::vector<char> isp(m,0); for(int c:piv) isp[c]=1;
  std::vector<std::vector<G>> K;
  for(int f=0;f<m;f++) if(!isp[f]){
    std::vector<G> w(m,0); w[f]=1;
    for(int i=0;i<r;i++) w[piv[i]]=A[i][f]; // char 2: -x = x
    K.push_back(w);
  }
  return K;
}
