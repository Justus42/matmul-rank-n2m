#!/usr/bin/env node
'use strict';
// Exact finite-field enumerator. No third-party dependencies.
// node fanokern-check.js 6      exhaustive, up to 6 intersection dimensions
// node fanokern-check.js 7      bounded: first 128 colour orbits of pointwise minimum 7
const assert=require('node:assert/strict');
const L=[[1,2,3],[1,4,5],[1,6,7],[2,4,6],[2,5,7],[3,4,7],[3,5,6]];
const enum6=()=>(()=>{
const lines=[[1,2,3],[1,4,5],[1,6,7],[2,4,6],[2,5,7],[3,4,7],[3,5,6]];
const X=[[2,0,0],[0,2,0],[0,0,2],[1,1,0],[1,0,1],[0,1,1]];
const id=x=>X.findIndex(z=>z.join()==x.join());
let local=new Map(), E=Array.from({length:3},()=>Array(3).fill(0));
function gen(j){if(j<12){for(let z=0;z<=2;z++){E[j%3][Math.floor(j/3)%3]=z;if(j>=9)G[j%3]=z;gen(j+1)}return;}}
// Enumerate edge dimensions, then triangular and solo components.
const ps=[[0,1],[0,2],[1,2]];
let e=Array(9).fill(0),g=Array(3).fill(0),el=Array.from({length:3},()=>[0,0,0]);
function register(n,ng){
 if(n+ng<2)return;
 let rem=el.map(x=>2-x.reduce((a,b)=>a+b,0)-ng);
 if(rem.some(x=>x<0))return;
 let opts=rem.map(y=>y===0?[[0,0,0]]:y===1?[[1,0,0],[0,1,0],[0,0,1]]:X);
 for(let a of opts[0])for(let b of opts[1])for(let c of opts[2]){
 let t=[a,b,c].map((x,i)=>id(x.map((v,k)=>v+el[i][k]+g[k])));
 let key=t[0]*49+t[1]*7+t[2];
 if(!local.has(key)||local.get(key)>n)local.set(key,n);
 }
}
function gs(j,n,ng){if(j==3){register(n,ng);return}for(let z=0;z<=2-ng;z++){g[j]=z;gs(j+1,n,ng+z)}}
function es(j,n){if(j==9){gs(0,n,0);return}let [a,b]=ps[Math.floor(j/3)],k=j%3;for(let z=0;z<3;z++){el[a][k]+=z;el[b][k]+=z;if(el[a].reduce((x,y)=>x+y,0)<=2&&el[b].reduce((x,y)=>x+y,0)<=2)es(j+1,n+z);el[a][k]-=z;el[b][k]-=z}}
es(0,0);
const ml=Array(343).fill(99);for(let [key,n] of local){const u=[Math.floor(key/49),Math.floor(key/7)%7,key%7];for(let m=0;m<8;m++){let t=u.map((x,j)=>m>>j&1?6:x),i=t[0]*49+t[1]*7+t[2];ml[i]=Math.min(ml[i],n)}}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const opts=[];for(let i=0;i<6;i++)for(let j=i;j<6;j++){let v=perms[i].map((a,k)=>id([0,1,2].map(c=>+(a===c)+ +(perms[j][k]===c))));if(!opts.some(w=>w.join()==v.join()))opts.push(v)}
let slots=Array.from({length:7},()=>[]);for(let l=0;l<7;l++)for(let p of lines[l])slots[p-1].push(l);


let cur=Array(7).fill(342),sol=[],all=[],vis=0;
const perms0=perms;
let {pseq,wseq}=(() => {
 let pseq=lines.map(L=>L.map(a=>a-1));
 return {pseq,wseq:pseq.map((L,i)=>L.map(x=>[49,7,1][slots[x].indexOf(i)]))};
})();
function dfs(l){
 vis++; if(l===7){all.push({rows:sol.slice(),pt:cur.map(x=>ml[x])});return}
 const p=pseq[l], w=wseq[l];
 for(let i=0;i<opts.length;i++){
 const v=opts[i],da=(v[0]-6)*w[0],db=(v[1]-6)*w[1],dc=(v[2]-6)*w[2];
 cur[p[0]]+=da;cur[p[1]]+=db;cur[p[2]]+=dc;
 let b=ml[cur[0]]+ml[cur[1]]+ml[cur[2]]+ml[cur[3]]+ml[cur[4]]+ml[cur[5]]+ml[cur[6]];
 if(b<=6){sol.push(i);dfs(l+1);sol.pop();}
 cur[p[0]]-=da;cur[p[1]]-=db;cur[p[2]]-=dc;
 }
}
let coord=(i,j,k,x)=> (x&1?i:0)^(x&2?j:0)^(x&4?k:0), perms1=[];
for(let i=1;i<=7;i++)for(let j=1;j<=7;j++)for(let k=1;k<=7;k++){let p=Array.from({length:7},(_,h)=>coord(i,j,k,h+1));if(new Set(p).size===7&&!p.includes(0))perms1.push(p)}
let oi=new Map(opts.map((x,j)=>[x.join(),j]));
let maps=perms1.map(p=>lines.map(l=>{let ll=l.map(x=>p[x-1]),j=lines.findIndex(L=>ll.every(x=>L.includes(x)));return [j,lines[j].map(x=>ll.indexOf(x))]}));let cs=perms0.map(c=>X.map(x=>X.findIndex(z=>z.join()==c.map(k=>x[k]).join())));
let seen=new Set(), reps=[];
const code=x=>x.reduce((s,j)=>21*s+j,0);
dfs(0);
let hist={};
for(let a of all){let n=a.pt.reduce((s,j)=>s+j,0);hist[n]=(hist[n]||0)+1;let k=code(a.rows);if(seen.has(k))continue;reps.push({...a,rows:a.rows.map(j=>opts[j]),n});
for(let m of maps)for(let c of cs){let out=[];for(let i=0;i<7;i++){let [j,p]=m[i];out[j]=oi.get(p.map(k=>c[opts[a.rows[i]][k]]).join())}seen.add(code(out))}}
return {reps,vis,hist,seen:seen.size,opts,X};
})();
const enum7=()=>(()=>{
const lines=[[1,2,3],[1,4,5],[1,6,7],[2,4,6],[2,5,7],[3,4,7],[3,5,6]];
const X=[[2,0,0],[0,2,0],[0,0,2],[1,1,0],[1,0,1],[0,1,1]];
const id=x=>X.findIndex(z=>z.join()==x.join());
let local=new Map(), E=Array.from({length:3},()=>Array(3).fill(0));
function gen(j){if(j<12){for(let z=0;z<=2;z++){E[j%3][Math.floor(j/3)%3]=z;if(j>=9)G[j%3]=z;gen(j+1)}return;}}
// Enumerate edge dimensions, then triangular and solo components.
const ps=[[0,1],[0,2],[1,2]];
let e=Array(9).fill(0),g=Array(3).fill(0),el=Array.from({length:3},()=>[0,0,0]);
function register(n,ng){
 if(n+ng<2)return;
 let rem=el.map(x=>2-x.reduce((a,b)=>a+b,0)-ng);
 if(rem.some(x=>x<0))return;
 let opts=rem.map(y=>y===0?[[0,0,0]]:y===1?[[1,0,0],[0,1,0],[0,0,1]]:X);
 for(let a of opts[0])for(let b of opts[1])for(let c of opts[2]){
 let t=[a,b,c].map((x,i)=>id(x.map((v,k)=>v+el[i][k]+g[k])));
 let key=t[0]*49+t[1]*7+t[2];
 if(!local.has(key)||local.get(key)>n)local.set(key,n);
 }
}
function gs(j,n,ng){if(j==3){register(n,ng);return}for(let z=0;z<=2-ng;z++){g[j]=z;gs(j+1,n,ng+z)}}
function es(j,n){if(j==9){gs(0,n,0);return}let [a,b]=ps[Math.floor(j/3)],k=j%3;for(let z=0;z<3;z++){el[a][k]+=z;el[b][k]+=z;if(el[a].reduce((x,y)=>x+y,0)<=2&&el[b].reduce((x,y)=>x+y,0)<=2)es(j+1,n+z);el[a][k]-=z;el[b][k]-=z}}
es(0,0);
const ml=Array(343).fill(99);for(let [key,n] of local){const u=[Math.floor(key/49),Math.floor(key/7)%7,key%7];for(let m=0;m<8;m++){let t=u.map((x,j)=>m>>j&1?6:x),i=t[0]*49+t[1]*7+t[2];ml[i]=Math.min(ml[i],n)}}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const opts=[];for(let i=0;i<6;i++)for(let j=i;j<6;j++){let v=perms[i].map((a,k)=>id([0,1,2].map(c=>+(a===c)+ +(perms[j][k]===c))));if(!opts.some(w=>w.join()==v.join()))opts.push(v)}
let slots=Array.from({length:7},()=>[]);for(let l=0;l<7;l++)for(let p of lines[l])slots[p-1].push(l);


let cur=Array(7).fill(342),sol=[],all=[],vis=0;
const perms0=perms;
let {pseq,wseq}=(() => {
 let pseq=lines.map(L=>L.map(a=>a-1));
 return {pseq,wseq:pseq.map((L,i)=>L.map(x=>[49,7,1][slots[x].indexOf(i)]))};
})();
function dfs(l){
 if(reps.length>=128)return;vis++; if(l===7){let pt=cur.map(x=>ml[x]);if(pt.reduce((x,y)=>x+y,0)===7)visit({rows:sol.slice(),pt});return}
 const p=pseq[l], w=wseq[l];
 for(let i=0;i<opts.length;i++){
 const v=opts[i],da=(v[0]-6)*w[0],db=(v[1]-6)*w[1],dc=(v[2]-6)*w[2];
 cur[p[0]]+=da;cur[p[1]]+=db;cur[p[2]]+=dc;
 let b=ml[cur[0]]+ml[cur[1]]+ml[cur[2]]+ml[cur[3]]+ml[cur[4]]+ml[cur[5]]+ml[cur[6]];
 if(b<=7){sol.push(i);dfs(l+1);sol.pop();}
 cur[p[0]]-=da;cur[p[1]]-=db;cur[p[2]]-=dc;
 }
}
let coord=(i,j,k,x)=> (x&1?i:0)^(x&2?j:0)^(x&4?k:0), perms1=[];
for(let i=1;i<=7;i++)for(let j=1;j<=7;j++)for(let k=1;k<=7;k++){let p=Array.from({length:7},(_,h)=>coord(i,j,k,h+1));if(new Set(p).size===7&&!p.includes(0))perms1.push(p)}
let oi=new Map(opts.map((x,j)=>[x.join(),j]));
let maps=perms1.map(p=>lines.map(l=>{let ll=l.map(x=>p[x-1]),j=lines.findIndex(L=>ll.every(x=>L.includes(x)));return [j,lines[j].map(x=>ll.indexOf(x))]}));let cs=perms0.map(c=>X.map(x=>X.findIndex(z=>z.join()==c.map(k=>x[k]).join())));
let seen=new Set(), reps=[];
const code=x=>x.reduce((s,j)=>21*s+j,0);
let hist={};
function visit(a){let n=a.pt.reduce((s,j)=>s+j,0);hist[n]=(hist[n]||0)+1;let k=code(a.rows);if(seen.has(k))return;reps.push({...a,rows:a.rows.map(j=>opts[j]),n});
for(let m of maps)for(let c of cs){let out=[];for(let i=0;i<7;i++){let [j,p]=m[i];out[j]=oi.get(p.map(k=>c[opts[a.rows[i]][k]]).join())}seen.add(code(out))}}
dfs(0);
return {reps,vis,hist,seen:seen.size,opts,X};
})();
const solveExact=((L)=>{
const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],par=x=>{let b=0;while(x){b^=1;x&=x-1}return b};
const spaces=[[],[],[],[]],spans=[new Set(),new Set(),new Set(),new Set()];
for(let x=1;x<64;x++)for(let y=x+1;y<64;y++){
 let z=x^y;if(z<y)continue;
 let U=[0,x,y,z];spaces[2].push({R:[x,y],U});
 for(let w=y+1;w<64;w++)if(!U.includes(w)){
 let V=U.concat(U.map(x=>x^w)).sort((a,b)=>a-b),key=V.join();
 if(!spans[3].has(key)){spans[3].add(key);spaces[3].push({R:[x,y,w],U:V});}
 }
}
let localCache=new Map();
const local=(p,lo,hi)=>{
 let key=p.join()+':'+lo+':'+hi;
 if(localCache.has(key))return localCache.get(key);
 let ms=[0,0,0];p.forEach((c,j)=>ms[c]|=1<<j);
 let arr=[];
 for(let d=2;d<=Math.min(3,hi);d++){
   for(let {R,U} of spaces[d]){
    if(U.slice(1).some(u=>[3,12,48].some(s=>!(u&~s))))continue;
    if(U.slice(1).some(u=>ms.some(s=>!U.includes(u&s))))continue;
    let e=[3,12,48].reduce((n,s)=>n+Math.log2(U.filter(u=>!(u&s)).length),0);
    if(e<lo||e>hi||d!==Math.max(2,e))continue;
    let cost=[3,12,48].map(s=>[3,12,48].reduce((n,t)=>s===t?n:n+Math.log2(U.filter(u=>!(u&t)).length),0));
    arr.push({e,R,cost});
   }
 }
 // d=2 additionally when hi<2.
 if(hi<2)for(let {R,U} of spaces[2]){
    if(U.slice(1).some(u=>[3,12,48].some(s=>!(u&~s))))continue;
    if(U.slice(1).some(u=>ms.some(s=>!U.includes(u&s))))continue;
    let e=[3,12,48].reduce((n,s)=>n+Math.log2(U.filter(u=>!(u&s)).length),0);
    if(e<lo||e>hi)continue;
    let cost=[3,12,48].map(s=>[3,12,48].reduce((n,t)=>s===t?n:n+Math.log2(U.filter(u=>!(u&t)).length),0));
    arr.push({e,R,cost});
 }
 localCache.set(key,arr);return arr;
};
return (A,X,limit)=>{
 const cpls=A.rows.map(r=>{for(let a of P)for(let b of P){if(r.every((x,j)=>X[x].every((t,k)=>t===+(a[j]===k)+ +(b[j]===k))))return [a,b]} throw Error('missing');});
 let T=L.flatMap((l,i)=>[0,1].map(t=>({l,p:cpls[i][t],n:[1,2,3,4,5,6,7].find(n=>l.every(x=>!par(n&x)))})));
 const slot=(i,j)=>{let r=T[i].l.indexOf(j);return r<0?0:(r+1)<<(2*i)};
 function extend(j,k){const t=T[j],i=t.l[0],l=t.l[1];return [0,1,2,3,4,5,6,7].find(x=>par(i&x)===k&&par(l&x)===1-k)}
 const ext=T.map((_,j)=>[0,extend(j,0),extend(j,1),extend(j,0)^extend(j,1)]);
 let eq=new Map();
 function tr(r){
 if(eq.has(r))return eq.get(r);let out=[];
 for(let k=0;k<3;k++){
  let s=0,b=0;for(let j=0;j<14;j++){
   let x=r>>(2*j)&3;
   if(T[j].n>>k&1)s^=x<<(2*j);
   if(ext[j][x]>>k&1)b^=1<<j;
  }out.push([s,b])
 }
 eq.set(r,out);return out;
 }
 const aa=[];for(let a=1;a<=7;a++){
 let ids=T.map((t,i)=>t.l.includes(a)?i:-1).filter(x=>x>=0);
 const lift=u=>ids.reduce((v,j,k)=>v^((u>>k&1)?slot(j,a):0),0);
 let opts=local(ids.map(i=>T[i].p[T[i].l.indexOf(a)]),A.pt[a-1],Math.min(3,A.pt[a-1]+limit-A.n)).map(({e,R,cost})=>({e,R:R.map(lift),cost,eq:R.map(lift).flatMap(tr)}));
 aa.push({a,opts,ids:ids.filter((x,i)=>!(i&1)).map(x=>x>>1),lo:A.pt[a-1]});
 }
 aa.sort((a,b)=>a.opts.length-b.opts.length);
 let budget=Array(8).fill(0);
 for(let i=6;i>=0;i--)budget[i]=budget[i+1]+aa[i].lo;
 let pending=[],cert=[],leaves={},tested=0,hit=0,stops=0,best=null,vis=0,current=[],load=Array(7).fill(0),Bs=Array(28).fill(0),Bb=Array(28).fill(0);
 function add(eqs,piv){
 for(let [s,b] of eqs){
  for(let i=27;i>=0;i--)if(s>>i&1){
   if(Bs[i]){s^=Bs[i];b^=Bb[i]}else{Bs[i]=s;Bb[i]=b;piv.push(i);break}
  }
  if(!s&&b)return false;
 }
 return true;
 }
 
 const masks=[0,1,2].map(k=>T.reduce((s,t,j)=>s|((t.n>>k&1)?3<<(2*j):0),0));
 const rank=arr=>{const B=Array(28).fill(0);let r=0;for(let s of arr)for(let k=27;k>=0;k--)if(s>>k&1){if(B[k])s^=B[k];else{B[k]=s;r++;break}}return r};
 const bits=(a,j)=>par(a&j);
 function rankTest(){
   let free=Bs.map((x,i)=>x?0:1<<i).filter(Boolean);
   function solve(j,init){let w=init;for(let i=0;i<28;i++)if(Bs[i]&&(bits(Bs[i],w)^(j<0?0:Bb[i]>>j&1)))w|=1<<i;return w}
   const ur=free.flatMap(x=>masks.map(m=>m&solve(-1,x)));
   const rows=Array.from({length:14},(_,j)=>{let w=solve(j,0);return masks.map((m,k)=>(m&w)^((ext[j][1]>>k&1)<<(2*j))^((ext[j][2]>>k&1)<<(2*j+1)));});
   const lo=rank(ur.concat(rows.flat()))-rank(ur);
   let key=free.length+':'+lo;leaves[key]=(leaves[key]||0)+1;
   if(lo>13)return false;
   if(free.length>1){pending.push({best:current.map(x=>({a:x[0],R:x[1].R,e:x[1].e})),fo:free.length});return false;}
   const move=free.length?masks.map(m=>m&solve(-1,free[0])):[0,0,0];
   let pass=0,passR=0,passClr=0;
   let options=null;
   if(free.length===1 && lo===13){
    let U=Array(28).fill(0);
    for(let s of move)for(let k=27;k>=0;k--)if(s>>k&1){if(U[k])s^=U[k];else{U[k]=s;break}}
    const red=s=>{for(let k=27;k>=0;k--)if((s>>k&1)&&U[k])s^=U[k];return s};
    let B=Array(28).fill(0),C=Array(28).fill(0n),eqs=[];
    for(let j=0;j<14;j++)for(let k=0;k<3;k++){
      let x=red(rows[j][k]),c=1n<<BigInt(3*j+k);
      for(let p=27;p>=0;p--)if(x>>p&1){if(B[p]){x^=B[p];c^=C[p]}else{B[p]=x;C[p]=c;break}}
      if(!x){
       let v=0,coef=Array(28).fill(0);
       for(let u=0;u<14;u++)for(let t=0;t<3;t++)if(c>>BigInt(3*u+t)&1n){
        v^=rows[u][t];for(let p=0;p<28;p++)if(move[t]>>p&1)coef[p]^=1<<u;
       }
       for(let p=0;p<28;p++)if(coef[p]||(v>>p&1))eqs.push([coef[p],v>>p&1]);
      }
    }
    let X=Array(14).fill(0),Y=Array(14).fill(0);
    for(let [x,y] of eqs){
     for(let p=13;p>=0;p--)if(x>>p&1){if(X[p]){x^=X[p];y^=Y[p]}else{X[p]=x;Y[p]=y;break}}
     if(!x&&y)return false;
    }
    let flex=X.map((x,i)=>x?0:1<<i).filter(Boolean);
    options=Array.from({length:1<<flex.length},(_,s)=>{let h=flex.reduce((x,v,i)=>x^((s>>i&1)?v:0),0);for(let p=0;p<14;p++)if(X[p]&&(par(h&X[p])^Y[p]))h|=1<<p;return h});
   }
   for(let jjj=0;jjj<(options?options.length:free.length?1<<14:1);jjj++){const h=options?options[jjj]:jjj;
    let rr=rows.map((t,j)=>h>>j&1?t.map((x,k)=>x^move[k]):t);
    let r=rank(rr.flat());if(r>13)continue;passR++;
    if([1,2,3,4,5,6,7].some(a=>rank(rr.map(t=>t.reduce((s,x,k)=>s^((a>>k&1)?x:0),0)))!==9))continue;pass++;
    const acc=Array.from({length:3},()=>[]);
    for(let i=0;i<14;i++)for(let k=0;k<3;k++){
      let a=T[i].l[k],z=slot(i,a),b=0n;
      for(let j=0;j<14;j++)for(let p=0;p<3;p++)if(par(rr[j][p]&z))b|=1n<<BigInt(3*j+p);
      let v=0n;for(let p=0;p<3;p++)if(a>>p&1)v|=b<<BigInt(42*p);
      acc[T[i].p[k]].push(v);
    }
    const bigrank=vec=>{let b=Array(126).fill(0n),d=0;for(let s of vec)for(let k=125;k>=0;k--)if(s>>BigInt(k)&1n){if(b[k])s^=b[k];else{b[k]=s;d++;break}}return d};
    let tot=bigrank(acc.flat());
    if(tot<=25&&acc.reduce((s,x)=>s+bigrank(x),0)===tot){passClr++;cert.push({h,r,rr,T,tot});return true}
   }
   leaves['actual-rank']=(leaves['actual-rank']||0)+passR;
   leaves['actual-seven']=(leaves['actual-seven']||0)+pass;
   return false;
 }
 function dfs(i,remain) {
 vis++;
 if(i===7){if(!rankTest())return false;hit++;best=current.map(x=>({a:x[0],R:x[1].R,e:x[1].e}));return true}
 const {a,opts,ids}=aa[i];
 for(let o of opts){
  if(o.e+budget[i+1]>remain||ids.some((j,k)=>load[j]+o.cost[k]>4))continue;
  tested++;
  let piv=[];
  if(add(o.eq,piv)){
   for(let k=0;k<3;k++)load[ids[k]]+=o.cost[k];
   current.push([a,o]);if(dfs(i+1,remain-o.e))return true;current.pop();
   for(let k=0;k<3;k++)load[ids[k]]-=o.cost[k];
  }else stops++;
  for(let k of piv)Bs[k]=0;
 }
 return false;
 }
 dfs(0,limit);
 return {pending,cert,leaves,hit,best,vis,tested,stops,counts:aa.map(x=>x.opts.length)};
};
});
const solvePlane=((L,A,X)=>{
const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],par=x=>{let b=0;while(x){b^=1;x&=x-1}return b};
 const cpls=A.rows.map(r=>{for(let a of P)for(let b of P){if(r.every((x,j)=>X[x].every((t,k)=>t===+(a[j]===k)+ +(b[j]===k))))return [a,b]} throw Error('missing');});
 let T=L.flatMap((l,i)=>[0,1].map(t=>({l,p:cpls[i][t],n:[1,2,3,4,5,6,7].find(n=>l.every(x=>!par(n&x)))})));
 const slot=(i,j)=>{let r=T[i].l.indexOf(j);return r<0?0:(r+1)<<(2*i)};
 function extend(j,k){const t=T[j],i=t.l[0],l=t.l[1];return [0,1,2,3,4,5,6,7].find(x=>par(i&x)===k&&par(l&x)===1-k)}
 const ext=T.map((_,j)=>[0,extend(j,0),extend(j,1),extend(j,0)^extend(j,1)]);
 let eq=new Map();
 function tr(r){
 if(eq.has(r))return eq.get(r);let out=[];
 for(let k=0;k<3;k++){
  let s=0,b=0;for(let j=0;j<14;j++){
   let x=r>>(2*j)&3;
   if(T[j].n>>k&1)s^=x<<(2*j);
   if(ext[j][x]>>k&1)b^=1<<j;
  }out.push([s,b])
 }
 eq.set(r,out);return out;
 }

const sum=A.best.flatMap(x=>x.R);
let RB=Array(28).fill(0);
for(let s of sum)for(let k=27;k>=0;k--)if(s>>k&1){if(RB[k])s^=RB[k];else{RB[k]=s;break}}
let free=RB.map((x,i)=>x?0:1<<i).filter(Boolean);
const red=s=>{for(let k=27;k>=0;k--)if((s>>k&1)&&RB[k])s^=RB[k];return s};
const pack=s=>{let t=0;free.forEach((f,i)=>{if(s&f)t|=1<<i});return t};
const BF=(lst,n=45)=>{let b=Array(n).fill(0n),d=0;for(let s of lst)for(let k=n-1;k>=0;k--)if(s>>BigInt(k)&1n){if(b[k])s^=b[k];else{b[k]=s;d++;break}}
 return {d, reduce:s=>{for(let k=n-1;k>=0;k--)if((s>>BigInt(k)&1n)&&b[k])s^=b[k];return s}, free:b.map((x,i)=>x?0n:1n<<BigInt(i)).filter(Boolean)};
};
let E=[[],[],[]],N=free.length;
for(let i=0;i<14;i++)for(let k=0;k<3;k++){
 let a=T[i].l[k],z=BigInt(pack(red(slot(i,a)))),v=0n;
 for(let p=0;p<3;p++)if(a>>p&1)v|=z<<BigInt(N*p);
 E[T[i].p[k]].push(v);
}
let Q=BF(E.flat(),3*N),qb=Q.free;
const qpack=s=>{let t=0;qb.forEach((b,i)=>{if(s&b)t|=1<<i});return t};
const im=Array.from({length:3},(_,k)=>free.map((_,i)=>qpack(Q.reduce(1n<<BigInt(N*k+i)))));
const r6=vec=>{let a=vec.slice(),r=0;for(let i=0;i<a.length;i++){let p=a[i];if(!p)continue;r++;let k=31-Math.clz32(p);for(let j=i+1;j<a.length;j++)if(a[j]>>k&1)a[j]^=p}return r};
let Bs=Array(28).fill(0),Bb=Array(28).fill(0);
function add(eqs,piv){
 for(let [s,b] of eqs){
  for(let i=27;i>=0;i--)if(s>>i&1){
   if(Bs[i]){s^=Bs[i];b^=Bb[i]}else{Bs[i]=s;Bb[i]=b;piv.push(i);break}
  }
  if(!s&&b)return false;
 }
 return true;
}
if(!add(sum.flatMap(tr),[]))throw Error('contradiction before extension');
let af=Bs.map((x,i)=>x?0:1<<i).filter(Boolean);
function solve(j,init){let w=init;for(let i=0;i<28;i++)if(Bs[i]&&(par(Bs[i]&w)^(j<0?0:Bb[i]>>j&1)))w|=1<<i;return w}
const masks=[0,1,2].map(k=>T.reduce((s,t,j)=>s|((t.n>>k&1)?3<<(2*j):0),0));
const rs=Array.from({length:14},(_,j)=>{let w=solve(j,0);return masks.map((m,k)=>(m&w)^((ext[j][1]>>k&1)<<(2*j))^((ext[j][2]>>k&1)<<(2*j+1)));});
const ds=Array.from({length:1<<af.length},(_,s)=>masks.map(m=>m&solve(-1,af.reduce((n,x,i)=>n^((s>>i&1)?x:0),0))));
let candidates=[], passGeom=0,passMasks=0,passColour=0,passRanks=0,best=null;
for(let mask=1;mask<(1<<N);mask++){
 let x=0;q: for(let i=0;i<N;i++)if(mask>>i&1)x|=free[i];
 let bs=[],valid=true,dmask=Array(8).fill(0);for(let z=0;z<ds.length;z++){let k=par(x&ds[z][0])|(par(x&ds[z][1])<<1)|(par(x&ds[z][2])<<2);dmask[k]|=1<<z;}
 for(let j=0;j<14;j++){
  const t=rs[j].reduce((s,r,k)=>s|(par(x&r)<<k),0);
  let u=dmask[t];
  if(u===0){valid=false;break}
  bs.push(u)
 }
 if(!valid)continue;
 let qm=im.map(arr=>arr.reduce((s,v,i)=>s^((mask>>i&1)?v:0),0));
 candidates.push({mask,x,bs,qm})
}
const fs=E.map(z=>BF(z,3*N));
if(N!==15||Q.d!==28)return {other:true,N,dE:Q.d,n:candidates.length};
let groups=new Map(), small=[];
for(let i=0;i<candidates.length;i++){let x=candidates[i];x.qset=[...new Set(Array.from({length:8},(_,m)=>x.qm.reduce((s,v,j)=>s^((m>>j&1)?v:0),0)))].sort((a,b)=>a-b); if(x.qset.length<8){small.push(i);continue}let key=x.qset.join();if(!groups.has(key))groups.set(key,[]);groups.get(key).push(i);x.grp=groups.get(key)}
for(let i=0;i<candidates.length;i++)for(let j of (candidates[i].grp?[...candidates[i].grp.filter(j=>j>i),...small.filter(j=>j>i)]:Array.from({length:candidates.length-i-1},(_,k)=>k+i+1))){
 const a=candidates[i],b=candidates[j];if((a.mask^b.mask)<b.mask)continue;
 if(r6([...a.qm,...b.qm])>31-Q.d)continue;
 passGeom++;
 if(a.bs.some((s,k)=>!(s&b.bs[k])))continue;
 passMasks++;
 const ker=[];for(let k=0;k<3;k++)ker.push(BigInt(a.mask)<<BigInt(k*N),BigInt(b.mask)<<BigInt(k*N));
 const inds=fs.map(f=>BF(ker.map(f.reduce),3*N).d-6+f.d);
 const d=Q.d+r6([...a.qm,...b.qm])-6;
 if(inds.reduce((s,t)=>s+t,0)!==d)continue;
 passColour++;
 // Point ranks: for each a there are only up to 2^3 homogeneous
 // moves, but all 14 output choices must be selected jointly.
 best={a,b,d,inds};
 return {N,dE:Q.d,fo:af.length,n:candidates.length,passGeom,passMasks,passColour,best};
}
return {N,dE:Q.d,fo:af.length,n:candidates.length,passGeom,passMasks,passColour,best};
});
const screen=((L)=>{
const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],par=x=>{let b=0;while(x){b^=1;x&=x-1}return b};
const spaces=[[],[],[],[]],spans=[new Set(),new Set(),new Set(),new Set()];
for(let x=1;x<64;x++)for(let y=x+1;y<64;y++){
 let z=x^y;if(z<y)continue;
 let U=[0,x,y,z];spaces[2].push({R:[x,y],U});
 for(let w=y+1;w<64;w++)if(!U.includes(w)){
 let V=U.concat(U.map(x=>x^w)).sort((a,b)=>a-b),key=V.join();
 if(!spans[3].has(key)){spans[3].add(key);spaces[3].push({R:[x,y,w],U:V});}
 }
}
let localCache=new Map();
const local=(p,lo,hi)=>{
 let key=p.join()+':'+lo+':'+hi;
 if(localCache.has(key))return localCache.get(key);
 let ms=[0,0,0];p.forEach((c,j)=>ms[c]|=1<<j);
 let arr=[];
 for(let d=2;d<=Math.min(3,hi);d++){
   for(let {R,U} of spaces[d]){
    if(U.slice(1).some(u=>[3,12,48].some(s=>!(u&~s))))continue;
    if(U.slice(1).some(u=>ms.some(s=>!U.includes(u&s))))continue;
    let e=[3,12,48].reduce((n,s)=>n+Math.log2(U.filter(u=>!(u&s)).length),0);
    if(e<lo||e>hi||d!==Math.max(2,e))continue;
    let cost=[3,12,48].map(s=>[3,12,48].reduce((n,t)=>s===t?n:n+Math.log2(U.filter(u=>!(u&t)).length),0));
    arr.push({e,R,cost});
   }
 }
 // d=2 additionally when hi<2.
 if(hi<2)for(let {R,U} of spaces[2]){
    if(U.slice(1).some(u=>[3,12,48].some(s=>!(u&~s))))continue;
    if(U.slice(1).some(u=>ms.some(s=>!U.includes(u&s))))continue;
    let e=[3,12,48].reduce((n,s)=>n+Math.log2(U.filter(u=>!(u&s)).length),0);
    if(e<lo||e>hi)continue;
    let cost=[3,12,48].map(s=>[3,12,48].reduce((n,t)=>s===t?n:n+Math.log2(U.filter(u=>!(u&t)).length),0));
    arr.push({e,R,cost});
 }
 localCache.set(key,arr);return arr;
};
return (A,X,limit)=>{
 const cpls=A.rows.map(r=>{for(let a of P)for(let b of P){if(r.every((x,j)=>X[x].every((t,k)=>t===+(a[j]===k)+ +(b[j]===k))))return [a,b]} throw Error('missing');});
 let T=L.flatMap((l,i)=>[0,1].map(t=>({l,p:cpls[i][t],n:[1,2,3,4,5,6,7].find(n=>l.every(x=>!par(n&x)))})));
 const slot=(i,j)=>{let r=T[i].l.indexOf(j);return r<0?0:(r+1)<<(2*i)};
 function extend(j,k){const t=T[j],i=t.l[0],l=t.l[1];return [0,1,2,3,4,5,6,7].find(x=>par(i&x)===k&&par(l&x)===1-k)}
 const ext=T.map((_,j)=>[0,extend(j,0),extend(j,1),extend(j,0)^extend(j,1)]);
 let eq=new Map();
 function tr(r){
 if(eq.has(r))return eq.get(r);let out=[];
 for(let k=0;k<3;k++){
  let s=0,b=0;for(let j=0;j<14;j++){
   let x=r>>(2*j)&3;
   if(T[j].n>>k&1)s^=x<<(2*j);
   if(ext[j][x]>>k&1)b^=1<<j;
  }out.push([s,b])
 }
 eq.set(r,out);return out;
 }
 const aa=[];for(let a=1;a<=7;a++){
 let ids=T.map((t,i)=>t.l.includes(a)?i:-1).filter(x=>x>=0);
 const lift=u=>ids.reduce((v,j,k)=>v^((u>>k&1)?slot(j,a):0),0);
 let opts=local(ids.map(i=>T[i].p[T[i].l.indexOf(a)]),A.pt[a-1],Math.min(3,A.pt[a-1]+limit-A.n)).map(({e,R,cost})=>({e,R:R.map(lift),cost,eq:R.map(lift).flatMap(tr)}));
 aa.push({a,opts,ids:ids.filter((x,i)=>!(i&1)).map(x=>x>>1),lo:A.pt[a-1]});
 }
 aa.sort((a,b)=>a.opts.length-b.opts.length);
 let budget=Array(8).fill(0);
 for(let i=6;i>=0;i--)budget[i]=budget[i+1]+aa[i].lo;
 let leaves={},tested=0,hit=0,stops=0,best=null,vis=0,current=[],load=Array(7).fill(0),Bs=Array(28).fill(0),Bb=Array(28).fill(0);
 function add(eqs,piv){
 for(let [s,b] of eqs){
  for(let i=27;i>=0;i--)if(s>>i&1){
   if(Bs[i]){s^=Bs[i];b^=Bb[i]}else{Bs[i]=s;Bb[i]=b;piv.push(i);break}
  }
  if(!s&&b)return false;
 }
 return true;
 }
 
 const masks=[0,1,2].map(k=>T.reduce((s,t,j)=>s|((t.n>>k&1)?3<<(2*j):0),0));
 const rank=arr=>{const B=Array(28).fill(0);let r=0;for(let s of arr)for(let k=27;k>=0;k--)if(s>>k&1){if(B[k])s^=B[k];else{B[k]=s;r++;break}}return r};
 const bits=(a,j)=>par(a&j);
 function rankTest(){
   let free=Bs.map((x,i)=>x?0:1<<i).filter(Boolean);
   function solve(j,init){let w=init;for(let i=0;i<28;i++)if(Bs[i]&&(bits(Bs[i],w)^(j<0?0:Bb[i]>>j&1)))w|=1<<i;return w}
   const ur=free.flatMap(x=>masks.map(m=>m&solve(-1,x)));
   const rows=Array.from({length:14},(_,j)=>{let w=solve(j,0);return masks.map((m,k)=>(m&w)^((ext[j][1]>>k&1)<<(2*j))^((ext[j][2]>>k&1)<<(2*j+1)));});
   const lo=rank(ur.concat(rows.flat()))-rank(ur);
   let key=free.length+':'+lo;leaves[key]=(leaves[key]||0)+1;
   if(lo>13)return false;
   if(!free.length){for(let a=1;a<=7;a++)if(rank(rows.map(t=>t.reduce((s,r,k)=>s^((a>>k&1)?r:0),0)))!==9)return false}
   return true;
 }
 function dfs(i,remain) {
 vis++;
 if(i===7){if(!rankTest())return false;hit++;best=current.map(x=>({a:x[0],R:x[1].R,e:x[1].e}));return true}
 const {a,opts,ids}=aa[i];
 for(let o of opts){
  if(o.e+budget[i+1]>remain||ids.some((j,k)=>load[j]+o.cost[k]>4))continue;
  tested++;
  let piv=[];
  if(add(o.eq,piv)){
   for(let k=0;k<3;k++)load[ids[k]]+=o.cost[k];
   current.push([a,o]);if(dfs(i+1,remain-o.e))return true;current.pop();
   for(let k=0;k<3;k++)load[ids[k]]-=o.cost[k];
  }else stops++;
  for(let k of piv)Bs[k]=0;
 }
 return false;
 }
 dfs(0,limit);
 return {leaves,hit,best,vis,tested,stops,counts:aa.map(x=>x.opts.length)};
};
});
function tally(obj,k,v=1){obj[k]=(obj[k]||0)+v}
const mode=process.argv[2]||'6';
if(mode==='7'){
 const data=enum7(), solve=screen(L), counters={}, open=[];
 let tests=0;
 for(const a of data.reps){
  const r=solve(a,data.X,7);tests+=r.tested;
  for(const [k,v] of Object.entries(r.leaves))tally(counters,k,v);
  if(r.hit)open.push({a,best:r.best});
 }
 console.log(JSON.stringify({scope:'sample, not exhaustive at seven',orbits:data.reps.length,tests,counters,open:open.length,firstOpen:open[0]??null},null,2));
}else if(mode==='6'){
 const data=enum6(),solve=solveExact(L), stats={}, colors={}, lo={}, pending=[];
 let tests=0, certificates=0;
 for(const a of data.reps){
  tally(colors,a.n);
  const r=solve(a,data.X,6);tests+=r.tested;certificates+=r.cert.length;
  for(const [k,v] of Object.entries(r.leaves))tally(lo,k,v);
  for(const f of r.pending)pending.push({...a,best:f.best,fo:f.fo});
 }
 let unresolved=0;
 for(const a of pending){
  const p=solvePlane(L,a,data.X);
  tally(stats,[p.N,p.dE,p.n,p.passGeom,p.passMasks,p.passColour].join(':'));
  if(p.other||p.passColour!==0)unresolved++;
 }
 let result={case:'two kernels per Fano line; seven rank-nine points',hist:data.hist,colors,tests,lo,pending:pending.length,stats,certificates,unresolved};
 console.log(JSON.stringify(result,null,2));
 assert.deepEqual(data.hist,{'4':9891,'5':161448,'6':1394442});
 assert.deepEqual(colors,{'4':19,'5':178,'6':1461});
 assert.equal(pending.length,66);
 assert.equal(certificates,0);
 assert.equal(unresolved,0);
}else throw Error('Use 6 or 7');

