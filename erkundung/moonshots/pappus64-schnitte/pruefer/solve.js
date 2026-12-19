
function solve(In,fib,Tc,cuts,graphs){
const mod=u=>(u%3+3)%3;
function reduce(x,P,ins,lim=x.length){x=x.slice();for(let j=0;j<lim;j++)if(x[j]){if(!P[j]){if(ins){P[j]=x.map(z=>z*x[j]%3);return null;}continue;}
let t=x[j],u=P[j];for(let k=j;k<x.length;k++)x[k]=mod(x[k]-t*u[k]);}return x;}
function basis(V){let B=[];for(let x of V)reduce(x,B,true);return B;}
function rank3(M){return mod(M[0]*(M[4]*M[8]-M[5]*M[7])-M[1]*(M[3]*M[8]-M[5]*M[6])+M[2]*(M[3]*M[7]-M[4]*M[6]))!==0;}
function testDim(V){
 let B=basis(V).filter(Boolean);let n=B.length;
 let test=(i,j,k,a,b,c)=>{let M=B[i].map((x,z)=>mod(a*x+(j<0?0:b*B[j][z])+(k<0?0:c*B[k][z])));return rank3(M);};
 for(let i=0;i<n;i++){if(test(i,-1,-1,1,0,0))return true;for(let j=i+1;j<n;j++)for(let b=1;b<=2;b++){
 if(test(i,j,-1,1,b,0))return true;
 for(let k=j+1;k<n;k++)for(let c=1;c<=2;c++)if(test(i,j,k,1,b,c))return true;}}
 return false;
}
let out=[];
for(let c=0;c<5;c++){
 let L=cuts[c],piv=L.map(x=>x.findIndex(y=>y)),J=Array.from({length:13},(_,i)=>i).filter(i=>!piv.includes(i)),P=[];
 let B0=[];
 for(let [a,b] of Tc){let B=[0,1].flatMap(h=>J.map(j=>mod(b[h*13+j]-piv.reduce((z,p,i)=>z+b[h*13+p]*L[i][j],0))));let p=a.flatMap(a=>B.map(b=>a*b%3));if(!reduce(p,P,true))B0.push(p);}
 let test=[];
 for(let idx=0;idx<In[c].pass.length;idx++){
   let K=In[c].pass[idx].K.map(v=>v.x),R=K.map(x=>Array.from({length:120},(_,i)=>x.reduce((s,z,j)=>s+z*B0[j][i],0)%3)),
     TT=fib[c].target.map(x=>Array.from({length:120},(_,i)=>x.reduce((s,z,j)=>s+z*B0[j][i],0)%3)),W=basis(R),h3=[];
   for(let m of TT){let r=reduce(m,W,false);if(r.some(x=>x)){h3.push(r);reduce(r,W,true);}}
   if(h3.length!==3)throw Error("wrong delta");
   let H=basis([...R,...h3].map((x,j)=>[...x,...Array.from({length:3},(_,i)=>j===45+i?2:0)]));
   if(H.filter(Boolean).length!==48)throw Error("wrong H");
   let residual=Array.from({length:729},()=>null);
   function cols(k){if(residual[k])return residual[k];let a=Array.from({length:6},(_,i)=>Math.floor(k/3**i)%3);
    return residual[k]=Array.from({length:20},(_,j)=>reduce([...Array.from({length:120},(_,i)=>i%20===j?a[i/20|0]:0),0,0,0],H,false,120));}
   let g=graphs[c][idx], hist={},wins=[];
   if(g.n!==g.cl.length){test.push({n:g.n,hist:null,wins:null});continue;}
   for(let cl of g.cl){let F=cl.map(cols),P=[],V=[];
    for(let i=0;i<80;i++){let w=i/20|0,q=F[w][i%20];let r=Array(369).fill(0);
      for(let j=0;j<3;j++)if(w===0||w-1===j){let s=w?1:2;for(let k=0;k<120;k++)r[j*120+k]=s*q[k]%3;
       for(let k=0;k<3;k++)r[360+j*3+k]=s*q[120+k]%3;}
      let x=reduce(r,P,true,360);if(x)V.push(x.slice(360));}
    let d=basis(V).filter(Boolean).length;hist[d]=(hist[d]??0)+1;
    if(d>=1&&testDim(V))wins.push(cl);
   }
   test.push({n:g.n,hist,wins});
 }
 out.push(test);
}
return out;
}

module.exports=solve;
