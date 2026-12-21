const pts=[1,2,3,4,5,6,7],pc=x=>{let s=0;for(;x;x&=x-1)s++;return s}
const mons=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]], free=[];for(let i=0;i<3;i++)for(let j=0;j<6;j++)if(i!==0||![0,3,4].includes(j))free.push([i,j])
const L=pts.map(n=>pts.filter(p=>!(pc(n&p)%2)).slice(0,2));
function cross(a,b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
function add(b,x){while(x){let j=31-Math.clz32(x);if(b[j])x^=b[j];else{b[j]=x;return 1}}return 0}
function rank(xs){let b=[],r=0;for(let x of xs)r+=add(b,x);return r}
const ev=(k,a,b)=>{let r=0;for(let j=0;j<15;j++)if(k>>j&1){let [i,t]=free[j],[s,l]=mons[t];if((a>>s&1)&&(b>>l&1))r^=1<<i}return r}
const mixed=new Uint8Array(32768), W=Array.from({length:7},()=>[]),tab=Array.from({length:7},()=>new Int8Array(32768).fill(-1));
for(let k=0;k<32768;k++){
 let par=pts.map(p=>cross(p,ev(k,p,p)));
 mixed[k]=par.reduce((a,b)=>a^b,0);
 for(let i=0;i<7;i++){
  if(par.every((x,j)=>j===i||x===0))W[i].push(k);
  let [a,b]=L[i],aa=ev(k,a,a),bb=ev(k,b,b);
  if((aa===0||aa===a)&&(bb===0||bb===b)&&(ev(k,a,b)^ev(k,b,a))===((bb?a:0)^(aa?b:0)))
     tab[i][k]=(aa?b:0)^ev(k,b,a);
 }
}
const gl=[];for(let a of pts)for(let b of pts)for(let c of pts)if(rank([a,b,c])===3)gl.push(pts.map(x=>((x&1?a:0)^(x&2?b:0)^(x&4?c:0))-1));
function placements(n){let out=[];function go(s,k){if(s.length===7){if(k)return;let a=s.join("");if(!gl.some(g=>g.map(i=>s[i]).join("")<a))out.push([...s]);return}for(let j=0;j<=k;j++)go([...s,j],k-j)}go([],n);return out}
function scan(n,extra=0){let Wall=W[0].filter(q=>W.every(w=>w.includes(q)));let ps=placements(n-extra), counts={},max=0,sample=null,num=0;
 for(let d of ps){let w=d.flatMap((v,i)=>Array(v).fill(W[i])).concat(Array(extra).fill(Wall));
  function go(Q){if(Q.length<n){for(let k of w[Q.length])go([...Q,k]);return}
   if(rank(Q.map(k=>mixed[k]))!==3)return;
   num++;
   let sums=[0];for(let q of Q)sums.push(...sums.map(z=>z^q));
   let B=[],r=0,lineCounts=[];
   for(let i=0;i<7;i++){let count=0;for(let e=1;e<(1<<n);e++){let h=tab[i][sums[e]];if(h<0)continue;count++;
    let normal=i+1,row=h<<3*n;for(let t=0;t<n;t++)if(e>>t&1)row^=normal<<(3*t);
    r+=add(B,row);}
   lineCounts.push(count)}
   counts[r]=(counts[r]??0)+1;
   if(r>max){max=r;sample={d,Q,r,lineCounts}}
  }
  go([]);
 }
 return {n,extra,placements:ps.length,num,counts,max,sample}
}
const result={pencilDims:W.map(a=>a.length),m13:scan(4),m13complement:scan(4,1)}; if(result.m13.max!==12||result.m13complement.max!==12||result.m13.num!==10752||result.m13complement.num!==672)throw Error('unexpected'); console.log(JSON.stringify(result,null,2));
