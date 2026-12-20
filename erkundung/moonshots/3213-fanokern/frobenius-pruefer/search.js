const bs=(vs)=>{let b=new Map();for(let x of vs){while(x){let k=x.toString(2).length-1;if(!b.has(k)){b.set(k,x);break;}x^=b.get(k);}}return [...b].sort((a,b)=>b[0]-a[0]);};
const rem=(x,B)=>{for(let [k,y] of B)if((x>>BigInt(k))&1n)x^=y;return x};
const ker=(vs)=>{let B=new Map(),K=[];vs.forEach((v,i)=>{let h=1n<<BigInt(i);while(v){let k=v.toString(2).length-1;if(!B.has(k)){B.set(k,[v,h]);break;}let [x,y]=B.get(k);v^=x;h^=y;}if(!v)K.push(h);});return K};
const pv=(a,b,m)=>{let x=0n,y=0n;for(let i=0;i<6;i++)for(let j=0;j<b.length;j++){let v=a[i]&&b[j]? ([0,1,2,3][a[i]]===1?b[j]:b[j]===1?a[i]:a[i]===b[j]?(a[i]^1):1):0;let k=1n<<BigInt(i*b.length+j);if(v&1)x|=k;if(v&2)y|=k;}return [x,y];};
const pure=(a,b,d)=>{let v=0n;for(let i=0;i<6;i++)if((a>>i)&1)v^=b<<BigInt(i*d);return v};
const mix=(m,v)=>{let x=0n;for(let i=0;i<v.length;i++)if((m>>BigInt(i))&1n)x^=v[i];return x};
const tgt=(m,mode)=>Array.from({length:(mode===0?3:2)*m},(_,o)=>{let i=Math.floor(o/m),j=o%m;if(mode===0)return (1n<<BigInt((2*i)*2*m+j))^(1n<<BigInt((2*i+1)*2*m+m+j));let t=0n;for(let k=0;k<3;k++)t^=1n<<BigInt((2*k+i)*3*m+k*m+j);return t;});
const run=(p,d,mode)=>{let M=p.m,v=p.products.map(t=>pv(t.u.flat().map(Number),t[mode?'w':'v'].flat().map(Number))), T=tgt(M,mode);let w=v.concat(v.map(([x,y])=>[y,x^y]));let P=bs(ker(w.map(t=>t[1])).map(k=>mix(k,w.map(t=>t[0]))));let F=bs(v.flat());let ans=[];for(let B of [P,F]){let groups=[],all=[];for(let a=1;a<64;a++){let L=ker(Array.from({length:d},(_,j)=>rem(pure(a,1n<<BigInt(j),d),B))).map(b=>pure(a,b,d));if(L.length)groups.push([a,L.length]);all.push(...L);}let S=bs(all);let rankT=bs(T.map(t=>rem(t,S))).length;ans.push({space:B.length,span:S.length,missing:rankT,groups:groups.length});}return ans};

function verified(p){
 const mul=(a,b)=>a&&b?(a===1?b:b===1?a:a===b?a^1:1):0;let m=p.m;
 let T=Array.from({length:6},()=>Array.from({length:2*m},()=>Array(3*m).fill(0)));
 for(let {u,v,w} of p.products){u=u.flat().map(Number);v=v.flat().map(Number);w=w.flat().map(Number);for(let i=0;i<6;i++)for(let j=0;j<2*m;j++){let uv=mul(u[i],v[j]);if(uv)for(let k=0;k<3*m;k++)T[i][j][k]^=mul(uv,w[k]);}}
 return T.every((x,i)=>x.every((y,j)=>y.every((z,k)=>z===+(i%2===Math.floor(j/m)&&Math.floor(i/2)===Math.floor(k/m)&&j%m===k%m))));
}
function extend(p){
 let d=p.m*2, T=tgt(p.m,0), B=bs(p.products.flatMap(t=>pv(t.u.flat().map(Number),t.v.flat().map(Number))));
 let old=B.length;
 let seeds=bs(T.map(t=>rem(t,B)));
 B=bs([...B.map(b=>b[1]),...T]);
 let all=[],lists=[];
 for(let a=1;a<64;a++){let L=ker(Array.from({length:d},(_,j)=>rem(pure(a,1n<<BigInt(j),d),B))).map(b=>pure(a,b,d));all.push(...L);if(L.length)lists.push(L);}
 let S=bs(all),miss=bs(T.map(t=>rem(t,S))).length;
 let best=S.length,R=4;
 const rnd=()=>{R=(Math.imul(R,1664525)+1013904223)|0;return (R>>>0)/4294967296};
 if(!miss)for(let trial=0;trial<100;trial++){
  let a=all.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]];}
  for(let i=a.length-1;i>=0;i--){let B=bs(a.filter((_,k)=>k!==i));if(T.every(t=>rem(t,B)===0n))a.splice(i,1);}
  best=Math.min(best,a.length);
 }
 return {verified:verified(p),old,new:B.length,extension:seeds.length,pureSpan:S.length,miss,best,maxGroup:Math.max(...lists.map(l=>l.length))};
}

