const fs=require('fs'), assert=require('node:assert/strict');
const T=JSON.parse(fs.readFileSync('input.json')).terms,C=T.map(t=>t[2]), n=T.length,N=1176;
const read=p=>fs.readFileSync(p,'utf8').trim().split('\n').map(s=>s.trim().split(/\s+/).map(Number));
const Q=read('four.txt'),F=read('five.txt'),S=read('six.txt');
assert.deepEqual([Q.length,F.length,S.length],[40,51,86]);
const norm=x=>{let c=x.find(z=>z);return c?String.fromCharCode(...x.map(z=>z*c%3)):null;};
const points=new Set(C.map(norm));assert.equal(points.size,482);assert(!points.has(null));
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=1;k<=2;k++)
 assert(!points.has(norm(C[i].map((x,z)=>(x+k*C[j][z])%3))));
let Brent=new Uint8Array(345744);
let support=a=>a.flatMap((x,i)=>x?[[i,x]]:[]);
for(let [A,B,C] of T)for(let [i,x] of support(A))for(let [j,y] of support(B))for(let [k,z] of support(C)){
 let p=(i*196+j)*294+k;Brent[p]=(Brent[p]+x*y*z)%3;
}
for(let i=0;i<6;i++)for(let j=0;j<196;j++)for(let k=0;k<294;k++)
 assert.equal(Brent[(i*196+j)*294+k], Number(i%2===(j/98|0)&&(i/2|0)===(k/98|0)&&j%98===k%98));
function red(x,P){for(let [j,v] of P){let a=x[j];if(a)for(let k=j;k<x.length;k++)x[k]=(x[k]+6-a*v[k])%3;}return x;}
function enter(x,P){red(x,P);let j=x.findIndex(z=>z);if(j>=0){let a=x[j];P.push([j,x.map(z=>z*a%3)]);}}
function basis(I){let P=[];for(let i of I)enter(C[i].slice(),P);return P;}
function quotientGroups(I,P){let R=new Map;for(let i=0;i<n;i++)if(!I.includes(i)){
 let k=norm(red(C[i].slice(),P));assert(k);let arr=R.get(k)??[];arr.push(i);R.set(k,arr);
}return R;}
for(let I of Q){let p=basis(I);assert.equal(p.length,3);assert([...quotientGroups(I,p).values()].every(g=>g.length===1));}
let seven=new Map;
function put(I){let a=I.slice().sort((x,y)=>x-y);assert.equal(new Set(a).size,7);seven.set(a.join(','),a);}
for(let I of F){let p=basis(I);assert.equal(p.length,4);for(let g of quotientGroups(I,p).values())for(let j=0;j<g.length;j++)for(let k=j+1;k<g.length;k++)put([...I,g[j],g[k]]);}
for(let I of S){let p=basis(I);assert.equal(p.length,5);for(let i=0;i<n;i++)if(!I.includes(i)&&!red(C[i].slice(),p).some(x=>x))put([...I,i]);}
const Seven=[[102,103,104,356,357,480,481],[102,103,104,230,231,480,481],[102,103,104,230,231,356,357]];
assert.deepEqual([...seven.keys()].sort(),Seven.map(a=>a.join(',')).sort());
const cases=[...Q,...F,...S,...Seven], lens=[Q.length,F.length,S.length,Seven.length];
const lam=cases.map(I=>{let rel=[];for(let b=1;b<3**I.length;b++){
 let c=Array.from({length:I.length},(_,i)=>Math.floor(b/3**i)%3);if(c.find(x=>x)!==1)continue;
 if(C[0].every((_,j)=>I.reduce((s,i,k)=>s+c[k]*C[i][j],0)%3===0))rel.push(c);}
 assert.equal(rel.length,I.length===7?4:1);return rel.slice(0,I.length===7?2:1);});
function alg(D,Z){const W=Math.ceil((D+Z)/32);
 const zero=()=>new Int32Array(W*2);
 function put(s,j,t){if(t)s[(j>>>5)+(t===2?W:0)]|=1<<(j&31);}
 function get(s,j){let i=j>>>5,b=1<<(j&31);return (s[i]&b)?1:(s[W+i]&b)?2:0;}
 function add(s,p,t=1,start=0){for(let i=start;i<W;i++){let c=s[i],d=s[W+i],e=p[i+(t===2?W:0)],f=p[i+(t===1?W:0)];s[i]=(c&~(e|f))|(e&~(c|d))|(d&f);s[W+i]=(d&~(e|f))|(f&~(c|d))|(c&e);}}
 function reduce(s,piv,ins){for(let k=0;k*32<D;k++){let mask=Math.min(32,D-k*32)===32?-1:(2**(D-k*32)-1),x=(s[k]|s[W+k])&mask;while(x){let bit=x&-x,j=k*32+31-Math.clz32(bit),p=piv[j];if(p){add(s,p,s[k]&bit?2:1,k);x=(s[k]|s[W+k])&mask;}else if(ins){if(s[W+k]&bit)for(let i=k;i<W;i++) [s[i],s[W+i]]=[s[W+i],s[i]];piv[j]=s;return false;}else x^=bit;}}return true;}return {zero,put,get,add,reduce};}
