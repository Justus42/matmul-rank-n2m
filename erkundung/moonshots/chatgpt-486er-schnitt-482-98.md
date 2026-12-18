Außerhalb der Stufen, ungeprüft, kein Status.

# Direkter 486→98-Schnitt: 482 Produkte, aber nicht 481

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **\(R_{\mathbb F_3}(\langle3,2,98\rangle)\le482\)** durch Weglassen der Spalte 36 (nullbasiert) und anschließende Aggregation zweier Produktrelationen. | exakte Rechnung, alle 345.744 Brent-Koeffizienten geprüft | Unabhängige Gegenlesung und Katalogabgleich; kein Anspruch auf Neuheits-/Exaktheitsbeweis. |
| Direktes Verschwinden und Zusammenlegen aus dem festen 486er spart bei einem Spaltenschnitt über 𝔽₃ höchstens zwei Produkte. | vollständige Kandidatenerhebung | Freie Ausgaberekombination kann, wie beim 482er, mehr leisten. |
| **Mit keinem Ein-Spalten-Schnitt und keiner Auswahl von 481 der daraus vorhandenen Produkte** lässt sich das Matrixprodukt über 𝔽₃ erzeugen, selbst bei frei gewählten Ausgabekoeffizienten. | hergeleitet und vollständige endliche Rangtests | Neue Rang-eins-Produkte, andere Algorithmen und andere Körper sind nicht erfasst. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Ausgangszertifikat [F108 über 𝔽₃][cert] auf Commit 4fe888a22e38e7d711633ea0fc7c316b7c481803 im Repo Justus42/matmul-rank-n2m; nicht zu verwechseln mit einer anderen Wahl der 486er-Gaußbasis. Nullbasierte Nummerierung der Produkte und Spalten in diesem Bericht. Kein Lean-Lauf, keine Repo-Änderung.

## 1. Der 482er

**Gerechnet.** Setze die Eingabespalte Nr. 36 auf null und lass die Ausgabespalte Nr. 36 weg. Altprodukte 110 und 111 verschwinden dabei. Schreibe jedes verbleibende Produkt als bilineare Form \(p_i=\alpha_i\otimes\beta_i\), mit zugehöriger Ausgabematrix \(C_i\), bereits auf Breite 98 eingeschränkt. Exakte Elimination im Produktspann findet zwei weitere Abhängigkeiten:
- \(p_{362}=2p_1+2p_{236}\), sodass \(C_1,C_{236}\) jeweils \(2C_{362}\) dazubekommen;
- \(p_{412}\) ist eine Linearkombination aus 47 beibehaltenen Produkten; Liste und Koeffizienten stehen in der JSON-Datei unter `removed_old_products`.

**Gerechnet.** Die verbleibenden 482 Produktformen mit den entsprechend addierten Ausgaben erfüllen alle \(6\cdot196\cdot294=345\,744\) Brent-Gleichungen. Die JSON-Datei speichert pro Produkt die drei flach gelesenen Koeffizientenmatrizen (Zeilenreihenfolge, Dimensionen \(3\times2,2\times98,3\times98\)), Einträge in \(\{0,1,2\}\). Der Prüfer im Anhang kann das Zertifikat direkt aus der Lean-Liste neu erzeugen.

## 2. Die unmittelbaren Schnitte und Fusionen

**Hergeleitet.** Ein Schnitt ist \(E=\ker\eta\subset \mathbb F_3^{99}\) mit \([\eta]\) projektiv. Die Wahl der Basis von \(E\) und der komplementären Linie ändert den Zielraum der geschnittenen Multiplikation nicht. Ein rechter Faktor verschwindet genau dann, wenn seine beiden Zeilen in \(\langle\eta\rangle\) liegen. Zwei nichtnullte Produkte sind nach dem Schnitt proportional genau dann, wenn ihre linken Faktoren proportional waren und für eine der Skalierungen \(c\in\{1,2\}\) die Zeilen von \(B_i-cB_j\) in \(\langle\eta\rangle\) liegen. Für eine unveränderte Ausgabematrix kann die Projektion entlang einer Linie höchstens eine Zeilendimension entfernen; Wegfall setzt also Rang höchstens eins voraus.

