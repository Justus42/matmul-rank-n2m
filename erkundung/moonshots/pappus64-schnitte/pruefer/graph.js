
const assert=require('node:assert/strict');
const {mod,reduce,basis}=require('./cuts');
const {binaryTrits,splitTerms}=require('./fibres');
function graphs(In,fib,Tc,cuts){
 const vecs=Array.from({length:729},(_,k)=>Array.from({length:6},(_,i)=>Math.floor(k/3**i)%3));
 const code=a=>{let s=a.find(x=>x);return a.reduceRight((t,x)=>3*t+x*s%3,0);};
 const ids=vecs.map((_,i)=>i).filter(i=>vecs[i].find(x=>x)===1);
 let lines=new Map;for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++){
  let a=vecs[ids[i]],b=vecs[ids[j]],L=[ids[i],ids[j],code(a.map((x,k)=>(x+b[k])%3)),code(a.map((x,k)=>(x+2*b[k])%3))].sort((a,b)=>a-b);lines.set(L.join(),L);
 }
 assert.equal(lines.size,11011);const A=binaryTrits(80,50);let out=[];
 for(let c=0;c<5;c++){
  const B0=splitTerms(Tc,cuts[c]);
  let PP=In[c].pass.map(({K})=>{
   let B=[];for(let {x} of K)reduce(x,B,true);let free=Array.from({length:50},(_,i)=>i).filter(i=>!B[i]);assert.equal(free.length,5);
   let pi=x=>{let z=reduce(x,B,false);return free.map(i=>z[i]);};
   let coords=Array.from({length:50},(_,j)=>pi(Array.from({length:50},(_,i)=>Number(i===j))));
   let U=basis(fib[c].target.map(pi));assert.equal(U.length,3);return {coords,U,edge:[],hist:{}};
  });
  for(let L of lines.values()){
   let a=vecs[L[0]],b=vecs[L[1]],i=a.findIndex(x=>x),t=b[i]; b=b.map((x,k)=>mod(x-t*a[k]));let j=b.findIndex(x=>x),bb=b[j];
   let free=[0,1,2,3,4,5].filter(k=>k!==i&&k!==j),P=[],ker=[];
   for(let z=0;z<50;z++){let {a:v,B}=B0[z],s=A.zero(),ta=v[i],tb=mod(v[j]-ta*a[j])*bb%3;
    for(let k=0;k<4;k++){let t=mod(v[free[k]]-ta*a[free[k]]-tb*b[free[k]]);if(t)for(let m=0;m<20;m++)A.put(s,k*20+m,t*B[m]%3);}
    A.put(s,80+z,1);if(A.cut(s,P,true)){let q=[];for(let z=0;z<50;z++){let v=A.get(s,80+z);if(v)q.push([z,v]);}ker.push(q);}
   }
   for(let Q of PP){let V=ker.map(v=>Array.from({length:5},(_,i)=>v.reduce((s,[z,a])=>s+a*Q.coords[z][i],0)%3));
    let B=basis(V);let d=B.length+3-basis([...B,...Q.U]).length;
    Q.hist[d]=(Q.hist[d]??0)+1;if(d)Q.edge.push([L,d]);
   }
  }
  out.push(PP.map(({edge,hist})=>{
   let G=new Map;for(let [L] of edge)for(let a of L){if(!G.has(a))G.set(a,new Set);for(let b of L)if(a!==b)G.get(a).add(b);}
   let cl=[];function go(S,C){if(S.length===4){cl.push(S);return;}for(let i=0;i<C.length;i++)go([...S,C[i]],C.slice(i+1).filter(u=>G.get(C[i]).has(u)));}
   go([], [...G.keys()].sort((a,b)=>a-b));return {hist,edges:edge.length,n:cl.length,cl};
  }));
 }
 return out;
}
module.exports=graphs;