const mul=(a,b)=>a&&b?(a===1?b:b===1?a:a===b?a^1:1):0;
function shear(p,i,j,a){
  let q=JSON.parse(JSON.stringify(p));
  for(let t of q.products){t.v=t.v.map(r=>r.map(Number)); t.w=t.w.map(r=>r.map(Number));for(let r of t.v)r[j]^=mul(a,r[i]);for(let r of t.w)r[i]^=mul(a,r[j]);}
  return q;
}
function core(p,mode=0){
  let d=p.m*(mode?3:2),T=tgt(p.m,mode),B=bs(p.products.flatMap(t=>pv(t.u.flat().map(Number),t[mode?'w':'v'].flat().map(Number)))),G=[];
  for(let a=1;a<64;a++){let L=ker(Array.from({length:d},(_,j)=>rem(pure(a,1n<<BigInt(j),d),B)));if(L.length)G.push([a,L]);}
  let all=G.flatMap(([a,L])=>L.map(b=>pure(a,b,d))),S=bs(all),R=T.map(t=>rem(t,S)),missing=bs(R).length;
  return {d,T,B,G,S,all,R,missing,summary:[B.length,S.length,missing]};
}
function ex(p){
 let all=[];
 for(let i=0;i<13;i++)if(i!==8)for(let [x,y] of [[i,8],[8,i]])for(let a of [2,3]){
  let q=shear(p,x,y,a);if(!verified(q))throw Error("shear fails");
  all.push([x,y,a,...core(q).summary]);
 }
 return all;
}

function other(p,mode,i,j,a){
  let q=JSON.parse(JSON.stringify(p));
  const scale=(z,k)=>mul(z,k);
  for(let t of q.products){
    for(let k of "uvw")t[k]=t[k].map(r=>r.map(Number));
    if(mode==='outer'){if(i!==j){for(let k=0;k<2;k++)t.u[j][k]^=mul(a,t.u[i][k]);for(let k=0;k<13;k++)t.w[i][k]^=mul(a,t.w[j][k]);}
    else {t.u[i]=t.u[i].map(x=>scale(x,a));t.w[i]=t.w[i].map(x=>scale(x,a^1));}}
    if(mode==='inner'){if(i!==j){for(let k=0;k<3;k++)t.u[k][j]^=mul(a,t.u[k][i]);for(let k=0;k<13;k++)t.v[i][k]^=mul(a,t.v[j][k]);}
    else {for(let k=0;k<3;k++)t.u[k][i]=scale(t.u[k][i],a);t.v[i]=t.v[i].map(x=>scale(x,a^1));}}
    if(mode==='col'){for(let k=0;k<2;k++)t.v[k][i]=scale(t.v[k][i],a);for(let k=0;k<3;k++)t.w[k][i]=scale(t.w[k][i],a^1);}
  }
  return q;
}

