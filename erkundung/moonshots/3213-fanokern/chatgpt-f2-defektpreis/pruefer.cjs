
const assert=require("node:assert/strict");
function span(v){const B=[0];for(let x of v){if(!B.includes(x))B.push(...B.map(y=>y^x));}return B;}
const rk=v=>Math.log2(span(v).length);
function par(x){let z=0;while(x){x&=x-1;z^=1;}return z;}
const I=9, rep=[1,3,5];
// E_h = matrices whose image lies in h; four-bit matrix stores its columns.
const E=[0,1,2,3].map(h=>span([h,h<<2]));
const red1=x=>Math.min(x,x^I);
const planes=[1,2,3].map(h=>E[h].map(red1)); 
for(let e=0;e<3;e++){const [h,k]=[[0,1],[1,2],[2,0]][e];
 assert.deepEqual(planes[h].filter(x=>planes[k].includes(x)).sort((a,b)=>a-b),[0,rep[e]]);
}
assert.equal(rk(rep),3);
function pack(D,s){let N=0;for(let i=0;i<s;i++){let x=0;for(let e=0;e<3;e++)if(D>>(e*s+i)&1)x^=rep[e];N^=x<<(4*i);}return N;}
function splitProp(D,s){let m=(1<<s)-1,axes=[0,1,2].map(e=>D.filter(x=>(x&~(m<<(e*s)))===0).map(x=>x>>(e*s)));
 return axes.reduce((z,x)=>z*rkProduct(x),1)===D.length&&span(axes.flat()).length===D.length;
}
const rkProduct=x=>x.length;
function inE(x,h,s){for(let i=0;i<s;i++)if(!E[h].includes(x>>(4*i)&15))return false;return true;}
function full(S,s){
 const all=span(Array.from({length:2*s},(_,i)=>(i&1?4:1)<<(4*(i>>1))));
 const Q=[...new Set(Array.from({length:1<<(4*s)},(_,x)=>Math.min(...S.map(y=>x^y))))];
 const red=x=>Math.min(...S.map(y=>x^y));
 const C=[1,2,3].map(h=>span(all.map(x=>{let v=0;for(let i=0;i<s;i++){const y=x>>(4*i)&15;v|=(y&1?h:0)<<(4*i);v|=(y&4?h:0)<<(4*i+2);}return v;})));
 for(let a of Q)for(let b of Q){
   const u=[a,b,red(a^b)];
   if(span(C.flatMap((xs,j)=>xs.filter(x=>red(x)===u[j]).map(x=>(j+1)|(x<<2)))).length===4*S.length)return true;
 }
 return false;
}
function test(s,d){
 let n=0,k=0;const P=[];
 function visit(B,next){
  if(B.length<d){for(let j=next;j<3*s;j++)visit(B.concat(j),j+1);return;}
  let mask=B.reduce((m,p)=>m|(1<<p),0);
  function rref(A){
   if(A.length<d){let p=B[A.length],f=((1<<p)-1)&~mask;for(let x=f;;x=(x-1)&f){rref(A.concat(x|(1<<p)));if(!x)break;}return;}
   const me=span(A),S=span(A.map(x=>pack(x,s)).concat(Array.from({length:s},(_,i)=>I<<(4*i))));
   const R=span(S.filter(x=>[1,2,3].some(h=>inE(x,h,s))));
   const ok=2*R.length>=S.length;
   const vm=(1<<s)-1, Dh=[1,2,0].map(e=>me.filter(x=>(x&(vm<<(e*s)))===0));
   const phi=[];
   for(let x of Dh[0])for(let y of Dh[1])if(Dh[2].includes(x^y))
      phi.push((x&vm)^((y>>s)&vm)^((x>>(2*s))&vm));
   const dd=rk(Dh.flat()), l=Dh.reduce((z,x)=>z+Math.log2(x.length),0)-dd;
   assert.equal(s+d-Math.log2(R.length),d-dd+s-rk(phi));
   const splitDim=rk([0,1,2].flatMap(e=>me.filter(x=>(x&~(vm<<(e*s)))===0)));
   assert.equal(splitDim>=d-2*(d-l),true);
   if(ok)assert.equal(splitDim>=d-2*(d-s+1),true);
   if(s===2&&d===1)assert.equal(ok,full(S,s)); // scan all actual lifts, not just necessary count
   if(d<s-1)assert.equal(ok,false);else if(d===s-1)assert.equal(ok,splitProp(me,s));
   n++;k+=ok;if(ok&&s===2&&d===1)P.push(A[0]);
  }
  rref([]);
 }
 visit([],0);
 console.log({s,d,spaces:n,possible:k,edgeCodes:P});
 return k;
}
assert.equal(test(2,0),0);
assert.equal(test(2,1),9);
test(2,2);
assert.equal(test(3,1),0);
assert.equal(test(3,2),147);