**Gerechnet.** Die 378 rechten Rang-eins-Faktoren benutzen 189 verschiedene Zeilenrichtungen, je zweimal. Die übrigen 108 haben Rang zwei. Die 486 Ausgaben haben Rang zwei (44) oder drei (442). Die Kandidatenliste aus direkten Nullfaktoren und Fusionen enthält 2997 projektive \(\eta\). In jedem Kandidaten gehen durch diese Operationen genau zwei Produkte verloren. Auch nach Aggregation der Ausgaben gibt es dort keinen weiteren Wegfall durch die Wahl einer komplementären Linie. Außerhalb dieser Liste geht auf diesem Weg nichts verloren. Die stärkere freie Rekombination in §3 ist davon verschieden.

## 3. Warum freies Rekombinieren keine 481 ergibt

**Hergeleitet (Produktspann).** Gruppiere Zeilen- und innere Variablen als \(V=\mathbb F_3^{12}\), Spaltenvariablen als \(Y^*=\mathbb F_3^{99}\). Der alte Produktspann ist \(P\subset V\otimes Y^*\), und die Multiplikationsscheiben bilden \(M=M_0\otimes Y^*\subset P\), wobei \(M_0\) die drei Zeilenrichtungen mit innerem Identitätstensor ist. Die alte Produktliste ist eine Basis von \(P\) (Rang 486). Beim Schnitt ist der Verlust genau \(D=P\cap(V\otimes\eta)\), und \(D\cap M=M_0\otimes\eta\) hat stets Dimension 3.

**Gerechnet / hergeleitet.** In \(V/M_0\) verwende für jeden der drei Ausgabezeilenblöcke die Basis \(s_0,s_1,s_2\) der inneren \(2\times2\)-Matrizen modulo \(I_2\):
\[
s_0=\begin{pmatrix}1&1\\0&0\end{pmatrix},\qquad
s_1=\begin{pmatrix}1&0\\-1&0\end{pmatrix},\qquad
s_2=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]
Der Quotient \(\bar P\) hat Rang 189; seine drei Farbprojektionen \(V_k\subset\mathbb F_3^3\otimes Y^*\) haben je Rang 63. Weil sich diese Dimensionen zu 189 addieren, ist \(\bar P\) die **direkte Summe seiner drei Farbprojektionen**. Für jeden der 13 projektiven \(a\in\mathbb P^2(\mathbb F_3)\) wird je Farbe der Raum \(D_{k,a}=\{\eta:a\otimes\eta\in V_k\}\) exakt berechnet. Es gibt je Farbe drei Fasern der Dimension 18 und drei der Dimension 3; sämtliche 18 Nichtnullfasern, auch aus verschiedenen Farben, haben paarweise trivialen Schnitt. Also ist \(\dim D\) genau 3 oder 4. Im zweiten Fall ist \(D\) die Summe von \(M_0\otimes\eta\) und einer nach \(P\) gehobenen Richtung \(s_k\otimes a\otimes\eta\). Die drei Ausgabekontraktionen \(C_i\eta\) und der Koeffizientenvektor \(\gamma(\eta)\) dieser Hebung sind eine explizite Basis von \(D\) in alten Produktkoordinaten.

**Hergeleitet (Streichkriterium).** Seien \(I\) fünf gestrichene alte Produkte. Die beibehaltenen geschnittenen Produktformen können die Multiplikation genau dann erzeugen, wenn die Projektion von \(M\) in die fünf Koeffizientenkoordinaten in der Projektion von \(D\) liegt: Man darf jede Multiplikationsscheibe durch ein Element des Schnittkerns ändern, um die fünf Koordinaten zu nullen. Diese Bedingung lässt die Ausgabekoeffizienten völlig frei. Sie verlangt insbesondere, dass der Rang der fünf alten Ausgabematrizen höchstens vier ist. In einer Ausgabebasis aus 108 Kernausgaben und je einer der beiden Ausgaben jedes Ergänzungspaars unterscheiden sich die zwei Ausgaben eines Paars, bis auf Skalierung, nur um einen Kernanteil. Eine auf fünf Indizes getragene Abhängigkeit benötigt also ein vollständiges Paar mit Kernanteil auf höchstens drei Indizes oder eine Kombination zweier solcher Paare mit Kernanteil auf höchstens einem Index.

