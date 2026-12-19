Außerhalb der Stufen, ungeprüft, kein Status.

# Restgeraden-Pilot am binären 64er: der isolierte gleichparige Dreier

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Kein Lean, keine Repo-Änderung. Lesestand: [PR #1667, Eingangscommit 2c801a9](https://github.com/Justus42/matmul-rank-n2m/commit/2c801a9), [fester Ausnahmeblock, §4](https://github.com/Justus42/matmul-rank-n2m/blob/2c801a9/erkundung/moonshots/3213-fanokern/chatgpt-3213-fester-ausnahmeblock.md). Dieser Test prüft das dortige isolierte Modell, nicht dessen Herleitung aus einem hypothetischen 64er.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| In allen 54 rechten Quotienten gibt es **sechs** gemeinsame Restgeraden, auf denen drei zusätzliche Rang-eins-Produkte die zwei fehlenden Dimensionen erzeugen. | gerechnet | Die lokalen Produkte müssen nicht den bereits vorhandenen Termplätzen einer vollständigen Zerlegung entsprechen. |
| Sind drei freie Produkte je einmal auf den drei Außenrichtungen vorgeschrieben, funktioniert **keine** Restgerade. Ohne diese Vorschrift geht es sogar mit nur einer Außenrichtung; bei drei Restgeraden geht auch ein Profil 2+1. | gerechnet | Brent erzwingt im vollständigen 64er bislang nicht das Profil 1+1+1. |
| Kein erfolgreiches Dreierpaket verlässt den linken Block oder den rechten Zeilenspann des Modells. | gerechnet + hergeleitet | Nur bei Festhalten der drei alten Produkte und des modellierten fünf­dimensionalen Zielraums. |

## Modell und exakter Test

**Übernommen.** Im gleichparigen Dreier sind die drei alten Linksformen I,J,J²; die rechten Matrizen sind P,Q,P+Q. Der Modellraum W wird von den drei alten Produkten und sechs Korrekturbildern erzeugt. Wie im Eingangsbericht werden alle 67 rechten Quotienten des formal vierdimensionalen Zeilenraums geprüft, von denen 54 P,Q unabhängig lassen. In diesen gilt dim W=5. Wir behalten die drei alten Produkte, deren Spann G Dimension 3 hat. Der Zielquotient W/G hat Dimension 2. Die Frage ist, ob **drei zusätzliche** Produkte mit Linksform vom Rang eins ganz W über G liefern. Das ist eine Ergänzungsrechnung, **kein** zulässiger Rang-zwei-Flip und **kein** Längen-64-Nachweis.

**Hergeleitet.** W selbst enthält keine nichtnulligen Produkte mit Linksrang eins (im Prüfer nochmals gezählt). Sind also x₁,x₂,x₃ zulässige neue Produkte und decken zusammen mit G den Zielraum, dann müssen ihre Klassen in V/W (V ganzer betrachteter Produktraum) dieselbe nichtnullige Klasse e ergeben. Das folgt aus dem Ein-Schlupf-Budget und daraus, dass eine Linie über F₂ genau ein Nichtnullelement besitzt. Umgekehrt genügen drei Produkte derselben Klasse e, deren Bilder in V/G unabhängig sind: Diese sind dann eine Basis des dreidimensionalen Urbilds von ⟨e⟩ in V/G; es enthält W/G. Es wird nicht angenommen, dass Ausgabewerte eines vollständigen Verfahrens frei bleiben.

**Gerechnet.** Die Enumeration erlaubt alle sieben äußeren Richtungen der ursprünglichen Dreierdimension, nicht nur die drei in H, und jeweils alle drei nichtnulligen inneren Formen. Sie umfasst je nach rechter Quotientendimension 42, 294, 1.302 oder 5.334 verschiedene nichtnullige Restklassen. In **jedem** der 54 Quotienten bleiben dieselben Anzahlen:

| Bedingung an die drei Plätze | erfolgreiche Restgeraden |
|---|---:|
| Unbeschränkt | 6 |
| Alle drei in einer einzelnen gegebenen Richtung von H | 3 |
| Nur zwei gegebene Richtungen von H erlaubt | 5 |
| Genau eine aus jeder der drei Richtungen in H | 0 |
| Genau zwei aus einer Richtung und eine aus einer anderen (Richtungen frei) | 3 |
| Erfolgsklasse enthält Kandidaten mit Außenrichtung außerhalb H | 0 |

**Hergeleitet.** Die Rechnung beschränkt die rechten Zeilen zunächst auf den Zeilenspann R der alten P,Q. Könnte ein ergänzendes Rang-eins-Linksprodukt eine rechte Matrix außerhalb R⊕R verwenden, so wäre seine Projektion dorthin als außerhalb projiziertes rechts–links-Einfachprodukt nichtnull. Die drei Produkte haben aber dieselbe Klasse modulo W und deshalb dieselbe Projektion rechts außerhalb R⊕R. Über F₂ hätten sie dann alle **dieselbe vollständige linke Form**, nicht nur dieselbe Außenrichtung. Ihre Unterschiede in W wären Produkte mit genau dieser Linksrang-eins-Form. W enthält keine solchen Nichtnullprodukte. Also wären alle drei gleich, im Widerspruch zur erforderlichen Unabhängigkeit modulo G. Das schließt diese Flucht für den konkreten Modelltest aus.

**Gerechnet.** Einfacher Zeuge im unquotientierten rechten Viererraum: Wähle eine feste Außenrichtung u=1. Die drei inneren Formen 1,2,3 bekommen rechts P,Q,P+Q. Die drei Produkte haben dieselbe nichtnullige Klasse modulo W und sind modulo G unabhängig. Damit ist die bloße Ein-Nachbarrichtung im lokalen Zielmodell kein Widerspruch.

## Entscheidung für die Übergabe

Der Test ist scharf genug, um die **gleichmäßige Belegung 1+1+1** lokal zu verwerfen. Er ist zugleich ein konkretes Gegenbeispiel zur Hoffnung, dass ein gemeinsamer Ein-Schlupf-Kanal **allein** den isolierten Fall widersprüchlich macht. Nicht als Ausschluss eines 64er-Profils weitergeben. Der nächste sinnvolle Aufwand ist erst gerechtfertigt, wenn aus ungekürztem Brent echte Termplatzlisten folgen, die die sechs Restgeraden (insbesondere die Ein-Richtungs-Zeugen) zusätzlich beschränken.

## Anhang: Prüfer (Node.js)

~~~js
function test(){
const A=[1,2],B=[2,3],C=[3,1],p=33,q=132,mat=M=>M[0]|M[1]<<2;
const prod=(l,r)=>{let x=0n;for(let i=0;i<6;i++)if(l>>i&1)x^=BigInt(r)<<(8n*BigInt(i));return x};
const rr=(u,d)=>((d&1)?((u&3)|((u&4)<<2)):0)^((d&2)?(((u&3)<<2)|((u&4)<<3)):0),app=(M,z)=>((z&1)?M[0]:0)^((z&2)?M[1]:0);
const co=(M,N,z,k)=>{let a=app(M,z),b=app(N,z);let e=[0,1,2,3].map(p=>((a>>(p>>1)&1)*(M[k]>>(p&1)&1))^((b>>(p>>1)&1)*(N[k]>>(p&1)&1)));return [e[0]^e[1],e[3]^e[1],e[1]]};
const span=v=>{let s=new Set([0n]);for(const x of v)for(const y of [...s])s.add(x^y);return [...s];};
const norm=(x,S)=>S.reduce((m,y)=>(x^y)<m?x^y:m,x);
const gs=[prod(mat(A),p),prod(mat(B),q),prod(mat(C),p^q)];
for(let z=1;z<=2;z++){
let x=co(A,C,z,0),y=co(A,C,z,1),v=co(B,C,z,0),w=co(B,C,z,1);
for(let j=0;j<3;j++){let m=0n,r=x[j]|y[j]<<1,s=v[j]|w[j]<<1;for(let k=0;k<2;k++)m^=prod(rr(j+1,r),p&(15<<(4*k)))^prod(rr(j+1,s),q&(15<<(4*k)));gs.push(m);}
}
let spaces=[[0]],ns=new Set(["0"]);
for(const S of spaces)for(let i=1;i<16;i++)if(!S.includes(i)){const W=[...S,...S.map(t=>t^i)].sort((a,b)=>a-b);if(!ns.has(W.join())){ns.add(W.join());spaces.push(W)}}
let results=[];
for(const V of spaces){const red=x=>Math.min(...V.map(y=>x^y)),sh=x=>red(x&15)|(red(x>>4)<<4);
if(!sh(p)||!sh(q)||sh(p)===sh(q))continue;
const project=x=>{let y=0n;for(let j=0;j<6;j++)y|=BigInt(sh(Number(x>>(8n*BigInt(j))&255n)))<<(8n*BigInt(j));return y;};
const W=span(gs.map(project)),G=span(gs.slice(0,3).map(project));if(W.length!==32||G.length!==8)throw "dims";
let rights=[...new Set(Array.from({length:256},(_,i)=>sh(i)))].filter(Boolean);
let maxFixedIntersection=0;for(let u=1;u<=7;u++)for(let d=1;d<=3;d++){const v=[0n,...rights.map(b=>prod(rr(u,d),b)).filter(x=>W.includes(x))];maxFixedIntersection=Math.max(maxFixedIntersection,Math.log2(span(v.map(x=>norm(x,G))).length));}let buckets=new Map(),pure=0,allRanks=new Set(), witnesses={};
for(let u=1;u<=7;u++)for(let d=1;d<=3;d++)for(let b of rights){const x=prod(rr(u,d),b),key=norm(x,W);if(key===0n){pure++;continue;}if(!buckets.has(key))buckets.set(key,[]);buckets.get(key).push({u,d,b,x,y:norm(x,G)});}
let count=[0,0,0,0,0,0,0,0], oneEach=0, keys=[], goodBefore=rights.length*21, width=0, outer=0, fixed=0,mixed=0;
for(const [k,L] of buckets){if(span(L.map(a=>a.y)).length!==8)continue;count[0]++;keys.push(k.toString(16));width+=L.length;if(L.some(a=>a.u>3))outer++;for(let u=1;u<=7;u++)for(let d=1;d<=3;d++)if(span(L.filter(z=>z.u===u&&z.d===d).map(z=>z.y)).length===8)fixed++;if(L.some(a=>L.some(b=>a!==b&&a.u===b.u&&L.some(c=>a.u!==c.u&&span([a.y,b.y,c.y]).length===8))))mixed++;if(L.filter(z=>z.u===1).some(a=>L.filter(z=>z.u===2).some(b=>L.filter(z=>z.u===3).some(c=>span([a.y,b.y,c.y]).length===8))))oneEach++;for(let mask=1;mask<8;mask++){const a=L.filter(z=>((mask>>(z.u-1))&1)); if(span(a.map(a=>a.y)).length!==8)continue; count[mask]++;if(!witnesses[mask]){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)for(let l=j+1;l<a.length;l++)if(span([a[i].y,a[j].y,a[l].y]).length===8){witnesses[mask]={k:k.toString(16),terms:[a[i],a[j],a[l]].map(({u,d,b,x})=>[u,d,b,x.toString(16)])};break;}}}}
results.push({V,d:4-Math.log2(V.length),pure,buckets:buckets.size,count,witnesses,oneEach,keys,goodBefore,width,outer,fixed,mixed,maxFixedIntersection});
}
return {spaces:spaces.length,results};}
const assert=require('node:assert/strict');
const r=test();assert.equal(r.spaces,67);assert.equal(r.results.length,54);
const h={};
for(const x of r.results){
assert.deepEqual([x.pure,x.outer,x.fixed,x.maxFixedIntersection,x.oneEach,x.mixed,x.width],
 [0,0,0,0,0,3,27]);
assert.deepEqual(x.count,[6,3,3,5,3,5,5,6]);
(h[x.d]??=[]).push(x.buckets);
}
console.log(JSON.stringify({hist:Object.fromEntries(Object.entries(h).map(([k,a])=>[k,[a.length,...new Set(a)]])),example:r.results.find(x=>x.d===4).witnesses[1]},null,2));
~~~

