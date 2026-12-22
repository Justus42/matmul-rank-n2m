/* Common GF(2) helpers for <3,2,m> schemes, m <= 21.
 * A term is (A,B): A in F2^{3x2} as 6 bits (bit i*2+j), B in F2^{2xm} as 2m bits (bit j*m+l).
 * Product vector x(A,B) in F2^{12m}: bit a*2m+b for a in bits(A), b in bits(B).
 * Path vector z(A,B) in F2^{9m}: channel c in {0,1,2} at offset c*3m, entry i*m+l:
 *   z0 = col0 (x) row1, z1 = col1 (x) row0, z2 = (col0+col1) (x) (row0+row1).
 * ker(x -> z) on the product space is tau(E) (dimension 3m), so
 *   dim(span X cap tau(E)) = rank X - rank Z, and a list is a scheme iff this equals 3m. */
#include <stdint.h>
#include <string.h>
#define W 4
typedef struct { uint64_t w[W]; } vec;
static int M;
static inline void vzero(vec *v){ memset(v,0,sizeof *v); }
static inline void vset(vec *v,int i){ v->w[i>>6] |= 1ULL<<(i&63); }
static inline int vget(const vec *v,int i){ return v->w[i>>6]>>(i&63)&1; }
static inline void vxor(vec *a,const vec *b){ for(int k=0;k<W;k++) a->w[k]^=b->w[k]; }
static inline int viszero(const vec *v){ uint64_t o=0; for(int k=0;k<W;k++) o|=v->w[k]; return o==0; }
static inline int vtop(const vec *v){ for(int k=W-1;k>=0;k--) if(v->w[k]) return k*64+63-__builtin_clzll(v->w[k]); return -1; }
static inline int col(int A,int j){ int c=0; for(int i=0;i<3;i++) if(A>>(i*2+j)&1) c|=1<<i; return c; }
static inline uint32_t row(uint64_t B,int j){ return (uint32_t)((B>>(j*M))&((1ULL<<M)-1)); }
static void prodvec(int A,uint64_t B,vec *x){
  vzero(x); int n=2*M;
  for(int a=0;a<6;a++) if(A>>a&1) for(int b=0;b<n;b++) if(B>>b&1) vset(x,a*n+b);
}
static void outer(int p,uint32_t y,vec *z,int off){
  for(int i=0;i<3;i++) if(p>>i&1) for(int l=0;l<M;l++) if(y>>l&1) vset(z,off+i*M+l);
}
static void pathvec(int A,uint64_t B,vec *z){
  vzero(z); int c0=col(A,0),c1=col(A,1); uint32_t r0=row(B,0),r1=row(B,1);
  outer(c0,r1,z,0); outer(c1,r0,z,3*M); outer(c0^c1,r0^r1,z,6*M);
}
/* rank of n vectors, destroys nothing */
static int rankv(const vec *v,int n){
  vec piv[256]; int has[256*0+ W*64]; memset(has,0,sizeof has); int r=0;
  for(int t=0;t<n;t++){ vec x=v[t];
    for(;;){ int h=vtop(&x); if(h<0) break; if(!has[h]){ has[h]=1; piv[h]=x; r++; break;} vxor(&x,&piv[h]); } }
  return r;
}
