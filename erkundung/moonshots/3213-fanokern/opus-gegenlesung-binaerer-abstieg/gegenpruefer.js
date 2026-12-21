// Independent re-check of the binary augmented rank test (profile 13.5, n = 4).
// Different gauge (kill X2-monomials in component 2), rows from the Theta lift
// formula on every ordered basis of each line, all placements without GL3 reduction.
'use strict';
const MON = [[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]]; // X0^2 X1^2 X2^2 X0X1 X0X2 X1X2
const bit = (x,i) => (x>>i)&1;
const PTS = [1,2,3,4,5,6,7];
// quadric: coefficient c[i][mon] ; encoded as 18-bit int, index 6*i+mon
const coef = (Q,i,mn) => (Q>>(6*i+mn))&1;
function evalQ(Q,x){let r=0;for(let i=0;i<3;i++){let s=0;for(let mn=0;mn<6;mn++)if(coef(Q,i,mn)){const[j,k]=MON[mn];s^=bit(x,j)&bit(x,k);}r|=s<<i;}return r;}
function bil(Q,b,a){let r=0;for(let i=0;i<3;i++){let s=0;for(let mn=0;mn<6;mn++)if(coef(Q,i,mn)){const[j,k]=MON[mn];s^=bit(b,j)&bit(a,k);}r|=s<<i;}return r;}
function cross(x,y){const c=[bit(x,1)&bit(y,2)^bit(x,2)&bit(y,1),bit(x,2)&bit(y,0)^bit(x,0)&bit(y,2),bit(x,0)&bit(y,1)^bit(x,1)&bit(y,0)];return c[0]|c[1]<<1|c[2]<<2;}
const dot=(x,y)=>{let s=0;for(let i=0;i<3;i++)s^=bit(x,i)&bit(y,i);return s};
// gauge X*l(X): component i = X_i (l0X0+l1X1+l2X2)
function gaugeQ(l){let Q=0;for(let i=0;i<3;i++)for(let k=0;k<3;k++)if(bit(l,k)){const j=Math.min(i,k),kk=Math.max(i,k);const mn=MON.findIndex(([p,q])=>p===j&&q===kk);Q^=1<<(6*i+mn);}return Q;}
// normal form: free monomials = all except X2^2, X0X2, X1X2 in component 2
const fixedMask=(1<<(12+2))|(1<<(12+4))|(1<<(12+5));
const reps=[];for(let Q=0;Q<(1<<18);Q++)if(!(Q&fixedMask))reps.push(Q);
// check bijectivity: every Q is uniquely rep + gauge
{const seen=new Set();for(const R of reps)for(let l=0;l<8;l++){const Q=R^gaugeQ(l);if(seen.has(Q))throw 'gauge not bijective';seen.add(Q);}if(seen.size!==1<<18)throw 'gauge size';}
// mixed coefficient straight from coefficients: X0X1X2 coefficient of X x Q(X)
function mixedCoef(Q){
  const c0=coef(Q,2,3)^coef(Q,1,4), c1=coef(Q,0,4)^coef(Q,2,5), c2=coef(Q,1,5)^coef(Q,0,3);
  // component k of X x Q:  (X1Q2+X2Q1, X2Q0+X0Q2, X0Q1+X1Q0)
  // X1*Q2: X0X1X2 from Q2[X0X2](mon4); X2*Q1: from Q1[X0X1](mon3)
  const k0=coef(Q,2,4)^coef(Q,1,3), k1=coef(Q,0,5)^coef(Q,2,3), k2=coef(Q,1,4)^coef(Q,0,5);
  // X2*Q0 -> Q0[X0X1](3); X0*Q2 -> Q2[X1X2](5); X0*Q1 -> Q1[X1X2](5); X1*Q0 -> Q0[X0X2](4)
  return (coef(Q,2,4)^coef(Q,1,3)) | ((coef(Q,0,3)^coef(Q,2,5))<<1) | ((coef(Q,1,5)^coef(Q,0,4))<<2);
}
const mixedSum=Q=>PTS.reduce((s,P)=>s^cross(P,evalQ(Q,P)),0);
for(const Q of reps)if(mixedCoef(Q)!==mixedSum(Q))throw 'mixed mismatch';
for(let l=0;l<8;l++)if(mixedCoef(gaugeQ(l)))throw 'gauge has mixed';
// lines
const LINES=PTS.map(N=>({N,pts:PTS.filter(P=>!dot(N,P))}));
// row of a quadric on a line (or null): checked on all six ordered bases
let basisChecks=0;
function lineRow(Q,L){
  let val=undefined;
  for(const a of L.pts)for(const b of L.pts){if(a===b)continue;
    const Qa=evalQ(Q,a),Qb=evalQ(Q,b),pol=evalQ(Q,a^b)^Qa^Qb;
    let ok=null;
    for(let la=0;la<2&&ok===null;la++)for(let lb=0;lb<2&&ok===null;lb++)
      if(Qa===(la?a:0)&&Qb===(lb?b:0)&&pol===((lb?a:0)^(la?b:0)))ok=[la,lb];
    // polynomial check on the whole line: Q(x)=x*l(x) for all x on the line incl. generic? binary line, quadratic in 2 vars: 3 coefficients
    const v= ok===null?null:(bil(Q,b,a)^(ok[0]?b:0));
    if(ok!==null&&cross(a,b)!==L.N)throw 'normal';
    if(val===undefined)val=v;else if(val!==v)throw 'row depends on basis';
    basisChecks++;
  }
  return val;
}
const NR=reps.length;const idx=new Map(reps.map((R,i)=>[R,i]));
// normal form of an arbitrary quadric
function nf(Q){for(let l=0;l<8;l++){const R=Q^gaugeQ(l);if(!(R&fixedMask))return R;}throw 'nf';}
// gauge independence of the full row set: compare with representative + gauge (spot check later)
const par=Q=>PTS.map(P=>cross(P,evalQ(Q,P)));
const W=PTS.map((P,pi)=>reps.filter(Q=>par(Q).every((x,j)=>j===pi||x===0)));
const Wall=reps.filter(Q=>par(Q).every(x=>x===0));
const lineTab=new Map();
function rowsOf(Q){let r=lineTab.get(Q);if(r)return r;r=LINES.map(L=>lineRow(Q,L));lineTab.set(Q,r);return r;}
function addRow(basis,x){while(x){const h=31-Math.clz32(x);if(basis[h])x^=basis[h];else{basis[h]=x;return 1;}}return 0;}
function rankOf(xs){const b=[];let r=0;for(const x of xs)r+=addRow(b,x);return r;}
function augRank(Q){const n=Q.length;const b=[];let r=0;
  for(let e=1;e<(1<<n);e++){let S=0;for(let t=0;t<n;t++)if(bit(e,t))S^=Q[t];const rw=rowsOf(S);
    LINES.forEach((L,li)=>{const h=rw[li];if(h===null)return;let row=h<<(3*n);for(let t=0;t<n;t++)if(bit(e,t))row^=L.N<<(3*t);r+=addRow(b,row);});}
  return r;}