**Gerechnet.** Vierzig Paarrelationen haben Trägergröße 4, 52 haben Trägergröße 5; die übrigen sind größer. Keine Kombination zweier vollständiger Paare liefert eine Relation auf höchstens fünf Indizes. Jede der 19.332 möglichen Fünfer-Streichmengen hat daher Ausgaberang genau vier und eine eindeutige Beziehung \(Q\); für die Viererträger bestehen die Fünfermengen aus dem Vierer plus einem beliebigen zusätzlichen Index. Damit scheiden alle Schnitte mit \(\dim D=3\) sofort aus.

**Hergeleitet.** Für \(\dim D=4\) muss die Hebung \(Q\cdot\gamma(\eta)=0\) erfüllen, da die drei Spalten \(C_i\eta\) bereits im Annullator von \(Q\) liegen. Das ist eine lineare Einschränkung an \(\eta\) in der jeweiligen Faser. Danach wird der Rang der Matrix mit vier Spalten \([C_i\eta,\gamma_i(\eta)]\) bestimmt. Auf einem echten Fünferträger wäre Rang vier nötig. Auf einem Viererträger ist wenigstens Rang drei nötig, bevor ein weiterer Index den Rang vier liefern könnte. Somit genügt die Prüfung der 92 minimalen Träger, ohne alle Aufpolsterungen separat zu testen.

**Hergeleitet (endliche Vollständigkeit des Rangtests).** Nach der linearen Einschränkung und dem Löschen einer durch \(Q\) eindeutig bestimmten Zeile ist die Matrix ein linearer Raum von \(3\times4\)- oder \(4\times4\)-Matrizen. Ein gesuchter voller Minor hat Grad höchstens \(d=3\) bzw. \(4\) in den Koeffizienten einer Basis dieses Matrixraums. Ist er als Funktion über 𝔽₃ nicht identisch null, gibt es ein nichtnulltes reduziertes Polynom modulo \(X_i^3-X_i\). Wähle ein nichtnulltes Monom: Nachdem alle Variablen außerhalb seines höchstens \(d\)-stelligen Trägers auf null gesetzt sind, ist das reduzierte Polynom noch nicht null und nimmt einen nichtnullten Wert an. Getestet werden daher exakt alle Basislinearkombinationen mit höchstens \(d\) Nichtnullkoeffizienten, mit führendem Koeffizienten eins bis auf Skalierung.

**Gerechnet.** In \(40\cdot18=720\) Tests erreicht kein Vierer Rang drei. In \(52\cdot18=936\) Tests erreicht kein Fünfer Rang vier. Damit kann man nach keinem Schnitt fünf vorhandene geschnittene Produkte streichen. Zusammen mit §1 ist **482 für die Operation „Ein-Spalten-Schnitt und anschließende Auswahl aus den alten geschnittenen Produkten“ scharf**.

## 4. Reichweite

**Offen.** Nicht ausgeschlossen sind ein 481er über 𝔽₃ mit neuen Produktformen, eine Zerlegung auf anderen Wegen, oder ein Vergleich über andere Körper. Insbesondere wurden keine neuen Rang-eins-Produkte im geschnittenen Span klassifiziert; das wäre eine andere Aufgabe als die Auswahl aus den vorhandenen 486 Produkten. Den neuen 482er würde ich vor einer Katalogmeldung getrennt von der Negativschranke gegengelesen und mit den vorhandenen Breiten-98-Konstruktionen abgeglichen haben.

[cert]: https://github.com/Justus42/matmul-rank-n2m/blob/4fe888a22e38e7d711633ea0fc7c316b7c481803/erkundung/steigung-150-31/lean/paket-pappus/PappusData99Gf3.lean

## Anhang A: Zertifikatserzeugung und Eingabe für den Negativtest

