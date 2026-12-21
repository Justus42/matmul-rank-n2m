const assert = require('node:assert/strict');
{
function span(v){let A=[0];for(let x of v){if(A.includes(x))continue;A=A.concat(A.map(y=>x^y));}return A;}
const rk=v=>Math.log2(span(v).length), mask=(1<<3)-1;
function lin(V,x){let y=0;for(let i=0;x;x>>=1,i++)if(x&1)y^=V[i];return y;}
function choose(upper,n){let out=[];function go(s){if(s.length===n){out.push(s);return;}for(let i=(s.at(-1)||0)+1;i<upper;i++)if(!span(s).includes(i))go(s.concat(i));}go([]);return out;}
const GL=[];for(let a=1;a<8;a++)for(let b=1;b<8;b++)for(let c=1;c<8;c++)if(rk([a,b,c])===3)GL.push([a,b,c]);
const A2=[[1,2],[2,1],[1,3],[3,1],[2,3],[3,2]];
const canonical=xs=>xs.sort((a,b)=>a-b).join(",");
function orbits(d){const used=new Set, O=[];for(let f of choose(64,d)){const U=span(f), k=canonical(U);if(used.has(k))continue;for(let T of GL)for(let [x,y] of A2){const image=U.map(f=>{let a=lin(T,f&7),b=lin(T,f>>3);return lin([a,b],x)|(lin([a,b],y)<<3);});used.add(canonical(image));}O.push(f);}return O;}
function test(m){const M=span(m), R=span(M.filter(x=>!(x&7)||!(x>>3)||(x&7)===(x>>3))), r=rk(R), z=m.length-r;if(z===0)return true;if(3+2*z>7)return false;
const red=x=>Math.min(...M.map(y=>x^y));const Q=[...new Set(Array.from({length:64},(_,i)=>red(i)))];const lifts=[];
for(let a of Q)for(let b of Q)for(let c of Q){let vals=Array(8).fill(-1), hs=[];for(let h=1;h<8;h++){let q=lin([a,b,c],h); for(let v of [0,h,h<<3,h|(h<<3)])if(red(v)===q){vals[h]=v;hs.push(h);break;}}if(hs.length>=3+2*z&&rk(hs)===3)lifts.push({vals,hs});}
for(let a of lifts)for(let b of lifts){const h=a.hs.filter(h=>b.vals[h]>=0);if(h.length<3+2*z)continue;const rr=M.filter(v=>{let x=v&7,y=v>>3;return (!x||!y||x===y)&&h.includes(x||y);});const full=h.map(h=>h|(a.vals[h]<<3)|(b.vals[h]<<9)).concat(rr.map(v=>v<<3),rr.map(v=>v<<9));if(rk(full)===3+2*m.length)return true;}return false;}

console.log("g=3: dim M / Orbits mit vollem Ausgabespann / realisierbar / nicht rang1-erzeugt aber realisierbar");
for(let d=0;d<=6;d++){
 const parity=x=>{let b=0;while(x){x&=x-1;b^=1;}return b;};
const dual=o=>{const B=[];for(let x=1;x<64;x++)if(o.every(y=>!parity(x&y))&&!span(B).includes(x))B.push(x);return B;};
const O=d<=3?orbits(d):orbits(6-d).map(dual), A=O.filter(o=>rk(o.flatMap(x=>[x&7,x>>3]))===3);
 let n=0,f=0;
 for(const o of A){
 const r=rk(span(o).filter(x=>!(x&7)||!(x>>3)||(x&7)===(x>>3))), ok=test(o);
 assert.equal(ok,r===d);
 n+=ok;f+=ok&&r!==d;
 }
 console.log(d,A.length,n,f);
}
}
{
function span(v){let A=[0];for(let x of v){if(A.includes(x))continue;A=A.concat(A.map(y=>x^y));}return A;}
const rk=v=>Math.log2(span(v).length);
function check(g,d){const lim=1<<g, mask=lim-1,Mseen=new Set;let total=0,pass=0,ex=null;const hist={};
const maps=Array.from({length:lim},(_,h)=>Array.from({length:lim},(_,x)=>{
if(!h)return x;let i=31-Math.clz32(h);if(x&(1<<i))x^=h;return (x&((1<<i)-1))|((x>>(i+1))<<i);
}));
function go(S,B,last){if(B.length<d){for(let i=last+1;i<lim*lim;i++)if(!S.includes(i))go(S.concat(S.map(x=>x^i)),B.concat(i),i);return;}
const key=S.slice().sort((a,b)=>a-b).join(",");if(Mseen.has(key))return;Mseen.add(key);if(rk(B.flatMap(x=>[x&mask,x>>g]))!==g)return; total++;
let active=[];const R=S.filter(x=>{let a=x&mask,b=x>>g;return !a||!b||a===b;});const mr=rk(R);
for(let h=1;h<lim;h++){const map=maps[h],T=Array.from(new Set(S.map(x=>map[x&mask]|(map[x>>g]<<(g-1))))),mm=(lim>>1)-1;
const P=T.filter(x=>{let a=x&mm,b=x>>(g-1);return !a||!b||a===b;});if(span(P).length===T.length)active.push(h);}
if(rk(active)===g&&active.length>=g+2*(d-mr)){
pass++; if(!ex)ex=B; hist[mr]=(hist[mr]||0)+1;
if(g===4&&d===3){
 if(mr!==2)throw Error('unerwarteter R1-Rang');
 const GR=span(R.flatMap(x=>[x&mask,x>>g]));
 if(GR.length!==4||active.some(h=>GR.includes(h))||active.length>9)throw Error('unerwarteter aktiver Träger');
}
}}
function rref(P,next){
 if(P.length<d){for(let p=next;p<2*g;p++)rref(P.concat(p),p+1);return;}
 const pm=P.reduce((x,p)=>x|(1<<p),0);
 function rows(B){if(B.length===d){go(span(B),B,0);return;}
 const p=P[B.length], f=((1<<p)-1)&~pm;
 for(let a=f;;a=(a-1)&f){rows(B.concat(a|(1<<p)));if(a===0)break;}
 }
 rows([]);
}
rref([],0);return {g,d,total,pass,ex,hist};}
const v=[1,2,3].map(d=>check(4,d));
assert.deepEqual(v.map(s=>[s.total,s.pass]),[[0,0],[3360,0],[77280,17640]]);
for(const s of v)console.log("g=4",JSON.stringify(s));
console.log("g=4 d=3: die 17640 Vorfilter-Treffer brauchen 10 aktive Richtungen, haben höchstens 9.");
}
{
const profiles = [[25,[3,5,5],[2,1,1]],[28,[4,4,5],[1,2,1]],[30,[4,4,5],[2,2,0]],[32,[2,5,6],[3,0,1]],[33,[2,5,6],[3,1,0]],[34,[3,4,6],[2,1,1]],[35,[3,4,6],[2,2,0]],[38,[2,4,7],[3,1,0]],[39,[3,3,7],[2,2,0]],[40,[3,5,5],[2,0,1]],[42,[4,4,5],[1,1,1]],[43,[4,4,5],[1,2,0]],[44,[2,5,6],[3,0,0]],[45,[3,4,6],[2,1,0]],[46,[3,5,5],[2,0,0]],[47,[4,4,5],[1,1,0]]];
let before=0,after=0;
for(const [id,r,k] of profiles){
const K=k[0]+k[1]+k[2],d=r.map(v=>13-v),sig=d.map((x,j)=>x-5-2*k[j]);
let A=0,B=0,D=[];
for(let g0=2*k[0];g0<=10;g0++)for(let g1=2*k[1];g1<=10-g0;g1++){
const g2=10-g0-g1,g=[g0,g1,g2];
if(g2<2*k[2]||r[0]===r[1]&&k[0]===k[1]&&g0>g1||r[1]===r[2]&&k[1]===k[2]&&g1>g2)continue;
if(g.some((v,j)=>sig[j]===0&&(v>3*k[j]||k[j]===1&&K===4&&v!==2)||K===4&&k[j]===0&&v===2&&d[j]===10-K+k[j]))continue;
A++;if(g.some((v,j)=>d[j]===10-K+k[j]&&5-K+k[j]<=3&&5-K+k[j]<v)){D.push(g);continue;}
B++;}
before+=A;after+=B;if(D.length)console.log(id,A,B,JSON.stringify(D));}
console.log("Summe",before,after);

assert.equal(before,137);assert.equal(after,111);
}

