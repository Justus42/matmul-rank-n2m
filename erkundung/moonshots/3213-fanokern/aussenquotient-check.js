'use strict';
const assert=require('node:assert/strict');
const P=33,Q=132,F=[[1,2],[2,3],[3,1]];
const outer=(u,x)=>((x&1)?u:0)^((x&2)?u<<2:0);
const dot=(A,z)=>((z&1)?A[0]:0)^((z&2)?A[1]:0);
function tensor(a,b){let w=0n;for(let i=0;i<4;i++)if(a>>i&1)w^=BigInt(b)<<(8n*BigInt(i));return w;}
function sym(A,C,z,k) {
  const x=dot(A,z), y=dot(C,z);
  const a=((x&1)&(A[k]&1))^((y&1)&(C[k]&1));
  const b=((x&1)&(A[k]>>1))^((y&1)&(C[k]>>1));
  const e=((x>>1)&(A[k]>>1))^((y>>1)&(C[k]>>1));
  return [a^b,e^b,b];
}
const right=[P,Q,P^Q];
const gens=F.map(([a,b],i)=>tensor(a|b<<2,right[i]));
for(const z of [1,2])for(let u=1;u<=3;u++){
  const shape=A=>sym(A,F[2],z,0)[u-1]|sym(A,F[2],z,1)[u-1]<<1;
  let w=0n;
  for(const [A,b] of [[F[0],P],[F[1],Q]])for(let k=0;k<2;k++)
    w^=tensor(outer(u,shape(A)),b&(15<<(4*k)));
  gens.push(w);
}
function subs(X) {
 const L=[[0]],S=new Set(['0']);
 for(const a of L)for(const x of X)if(!a.includes(x)){
  const b=a.concat(a.map(y=>y^x)).sort((u,v)=>u-v),k=b.join();
  if(!S.has(k)){S.add(k);L.push(b);}
 }return L;
}
const quotient=V=>{const f=x=>Math.min(...V.map(y=>x^y));return [f,
 x=>Array.from({length:6},(_,i)=>{
 const a=Number(x>>(8n*BigInt(i))&255n);
 return BigInt(f(a&15)|(f(a>>4)<<4))<<(8n*BigInt(i));
 }).reduce((y,z)=>y^z,0n)];};
function rank(g){
 const h=[];
 for(let x of g)while(x){const j=x.toString(2).length-1;if(!h[j]){h[j]=x;break;}x^=h[j];}
 return h.filter(Boolean).length;
}
const hist={}, maxima=[0,0,0,0,0], caps=[0,5,10,15,20];
for(const V of subs([...Array(16).keys()])){
 const [f,cut]=quotient(V), R=right.map(x=>f(x&15)|(f(x>>4)<<4));
 if(!R[0]||!R[1]||R[0]===R[1])continue;
 const G=gens.map(cut), old=G.slice(0,3);
 assert.deepEqual([rank(old),rank(G.slice(0,6)),rank(old.concat(G.slice(6))),rank(G)],[3,4,4,5]);
 const ambient=[...new Set([...Array(16).keys()].map(f))],
   d=Math.log2(ambient.length);
 const T=ambient.flatMap(x=>[1,2,4].map(u=>u===4?
  (BigInt(x)<<32n)^(BigInt(x)<<44n):
  tensor(outer(u,1),x)^tensor(outer(u,2),x<<4)));
 const W=G.concat(T), D=rank(W);
 const h=hist[d]??={};h[D]=(h[D]??0)+1;
 const triples=[[1,2,1],[1,0,2],[1,1,3],[2,0,1],[2,1,2],[2,2,3],
                [3,1,1],[3,2,2],[3,0,3]];
 if(d>=2)for(const [u,i,x] of triples){
   const K=W.concat(tensor(outer(u,x),R[i])), dim=rank(K);
   assert.equal(dim,D+1);
   if(d<3)continue;
   for(const V0 of subs(ambient)){
     const k=Math.log2(V0.length);if(!k||k===d)continue;
     const a=dim-rank(K.map(quotient(V0)[1]));
     maxima[k]=Math.max(maxima[k],a);assert(a<=caps[k]);
   }
 }
}
assert.deepEqual(hist,{1:{6:3,8:3},2:{11:32},3:{14:15},4:{17:1}});
assert.deepEqual(maxima,[0,5,8,11,0]);
console.log({hist,maxima});
{

 // Fester Außenscan: d=4, Nachbar (u1,e1,P+Q), Belegung 53.
 const liftRight=x=>(x&15)|((x>>4)<<5);
 function lift(x){let y=0n;for(let i=0;i<4;i++)y|=BigInt(liftRight(Number(x>>(8n*BigInt(i))&255n)))<<(10n*BigInt(i));return y;}
 function p10(a,b){let w=0n;for(let i=0;i<4;i++)if(a>>i&1)w|=BigInt(b)<<(10n*BigInt(i));return w;}
 const base=[], links=[];
 function red(x){let m=0;for(let i=39;i>=0;i--)if(base[i]&&(x>>BigInt(i)&1n)){x^=base[i][0];m^=base[i][1];}return [x,m];}
 function add(x,m){const [y,n]=red(x);if(y)base[y.toString(2).length-1]=[y,n^m];else links.push(n^m);}
 const h=53, label=[1,2,4];
 for(const z of [1,2])for(let u=0;u<3;u++){
   label.push(F.reduce((m,A,i)=>{
     const x=h>>(3*(z-1)+i)&1;
     return m|((u===2?x:(dot(A,z)>>u&1)^x)<<i);
   },0));
 }
 gens.forEach((g,i)=>add(lift(g),label[i]));
 add(p10(outer(1,1),liftRight(P^Q)),0);
 for(let f=0;f<5;f++)for(let u=1;u<=2;u++)
   add(p10(outer(u,1),1<<f)^p10(outer(u,2),1<<(f+5)),1<<(3+2*f+u-1));
 const fibers=new Map();
 for(let u=1;u<=3;u++)for(let z=1;z<=3;z++)for(let b=1;b<1024;b++){
   const [key,m]=red(p10(outer(u,z),b));
   if(!fibers.has(key))fibers.set(key,[]);
   fibers.get(key).push(m);
 }
 const root=links.concat(fibers.get(0n)||[]);
 function compatible(a,b){
   const eq=root.slice();
   if(a)for(const m of fibers.get(a.key)||[])eq.push(m^a.m);
   if(b){
     for(const m of fibers.get(b.key)||[])eq.push(m^b.m);
     for(const m of fibers.get(a.key^b.key)||[])eq.push(m^a.m^b.m);
   }
   const H=[];
   for(let x of eq){
     while(x>>3){let i=31-Math.clz32(x);if(H[i])x^=H[i];else{H[i]=x;break;}}
     if(x&&!(x>>3))return false;
   }
   return true;
 }
 const cand=[[],[],[]];
 for(let u=1;u<=3;u++)for(let z=1;z<=3;z++)for(let beta=1;beta<=3;beta++){
   if(![1,2].includes(z&beta))continue;
   for(let a=0;a<256;a++){
     const b=liftRight(a)|((beta&1)?16:0)|((beta&2)?512:0);
     const [key,m]=red(p10(outer(u,z),b));
     const c={key,m};assert(compatible(c));cand[u-1].push(c);
   }
 }
 let n=0,fail=0;
 for(const A of cand)for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){
   if(A[i].key===A[j].key)continue;
   n++;if(!compatible(A[i],A[j]))fail++;
 }
 assert.deepEqual([cand.flat().length,n,fail],[4608,3535104,15744]);
 console.log({singles:cand.flat().length,pairs:n,fail});
}