**Gerechnet.** Diesen Block als cut98.js speichern. Aufruf: „node cut98.js /pfad/zu/PappusData99Gf3.lean“. Er erzeugt cut98-482.json und cut98-data.txt im aktuellen Arbeitsverzeichnis und prüft das 482er-Zertifikat vollständig. Keine npm-Abhängigkeiten.

```js
'use strict';
const fs=require('node:fs');
function cutAudit(s){
let m=99;
function read(t,n){let r=[];t=BigInt(t);for(let i=0;i<n;i++){r.push(Number(t%3n));t/=3n}if(t)throw Error('decode');return r}
function norm(v){let c=v.find(Boolean);return c?[v.map(x=>x*c%3).join(""),c]:["",0]}
const dec=[...s.split("def gf3_99 : List Term := [")[1].split("]")[0].matchAll(/\((\d+),\s*(\d+),\s*(\d+)\)/g)].map(z=>{let [a,k]=norm(read(z[1],6));return {a,b:read(z[2],198),C:read(z[3],297).map(x=>x*k%3)}})
function rank(rows){let E={};for(let v of rows){v=v.slice();for(let i=0;i<v.length;i++)if(v[i]){let c=v[i],r=E[i];if(!r){E[i]=v.map(x=>x*c%3);break;}for(let j=i;j<v.length;j++)v[j]=(v[j]+(3-c)*r[j])%3;}}return Object.values(E)}
let RH={},CH={}, left=new Map, etas=new Map;function flag(k,ij){let o=etas.get(k)??new Set;for(let i of ij)o.add(i);etas.set(k,o);}
for(let [i,{a,b,C}] of dec.entries()){let B=rank([b.slice(0,m),b.slice(m)]),Z=rank([C.slice(0,m),C.slice(m,2*m),C.slice(2*m)]);RH[B.length]=(RH[B.length]??0)+1;CH[Z.length]=(CH[Z.length]??0)+1;if(B.length===1)flag(B[0].join(""),[i]);let g=left.get(a)??[];g.push(i);left.set(a,g);}
let zeroEtas=etas.size,nPairs=0;for(let g of left.values())for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++)for(let c of [1,2]){let mod=dec[g[i]].b.map((x,k)=>(x+c*dec[g[j]].b[k])%3),R=rank([mod.slice(0,m),mod.slice(m)]);if(R.length===1){flag(R[0].join(""),[g[i],g[j]]);nPairs++}if(!R.length)throw Error('duplicate');}
let hist={},max=0,examples=[],histDetail={},maxCases=[];for(let [eta,S] of etas){let v=[...eta].map(Number),j=v.findIndex(Boolean),G=new Map;for(let i of S){let {a,b,C}=dec[i],w=b.map((x,k)=>(x+(3-b[Math.floor(k/m)*m+j])*v[k%m])%3),[key,scale]=norm(w);if(!key)continue;
 let t=a+key,g=G.get(t)??{v:Array(297).fill(0),idx:[]}; C.forEach((x,i)=>g.v[i]=(g.v[i]+scale*x)%3);g.idx.push(i);G.set(t,g);
}let kills={}, n=0,kill=[];for(let {v:Z,idx} of G.values()){let R=rank([Z.slice(0,m),Z.slice(m,2*m),Z.slice(2*m)]);if(!R.length)continue;n++;if(R.length===1){let e=R[0];if(e.reduce((s,x,i)=>s+x*v[i],0)%3){let t=e.join("");kills[t]=(kills[t]??0)+1;kill.push([idx,t]);}}}
 let loss=S.size-n-Math.max(0,...Object.values(kills));hist[loss]=(hist[loss]??0)+1;let tag=[S.size-G.size,G.size-n,Math.max(0,...Object.values(kills))].join(',');histDetail[tag]=(histDetail[tag]??0)+1;if(loss>max){max=loss;maxCases=[]}if(loss===max)maxCases.push({eta,affected:[...S],groups:[...G.values()].map(g=>g.idx),n,kill});}
return {N:dec.length,RH,CH,left:left.size,zeroEtas,nPairs,etas:etas.size,hist,max,histDetail,maxCases,dec};
}
function fibreAudit(dec){
const m=99, mod=x=>(x+9)%3;
function base(n){const E=Array(n);let d=0;return {E,rank:()=>d,ins(v){v=v.slice();for(let i=0;i<n;i++)if(v[i]){let c=v[i],r=E[i];if(!r){for(let j=i;j<n;j++)v[j]=v[j]*c%3;E[i]=v;d++;return true;}for(let j=i;j<n;j++)v[j]=(v[j]+(3-c)*r[j])%3;}return false;},ker(){let out=[];for(let i=0;i<n;i++)if(!E[i]){let v=Array(n).fill(0);v[i]=1;for(let j=i-1;j>=0;j--)if(E[j]){let sum=0;for(let k=j+1;k<=i;k++)sum+=E[j][k]*v[k];v[j]=(3-sum%3)%3;}out.push(v);}return out;}}}
const comp=[base(3*m),base(3*m),base(3*m)], full=base(9*m),old=base(12*m);
for(let {a,b} of dec){let A=[...a].map(Number),Z=[[],[],[]];for(let i=0;i<3;i++)for(let j=0;j<m;j++){let [p,q,u,v]=[A[2*i]*b[j],A[2*i]*b[m+j],A[2*i+1]*b[j],A[2*i+1]*b[m+j]];
Z[0].push(q%3);Z[1].push(mod(-u));Z[2].push(mod(p-v-q+u));}
for(let k=0;k<3;k++)comp[k].ins(Z[k]);full.ins(Z.flat());old.ins(A.flatMap(u=>b.map(v=>u*v%3)));}
const spaces=[];
for(let [k,C] of comp.entries()){let B=C.E.filter(Boolean);
 for(let i=0;i<27;i++){let a=[i%3,Math.floor(i/3)%3,Math.floor(i/9)];let p=a.findIndex(Boolean);if(p<0||a[p]!==1)continue;
 let F=base(B.length);for(let l=0;l<3;l++)if(l!==p)for(let j=0;j<m;j++)F.ins(B.map(v=>mod(v[l*m+j]-a[l]*v[p*m+j])));
 let I=F.ker().map(v=>Array.from({length:m},(_,j)=>v.reduce((s,x,i)=>s+x*B[i][p*m+j],0)%3));if(I.length)spaces.push({k,a,I});}}
const inters=[];
for(let i=0;i<spaces.length;i++)for(let j=i+1;j<spaces.length;j++){let u=spaces[i],v=spaces[j],E=base(m);for(let z of u.I.concat(v.I))E.ins(z);let d=u.I.length+v.I.length-E.rank();if(d)inters.push({i,j,d});}
return {old:old.rank(),projected:full.rank(),comp:comp.map(x=>x.rank()),spaces,inters};
}
function cutCircuits(dec){
const m=99,n=297,N=486;
let E=Array(n);let R=Array(n);
function process(v,rep,add){v=v.slice();rep=rep.slice();for(let i=0;i<n;i++)if(v[i]){let c=v[i],r=E[i];if(!r){if(!add)throw 'not span';for(let j=i;j<n;j++)v[j]=v[j]*c%3;for(let j=0;j<n;j++)rep[j]=rep[j]*c%3;E[i]=v;R[i]=rep;return;}for(let j=i;j<n;j++)v[j]=(v[j]+(3-c)*r[j])%3;for(let j=0;j<n;j++)rep[j]=(rep[j]+(3-c)*R[i][j])%3;}if(add)throw 'dependent';return rep.map(x=>(3-x)%3);}
let first=Array.from({length:108},(_,j)=>j).concat(Array.from({length:189},(_,j)=>108+2*j));for(let [i,j] of first.entries()){let r=Array(n).fill(0);r[i]=1;process(dec[j].C,r,true);}
let W=[];for(let j=0;j<189;j++){let i=109+2*j,v=process(dec[i].C,Array(n).fill(0),false);
 if(v.slice(108).filter(Boolean).length!==1||!v[108+j])throw Error('not pair '+j);
 let c=v[108+j],q=Array(N).fill(0);for(let k=0;k<108;k++)q[k]=(3-v[k])%3;q[i]=1;q[i-1]=(3-c)%3;W.push(q);}
let C=new Map();
for(let j=0;j<189;j++){let I=W[j].flatMap((x,i)=>x?[i]:[]);if(I.length<=5){if(I.length<4)throw "earlier";let fills=I.length===5?[-1]:Array.from({length:N},(_,i)=>i).filter(i=>!I.includes(i));for(let f of fills){let ids=(f>=0?[...I,f]:I).sort((a,b)=>a-b);C.set(ids.join(),{I:ids,Q:ids.map(i=>W[j][i])});}}}
let pair=0;for(let i=0;i<189;i++)for(let j=i+1;j<189;j++)for(let c of [1,2]){let q=W[i].map((x,k)=>(x+c*W[j][k])%3),I=q.flatMap((x,i)=>x?[i]:[]);if(I.length<=5){pair++;if(I.length<5)throw 'small pair';C.set(I.join(),{I,Q:I.map(i=>q[i])});}}
let hist={};for(let q of W){let n=q.filter(Boolean).length;hist[n]=(hist[n]??0)+1;}
return {W,circs:[...C.values()],hist,pair};
}
function cutLift(dec,spaces){
 const R=486,N=1188,m=99,E=Array(N),W=Array(N);
 for(let [i,{a,b}] of dec.entries()){
  let v=[...a].flatMap(x=>b.map(y=>Number(x)*y%3)), c=Array(R).fill(0);c[i]=1;
  for(let j=0;j<N;j++)if(v[j]){let h=v[j],e=E[j],w=W[j];if(!e){
    for(let k=j;k<N;k++)v[k]=v[k]*h%3;for(let k=0;k<R;k++)c[k]=c[k]*h%3;E[j]=v;W[j]=c;break;
   }for(let k=j;k<N;k++)v[k]=(v[k]+(3-h)*e[k])%3;for(let k=0;k<R;k++)c[k]=(c[k]+(3-h)*w[k])%3;
  }}
 const inner=[[1,1,0,0],[1,0,2,0],[1,0,0,0]];
 function lift(k,a,eta){
   let v=a.flatMap(a=>inner[k].flatMap(x=>eta.map(y=>x*y*a%3))),c=Array(R).fill(0);
   for(let j=0;j<N;j++)if(v[j]){let h=v[j],e=E[j],w=W[j];if(!e)throw 'not in P';
      for(let k=j;k<N;k++)v[k]=(v[k]+(3-h)*e[k])%3;for(let k=0;k<R;k++)c[k]=(c[k]+h*w[k])%3;
   }return c;
 }
 return spaces.map(g=>({...g,L:g.I.map(eta=>lift(g.k,g.a,eta)),O:g.I.map(eta=>dec.map(o=>[0,1,2].map(j=>eta.reduce((s,x,i)=>s+x*o.C[j*m+i],0)%3)))}));
}
function cutCertificate(dec,drop){
 const m=98,n=12*m,R=486, E=Array(n),V=Array(n),out=[],deleted=[];
 for(let [i,{a,b,C}] of dec.entries()){
  const A=[...a].map(Number),B=b.filter((_,k)=>k%99!==drop),Z=C.filter((_,k)=>k%99!==drop);
  let v=A.flatMap(x=>B.map(y=>x*y%3)),c=Array(R).fill(0);c[i]=1;
  let ok=false;
  for(let j=0;j<n;j++)if(v[j]){let h=v[j],e=E[j],w=V[j];if(!e){
    for(let k=j;k<n;k++)v[k]=v[k]*h%3;for(let k=0;k<R;k++)c[k]=c[k]*h%3;E[j]=v;V[j]=c;out[i]=[A,B,Z];ok=true;break;}
    for(let k=j;k<n;k++)v[k]=(v[k]+(3-h)*e[k])%3;for(let k=0;k<R;k++)c[k]=(c[k]+(3-h)*w[k])%3;
  }
  if(!ok){const replacements=[];for(let j=0;j<i;j++)if(c[j]){
   if(!out[j])throw 'missing basis';let u=out[j][2],f=3-c[j];for(let k=0;k<u.length;k++)u[k]=(u[k]+f*Z[k])%3;
   replacements.push([j,f]);
  }deleted.push([i,replacements]);}
 }
 return {drop,terms:out.filter(Boolean),deleted};
}
function verify482(terms){
 const m=98, w=2*m, q=3*m, s=new Int32Array(6*w*q);
 for(let [A,B,C] of terms){
  for(let i=0;i<6;i++)if(A[i])for(let j=0;j<w;j++)if(B[j]){
     const a=A[i]*B[j],b=(i*w+j)*q;
     for(let k=0;k<q;k++)s[b+k]+=a*C[k];
  }
 }
 for(let i=0;i<6;i++)for(let j=0;j<w;j++)for(let k=0;k<q;k++){
  const yes=+(i%2===Math.floor(j/m)&&Math.floor(i/2)===Math.floor(k/m)&&j%m===k%m);
  if(s[(i*w+j)*q+k]%3!==yes)throw Error('Brent '+[i,j,k]);
 }
 return 6*w*q;
}

const s=fs.readFileSync(process.argv[2],'utf8');
const audit=cutAudit(s), dec=audit.dec;
if(audit.max!==2||audit.etas!==2997)throw Error('direct cut');
const f=fibreAudit(dec), C=cutCircuits(dec);
if(f.old!==486||f.projected!==189||f.comp.some(x=>x!==63)||f.spaces.length!==18||f.inters.length||C.pair||C.circs.length!==19332)throw Error('ranks');
const G=cutLift(dec,f.spaces), qcs=C.W.map(q=>q.flatMap((x,i)=>x?[[i,x]]:[])).filter(q=>q.length<=5);
let d=qcs.length+' '+G.length+'\n'+qcs.map(x=>x.length+' '+x.flat().join(' ')).join('\n')+'\n';
for(let g of G){d+=g.I.length+'\n';for(let i=0;i<g.I.length;i++)d+=g.L[i].map((x,j)=>g.O[i][j].join('')+x).join(' ')+'\n';}
fs.writeFileSync('cut98-data.txt',d);
const Z=cutCertificate(dec,36);if(Z.terms.length!==482)throw Error('length');
console.log('Brent coefficients checked:',verify482(Z.terms));
fs.writeFileSync('cut98-482.json',JSON.stringify({format:[3,2,98],field:3,zero_based_removed_column:36,encoding:'A,B,C flat row-major',removed_old_products:Z.deleted,terms:Z.terms}));
```

