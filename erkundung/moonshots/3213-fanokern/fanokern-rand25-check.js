#!/usr/bin/env node
'use strict';
const assert=require('node:assert/strict');
const out=[];
for(let d=0;d<=13;d++){
 let viable=[];
 for(let g=0;g<=d;g++)for(let t=0;2*t<=g;t++){
  const r=38-d, floor=Math.ceil((91-3*g-t)/2), e=r-floor;
  if(e<0||(g===d&&t-2*e>0))continue;
  viable.push({g,t,e});
 }
 out.push({d,r:38-d,viable});
}
assert.equal(out.find(x=>x.viable.length).d,13);
assert.deepEqual(out[13].viable,[{g:12,t:5,e:0},{g:12,t:6,e:0}]);
console.log('Erster Rand:',JSON.stringify(out[13]));
if(process.argv.includes('--nachbarn')){
  const scan=((dWanted)=>{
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
 if(4-Math.log2(V.length)!==dWanted)continue;const red=t=>Math.min(...V.map(x=>x^t)),sh=t=>red(t&15)|(red(t>>4)<<4);
 if(!sh(p)||!sh(q)||sh(p)===sh(q))continue;
 const G=gs.map(x=>{let y=0n;for(let j=0;j<4;j++)y|=BigInt(sh(Number(x>>(8n*BigInt(j))&255n)))<<(8n*BigInt(j));return y;});
 let ker=[],rank1=[],seen=new Set(["0"]);
 for(let i=1;i<512;i++){let R=G.reduce((s,x,j)=>s^((i>>j&1)?x:0n),0n);if(!R){ker.push(i);continue};if(seen.has(R.toString()))continue;seen.add(R.toString());
  let rows=Array.from({length:4},(_,j)=>Number(R>>(8n*BigInt(j))&255n));let S=[...new Set(rows.filter(Boolean))];if(S.length!==1)continue;let a=rows.reduce((s,x,j)=>s|(+!!x<<j),0),u=a&3,v=a>>2;if(!u||!v||u===v)rank1.push({i,a,b:S[0]});
 }
 let compatible=codes.filter(x=>ker.every(i=>!x[i])),sr=compatible.filter(x=>rank1.every(z=>!x[z.i]));
 
 let gg=[];let uq=new Set();for(let i=0;i<512;i++){let R=G.reduce((s,x,j)=>s^((i>>j&1)?x:0n),0n);if(!uq.has(R.toString())){uq.add(R.toString());gg.push([Number(R)>>>0,i]);}}
 const right=[...new Set(Array.from({length:16},(_,i)=>red(i)))], id=(u,f)=>Number(prod(rr(u,1),f)^prod(rr(u,2),f<<4))>>>0;
 const r0=[sh(p),sh(q),sh(p^q)], a0=[mat(A),mat(B),mat(C)], lrank=a=>{let u=a&3,v=a>>2;return a&&(!u||!v||u===v)?1:2};
 const trivial=(a,r)=>r0.some((b,i)=>r===b&&lrank(a^a0[i])===1);
 const id0=right.flatMap(f=>right.map(g=>[id(1,f)^id(2,g),f|g<<4]));
 function okProd(X){let l=0,r=0;for(let i=0;i<4;i++){let t=X>>>(8*i)&255;if(!t)continue;if(r&&r!==t)return false;r=t;l|=1<<i}return l===0||lrank(l)===1}
 let qs=[];for(let u=1;u<=3;u++)for(let xi=1;xi<=3;xi++)for(let f of right)for(let g of right){let r=f|g<<4,a=rr(u,xi);if(r&&!trivial(a,r))qs.push({u,xi,r,a,Q:Number(prod(a,r))>>>0})}
 function eq(q){let out=[];for(let [Z,m] of gg)for(let [I,ff] of id0)if(okProd(Z^I^q))out.push([m,ff]);return out}
 const mx=(m,ff,t)=>{let v0=codes[0][m]>>t&1;return [((codes[1<<t][m]>>t&1)^v0)|(((codes[1<<(3+t)][m]>>t&1)^v0)<<1)|(ff<<2),v0]}
 function check(rows){for(let t=0;t<3;t++){let st=Array(10).fill(0);for(let [m,ff] of rows){let [h,c0]=mx(m,ff,t);for(let j=9;j>=0;j--)if(h>>j&1){let e=st[j];if(e){h^=e>>>1;c0^=e&1}else{st[j]=(h<<1)|c0;break}}if(!h&&c0)return false;}}return true}
 const base=eq(0);
 if(!check(base)){results.push({V,base:false,n:qs.length});continue}
 for(let z of qs){z.E=eq(z.Q);z.ok=check(base.concat(z.E));}
 let fail=0, baselineFail=0, cases=[];
 for(let i=0;i<qs.length;i++)for(let j=i+1;j<qs.length;j++){
  let a=qs[i],b=qs[j];if(!a.ok||!b.ok)continue;
  const old=base.concat(a.E,b.E),pre=check(old);
  if(!pre){baselineFail++;continue}
  let ex=eq(a.Q^b.Q);if(!check(old.concat(ex))){fail++;if(cases.length<5)cases.push([{u:a.u,xi:a.xi,r:a.r},{u:b.u,xi:b.xi,r:b.r}]);}
 }
 results.push({V,base:true,n:qs.length,baselineFail,fail,cases});

}
return {total:spaces.length,results};
});
  const r=scan(2);
  assert.equal(r.results.length,32);
  let c=r.results.reduce((n,x)=>n+x.fail,0);
  assert.equal(c,12960);
  console.log('Rechte Quotienten:',r.results.length,'neue Zwei-Nachbar-Ausschlüsse:',c);
}

