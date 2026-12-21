const text = console.log;
const bit=i=>1n<<BigInt(i);
function red(B,v,tag=0n,insert=false){while(v){let i=v.toString(2).length-1;if(B[i]){v^=B[i][0];tag^=B[i][1]}else if(insert){B[i]=[v,tag];return [v,tag]}else{let tail=0n;for(let j=i;j>=0;j--)if(v&bit(j)){if(B[j]){v^=B[j][0];tag^=B[j][1]}else{v^=bit(j);tail^=bit(j)}}return [tail,tag]}}return [0n,tag]}
const basis=xs=>{let b=[];for(let v of xs)red(b,v,0n,true);return b};
const rk=xs=>basis(xs).filter(Boolean).length;
function z(a,b){return (a&1?b:0n)^(a&2?b<<13n:0n)^(a&4?b<<26n:0n)}
function p(a,b,f,g){return [z(a,g),z(b,f),z(a^b,f^g)]}
function prod(a,b,f,g){return z(a,f)^(z(a,g)<<39n)^(z(b,f)<<78n)^(z(b,g)<<117n)}
const f=1n,g=2n,h=4n; 
const er=[[z(3,g)],[z(1,f),z(3,h)],[z(2,f^g),z(1,h)]];
// A=(1,2), B=(2,3). p_c differences are respectively 3*g, 1*f+3*h, 2*(f+g)+1*h.
// Extend to 8 per color by dummy pure coordinates, using no repeats.
let dummy=0;for(let c=0;c<3;c++)while(er[c].length<8){er[c].push(z(1<<(dummy%3),bit(3+Math.floor(dummy/3))));dummy++}
const eb=er.map(basis);
function col(a,b,f,g){return p(a,b,f,g).reduce((v,w,c)=>v^(red(eb[c],w)[0]<<BigInt(c*39)),0n)}
const defect=col(1,2,f,g);
if(!defect||defect!==col(2,3,f^h,g))throw Error("defect");
let pair=[];for(let c=0;c<3;c++)for(let v of er[c]){let I=v^(v<<117n),pr=c===0?v^(v<<39n):c===1?(v<<78n)^(v<<117n):v;pair.push(pr,I^pr)}
let clean=[...pair], plus=[], classes=[], rank1=0;
for(let a=0;a<8;a++)for(let b=0;b<8;b++){
 if(!a&&!b)continue;let r=a&&b&&a!==b?2:1, L=[],ker=[];
 for(let i=0;i<26;i++){let f=i<13?bit(i):0n,g=i>=13?bit(i-13):0n;let [v,t]=red(L,col(a,b,f,g),bit(i),true);if(!v)ker.push(t)}
 let [v,t]=red(L,defect);
 if(!v){if(r===1)rank1++;else{classes.push([a,b]);plus.push(prod(a,b,t&8191n,t>>13n));}}
 if(r===2)for(let t of ker)clean.push(prod(a,b,t&8191n,t>>13n))
}
text({directRank:rk(er.flat()),pairsRank:rk(pair),activeColors:[0,1,2].filter(c=>defect & (((1n<<39n)-1n)<<BigInt(c*39))),rank1,classes,cleanRank:rk(clean),augmentedRank:rk([...clean,...plus])});

const spans=new Map([[0,[0]]]);
for(let v=1;v<16;++v)for(let [m,s] of [...spans]){
 if(s.includes(v))continue;
 const t=[...s,...s.map(w=>w^v)].sort((a,b)=>a-b);
 spans.set(t.reduce((z,x)=>z|(1<<x),0)&~1,t);
}
const mat=(M,v)=>((v&1)?M&3:0)^((v&2)?M>>2:0);
const admissible=[...spans.values()].filter(S=>S.every(M=>new Set([1,2,3].map(v=>mat(M,v))).size<=2));
for(const S of admissible){
 const image=new Set(S.flatMap(M=>[1,2,3].map(v=>mat(M,v))).filter(Boolean));
 const commonKernel=[1,2,3].some(v=>S.every(M=>mat(M,v)===0));
 if(image.size>1&&!commonKernel)throw Error("singular pencil");
}
text({singularSpaces:admissible.length,maxDimension:Math.max(...admissible.map(S=>Math.log2(S.length)))});

