
'use strict';
const assert=require('node:assert/strict');
function span(v){const A=[0];for(const x of v)if(!A.includes(x))A.push(...A.map(y=>y^x));return A;}
const dim=A=>Math.log2(A.length), rank=v=>dim(span(v));
function test(n,ys,delta){
 const s=ys.length, mask=2**n-1,U=Array.from({length:2**s},(_,i)=>i),V=span(ys);
 assert.equal(dim(V),s);
 const C=span(ys.map((y,i)=>(1<<i)|(y<<n)));
 const isColor=x=>!(x&mask)||!(x>>n)||(x&mask)===(x>>n);
 assert.equal(C.filter(isColor).length,1);
 const h=Math.log2(V.filter(x=>U.includes(x)).length);
 const q=Array(2**(2*n)).fill(-1), reps=[];
 for(let x=0;x<q.length;x++)if(q[x]<0){reps.push(x);for(const y of C)q[x^y]=x;}
 const es=[new Set(),new Set(),new Set()];
 for(let x=0;x<=mask;x++){es[0].add(q[x]);es[1].add(q[x<<n]);es[2].add(q[x|(x<<n)]);}
 assert.equal([...es[0]].filter(x=>es[1].has(x)&&es[2].has(x)).length,2**h);
 let seen=new Set(),total=0,passed=0;
 function check(B){
   const D=[...new Set(span(B).map(x=>q[x]))].sort((a,b)=>a-b),key=D.join(',');
   if(seen.has(key))return;seen.add(key);total++;
   assert.equal(D.length,2**delta);
   const S=D.flatMap(x=>C.map(y=>x^y)),R=span(S.filter(isColor));
   const ok=dim(R)>=s+delta-1;
   const ds=es.map(E=>D.filter(x=>E.has(x)));
   const triple=ds[0].filter(x=>ds[1].includes(x)&&ds[2].includes(x));
   const L=ds.reduce((a,b)=>a+dim(b),0)-rank(ds.flat());
   assert.ok(L<=delta+dim(triple));assert.ok(dim(triple)<=h);
   assert.ok(Math.log2(R.filter(x=>q[x]===0).length)<=L);
   if(ok){passed++;assert.ok(delta+Math.min(delta,h)>=s-1);}
   if(delta===1)assert.equal(ok,es.filter(e=>e.has(D[1])).length>=s);
 }
 if(delta===1)for(const d of reps.slice(1))check([d]);
 else if(delta===2)for(let i=1;i<reps.length;i++)for(let j=i+1;j<reps.length;j++)check([reps[i],reps[j]]);
 else throw Error('delta nur 1 oder 2');
 if(delta===1&&s>=4)assert.equal(passed,0);
 if(delta===1&&s===3)assert.equal(passed,2**h-1);
 if(delta===1&&s===2)assert.equal(passed,9-2*(2**h-1));
 console.log({n,s,h,delta,total,passed});
}
for(const [n,ys] of [[4,[4,8]],[3,[2,4]],[2,[2,3]],[6,[8,16,32]],[5,[4,8,16]],[4,[2,4,8]],[3,[2,4,3]],[4,[2,4,8,3]]])test(n,ys,1);
for(const [n,ys] of [[4,[4,8]],[4,[2,4,8]],[4,[2,4,8,3]]])test(n,ys,2);

// Unabhaengige Kontrolle des scharfen Beispiels inklusive echtem W.
// Positionen: erste Ausgabekomponente 5 Bits, zweite 5 Bits.
const C=span([1|(4<<5),2|(8<<5),4|(16<<5)]);
const S=span([1|(4<<5),2|(8<<5),4|(16<<5),5]);
const lifts=[5,(4^16)<<5,4|(4<<5)];
const R=span(lifts);
assert.equal(dim(R),3);assert.ok(lifts.every(x=>S.includes(x)));
const missing=S.find(z=>!R.includes(z));
const anchors=[missing&31,missing&~31,0];
const basisW=[1,2,3].flatMap((h,j)=>[h|(anchors[j]<<2),h|((anchors[j]^lifts[j])<<2)]);
const W=span(basisW);
assert.equal(rank(basisW),6);
assert.deepEqual(W.filter(z=>(z&3)===0).map(z=>z>>2).sort((a,b)=>a-b),S.slice().sort((a,b)=>a-b));
assert.equal(dim(C),3);
console.log('Expliziter W-Zeuge:',basisW);

