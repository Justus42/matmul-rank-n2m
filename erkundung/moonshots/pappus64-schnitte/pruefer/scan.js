
function scan(In,target,codim=2){
 function pack(p){let a=0,b=0;for(let i=0;i<20;i++){if(p[i]===1)a|=1<<i;if(p[i]===2)b|=1<<i;}return [a,b];}
 function packB(p){let a=0n,b=0n;for(let i=0;i<p.length;i++){if(p[i]===1)a|=1n<<BigInt(i);if(p[i]===2)b|=1n<<BigInt(i);}return [a,b];}
 function enter(w,B){let [a,b]=w;while(a|b){let u=a|b,bit=u&-u,z=B.get(bit);
  if(!z){B.set(bit,a&bit?[a,b]:[b,a]);return true;}
  let [v,t]=a&bit?z.slice().reverse():z;
  [a,b]=[(a&~(v|t))|(v&~(a|b))|(b&t),(b&~(v|t))|(t&~(a|b))|(a&v)];}return false;}
 function addSmall(w,A,B){let [a,b]=w;while(a|b){let u=a|b,bit=u&-u,j=31-Math.clz32(bit),z=A[j],t=B[j];
  if(!(z|t)){if(a&bit){A[j]=a;B[j]=b;}else{A[j]=b;B[j]=a;}return j;}
  if(a&bit)[z,t]=[t,z];let x=(a&~(z|t))|(z&~(a|b))|(b&t),y=(b&~(z|t))|(t&~(a|b))|(a&z);a=x;b=y;
 }return -1;}
 function canon2(u,v){let a=u.slice(),b=v.slice();let i=a.findIndex(x=>x);a=a.map(x=>x*a[i]%3);let c=b[i];b=b.map((x,j)=>(x+6-c*a[j])%3);let j=b.findIndex(x=>x);if(j<0)return null;b=b.map(x=>x*b[j]%3);if(j<i)[a,b,i,j]=[b,a,j,i];c=a[j];a=a.map((x,i)=>(x+6-c*b[i])%3);return [a,b];}
 const result=[];
 for(let c=0;c<In.length;c++){
  let {F}=In[c];F=F.map(({a,fib})=>fib.map(({p,h})=>({p,h,hh:pack(h),a})));
  let budget=F.reduce((s,g)=>s+g.length,0)-target;
  let order=[], aa=new Uint32Array(20),bb=new Uint32Array(20);
  for(;;){let best=-1,n=0;for(let j=0;j<F.length;j++)if(!order.includes(j)){let A=aa.slice(),B=bb.slice();let a=F[j].reduce((r,z)=>r+Number(addSmall(z.hh,A,B)>=0),0);if(a>n){n=a;best=j;}}if(best<0)break;order.push(best);for(let z of F[best])addSmall(z.hh,aa,bb);}
  for(let j=0;j<F.length;j++)if(!order.includes(j))order.push(j);F=order.map(j=>F[j]);
  const A=new Uint32Array(20),B=new Uint32Array(20),D=new Set,H={},costHist={};let leaves=0,nodes=0,nullh={},best=0,pass=[];
  function dot(l,h){let s=0;for(let i=0;i<20;i++)s+=l[i]*h[i];return s%3;}
  function attempt(L){let k=L.map(l=>l.join("")).join(":");if(D.has(k))return;D.add(k);let W=new Map,K=[],cost=0;
   for(let g of F){let piv=Array(codim).fill(null);for(let {p,h,a} of g){let x=p.slice(),s=L.map(l=>dot(l,h)),bad=false;
     for(let i=0;i<codim;i++)if(s[i]){let v=piv[i];if(!v){let t=s[i];piv[i]={s:s.map(z=>z*t%3),x:x.map(z=>z*t%3)};bad=true;cost++;break;}
       let t=s[i];s=s.map((z,j)=>(z+6-t*v.s[j])%3);x=x.map((z,j)=>(z+6-t*v.x[j])%3);}
     if(!bad&&enter(packB(x),W))K.push({x,a});
   }}
   let r=W.size;H[r]=(H[r]??0)+1;costHist[cost]=(costHist[cost]??0)+1;best=Math.max(r,best);if(r>=target){let W1=new Map(W);for(let x of In[c].target)enter(packB(x),W1);pass.push({L,r,K,cost,delta:W1.size-r});}
  }
  function leaf(r){leaves++;let h=20-r;nullh[h]=(nullh[h]??0)+1;
   let free=[];for(let i=0;i<20;i++)if(!(A[i]|B[i]))free.push(i);
   if(h>7)throw Error("unexpected-large nullity "+h);
   let u=[];
   for(let z=1;z<3**h;z++){let l=Array(20).fill(0);for(let j=0;j<h;j++)l[free[j]]=Math.floor(z/3**j)%3;
    if(l.find(x=>x)!==1)continue;
    for(let j=19;j>=0;j--)if(A[j]|B[j]){let s=0;for(let i=j+1;i<20;i++)if(l[i])s+=l[i]*(A[j]>>i&1?1:B[j]>>i&1?2:0);l[j]=(3-s%3)%3;}
    u.push(l);
   }
   if(codim===1){for(let v of u){let a=v.find(x=>x);attempt([v.map(x=>x*a%3)]);}}else{for(let i=0;i<u.length;i++)for(let j=i+1;j<u.length;j++)attempt(canon2(u[i],u[j]));}
  }
  function rec(i,skip,r){
   nodes++;if(r>=21-codim)return;
   if(F.length-i===budget-skip){leaf(r);return;}
   if(skip<budget)rec(i+1,skip+1,r);
   let positions=[];for(let o of F[i]){let j=addSmall(o.hh,A,B);if(j>=0){positions.push(j);if(r+positions.length>=21-codim)break;}}
   if(r+positions.length<21-codim)rec(i+1,skip,r+positions.length);
   for(let j of positions)A[j]=B[j]=0;
  }
  rec(0,0,0);result.push({c,budget,nodes,leaves,nullh,distinct:D.size,H,costHist,best,pass});
 }
 return result;
}

module.exports=scan;
