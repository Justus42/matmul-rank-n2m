function test(){
const A=[1,2],B=[2,3],C=[3,1],p=33,q=132,mat=M=>M[0]|M[1]<<2;
const prod=(l,r)=>{let x=0n;for(let i=0;i<6;i++)if(l>>i&1)x^=BigInt(r)<<(8n*BigInt(i));return x};
const rr=(u,d)=>((d&1)?((u&3)|((u&4)<<2)):0)^((d&2)?(((u&3)<<2)|((u&4)<<3)):0),app=(M,z)=>((z&1)?M[0]:0)^((z&2)?M[1]:0);
const co=(M,N,z,k)=>{let a=app(M,z),b=app(N,z);let e=[0,1,2,3].map(p=>((a>>(p>>1)&1)*(M[k]>>(p&1)&1))^((b>>(p>>1)&1)*(N[k]>>(p&1)&1)));return [e[0]^e[1],e[3]^e[1],e[1]]};
const span=v=>{let s=new Set([0n]);for(const x of v)for(const y of [...s])s.add(x^y);return [...s];};
const norm=(x,S)=>S.reduce((m,y)=>(x^y)<m?x^y:m,x);
const gs=[prod(mat(A),p),prod(mat(B),q),prod(mat(C),p^q)];
for(let z=1;z<=2;z++){
let x=co(A,C,z,0),y=co(A,C,z,1),v=co(B,C,z,0),w=co(B,C,z,1);
for(let j=0;j<3;j++){let m=0n,r=x[j]|y[j]<<1,s=v[j]|w[j]<<1;for(let k=0;k<2;k++)m^=prod(rr(j+1,r),p&(15<<(4*k)))^prod(rr(j+1,s),q&(15<<(4*k)));gs.push(m);}
}
let spaces=[[0]],ns=new Set(["0"]);
for(const S of spaces)for(let i=1;i<16;i++)if(!S.includes(i)){const W=[...S,...S.map(t=>t^i)].sort((a,b)=>a-b);if(!ns.has(W.join())){ns.add(W.join());spaces.push(W)}}
let results=[];
for(const V of spaces){const red=x=>Math.min(...V.map(y=>x^y)),sh=x=>red(x&15)|(red(x>>4)<<4);
if(!sh(p)||!sh(q)||sh(p)===sh(q))continue;
const project=x=>{let y=0n;for(let j=0;j<6;j++)y|=BigInt(sh(Number(x>>(8n*BigInt(j))&255n)))<<(8n*BigInt(j));return y;};
const W=span(gs.map(project)),G=span(gs.slice(0,3).map(project));if(W.length!==32||G.length!==8)throw "dims";
let rights=[...new Set(Array.from({length:256},(_,i)=>sh(i)))].filter(Boolean);
let maxFixedIntersection=0;for(let u=1;u<=7;u++)for(let d=1;d<=3;d++){const v=[0n,...rights.map(b=>prod(rr(u,d),b)).filter(x=>W.includes(x))];maxFixedIntersection=Math.max(maxFixedIntersection,Math.log2(span(v.map(x=>norm(x,G))).length));}let buckets=new Map(),pure=0,allRanks=new Set(), witnesses={};
for(let u=1;u<=7;u++)for(let d=1;d<=3;d++)for(let b of rights){const x=prod(rr(u,d),b),key=norm(x,W);if(key===0n){pure++;continue;}if(!buckets.has(key))buckets.set(key,[]);buckets.get(key).push({u,d,b,x,y:norm(x,G)});}
let count=[0,0,0,0,0,0,0,0], oneEach=0, keys=[], goodBefore=rights.length*21, width=0, outer=0, fixed=0,mixed=0;
for(const [k,L] of buckets){if(span(L.map(a=>a.y)).length!==8)continue;count[0]++;keys.push(k.toString(16));width+=L.length;if(L.some(a=>a.u>3))outer++;for(let u=1;u<=7;u++)for(let d=1;d<=3;d++)if(span(L.filter(z=>z.u===u&&z.d===d).map(z=>z.y)).length===8)fixed++;if(L.some(a=>L.some(b=>a!==b&&a.u===b.u&&L.some(c=>a.u!==c.u&&span([a.y,b.y,c.y]).length===8))))mixed++;if(L.filter(z=>z.u===1).some(a=>L.filter(z=>z.u===2).some(b=>L.filter(z=>z.u===3).some(c=>span([a.y,b.y,c.y]).length===8))))oneEach++;for(let mask=1;mask<8;mask++){const a=L.filter(z=>((mask>>(z.u-1))&1)); if(span(a.map(a=>a.y)).length!==8)continue; count[mask]++;if(!witnesses[mask]){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)for(let l=j+1;l<a.length;l++)if(span([a[i].y,a[j].y,a[l].y]).length===8){witnesses[mask]={k:k.toString(16),terms:[a[i],a[j],a[l]].map(({u,d,b,x})=>[u,d,b,x.toString(16)])};break;}}}}
results.push({V,d:4-Math.log2(V.length),pure,buckets:buckets.size,count,witnesses,oneEach,keys,goodBefore,width,outer,fixed,mixed,maxFixedIntersection});
}
return {spaces:spaces.length,results};}
const assert=require('node:assert/strict');
const r=test();assert.equal(r.spaces,67);assert.equal(r.results.length,54);
const h={};
for(const x of r.results){
assert.deepEqual([x.pure,x.outer,x.fixed,x.maxFixedIntersection,x.oneEach,x.mixed,x.width],
 [0,0,0,0,0,3,27]);
assert.deepEqual(x.count,[6,3,3,5,3,5,5,6]);
(h[x.d]??=[]).push(x.buckets);
}
console.log(JSON.stringify({hist:Object.fromEntries(Object.entries(h).map(([k,a])=>[k,[a.length,...new Set(a)]])),example:r.results.find(x=>x.d===4).witnesses[1]},null,2));