const profiles=[[0,3,2,5,1,5,2],[1,3,3,5,0,5,2],[2,3,3,5,1,5,1],[3,4,1,4,2,5,2],[4,4,1,4,3,5,1],[5,4,2,4,2,5,1],[6,4,2,4,3,5,0],[7,1,4,6,0,6,1],[8,2,3,5,0,6,2],[9,2,3,5,1,6,1],[10,2,3,5,2,6,0],[11,3,2,4,1,6,2],[12,3,2,4,2,6,1],[13,3,2,4,3,6,0],[14,3,3,4,1,6,1],[15,3,3,4,2,6,0],[16,1,4,5,0,7,1],[17,1,4,5,1,7,0],[18,2,3,4,1,7,1],[19,2,3,4,2,7,0],[20,3,2,3,2,7,1],[21,3,2,3,3,7,0],[22,1,4,4,1,8,0],[23,2,3,3,2,8,0],[24,3,2,5,0,5,2],[25,3,2,5,1,5,1],[26,3,3,5,0,5,1],[27,4,1,4,1,5,2],[28,4,1,4,2,5,1],[29,4,1,4,3,5,0],[30,4,2,4,2,5,0],[31,1,4,6,0,6,0],[32,2,3,5,0,6,1],[33,2,3,5,1,6,0],[34,3,2,4,1,6,1],[35,3,2,4,2,6,0],[36,3,3,4,1,6,0],[37,1,4,5,0,7,0],[38,2,3,4,1,7,0],[39,3,2,3,2,7,0],[40,3,2,5,0,5,1],[41,3,3,5,0,5,0],[42,4,1,4,1,5,1],[43,4,1,4,2,5,0],[44,2,3,5,0,6,0],[45,3,2,4,1,6,0],[46,3,2,5,0,5,0],[47,4,1,4,1,5,0]];
let remaining=0, special=[];
for(const [id,r0,k0,r1,k1,r2,k2] of profiles){
const r=[r0,r1,r2],k=[k0,k1,k2],K=k0+k1+k2,d=r.map(v=>13-v),sig=d.map((x,j)=>x-5-2*k[j]);
if(sig.some(x=>x<0)||K>=5)continue;
for(let g0=2*k0;g0<=10;g0++)for(let g1=2*k1;g1<=10-g0;g1++){
const g2=10-g0-g1,g=[g0,g1,g2];
if(g2<2*k2||r0===r1&&k0===k1&&g0>g1||r1===r2&&k1===k2&&g1>g2)continue;
if(g.some((v,j)=>sig[j]===0&&(v>3*k[j]||k[j]===1&&K===4&&v!==2)||K===4&&k[j]===0&&v===2&&d[j]===10-K+k[j]))continue;
if(g.some((v,j)=>d[j]===10-K+k[j]&&5-K+k[j]<=3&&5-K+k[j]<v))continue;
remaining++;
g.forEach((v,j)=>{if(v===2&&5-K+k[j]===1&&d[j]===11-K+k[j])special.push([id,g,j+1]);});
}}
assert.equal(remaining,111);
assert.deepEqual(special,[[33,[6,2,2],3],[35,[4,4,2],3]]);
console.log({remaining,special});

