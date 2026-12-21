'use strict';
// Additional runs: (a) small binary kernel sums without the mixed filter,
// (b) histograms restricted to Dot's canonical placements (lexicographic minimum under GL3).
const {PTS,W,Wall,compositions,rankOf,mixedCoef,augRank,scanAll}=require('./gegenpruefer.js');
const out={};
for(const [k,e] of [[2,2],[1,3],[0,4]])out['kappa'+k+'plus'+e+'_noMixedFilter']=scanAll(k,e,false);
// GL3 on points 1..7 (index = point-1)
const gl=[];for(const a of PTS)for(const b of PTS)for(const c of PTS)if(rankOf([a,b,c])===3)gl.push(PTS.map(x=>((x&1?a:0)^(x&2?b:0)^(x&4?c:0))-1));
const isCanon=d=>{const s=d.join('');return !gl.some(g=>g.map(i=>d[i]).join('')<s);};
function scanCanon(kappa,extra){let num=0,hist={},max=-1,classes=0;
  for(const d of compositions(kappa,7)){if(!isCanon(d))continue;classes++;
    const sets=[];d.forEach((c,pi)=>{for(let u=0;u<c;u++)sets.push(W[pi]);});for(let u=0;u<extra;u++)sets.push(Wall);
    const Q=new Array(sets.length);
    (function go(i){if(i===sets.length){if(rankOf(Q.map(mixedCoef))!==3)return;num++;const r=augRank(Q);hist[r]=(hist[r]||0)+1;if(r>max)max=r;return;}
      for(const q of sets[i]){Q[i]=q;go(i+1);}})(0);}
  return {classes,num,max,hist};}
out.canon4=scanCanon(4,0);out.canon3plus1=scanCanon(3,1);
out.glSize=gl.length;
console.log(JSON.stringify(out,null,1));
