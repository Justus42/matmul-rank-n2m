
const assert=require('node:assert/strict');
const {mod,reduce,basis,colour}=require('./cuts');
function binaryTrits(D,Z){const W=Math.ceil((D+Z)/32);const zero=()=>new Int32Array(W*2);
function put(s,j,t){if(t)s[(j>>>5)+(t===2?W:0)]|=1<<(j&31);}
function get(s,j){let i=j>>>5,b=1<<(j&31);return (s[i]&b)?1:(s[W+i]&b)?2:0;}
function add(s,p,t=1,start=0){for(let i=start;i<W;i++){let c=s[i],d=s[W+i],e=p[i+(t===2?W:0)],f=p[i+(t===1?W:0)];s[i]=(c&~(e|f))|(e&~(c|d))|(d&f);s[W+i]=(d&~(e|f))|(f&~(c|d))|(c&e);}}
function cut(s,piv,ins){for(let k=0;k*32<D;k++){let mask=Math.min(32,D-k*32)===32?-1:(2**(D-k*32)-1),x=(s[k]|s[W+k])&mask;while(x){let bit=x&-x,j=k*32+31-Math.clz32(bit),p=piv[j];if(p){add(s,p,s[k]&bit?2:1,k);x=(s[k]|s[W+k])&mask;}else if(ins){if(s[W+k]&bit)for(let i=k;i<W;i++) [s[i],s[W+i]]=[s[W+i],s[i]];piv[j]=s;return false;}else x^=bit;}}return true;}return {zero,put,get,add,cut};}
function splitTerms(T,L){let piv=L.map(x=>x.findIndex(y=>y)),J=Array.from({length:13},(_,i)=>i).filter(i=>!piv.includes(i)),P=[];
 let B0=[];
 for(let [a,b] of T){let B=[0,1].flatMap(h=>J.map(j=>mod(b[h*13+j]-piv.reduce((z,p,i)=>z+b[h*13+p]*L[i][j],0))));let p=a.flatMap(a=>B.map(b=>a*b%3));if(!reduce(p,P,true))B0.push({a,B,p});}
 assert.equal(B0.length,50);return B0;
}
function makeFibres(T,cuts){
 let results=[];
 for(let L of cuts){
 let B0=splitTerms(T,L);
 let alg0=binaryTrits(120,50),old=[];for(let i=0;i<50;i++){let s=alg0.zero();for(let j=0;j<120;j++)alg0.put(s,j,B0[i].p[j]);alg0.put(s,120+i,2);assert(!alg0.cut(s,old,true));}
 let coord=Array(120);for(let z=0;z<120;z++){let s=alg0.zero();alg0.put(s,z,1);alg0.cut(s,old,false);coord[z]=s;}
 const v0=colour(B0.map(({a,B})=>[a,B]),10);
 const basisIdx=[0,1,2].map(k=>{let P=[],I=[];for(let j=0;j<50;j++)if(!reduce(v0[j][k],P,true))I.push(j);return I;});
 let C=[0,1,2].map(k=>{
  let q=binaryTrits(30,basisIdx[k].length),old=[];for(let i=0;i<basisIdx[k].length;i++){let s=q.zero();for(let j=0;j<30;j++)q.put(s,j,v0[basisIdx[k][i]][k][j]);q.put(s,30+i,2);q.cut(s,old,true);}
  return v0.map(v=>{let s=q.zero();for(let j=0;j<30;j++)q.put(s,j,v[k][j]);q.cut(s,old,false);return Array.from({length:basisIdx[k].length},(_,i)=>q.get(s,30+i));});
 });
 let CV=B0.map((_,j)=>C.flatMap(e=>e[j]));
 assert.equal(CV[0].length,20);assert.equal(basis(CV).length,20);
 const F=[],H={};
 for(let k=1;k<729;k++){
  let a=Array.from({length:6},(_,i)=>Math.floor(k/3**i)%3);if(a.find(x=>x)!==1)continue;
  const rows=[],fib=[];
  for(let j=0;j<20;j++){let s=alg0.zero();for(let i=0;i<6;i++)if(a[i])alg0.add(s,coord[i*20+j],a[i]);
  if(alg0.cut(s,rows,true)){let p=Array.from({length:50},(_,i)=>alg0.get(s,120+i));assert(p.some(x=>x));let h=CV[0].map((_,i)=>p.reduce((x,k,j)=>x+k*CV[j][i],0)%3);fib.push({p,h});}}
  H[fib.length]=(H[fib.length]??0)+1;if(fib.length)F.push({a,fib});
 }
 let target=[];for(let i=0;i<3;i++)for(let j=0;j<10;j++){let s=alg0.zero();alg0.put(s,(i*2)*20+j,1);alg0.put(s,(i*2+1)*20+10+j,1);alg0.cut(s,old,false);
 assert(Array.from({length:120},(_,i)=>alg0.get(s,i)).every(x=>x===0));
 target.push(Array.from({length:50},(_,i)=>alg0.get(s,120+i)));}
 assert.equal(basis(target).length,30);
 results.push({F,H,dims:basisIdx.map(x=>x.length),target});
 }
 return results;
}
module.exports={binaryTrits,makeFibres,splitTerms};