function search(p,seq,seed,steps){
  let q=p;for(let s of seq)q=typeof s[0]==='string'?other(q,...s):shear(q,...s);if(!verified(q))throw Error("shear vs Brent");
  let c=core(q), G=c.G, d=c.d, T=c.T;if(c.missing)throw Error('missing');
  const bit=(u,i)=>Number((u>>BigInt(i))&1n);
  const parity0=x=>{let p=0;while(x){p^=1;x&=x-1n;}return p};
  const spanG=G=>bs(G.flatMap(([a,L])=>L.map(z=>pure(a,z,d))));
  let path=[],S=spanG(G);
  function getC(S){
    let co=x=>{let v=0n;for(let i=0;i<S.length;i++){let [p,z]=S[i];if(bit(x,p)){x^=z;v^=1n<<BigInt(i)}}if(x)throw Error("coords");return v};
    let C=ker(S.map((_,i)=>T.reduce((r,t,j)=>r^((co(t)>>BigInt(i)&1n)<<BigInt(j)),0n)));
    return [C, G.map(([a,L])=>[a,L,L.map(b=>co(pure(a,b,d)))])];
  }
  let R=seed>>>0;
  let rng=()=>{R=(Math.imul(R,1664525)+1013904223)>>>0;return R};
  while(S.length>64){
    let [C,H]=getC(S), cand=C.slice();
    for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++)cand.push(C[i]^C[j]);
    for(let j=0;j<320;j++){let v=0n;for(let k=0;k<5;k++)v^=C[rng()%C.length];if(v)cand.push(v);}
    for(let i=cand.length-1;i>0;i--){let j=rng()%(i+1);[cand[i],cand[j]]=[cand[j],cand[i]];}
    let moved=false;
    for(let z of cand.slice(0,steps)){
      let NG=[];
      for(let [a,L,M] of H){
        let X=[],pivot=0n;for(let i=0;i<L.length;i++)if(!parity0(z&M[i]))X.push(L[i]);else if(pivot)X.push(L[i]^pivot);else pivot=L[i];
        if(X.length)NG.push([a,X]);
      }
      let NS=spanG(NG);if(NS.length>=S.length||!T.every(t=>rem(t,NS)===0n))continue;
      path.push(NS.length);S=NS;G=NG;moved=true;break;
    }
    if(!moved)break;
  }
  let products=[], cols=[];
  for(let [a,L] of G)for(let b of L){let v=pure(a,b,d),R=bs(cols);if(rem(v,R)!==0n){cols.push(v);products.push([a,b.toString()]);}}
  // Reconstruct the binary output factors from the chosen product basis and verify Brent directly.
  let M=new Map();cols.forEach((v,i)=>{let h=1n<<BigInt(i);while(v){let k=v.toString(2).length-1;if(!M.has(k)){M.set(k,[v,h]);break;}let[x,y]=M.get(k);v^=x;h^=y;}if(!v)throw Error('dependent');});
  let W=Array(cols.length).fill(0n);
  T.forEach((t,o)=>{let v=t,h=0n;while(v){let k=v.toString(2).length-1;let[x,y]=M.get(k);v^=x;h^=y;}products.forEach((_,i)=>{if(bit(h,i))W[i]^=1n<<BigInt(o)});});
  let arrays=(z,rows,m)=>Array.from({length:rows},(_,i)=>Array.from({length:m},(_,j)=>bit(z,i*m+j)));
  let cert={m:p.m,products:products.map(([a,b],i)=>({u:arrays(BigInt(a),3,2),v:arrays(BigInt(b),2,p.m),w:arrays(W[i],3,p.m)}))};
  if(!verified(cert))throw Error("binary Brent");
  return {r:S.length,path,cert};
}
const fs=require("fs"),assert=require("assert");
const p=JSON.parse(fs.readFileSync("pappus64-gf4.json","utf8"));
assert(verified(p));
const lines=ex(p);
console.log("single shears incident to column 9:",lines.length,"complete",lines.filter(r=>r[5]===0).length);
let a=search(p,[[7,8,2],["col",2,2,3],["col",0,0,3]],8,720);
assert(a.r===69);
assert(JSON.stringify(a.cert)===JSON.stringify(JSON.parse(fs.readFileSync("bin69.json","utf8"))));
console.log("product count",a.r,"hyperplane dimensions",a.path,"Brent OK");
