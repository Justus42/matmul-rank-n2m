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

const line = L.map(([a,b])=>{
 const la=31-Math.clz32(a), lb=31-Math.clz32(b);
 const A=a^(b<<6), B=(b<<3)^(a<<6);
 const B0=[];add(B0,A);add(B0,B);
 const reduce=x=>{for(let j=8;j>=0;j--)if(x>>j&1 && B0[j])x^=B0[j];return x};
 const columns=new Uint16Array(32768),value=new Uint8Array(32768);
 for(let q=0;q<32768;q++){
  const aa=ev(q,a,a), bb=ev(q,b,b), ba=ev(q,b,a), ab=ev(q,a,b);
  columns[q]=reduce(aa^(bb<<3)^((ba^ab)<<6));
  value[q]=((aa>>la&1)?b:0)^ba;
  const z=tab[L.findIndex(x=>x[0]===a&&x[1]===b)][q];
  if((z>=0)!==(columns[q]===0)||(z>=0&&z!==value[q]))throw Error("line table");
 }
 return {columns,value};
});
function scan19(extra){
 const n=6, wall=W[0].filter(q=>W.every(w=>w.includes(q)));
 let hist=new Uint32Array(22), max=0, witness=null, cnt=0, raw=0; const ps=placements(n-extra);
 const sums=new Uint16Array(64), bas=new Int32Array(21), mb=new Int32Array(3);
 const Ns=pts.map(n=>Uint32Array.from({length:64},(_,e)=>{let r=0;for(let i=0;i<6;i++)if(e>>i&1)r^=n<<(3*i);return r;}));
 const Q=new Uint16Array(n);
 for(const d of ps){
 const lists=d.flatMap((v,i)=>Array(v).fill(W[i])).concat(Array(extra).fill(wall));
 function go(k){
 if(k<n){for(const x of lists[k]){
  if(k&&lists[k]===lists[k-1]&&x<Q[k-1])continue;
  Q[k]=x;for(let j=0;j<(1<<k);j++)sums[j+(1<<k)]=sums[j]^x;go(k+1);
 }return;}
 raw++;
 mb.fill(0);let r=0;for(let i=0;i<n;i++)r+=add(mb,mixed[Q[i]]);if(r!==3)return;
 cnt++;r=0;bas.fill(0);
 for(let i=0;i<7;i++){
  const {columns,value}=line[i],nn=Ns[i], images=[], tags=[];
  for(let j=0;j<6;j++){
    let x=columns[Q[j]], tag=1<<j;
    while(x){const k=31-Math.clz32(x);if(images[k]){x^=images[k];tag^=tags[k];}else{images[k]=x;tags[k]=tag;break;}}
    if(!x)r+=add(bas,nn[tag]^(value[sums[tag]]<<18));
  }
 }
 hist[r]++; if(r>max){max=r;witness={d,Q:[...Q]};}
 }
 go(0);
 }
 return {extra,placements:ps.length,raw,cnt,max,hist:[...hist],witness};
}
const result=Array.from({length:7},(_,i)=>scan19(i));console.log(JSON.stringify(result,null,2));

