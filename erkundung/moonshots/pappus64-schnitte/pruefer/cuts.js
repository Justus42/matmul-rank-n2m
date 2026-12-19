
const assert=require('node:assert/strict');
const fs=require('node:fs');
const mod=x=>(x%3+3)%3;
function reduce(x,P,ins,lim=x.length){x=x.slice();for(let j=0;j<lim;j++)if(x[j]){if(!P[j]){if(ins){P[j]=x.map(z=>z*x[j]%3);return null;}continue;}
let t=x[j],u=P[j];for(let k=j;k<x.length;k++)x[k]=mod(x[k]-t*u[k]);}return x;}
function basis(V){let B=[];for(let x of V)reduce(x,B,true);return B.filter(Boolean);}
function q13(){
 let S=fs.readFileSync('PappusData13.lean','utf8').split('def q13 : List Term := [')[1].split(']')[0];
 let T=[...S.matchAll(/\((\d+),\s*(\d+),\s*(\d+)\)/g)].map(t=>t.slice(1).map((w,i)=>Array.from({length:[6,26,39][i]},(_,j)=>{let b=Number(BigInt(w)>>BigInt(j*8)&255n);return mod(b%2?-(b+1)/2:b/2);})));
 assert.equal(T.length,64); // 16 mod 3 = 1.
 let C=new Uint8Array(6084);for(let [a,b,c] of T)for(let i=0;i<6;i++)if(a[i])for(let j=0;j<26;j++)if(b[j])for(let k=0;k<39;k++)if(c[k]){
 let u=(26*i+j)*39+k;C[u]=(C[u]+a[i]*b[j]*c[k])%3;}
 for(let i=0;i<6;i++)for(let j=0;j<26;j++)for(let k=0;k<39;k++)assert.equal(C[(26*i+j)*39+k],Number(i%2===(j/13|0)&&(i/2|0)===(k/13|0)&&j%13===k%13));
 return {T};
}
function colour(T,m){return T.map(([a,b])=>[0,1,2].map(j=>Array.from({length:3*m},(_,k)=>{
 let i=k/m|0,h=k%m,x=a[2*i]*b[h],y=a[2*i]*b[m+h],z=a[2*i+1]*b[h],v=a[2*i+1]*b[m+h];return mod(j===0?y:j===1?-z:x-v-y+z);
})));}
const zero=()=>Array(13).fill(0), plus=(a,b,s=1)=>a.map((x,j)=>(x+s*b[j])%3);
function rref(V){let B=[];for(let v of V){v=v.slice();for(let [p,u] of B)if(v[p])v=plus(v,u,3-v[p]);let j=v.findIndex(x=>x);if(j<0)continue;let c=v[j];if(c===2)v=v.map(x=>2*x%3);for(let z=0;z<B.length;z++){let [p,u]=B[z];if(u[j])B[z]=[p,plus(u,v,3-u[j])];}B.push([j,v]);B.sort((a,b)=>a[0]-b[0]);}return B.map(x=>x[1]);}
const code=v=>v.reduceRight((s,x)=>3*s+x,0), key=B=>B.map(code).join(",");
const points=B=>{let P=[];for(let n=1;n<3**B.length;n++){let v=zero(),first=0;for(let j=0;j<B.length;j++){let s=Math.floor(n/3**j)%3;if(s&&!first)first=s;if(s)v=plus(v,B[j],s);}if(first===1)P.push(v);}
return P;};
function allCuts(T){
 const C=colour(T,13);
 assert.equal(basis(C.map(x=>x.flat())).length,25);
 const H=[0,1,2].map(i=>basis(C.map(x=>x[i])));
 assert.deepEqual(H.map(x=>x.length),[8,8,9]);
 const M=[null,new Map,new Map,new Map], allh=[];
 for(let c=0;c<3;c++){let V=H[c],h=[0,0,0,0];
  let X=Array(39).fill(0);function rec(i){if(i===V.length){let b=rref([X.slice(0,13),X.slice(13,26),X.slice(26)]);h[b.length]++;if(b.length){let k=key(b),d=M[b.length].get(k);if(!d){d={b,c:[0,0,0]};M[b.length].set(k,d);}d.c[c]++;}return;}
  rec(i+1);for(let n=0;n<2;n++){for(let j=0;j<39;j++)X[j]=(X[j]+V[i][j])%3;rec(i+1);}for(let j=0;j<39;j++)X[j]=(X[j]+V[i][j])%3;}
  rec(0);allh.push(h);}
 assert.deepEqual(M.slice(1).map(m=>m.size),[109,8898,2896]);
 assert([...M[1].values()].every(v=>v.c.reduce((a,b)=>a+b)===2));
 let D2=new Map,D3=new Map;
 for(let [k,d] of M[2])D2.set(k,d.b);
 for(let [k,d] of M[3])D3.set(k,d.b);
 const V=[...M[1].values()].map(x=>x.b[0]);const planes=[...M[2].values()].map(x=>x.b);
 for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){let b=rref([V[i],V[j]]);D2.set(key(b),b);
 for(let k=j+1;k<V.length;k++){let B=rref([...b,V[k]]);if(B.length===3)D3.set(key(B),B);}}
 let index=new Map;for(let i=0;i<planes.length;i++)for(let p of points(planes[i])){let k=code(p),g=index.get(k)??[];g.push(i);index.set(k,g);}
 for(let i=0;i<planes.length;i++)for(let v of V){let b=rref([...planes[i],v]);if(b.length===3)D3.set(key(b),b);}
 for(let g of index.values())for(let j=0;j<g.length;j++)for(let k=j+1;k<g.length;k++){let b=rref([...planes[g[j]],...planes[g[k]]]);assert.equal(b.length,3);D3.set(key(b),b);}
 const log=x=>{let r=0;while(x>1&&x%3===0){x/=3;r++;}assert.equal(x,1);return r;};
 let h2={},h3={},best=[0,0],W=[[],[]];
 for(let [k,b] of D2){let v=[1,1,1];for(let p of points(b)){let a=M[1].get(String(code(p)));if(a)for(let i=0;i<3;i++)v[i]+=a.c[i];}
 let a=M[2].get(k);if(a)for(let i=0;i<3;i++)v[i]+=a.c[i];let d=v.map(log).reduce((a,b)=>a+b);h2[d]=(h2[d]??0)+1;
 if(d>best[0]){best[0]=d;W[0]=[];}if(d===best[0])W[0].push(b);}
 for(let [k,b] of D3){let v=[1,1,1];for(let u of points(b)){let a=M[1].get(String(code(u)));if(a)for(let i=0;i<3;i++)v[i]+=a.c[i];}
 for(let l=1;l<27;l++){let x=[l%3,Math.floor(l/3)%3,Math.floor(l/9)%3];if(x.find(y=>y)!==1)continue;let r=x.findIndex(y=>y);let g=rref([0,1,2].filter(j=>j!==r).map(j=>plus(b[j],b[r],(3-x[j])%3)));
 let a=M[2].get(key(g));if(a)for(let i=0;i<3;i++)v[i]+=a.c[i];}
 let a=M[3].get(k);if(a)for(let i=0;i<3;i++)v[i]+=a.c[i];let d=v.map(log).reduce((a,b)=>a+b);h3[d]=(h3[d]??0)+1;
 if(d>best[1]){best[1]=d;W[1]=[];}if(d===best[1])W[1].push(b);
 }
 assert.deepEqual(h2,{1:7968,2:4896,3:20});assert.deepEqual(h3,{2:670994,3:121984,4:1534,5:5});assert.deepEqual(best,[3,5]);
 return {h2,h3,cuts:W[1],allh};
}
module.exports={mod,reduce,basis,q13,colour,allCuts};