## Anhang B: Endlicher Rangtest

**Gerechnet.** Als cut98-exact.cc speichern. Aufruf „g++ -O3 -std=c++17 cut98-exact.cc -o cut98-exact && ./cut98-exact < cut98-data.txt“. Erwartet: `total 0`, `size 4 tests 720 passes 0`, `size 5 tests 936 passes 0`.

```cpp
#include <bits/stdc++.h>
using namespace std;
struct Vec {array<int,16>a{};vector<int> eta;};
bool ins(vector<Vec>&E,Vec v,int n){for(int i=0;i<n;i++)if(v.a[i]){int c=v.a[i];if(E[i].eta.empty()){for(int j=i;j<n;j++)v.a[j]=v.a[j]*c%3;for(int &x:v.eta)x=x*c%3;E[i]=v;return true;}for(int j=i;j<n;j++)v.a[j]=(v.a[j]+(3-c)*E[i].a[j])%3;for(int j=0;j<(int)v.eta.size();j++)v.eta[j]=(v.eta[j]+(3-c)*E[i].eta[j])%3;}return false;}
int rankm(array<int,16> x,int n){int h=0;for(int k=0;k<4;k++){int i=h;while(i<n&&!x[4*i+k])i++;if(i==n)continue;for(int j=k;j<4;j++)swap(x[4*i+j],x[4*h+j]);for(int i=h+1;i<n;i++){int c=x[4*i+k]*x[4*h+k]%3;if(c)for(int j=k;j<4;j++)x[4*i+j]=(x[4*i+j]+(3-c)*x[4*h+j])%3;}h++;}return h;}
int main(){int nc,ng;cin>>nc>>ng;vector<vector<pair<int,int>>> C(nc);for(auto& Q:C){int t;cin>>t;while(t--){int i,v;cin>>i>>v;Q.emplace_back(i,v);}}
 int tests[6]{}, alive[6]{}, hd[6][17]{}, found=0;
 for(int g=0;g<ng;g++){int d;cin>>d;vector<int> X(d);vector<array<array<int,4>,486>> M(d);for(auto& v:M)for(auto& row:v){string s;cin>>s;assert(s.size()==4);for(int j=0;j<4;j++)row[j]=s[j]-'0';}
 for(int u=0;u<nc;u++){
  auto& Q=C[u];int n=Q.size()-1, len=4*n;tests[n+1]++;int p=-1;for(int i=0;i<d;i++){int f=0;for(auto [k,c]:Q)f+=c*M[i][k][3];X[i]=f%3;if(X[i])p=i;}
  vector<Vec>B(len);
  for(int i=0;i<d;i++)if(i!=p){Vec v;v.eta.resize(d);v.eta[i]=1;int c=p<0?0:(3-X[i]*X[p]%3)%3;if(p>=0)v.eta[p]=c;for(int j=0;j<n;j++)for(int k=0;k<4;k++)v.a[4*j+k]=(M[i][Q[j].first][k]+(p<0?0:c*M[p][Q[j].first][k]))%3;ins(B,v,len);}
  vector<Vec>E;for(auto& v:B)if(!v.eta.empty())E.push_back(v);hd[n+1][E.size()]++;
  array<int,16> y{};vector<int> choice(d);bool yes=false;
  function<void(int,int)> rec=[&](int at,int k){if(k&&rankm(y,n)==n){yes=true;return;}if(k==n)return;for(int i=at;i<(int)E.size()&&!yes;i++)for(int c=1;c<=(k?2:1)&&!yes;c++){
   for(int j=0;j<len;j++)y[j]=(y[j]+c*E[i].a[j])%3;for(int j=0;j<d;j++)choice[j]=(choice[j]+c*E[i].eta[j])%3;
   rec(i+1,k+1);if(yes)return;
   for(int j=0;j<len;j++)y[j]=(y[j]+(3-c)*E[i].a[j])%3;for(int j=0;j<d;j++)choice[j]=(choice[j]+(3-c)*E[i].eta[j])%3;
  }};rec(0,0);
  if(yes){alive[n+1]++;found++;cout<<"witness "<<g<<" "<<u<<" ";for(int x:choice)cout<<x;cout<<endl;}
 }}
 cout<<"total "<<found<<endl;for(int n:{4,5}){cout<<"size "<<n<<" tests "<<tests[n]<<" passes "<<alive[n]<<" label-ranks";for(int j=0;j<=16;j++)if(hd[n][j])cout<<" "<<j<<":"<<hd[n][j];cout<<endl;}
}
```


