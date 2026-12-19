#!/usr/bin/env node
'use strict';
const assert=require('node:assert/strict');
// Koszul certificate at multiplicity 1; the width-m map is m copies.
const pop=x=>x.toString(2).replaceAll('0','').length;
function hankel(d){
 const n=d+2, s=1<<n, P=Array.from({length:s},(_,i)=>i).filter(i=>pop(i)===d), Q=Array.from({length:s},(_,i)=>i).filter(i=>pop(i)===d+1);
 const cols=[];
 for(const S of P)for(let k=0;k<2;k++){
   let x=0;for(let j=0;j<=d;j++)if(!(S>>(j+k)&1))x^=1<<(Q.indexOf(S|(1<<(j+k)))*(d+1)+j);
   cols.push(x);
 }
 let B=[];for(let x of cols)while(x){let p=31-Math.clz32(x);if(B[p])x^=B[p];else{B[p]=x;break}}
 return {d,rank:B.filter(Boolean).length,source:P.length*2,target:Q.length*(d+1),cols};
}
const cases=[0,1,2].map(hankel);assert.deepEqual(cases.map(x=>x.rank),[2,6,12]);console.log('Koszul:',JSON.stringify(cases));
const cross=(()=>{
let {cols}=cases[2];
const lists=k=>Array.from({length:16},(_,i)=>i).filter(i=>i.toString(2).replaceAll("0","").length===k),P=lists(2),Q=lists(3);
const wedge=(a,S)=>Q.reduce((z,T,i)=>{let diff=T^S;return z|(((S&T)===S&&(diff&a)!==0)?1<<i:0)},0);
let inv=[];for(let i=0;i<4096;i++){let x=cols.reduce((z,c,j)=>z^((i>>j&1)?c:0),0);assert.equal(inv[x],undefined);inv[x]=i}
let r=[],actual=[];
for(let a=1;a<16;a++)for(let ap=1;ap<16;ap++){let wa=P.map(S=>wedge(a,S)),wb=P.map(S=>wedge(ap,S));
let basis=[];for(let S=0;S<6;S++){let w=wb[S];if(w&&!basis.some(x=>x===w)&&!(basis.length===2&&(basis[0]^basis[1])===w))basis.push(w);if(basis.length===3)break}
let images=Array.from({length:6},(_,t)=>basis.map(w=>{let k=Math.floor(t/3),j=t%3;let y=0;for(let p=0;p<4;p++)if(w>>p&1)y|=1<<(3*p+j);let inp=inv[y];return wa.reduce((z,c,p)=>z^((inp>>(2*p+k)&1)?c:0),0)}));
let ok=[],self=[];for(let c=0;c<64;c++){let y=images.reduce((z,v,i)=>z.map((x,j)=>x^((c>>i&1)?v[j]:0)),[0,0,0]);if(y.every(x=>!x))ok.push(c);if(a===ap&&y.join()===basis.join())self.push(c)}r.push({a,ap,e:Math.log2(ok.length),ok,self})}return r
})();
let adj=Array.from({length:16},()=>new Set()),counts={};
for(const x of cross){counts[x.e]=(counts[x.e]||0)+1;
 if(x.a!==x.ap&&x.e){assert.equal(x.e,1);let [u,v]=[x.ok[1]&7,x.ok[1]>>3];assert.ok(!u||!v||u===v);adj[x.a].add(x.ap);adj[x.ap].add(x.a)}}
assert.deepEqual(counts,{0:168,1:42,3:15});
const seen=new Set(),components=[];
for(let i=1;i<16;i++)if(!seen.has(i)){let p=[i];seen.add(i);for(let z of p)for(let y of adj[z])if(!seen.has(y)){seen.add(y);p.push(y)}components.push(p.sort((a,b)=>a-b))}
assert.deepEqual(components,[[1,2,3,4,5,6,8,10,12,15],[7,9,14],[11],[13]]);
console.log('Kreuzkerne:',counts,'Komponenten:',JSON.stringify(components));
if(process.argv.includes('--voll'))console.log(JSON.stringify(cross,null,2));

const tests=[];
const gf=(a,b)=>{let x=0;for(let i=0;i<2;i++)if(b>>i&1)x^=a<<i;return x};
const per=x=>((x&1)<<1)|(x>>1);
const tab=(a,b)=>cross.find(x=>x.a===a&&x.ap===b);
const pack=(eta,w)=>(eta&1?w:0)^(eta&2?w<<3:0);
for(let u=1;u<8;u++)for(let i=1;i<=3;i++)for(let j=i+1;j<=3;j++){
 let a=gf(u,i),b=gf(u,j),e=per(j),f=per(i),sol=[];
 for(let w=0;w<8;w++)for(let z=0;z<8;z++)
 if(tab(a,a).self.includes(pack(e,w))&&tab(b,b).self.includes(pack(f,z))&&tab(a,b).ok.includes(pack(e,z))&&tab(b,a).ok.includes(pack(f,w)))sol.push([w,z]);
 if(sol.length)tests.push([u,i,j]);
}
const tr=[];
for(let u=1;u<=7;u++){
 const a=[1,2,3].map(x=>gf(u,x)),counts=[];
 for(let j=0;j<3;j++){
 let ok=0;
 for(let h=0;h<8;h++)for(let f=0;f<8;f++)for(let g=0;g<8;g++){
  let G=[(h^f)|(f<<3),g|((h^g)<<3),g|(f<<3)];
  if(G.every((v,i)=>(i===j?tab(a[i],a[j]).self:tab(a[i],a[j]).ok).includes(v)))ok++;
 }
 counts.push(ok);
 }
 tr.push([u,counts]);
}
const allowed=new Set(components[0]),within=[1,4,5];
const pairs=tests.filter(([u,i,j])=>allowed.has(gf(u,i))&&allowed.has(gf(u,j)));
const triples=tr.filter(([u,n])=>n.every(x=>x>0)&&[1,2,3].every(i=>allowed.has(gf(u,i)))).map(x=>x[0]);
assert.deepEqual(pairs,[[1,2,3],[4,1,3],[5,1,2]]);
assert.deepEqual(triples,within);
console.log('Paar-Typen ohne Komponentenfilter:',JSON.stringify(tests));
console.log('Dreier-Ausgabevarianten je u:',JSON.stringify(tr));
console.log('Nach Komponentenfilter: Paare',JSON.stringify(pairs),'Dreier',JSON.stringify(triples));

