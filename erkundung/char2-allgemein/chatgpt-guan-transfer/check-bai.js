function lift(p,d,h){
  const K=Array.from({length:p-1},(_,t)=>[1,t,0]).concat([[0,0,1]]), W=[];
  for(let t=0;t<p;t++)W.push([0,t,t<h?t+h:t]);
  for(let t=0;t<d;t++)W.push([1,(h?t:t-1+p)%p,h?t%h:t]);
  const mod=x=>(x%p+p)%p,enc=v=>v[0]*p*p+v[1]*p+v[2], S=new Set(W.map(enc));
  const cross=(x,y)=>[mod(x[1]*y[2]-x[2]*y[1]),mod(x[2]*y[0]-x[0]*y[2]),mod(x[0]*y[1]-x[1]*y[0])];
  const dot=(x,y)=>mod(x.reduce((s,v,i)=>s+v*y[i],0));
  const normals=[];let maxface=0;
  for(let i=0;i<p;i++)for(let j=i+1;j<p;j++){
    const n=cross(K[i],K[j]);normals.push(n);const count=Array(p).fill(0);for(let w of W)count[dot(n,w)]++;
    if(Math.min(...count)===0)throw Error('B');maxface=Math.max(maxface,...count);
  }
  const edges=Array(W.length).fill(0);
  for(let i=0;i<W.length;i++)for(let j=i+1;j<W.length;j++){
    const v=W[j].map((x,k)=>mod(x-W[i][k]));for(let k of K)if(cross(v,k).every(x=>x===0))throw Error('G');
    if(normals.some(n=>dot(n,v)===0)){edges[i]|=1<<j;edges[j]|=1<<i;}
  }
  let alpha=0;for(let mask=0;mask<2**W.length;mask++)if(edges.every((row,i)=>!(mask>>i&1)||!(row&mask)))alpha=Math.max(alpha,mask.toString(2).replace(/0/g,'').length);
  const memo={0:0};function matching(mask){if(mask in memo)return memo[mask];let i=0;while(!(mask>>i&1))i++;let left=mask^(1<<i),v=matching(left);for(let j=i+1;j<W.length;j++)if((edges[i]>>j&1)&&(left>>j&1))v=Math.max(v,1+matching(left^(1<<j)));return memo[mask]=v;}
  let holes=0,bad=0,maxe=0,coh=0,full=0;
  for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++){
    const z=[a,b,c];if(S.has(enc(z)))continue;holes++;
    const G=Array.from({length:p},()=>Array.from({length:p},()=>Array(p).fill(0)));
    let es=0;
    for(let i=0;i<p;i++)for(let j=i+1;j<p;j++)for(let u=1;u<p;u++)for(let v=1;v<p;v++)if(S.has(enc(z.map((x,t)=>mod(x+u*K[i][t]+v*K[j][t]))))){
      if(G[i][j][u]||G[j][i][v])throw Error('not matching');G[i][j][u]=v;G[j][i][v]=u;es++;
    }
    maxe=Math.max(maxe,es);const sat=es===p*(p-1)*(p-1)/2;full+=sat;let consistent=sat;
    if(sat)for(let i=1;i<p;i++)for(let j=i+1;j<p;j++)for(let u=1;u<p;u++)if(G[i][j][G[0][i][u]]!==G[0][j][u])consistent=false;
    coh+=consistent;
    const vals=[];function dfs(i){if(i===p)return true;for(let u=1;u<p;u++)if(vals.every((v,j)=>G[j][i][v]!==u)){vals.push(u);if(dfs(i+1))return true;vals.pop();}return false;}
    const found=dfs(0);if(found===consistent)throw Error('dichotomy');bad+=!found;
  }
  if(bad||coh||full||W.length-alpha!==d+h||matching((1<<W.length)-1)!==d+h)throw Error('lift counterprobe mismatch');
  console.log([p,d,h,holes,bad,maxe,p*(p-1)*(p-1)/2,W.length-alpha,matching((1<<W.length)-1),maxface].join(' '));
}
function shell(q,T){
  const words=[];for(let z=0;z<q**q;z++){let w=[];for(let i=0;i<q;i++)w.push(Math.floor(z/q**i)%q);words.push(w);}
  const code=new Set(T.map(w=>w.join(','))), c=T.length-q**(q-2);
  const heavy=[];
  for(let i=0;i<q;i++)for(let j=i+1;j<q;j++){
    let fibers={};for(let w of T){let k=w.filter((x,k)=>k!==i&&k!==j).join(',');fibers[k]=(fibers[k]??0)+1;}
    if(Object.keys(fibers).length!==q**(q-2))throw Error('B');heavy.push(Object.values(fibers).filter(n=>n===q-1).length);
  }
  for(let i=0;i<T.length;i++)for(let j=0;j<i;j++)if(T[i].filter((v,k)=>v!==T[j][k]).length<2)throw Error('G');
  let bad=[],total=0;
  for(let x of words){if(code.has(x.join(',')))continue;total++;let vals=[];
    function dfs(i){if(i===q)return true;for(let u=0;u<q;u++){if(u===x[i])continue;if(vals.every((v,j)=>{let y=x.slice();y[i]=u;y[j]=v;return !code.has(y.join(','))})){vals.push(u);if(dfs(i+1))return true;vals.pop();}}return false;}
    if(!dfs(0))bad.push(x.join(''));
  }
  if(bad.length!==1||bad[0]!=='0'.repeat(q)||bad.length*(q-2)>c)throw Error('positive counterprobe mismatch');
  console.log([q,T.length,c,total,bad.join(','),heavy.join(',')].join(' '));
}
console.log('p d h holes bad maxedges saturation tau M maxface');
for(let v of [[5,0,0],[5,1,1],[7,2,2],[11,2,2]])lift(...v);
console.log('q size c holes badword heavyfaces');
let T=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let g=1;g<3;g++){let a=Array(3).fill(0);a[i]=a[j]=g;T.push(a);}shell(3,T);
let U=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++){let d=a^b^c;if(a||b||c||d)U.push([a,b,c,d]);}shell(4,U);