const a=alg(N,482),old=Array(N);
for(let z=0;z<T.length;z++){let [L,B]=T[z],s=a.zero();for(let i=0;i<6;i++)for(let j=0;j<196;j++)a.put(s,i*196+j,L[i]*B[j]%3);a.put(s,N+z,2);assert(!a.reduce(s,old,true));}
const coord=Array(N);for(let z=0;z<N;z++){let s=a.zero();a.put(s,z,1);a.reduce(s,old,false);coord[z]=s;}
const spaces=cases.map(()=>[]);
for(let idx=1;idx<729;idx++){
 let L=Array.from({length:6},(_,i)=>Math.floor(idx/3**i)%3);if(L.find(x=>x)!==1)continue;
 let rows=Array(N),fib=[];
 for(let j=0;j<196;j++){let s=a.zero();for(let i=0;i<6;i++)if(L[i])a.add(s,coord[i*196+j],L[i]);if(a.reduce(s,rows,true))fib.push(s);}
 for(let k=0;k<cases.length;k++){let p=[],I=cases[k],L=lam[k];
  for(let s of fib){let x=I.map(i=>a.get(s,N+i)),bad=false;
   for(let j=0;j<L.length;j++){let l=L[j],d=x.reduce((s,z,i)=>s+z*l[i],0)%3;if(d){if(!p[j]){p[j]=d===1?x:x.map(t=>t*2%3);bad=true;break;}x=x.map((z,i)=>(z+6-d*p[j][i])%3);}}
   if(!bad)enter(x,spaces[k]);}}
}
let ranks=spaces.map(x=>x.length),m=0;
function hist(r){return r.reduce((o,a)=>(o[a]=(o[a]??0)+1,o),{});}
let h=lens.map(l=>{let z=hist(ranks.slice(m,m+l));m+=l;return z;});
assert.deepEqual(h,[{0:36,1:4},{0:27,1:23,2:1},{0:36,1:6,2:38,3:6},{0:3}]);
console.log('pure quotient ranks',h);
const data=read('graph.txt'), expected=[31,81,112,243,274,567];
for(let t=0;t<3;t++){let H=new Map;
 for(let [z,k,...P] of data)if(z===t)for(let u of P){if(!H.has(u))H.set(u,new Set);for(let v of P)if(u!==v)H.get(u).add(v);}
 assert.equal(H.size,216);assert.equal([...H.values()].reduce((s,h)=>s+h.size,0),1428);assert.equal(data.filter(x=>x[0]===t).length,119);
 let by6=[];
 function go(X,C){if(X.length===6){by6.push(X);return;}for(let i=0;i<C.length;i++)go([...X,C[i]],C.slice(i+1).filter(u=>H.get(C[i]).has(u)));}
 go([], [...H.keys()].sort((a,b)=>a-b));assert.deepEqual(by6,[expected]);
}
const left=expected.map(x=>Array.from({length:6},(_,i)=>Math.floor(x/3**i)%3));
const col=left.flatMap(L=>Array.from({length:196},(_,j)=>{let s=a.zero();for(let i=0;i<6;i++)if(L[i])a.add(s,coord[i*196+j],L[i]);return Uint8Array.from({length:N+482},(_,i)=>a.get(s,i));}));
for(let c=0;c<3;c++){
 const I=Seven[c], Lam=lam[lam.length-3+c], D=5*(N+2),g=alg(D,N),piv=Array(D), bas=[];
 for(let j=0;j<N;j++){
  const w=Math.floor(j/196),co=col[j],s=g.zero(),sign=w===0?2:1;
  for(let u=0;u<5;u++){if(w!==0&&w!==u+1)continue;let p=u*(N+2);for(let z=0;z<N;z++)g.put(s,p+z,sign*co[z]%3);for(let i=0;i<2;i++)g.put(s,p+N+i,sign*Lam[i].reduce((t,d,k)=>t+d*co[N+I[k]],0)%3);}
  g.put(s,D+j,1);
  if(g.reduce(s,piv,true))bas.push(Uint8Array.from({length:N},(_,i)=>g.get(s,D+i)));
 }
 assert.equal(bas.length,15);
 for(let v of bas){let z=Array.from({length:6},()=>Array(7).fill(0));
  for(let j=0;j<N;j++)if(v[j])for(let i=0;i<7;i++){let w=Math.floor(j/196);z[w][i]=(z[w][i]+v[j]*col[j][N+I[i]])%3;}
  for(let w of z)assert.deepEqual(w,z[0]);
 }
 console.log('coset',c,'solution dimension',bas.length,'difference dimension',0);
}
