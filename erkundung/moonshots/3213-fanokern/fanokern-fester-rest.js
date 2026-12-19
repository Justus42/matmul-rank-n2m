#!/usr/bin/env node
'use strict';
const assert=require('node:assert/strict');
const toy=(()=>{
const terms=[];for(let u of [1,2,3,4])for(let k=0;k<2;k++)terms.push({u,k,c:u===1?2:u===2?1:u});
const gf=(a,b)=>{let r=0;for(let i=0;i<4;i++){if(b>>i&1)r^=a;a<<=1;if(a&16)a^=19;}return r},
iv=x=>{for(let y=1;y<16;y++)if(gf(x,y)===1)return y;throw Error('zero')};
const rank=vv=>{let B=[];for(let a of vv){a=a.slice();for(let i=0;i<a.length;i++){if(!a[i])continue;if(B[i]){let c=a[i];a=a.map((x,j)=>x^gf(c,B[i][j]))}else{let c=iv(a[i]);B[i]=a.map(x=>gf(c,x));break}}}return B.filter(Boolean).length};
const tau=2,t=terms, lam=t.map(z=>gf(z.k?tau:1,(z.u&1?1:0)^(z.u&2?tau:0)^(z.u&4?1:0))), d1=t.map(z=>gf((z.u>>1)&1,iv((z.u&1?1:0)^(z.u&2?tau:0)^(z.u&4?1:0)))),d2=t.map(z=>z.u>>2&1);
let K=[];for(let m=1;m<256;m++)if(t.reduce((x,z,j)=>x^((m>>j&1)?z.c:0),0)===0)K.push(lam.map((x,j)=>(m>>j&1)?iv(x):0));
const mul=(V,D)=>V.map(x=>x.map((y,j)=>gf(y,D[j]))), M=K.concat(mul(K,d1),mul(K,d2)), M1=M.concat(mul(M,d1),mul(M,d2));
const par=x=>{let b=0;while(x){b^=1;x&=x-1}return b};
for(let a=0;a<64;a++)for(let b=0;b<4;b++){
 let out=t.reduce((s,z)=>s^(par(z.u&(a>>(3*z.k)&7))&&(b>>z.k&1)?z.c:0),0);
 if(out!==((b&1?a&7:0)^(b&2?a>>3:0)))throw Error('Brent');
}
return {term:t,dim:[rank(K),rank(M),rank(M1)],checks:256};
})();
assert.deepEqual(toy.dim,[5,6,7]);
const mixed=(()=>{
const GL=[];for(let a=1;a<4;a++)for(let b=1;b<4;b++)if(a!==b)GL.push([a,b]);
const app=(M,z)=>((z&1)?M[0]:0)^((z&2)?M[1]:0);
const sym=(A,C,z,k)=>{let a=app(A,z),c=app(C,z);const entries=[0,1,2,3].map(p=>((a>>(p>>1)&1)*(A[k]>>(p&1)&1))^((c>>(p>>1)&1)*(C[k]>>(p&1)&1)));return [entries[0]^entries[1],entries[3]^entries[1],entries[1]]};
let results=[];
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++){
 let A=GL[i],B=GL[j],C=GL[k],o=[];
 for(let z=1;z<4;z++){
  let h0=sym(A,C,z,0),h1=sym(A,C,z,1),p0=sym(B,C,z,0),p1=sym(B,C,z,1);
  let rows=h0.map((v,l)=>[v|h1[l]<<1,p0[l]|p1[l]<<1]);
  let eligible=rows.flatMap(([r,s],l)=> (r||s)&&(!r||!s||r===s)?[l+1]:[]);
  let nz=[app(A,z),app(B,z),app(C,z)];
  let avoid=Array.from({length:8},(_,h)=>h).filter(h=>eligible.every(i=>!(h>>(i-1)&1))).map(h=>((h&1)?1:0)^((h&2)?2:0)^((h&4)?3:0));
  let forced=nz.some(u=>!avoid.includes(u));
  o.push({z,rows,eligible,nz,forced});
 }
 results.push({i,j,k,forms:[A,B,C],o});
}
return {GL,results};
})();
let noSwap=mixed.results.filter(x=>!x.o.some(y=>y.forced)).map(x=>[x.i,x.j,x.k]);
assert.deepEqual(noSwap,[[0,3,4],[1,2,5]]);
const local=(()=>{
const A=[1,2],B=[2,3],C=[3,1],p=33,q=132,mat=M=>M[0]|M[1]<<2;
const prod=(l,r)=>{let x=0n;for(let i=0;i<4;i++)if(l>>i&1)x^=BigInt(r)<<(8n*BigInt(i));return x};
const rr=(u,d)=>((d&1)?u:0)^((d&2)?(u<<2):0),app=(M,z)=>((z&1)?M[0]:0)^((z&2)?M[1]:0);
const right=(k,b)=>b>>>(4*k)&15;
const coeff=(M,N,z,k)=>{let a=app(M,z),b=app(N,z);let e=[0,1,2,3].map(p=>((a>>(p>>1)&1)*(M[k]>>(p&1)&1))^((b>>(p>>1)&1)*(N[k]>>(p&1)&1)));return [e[0]^e[1],e[3]^e[1],e[1]]};
let gs=[prod(mat(A),p),prod(mat(B),q),prod(mat(C),p^q)],gam=[[],[]];
for(let z=1;z<=2;z++){
 let x=coeff(A,C,z,0),y=coeff(A,C,z,1),v=coeff(B,C,z,0),w=coeff(B,C,z,1);
 for(let j=0;j<3;j++){
  const r=x[j]|y[j]<<1,s=v[j]|w[j]<<1,u=j+1;
  let m=0n;for(let k=0;k<2;k++)m^=prod(rr(u,r),right(k,p)<<(4*k))^prod(rr(u,s),right(k,q)<<(4*k));
  gs.push(m);
 }
 gam[z-1]=[A,B,C].map(M=>app(M,z));
}
let codes=[];
for(let h=0;h<64;h++){
 let cs=[1,2,4];
 for(let z=0;z<2;z++)for(let j=0;j<3;j++){
  cs.push(gam[z].reduce((r,n,t)=>{
   let e=h>>(3*z+t)&1,b=j===2?e:(n>>j&1)^e;
   return r|(b<<t);
  },0))
 }
 codes.push(Array.from({length:512},(_,i)=>cs.reduce((r,c,j)=>r^((i>>j&1)?c:0),0)));
}
let spaces=[[0]],seen=new Set(["0"]);
for(let V of spaces)for(let x=1;x<16;x++)if(!V.includes(x)){let W=V.concat(V.map(a=>a^x)).sort((a,b)=>a-b),key=W.join();if(!seen.has(key)){seen.add(key);spaces.push(W)}}
let results=[];
for(let V of spaces){
 const red=t=>Math.min(...V.map(x=>x^t)),sh=t=>red(t&15)|(red(t>>4)<<4);
 if(!sh(p)||!sh(q)||sh(p)===sh(q))continue;
 const G=gs.map(x=>{let y=0n;for(let j=0;j<4;j++)y|=BigInt(sh(Number(x>>(8n*BigInt(j))&255n)))<<(8n*BigInt(j));return y;});
 let ker=[],rank1=[],seen=new Set(["0"]);
 for(let i=1;i<512;i++){let R=G.reduce((s,x,j)=>s^((i>>j&1)?x:0n),0n);if(!R){ker.push(i);continue};if(seen.has(R.toString()))continue;seen.add(R.toString());
  let rows=Array.from({length:4},(_,j)=>Number(R>>(8n*BigInt(j))&255n));let S=[...new Set(rows.filter(Boolean))];if(S.length!==1)continue;let a=rows.reduce((s,x,j)=>s|(+!!x<<j),0),u=a&3,v=a>>2;rank1.push({i,a,b:S[0],leftR:(!u||!v||u===v)?1:2});
 }
 let compatible=codes.filter(x=>ker.every(i=>!x[i])),sr=compatible.filter(x=>rank1.every(z=>!x[z.i]));
 results.push({V,d:4-Math.log2(V.length),dim:Math.log2(seen.size),possible:compatible.length,survive:sr.length,ranks:rank1.length,example:rank1[0]});
}
return {total:spaces.length,results};
})();
assert.equal(local.total,67);assert.equal(local.results.length,54);
assert.ok(local.results.every(x=>x.dim===5&&x.ranks===3&&x.possible===64));
const neighbor=(()=>{
const A=[1,2],B=[2,3],C=[3,1],p=33,q=132,mat=M=>M[0]|M[1]<<2;
const prod=(l,r)=>{let x=0n;for(let i=0;i<4;i++)if(l>>i&1)x^=BigInt(r)<<(8n*BigInt(i));return x};
const rr=(u,d)=>((d&1)?u:0)^((d&2)?(u<<2):0),app=(M,z)=>((z&1)?M[0]:0)^((z&2)?M[1]:0);
const right=(k,b)=>b>>>(4*k)&15;
const coeff=(M,N,z,k)=>{let a=app(M,z),b=app(N,z);let e=[0,1,2,3].map(p=>((a>>(p>>1)&1)*(M[k]>>(p&1)&1))^((b>>(p>>1)&1)*(N[k]>>(p&1)&1)));return [e[0]^e[1],e[3]^e[1],e[1]]};
let gs=[prod(mat(A),p),prod(mat(B),q),prod(mat(C),p^q)],gam=[[],[]];
for(let z=1;z<=2;z++){
 let x=coeff(A,C,z,0),y=coeff(A,C,z,1),v=coeff(B,C,z,0),w=coeff(B,C,z,1);
 for(let j=0;j<3;j++){
  const r=x[j]|y[j]<<1,s=v[j]|w[j]<<1,u=j+1;
  let m=0n;for(let k=0;k<2;k++)m^=prod(rr(u,r),right(k,p)<<(4*k))^prod(rr(u,s),right(k,q)<<(4*k));
  gs.push(m);
 }
 gam[z-1]=[A,B,C].map(M=>app(M,z));
}
let codes=[];
for(let h=0;h<64;h++){
 let cs=[1,2,4];
 for(let z=0;z<2;z++)for(let j=0;j<3;j++){
  cs.push(gam[z].reduce((r,n,t)=>{
   let e=h>>(3*z+t)&1,b=j===2?e:(n>>j&1)^e;
   return r|(b<<t);
  },0))
 }
 codes.push(Array.from({length:512},(_,i)=>cs.reduce((r,c,j)=>r^((i>>j&1)?c:0),0)));
}
let spaces=[[0]],seen=new Set(["0"]);
for(let V of spaces)for(let x=1;x<16;x++)if(!V.includes(x)){let W=V.concat(V.map(a=>a^x)).sort((a,b)=>a-b),key=W.join();if(!seen.has(key)){seen.add(key);spaces.push(W)}}
let results=[];
for(let V of spaces){
 const red=t=>Math.min(...V.map(x=>x^t)),sh=t=>red(t&15)|(red(t>>4)<<4);
 if(!sh(p)||!sh(q)||sh(p)===sh(q))continue;
 const G=gs.map(x=>{let y=0n;for(let j=0;j<4;j++)y|=BigInt(sh(Number(x>>(8n*BigInt(j))&255n)))<<(8n*BigInt(j));return y;});
 let ker=[],rank1=[],seen=new Set(["0"]),local=[];
 for(let i=1;i<512;i++){let R=G.reduce((s,x,j)=>s^((i>>j&1)?x:0n),0n);if(!R){ker.push(i);continue};if(seen.has(R.toString()))continue;seen.add(R.toString());local.push([i,R]);
  let rows=Array.from({length:4},(_,j)=>Number(R>>(8n*BigInt(j))&255n));let S=[...new Set(rows.filter(Boolean))];if(S.length!==1)continue;let a=rows.reduce((s,x,j)=>s|(+!!x<<j),0),u=a&3,v=a>>2;if(!u||!v||u===v)rank1.push({i,a,b:S[0]});
 }
 let compatible=codes.filter(x=>ker.every(i=>!x[i])),sr=compatible.filter(x=>rank1.every(z=>!x[z.i]));
 
 function typ(R){let a=0,b=0;for(let j=0;j<4;j++){let v=Number(R>>(8n*BigInt(j))&255n);if(!v)continue;if(b&&b!==v)return 0;b=v;a|=1<<j;}let v=a>>2,u=a&3;return a&&(!u||!v||u===v)?a:0;}
 const good=new Set([0]);for(let a=1;a<16;a++)good.add(red(a));let neighbors=0,trivial=0,necessary=0,conditional=0,example=null,dead=[],co=[];
 for(let u=1;u<=3;u++)for(let xi=1;xi<=3;xi++)for(let b0 of good)for(let b1 of good){
  let b=b0|(b1<<4);if(!b)continue;let a=rr(u,xi),q0=prod(a,b);
  neighbors++;
  if([[mat(A),sh(p)],[mat(B),sh(q)],[mat(C),sh(p^q)]].some(([L,B])=>b===B&&typ(prod(a^L,b)))){trivial++;continue;}
  let moves=local.filter(([i,R])=>typ(R^q0));
  if(!moves.length)continue;
  let succ=compatible.filter(code=>moves.some(([i])=>code[i])).length;
  if(succ===compatible.length){necessary++;example??={u,xi,b,b0,b1,moves:moves.map(x=>x[0]),coords:compatible[0]?moves.map(x=>compatible[0][x[0]]):[]};}
  else if(succ>0){conditional++;co.push({u,xi,b,b0,b1,succ,moves:moves.map(x=>x[0]),R:[sh(p),sh(q),sh(p^q)].indexOf(b),bad:codes.findIndex(z=>moves.every(([i])=>!z[i]))});}
  else dead.push([u,xi,b]);
 }
 results.push({V,d:4-Math.log2(V.length),neighbors,trivial,necessary,conditional,dead:dead.length,example,co});

}
return {total:spaces.length,results};
})();
let hist={};
for(const x of neighbor.results){
 const h=hist[x.d]??=[0,0,0,0,0,0];
 [1,x.neighbors,x.trivial,x.necessary,x.conditional,x.dead].forEach((z,i)=>h[i]+=z);
 assert.ok(x.co.length===9&&x.co.every(y=>y.succ===63&&y.R>=0));
 for(const y of x.co){
  assert.equal(y.bad,[53,30,0][y.u-1]);
  assert.ok(y.moves.length===2);
 }
}
assert.deepEqual(hist,{1:[6,162,108,0,54,0],2:[32,4320,576,0,288,0],3:[15,8505,270,0,135,0],4:[1,2295,18,0,9,0]});
console.log(JSON.stringify({toy:{checks:toy.checks,dims:toy.dim},mixed:{tests:mixed.results.length,remaining:noSwap,GL:mixed.GL},rigidity:{total:local.total,admissible:local.results.length,dim:5,products:3},neighbors:{columns:['quotients','neighbors','direct_flip','unconditional','conditional','impossible'],hist,remaining_parameters_by_outer:[53,30,0],example:neighbor.results.find(x=>x.d===4).co}},null,2));