function compositions(total,parts){const out=[];(function go(pre,rest){if(pre.length===parts-1){out.push([...pre,rest]);return;}for(let k=0;k<=rest;k++)go([...pre,k],rest-k);})([],total);return out;}
function scanAll(kappa,extra,requireMixed){
  let num=0,max=-1,hist={};
  for(const d of compositions(kappa,7)){
    const sets=[];d.forEach((c,pi)=>{for(let u=0;u<c;u++)sets.push(W[pi]);});for(let u=0;u<extra;u++)sets.push(Wall);
    const Q=new Array(sets.length);
    (function go(i){if(i===sets.length){
        if(requireMixed&&rankOf(Q.map(mixedCoef))!==3)return;
        num++;const r=augRank(Q);hist[r]=(hist[r]||0)+1;if(r>max)max=r;return;}
      for(const q of sets[i]){Q[i]=q;go(i+1);}})(0);
  }
  return {kappa,extra,requireMixed,num,max,hist};
}
module.exports={PTS,W,Wall,compositions,rankOf,mixedCoef,augRank,scanAll};
if(require.main===module){
const out={};
out.Wsizes=W.map(w=>w.length);out.WallSize=Wall.length;
out.WallMixedZero=Wall.every(Q=>mixedCoef(Q)===0);
// gauge invariance spot check: rank unchanged if each Q_nu is replaced by Q_nu + X l_nu
{let bad=0,tested=0;const rnd=()=>Math.floor(Math.random()*8);
 for(let s=0;s<3000;s++){const Q=[0,1,2,3].map(()=>reps[Math.floor(Math.random()*NR)]);
  const r1=augRank(Q);const Q2=Q.map(q=>q^gaugeQ(rnd()));
  // rows for non-normal quadrics computed directly
  const r2=augRank(Q2);tested++;if(r1!==r2)bad++;}
 out.gaugeSpotCheck={tested,bad};}
out.main4=scanAll(4,0,true);
out.main3plus1=scanAll(3,1,true);
out.kappa2plus2=scanAll(2,2,true);
out.kappa1plus3=scanAll(1,3,true);
out.main4_noMixedFilter=scanAll(4,0,false);
out.main3plus1_noMixedFilter=scanAll(3,1,false);
out.basisChecks=basisChecks;
console.log(JSON.stringify(out,null,1));
}
