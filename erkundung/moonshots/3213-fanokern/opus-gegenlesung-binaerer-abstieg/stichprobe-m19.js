'use strict';
// Random probe only (no exhaustive search, no proof): the same binary rows for n = 6
// (tight tuple at m = 19, length 93, where 21 independent rows would be needed).
const {PTS,W,Wall,rankOf,mixedCoef,augRank}=require('./gegenpruefer.js');
let seed=12345;function mulberry(){seed=(seed+0x6D2B79F5)|0;let t=Math.imul(seed^(seed>>>15),1|seed);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;}
const rnd=k=>Math.floor(mulberry()*k);
function probe(kappa,extra,samples){const hist={};let max=-1,num=0;
  for(let s=0;s<samples;s++){
    const sets=[];for(let u=0;u<kappa;u++)sets.push(W[rnd(7)]);for(let u=0;u<extra;u++)sets.push(Wall);
    const Q=sets.map(w=>w[rnd(w.length)]);
    if(rankOf(Q.map(mixedCoef))!==3)continue;num++;
    const r=augRank(Q);hist[r]=(hist[r]||0)+1;if(r>max)max=r;}
  return {kappa,extra,samples,withMixedRank3:num,max,hist};}
console.log(JSON.stringify([probe(6,0,200000),probe(5,1,50000)],null,1));