## Nachrechnung (Begleitchat)

**gerechnet.** Am 18.12. auf zwei Wegen nachgerechnet:
- **Eigene Brent-Prüfung:** Ein eigenes Python-Programm (numpy, unabhängig von Dots Prüfer) hat die Zerlegung `chatgpt-matmul-3-2-98-482-gf3.json` gegen alle 345.744 Brent-Koeffizienten über F₃ geprüft. Ergebnis: 482 Terme, keine Verletzung, kein Nullfaktor.
- **Dots Programme:** `cut98.js` (Anhang A) lief gegen `PappusData99Gf3.lean` bei Commit 4fe888a und erzeugte eine Datei mit denselben Termen und denselben entfernten Produkten wie die abgelegte JSON-Datei. `cut98-exact.cc` (Anhang B) gab `total 0`, `size 4 tests 720 passes 0` und `size 5 tests 936 passes 0`.

**Einordnung (Begleitchat).** Die beste registrierte obere Schranke bei m = 98 ist 5m − ⌊2m/25⌋ = 483 (B-043, Körper mit einem Element außer 0 und 1). Ebenso viel ergibt die Zerlegung 98 = 7 · 14 mit R(14) = 69. Der 482er unterbietet das über F₃ um eins. Die Steigung 482/98 ≈ 4,918 liegt über 54/11. Die Negativaussage gilt nur für Ein-Spalten-Schnitte mit Auswahl aus den alten Produkten über F₃ und ist nicht gegengelesen.
