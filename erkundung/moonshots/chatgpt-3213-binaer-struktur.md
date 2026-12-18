Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres ⟨3,2,13⟩: Was sechs 65er am letzten Produkt hindert

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| In sechs geprüften Produktspannen ist kein binärer 64er möglich, auch mit neuen Rang-eins-Produkten innerhalb des jeweiligen Spanns und freier Ausgabe. | hergeleitet; endlicher exakter Test | Neue Produkte außerhalb des alten Spanns. |
| Von keinem der sechs 65er führt ein Austausch von höchstens fünf alten Termen gegen einen Term weniger zum 64er, auch mit Produkten außerhalb des Spanns. | hergeleitet und gerechnet | Ab sechs alten Termen sind neue Außenrichtungen möglich. |
| Bei den drei 65ern aus dem 79er bleiben genau 10, 9 bzw. 9 Sechser-Auswahlen für einen Austausch 6→5. Bei jeder müssten die Außenprodukte in derselben nichtnullen Quotientenklasse liegen. | gerechnet und hergeleitet | Die 28 Auswahlen nicht ausgeschlossen. |
| Beim binären 79er auf 16 Spalten reichen zwei Koordinatenschnitte plus ein beliebiger dritter linearer Schnitt nicht, um den gesamten geschnittenen Produktraum auf 64 zu bringen. | exakt gerechnet (1 965 960 Paare mit letzter Schnittrichtung) | Ein Ausgabeteilraum in einem größeren Produktraum oder Schnitte ohne zwei Koordinatenrichtungen sind nicht mit diesem Rangtest erfasst. |

**Übernommen (Quelle).** Repo Justus42/matmul-rank-n2m, Commit [5aae696e67f93c87b7262f1f6aafea2048abf045](https://github.com/Justus42/matmul-rank-n2m/commit/5aae696e67f93c87b7262f1f6aafea2048abf045). Autor OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Kein Flip-Graph, keine Repo-Änderung. Das Ergebnis bestimmt weder 64 noch 65 für das Format.

## 1. Startverfahren und neuer schiefer Schnitt

**Gerechnet.** Die Startverfahren sind die direkten Summen HK3+HK5+HK5, HK4+HK4+HK5 und HK3+HK3+HK3+HK4 aus den drei Ganzzahl-JSON-Dateien in erkundung/katalog-export/bausteine, auf \(\mathbb F_2\) reduziert. Hinzu kommen drei auf Breite 13 eingeschränkte und vollständig mit frei angepasster Ausgabe rekonstruierte 65er aus 3x2x16-r79-gf2-binaryTerms16.json. Ihre Schnitträume in \(Y^*=\mathbb F_2^{16*}\) sind:
1. \(\langle e_1,e_3,e_4\rangle\);
2. \(\langle e_{10},e_{12},e_{13}\rangle\);
3. \(\langle e_{14},e_{15},e_0+e_1+e_9\rangle\).

**Gerechnet.** Jedes der sechs Verfahren wurde gegen sämtliche 6084 Einträge des Brent-Tensors geprüft. Unter allen 560 reinen Drei-Koordinaten-Schnitten des 79ers ergeben sich 2 Ränge 65, 71 Ränge 66, 487 Ränge 67. Erlaubt man nach zwei Koordinatenschnitten jede der \(2^{14}-1\) letzten Richtungen, erhält man 7 Rang-65-Fälle (die zwei reinen Schnitte jeweils dreimal und einen schiefen Schnitt einmal), 554 Rang-66-, 89 000 Rang-67- sowie 1 876 399 Rang-68-Fälle. Kontrollrechnung am binären 84er für Breite 17: unter seinen 2380 reinen Vier-Koordinaten-Schnitten war der beste Produktraumrang 66 (48-mal).

**Hergeleitet.** Für den Schnitttest wird bei jeder der drei Ausgabezeilen die innere \(2\times2\)-Matrix nach \(KI_2\) quotientiert, wie im Bericht zum 482er. Nach zwei entfernten Koordinaten liegt dieser Produktraumquotient \(Q\) in \(K^9\otimes K^{14*}\). Für die letzte Richtung \(\eta\) ist der Verlust \(\dim\ker(K^9\to(K^9\otimes K^{14*})/Q,\; u\mapsto[u\otimes\eta])\). Hat die Abbildung Rang \(d\), lautet der Produktraumrang nach dem Schnitt \(39+\dim Q-(9-d)\); 39 sind die beibehaltenen Ausgabescheiben. Rang größer 64 allein schließt die Existenz eines kleineren Teilspanns nicht aus.

## 2. Alle Rang-eins-Produkte im alten Spann erfasst

**Hergeleitet.** Die 65 alten Produkte bilden jeweils eine Basis von \(P\). Schreibe \(M\subseteq P\) für die 39 ursprünglichen Ausgabescheiben. Für jede der 63 binären Linksfaktorrichtungen \(a\ne0\) wird der ganze Raum \(F_a=P\cap (a\otimes K^{26})\) berechnet. In alten Termkoordinaten ist das der Kern der Gleichungen \(X_i=a_i X_j\) für alle sechs Zeilen \(X_i\), mit einem \(j\) mit \(a_j=1\). Dies erfasst auch Produkte, die keiner der alten Terme ist. Die sechs Produktspanne haben jeweils nur 1, 4, 5, 3, 3, 2 zusätzliche Basisrichtungen über ihren alten Linksfaktorgruppen; genau diese Zusatzrichtungen können die Gruppen verkoppeln.

**Hergeleitet.** Wenn ein 64er in \(P\) existiert, liegt sein Spann in einer Hyperebene \(\ker\phi\) mit \(\phi\ne0\), \(\phi|_M=0\) und \(M\subseteq\sum_a(F_a\cap\ker\phi)\). Umgekehrt liefert eine solche Hyperebene eine kürzere Zerlegung durch Basiswahl. Eine alte Linksfaktorgruppe \(G_a\), die weder eigene Zusatzrichtungen hat noch von denen anderer Gruppen getroffen wird, muss von \(\phi\) vollständig annihiliert werden: Die Projektion von \(M\) auf diese Gruppe ist surjektiv (exakt geprüft), und Produkte anderer Gruppen können nichts zu ihren Koordinaten beitragen.

**Hergeleitet.** Zum effizienten Test für ein verbleibendes \(\phi\) quotientiert das Programm nach \(\bigoplus_a(G_a\cap\ker\phi)\). Jede aktive Gruppe (\(\phi|_{G_a}\ne0\)) liefert genau eine Koordinate, die auf einem Vektor \(v\) durch \(\phi(v|_{G_a})\) gegeben ist. Ein Zusatzvektor \(x\) aus \(F_a\) mit \(\phi(x)=0\) ist direkt nutzbar. Hat er \(\phi(x)=1\) und ist seine native Gruppe aktiv, kann man ihn durch Addition einer nativen Richtung mit Wert 1 korrigieren. Ist die native Gruppe inaktiv, kombiniert man jeden weiteren ungeraden Zusatzvektor mit dem ersten ungeraden aus **derselben** Faser. Zusammen mit den geraden erzeugen diese genau das zulässige Bild. Der Test prüft darin sämtliche Ausgabescheiben \(M\); ein bloßer Dimensionsvergleich reicht nicht.

| 65er | Nichtnull-\(\phi\) nach dem Vorfilter | Alle aktiven Ausgabekoordinaten überhaupt erreichbar | Enthält \(M\) |
|---|---:|---:|---:|
| HK 3+5+5 | 63 | 31 | 0 |
| HK 4+4+5 | 0 | 0 | 0 |
| HK 3+3+3+4 | 262 143 | 99 505 | 0 |
| Schnitt 1,3,4 | 2 047 | 943 | 0 |
| Schnitt 10,12,13 | 1 023 | 327 | 0 |
| Schiefer Schnitt | 32 767 | 2 414 | 0 |

## 3. Warum mindestens sechs alte Terme geändert werden müssen

**Hergeleitet.** Für eine Auswahl \(I\) entfernter alter Produkte hat der Quotient der verlangten Ausgabescheiben nach dem Spann der behaltenen Produkte Rang \(\operatorname{rk}(C_i)_{i\in I}\), weil die alte Produktliste unabhängig ist. Ist dieser Rang mindestens \(|I|-1\), dann kann ein Austausch gegen \(|I|-1\) neue Produkte nur im selben alten Produktraum gelingen: Im Gleichheitsfall erschöpfen die verlangten Ausgabescheiben bereits den ganzen von den neuen Produkten beizusteuernden Quotienten. Das ist durch §2 ausgeschlossen. Ein erfolgreicher Austausch muss also mindestens **zwei unabhängige Ausgaberelationen auf \(I\)** tragen.

**Gerechnet.** Bei allen sechs Verfahren haben nichttriviale Ausgaberelationen Mindestgewicht 3. Der kleinste gemeinsame Träger eines zweidimensionalen Raums solcher Relationen hat Größe 6. Für die Vollständigkeit bis 6 reicht die Liste der Relationen vom Gewicht höchstens 4: Ein zweidimensionaler binärer Raum hat drei Nichtnullvektoren, deren Gewichte sich zu zweimal der Trägergröße addieren. Bei Trägergröße höchstens 6 und Mindestgewicht 3 müssen mindestens zwei Gewichte höchstens 4 sein. Der Anhang erhebt diese Liste aus Paar- und Dreiergleichungen vollständig.

**Gerechnet.** Die Tabelle der verbleibenden Sechser-Auswahlen lautet in der Reihenfolge von §2: **104, 104, 104, 10, 9, 9**. Jede hat Ausgaberang genau 4. Bei einem Austausch gegen fünf Produkte darf dann der Quotient des neuen Spanns nach dem alten höchstens eindimensional sein. Da der alte Spann nicht reicht, ist es genau eine Dimension. Über \(\mathbb F_2\) müssen alle neuen Außenprodukte somit dieselbe nichtnullte Quotientenklasse haben. Eins allein kann nicht helfen, weil dann vier reine Innenprodukte bereits die Ausgabe erzeugen müssten, im Widerspruch zu §2. Damit müssen mindestens zwei Außenprodukte diese Klasse teilen. Die drei Schnittstarts verkleinern die nächste, klar abgegrenzte Fallprüfung auf zusammen **28** Auswahlen.

**Offen.** Weder wurden die 28 Sechser-Auswahlen ausgeschlossen noch beliebige binäre 64er klassifiziert. Der nächste konkrete Test wäre, aus zwei verschiedenen Rang-eins-Produkten mit derselben Außenklasse und ihrer Differenz im alten Produktraum die vier geforderten Ausgaberichtungen gemeinsam zu rekonstruieren. Ohne diese Kopplung wäre ein weiterer lokaler Suchlauf keine Prüfung dieser Engstelle.

## Anhang

**Gerechnet.** JSON-Quellen für die Reproduktion aus dem gepinnten Verzeichnis [bausteine](https://github.com/Justus42/matmul-rank-n2m/tree/5aae696e67f93c87b7262f1f6aafea2048abf045/erkundung/katalog-export/bausteine) neben die Skripte kopieren. Die drei HK-Dateien lauten 3x2x3-r15-z-hk3.json, 3x2x4-r20-z-hk4.json und 3x2x5-r25-z-hk5.json; dazu 3x2x16-r79-gf2-binaryTerms16.json und 3x2x17-r84-gf2-terms17.json. Dann node vorbereiten.js, g++ -O3 -std=c++17 exact.cc -o exact und ./exact < exact.in. Den optionalen Schnitt-Scan mit g++ -O3 -std=c++17 axis.cc -o axis und ./axis < axis.in ausführen.

### vorbereiten.js

```js
const assert=(x,s)=>{if(!x)throw Error(s??'assert')};
const bit=i=>1n<<BigInt(i);
const ids=x=>{let a=[];while(x){let y=x&-x;a.push(y.toString(2).length-1);x^=y}return a};
const singleton=x=>x!==0n&&!(x&(x-1n));
const odd=x=>{let z=0;while(x){x&=x-1n;z^=1}return z};
const pack=a=>a.reduce((s,x,i)=>s|((BigInt(x)&1n)<<BigInt(i)),0n);
function gf(vs,track=false){let E=new Map(),dep=[];for(let i=0;i<vs.length;i++){let x=vs[i],c=track?bit(i):0n;while(x){let j=x&-x;if(!E.has(j)){E.set(j,[x,c,i]);break}let [v,w]=E.get(j);x^=v;c^=w}if(!x&&track)dep.push(c)}return {E,dep,rank:E.size};}
function red(x,E){let cs=0n;while(x){let j=x&-x;if(!E.has(j))return null;let [v,w]=E.get(j);x^=v;cs^=w}return cs;}
function norm(x,E){let y=0n;while(x){let j=x&-x;if(!E.has(j)){x^=j;y^=j}else x^=E.get(j)[0]}return y;}
function fixture(D){return D.summanden.map(x=>[pack(x.u.flat()),x.v.map(pack),x.w.map(pack)]);}
function sum(fixtures){let Z=[],off=0;for(let f of fixtures){let m=f.format[2];for(let [a,B,C] of fixture(f))Z.push([a,B.map(x=>x<<BigInt(off)),C.map(x=>x<<BigInt(off))]);off+=m}return Z;}
const tensorB=(v,m)=>v[0]|(v[1]<<BigInt(m));
function prod(a,b,m){let x=0n;for(let i of ids(a))x^=b<<BigInt(2*m*i);return x;}
function target(i,c,m){return bit((2*i)*2*m+c)^bit((2*i+1)*2*m+m+c);}
function verify(Z,m){let S=Array(3*m).fill(0n);for(let [a,B,C] of Z){let x=prod(a,tensorB(B,m),m);C.forEach((v,i)=>{for(let j of ids(v))S[i*m+j]^=x;});}for(let i=0;i<3;i++)for(let j=0;j<m;j++)assert(S[i*m+j]===target(i,j,m),'Brent '+i+','+j);return 36*m*m;}
function fit(F,m){let E=gf(F.map(([a,B])=>prod(a,tensorB(B,m),m)),true).E;
let Z=Array.from(E.values(),([_v,_w,i])=>[i,F[i][0],F[i][1],Array(3).fill(0n)]);
let by=new Map(Z.map(z=>[z[0],z]));for(let i=0;i<3;i++)for(let j=0;j<m;j++){let v=red(target(i,j,m),E);assert(v!==null,'span');for(let k of ids(v))by.get(k)[3][i]^=bit(j);}
let out=Z.map(x=>x.slice(1));verify(out,m);return out;}
function quotient(A,B){let v=[];for(let i=0;i<3;i++){let a=!!(A&bit(2*i)),b=!!(A&bit(2*i+1));v.push(a?B[1]:0n,b?B[0]:0n,(a?B[0]:0n)^(b?B[1]:0n));}return v;}
function cutRows(Z,m){return Z.map(([a,B])=>quotient(a,B).reduce((s,x,i)=>s^(x<<BigInt(i*m)),0n));}
function pc(x){return ids(x).length;}
function searchAxes(Z,m){
 verify(Z,m);let Q=cutRows(Z,m),len=Q.length,k=m-13, stats={},best=null,bestN=1e6;
 let cols=Array.from({length:9},(_,i)=>Array.from({length:m},(_,j)=>pack(Q.map(r=>(r&bit(i*m+j))!==0n))));
 let v=Array.from({length:m},(_,j)=>cols.map(row=>row[j]));
 function branch(start,cut){if(cut.length===k){let s=new Set(cut),R=gf(v.flatMap((w,i)=>s.has(i)?[]:w)).rank+39;stats[R]=(stats[R]??0)+1;if(R<bestN){best=cut.slice();bestN=R;}return;}for(let i=start;i<=m-(k-cut.length);i++)branch(i+1,cut.concat(i));}
 branch(0,[]);return {rank:gf(Q).rank,stats,best,bestN};
}
function fibres(Z,m){
 verify(Z,m);let N=2*m,base=Z.map(([a,B])=>prod(a,tensorB(B,m),m)),{E,rank}=gf(base,true);assert(rank===Z.length,'not basis');
 let groups={},fibs={},left=Z.map(([a])=>Number(a));
 for(let a=1;a<64;a++){let j=ids(BigInt(a))[0],mask=bit(N)-1n,rows=base.map(x=>{let z=(x>>BigInt(j*N))&mask;return x^prod(BigInt(a),z,m);});let f=gf(rows,true).dep;fibs[a]=f.length;let I=left.flatMap((x,i)=>x===a?[i]:[]);groups[a]={n:I.length,output:gf(I.map(i=>Z[i][2].reduce((z,x,j)=>z^(x<<BigInt(m*j)),0n))).rank};}
 return {rank,extras:Object.keys(fibs).filter(i=>fibs[i]!==groups[i].n).map(i=>[+i,groups[i].n,fibs[i]]),deficits:Object.keys(groups).filter(i=>groups[i].output!==groups[i].n).map(i=>[+i,groups[i]]),counts:Object.values(groups).filter(x=>x.n).map(x=>x.n).sort((a,b)=>a-b)};
}


function cutAxis(Z,m,cut){let keep=Array.from({length:m},(_,i)=>i).filter(i=>!cut.includes(i));function proj(x){return pack(keep.map(j=>(x&bit(j))!==0n));}return fit(Z.map(([a,B])=>[a,B.map(proj)]),keep.length);}
function exportSpan(Z,m){
 const n=Z.length,N=2*m,base=Z.map(([a,B])=>prod(a,tensorB(B,m),m)), {E,rank}=gf(base,true);assert(rank===n);
 let M=[];for(let i=0;i<3;i++)for(let j=0;j<m;j++){let v=red(target(i,j,m),E);assert(v!==null);M.push(v);}
 let natives=Array(64).fill(0n);Z.forEach(([a],i)=>natives[Number(a)]|=bit(i));
 const F=[];let touch=0n;
 for(let a=1;a<64;a++){let j=ids(BigInt(a))[0],mask=bit(N)-1n,rows=base.map(x=>{let z=(x>>BigInt(j*N))&mask;return x^prod(BigInt(a),z,m);});let f=gf(rows,true).dep;const extra=f.filter(v=>(v&~natives[a])!==0n).map(v=>v&~natives[a]);let er=gf(extra).E;let el=Array.from(er.values(),([v])=>v);if(el.length){F.push([a,el]);touch|=natives[a];for(let v of el)touch|=v;}}
 // An untouched native group must be completely annihilated by any candidate cut.
 let sel=ids(touch), K=gf(sel.map(i=>pack(M.map(v=>(v&bit(i))!==0n))),true).dep.map(v=>ids(v).reduce((s,j)=>s|bit(sel[j]),0n));
 return {M,natives,F,K,stats:[n,pc(touch),K.length,F.reduce((s,[a,f])=>s+f.length,0)]};
}
function writeInputs(T){
 let out=[T.length],wr=x=>[BigInt.asUintN(64,x),x>>64n].join(' ');
 for(let Z of T){let {M,natives,F,K}=exportSpan(Z,13);out.push([M.length,natives.length,F.length,K.length].join(' '));out.push(...M.map(wr),...natives.map(wr),...K.map(wr));for(let [a,B] of F)out.push([a,B.length].join(' '),...B.map(wr));}
 return out.join('\n')+'\n';
}


function punch(P,Q,m){let keep=Array.from({length:m},(_,i)=>i).filter(i=>i!==P&&i!==Q);let cv=x=>pack(keep.map(j=>(x&bit(j))!==0n));return [keep,cv]}
function axisPairsInput(Z){let parts=[120],Q=cutRows(Z,16);
 for(let a=0;a<16;a++)for(let b=a+1;b<16;b++){
 let [keep,cv]=punch(a,b,16),dim=14;
 let R=Q.map(x=>{let v=0n;for(let i=0;i<9;i++)v^=cv(x>>BigInt(16*i))<<BigInt(14*i);return v;});
 let B=gf(R);parts.push([a,b,B.rank].join(' '));
 for(let j=0;j<dim;j++){let v=Array.from({length:9},(_,i)=>norm(bit(i*dim+j),B.E));parts.push(v.map(x=>[BigInt.asUintN(64,x),x>>64n].join(' ')).join(' '));}}
 return parts.join('\n')+'\n';
}


function outputRows(Z,m){return Z.map(([a,B,C])=>C.reduce((s,v,i)=>s^(v<<BigInt(i*m)),0n));}
function minD2Block(D){let m=D.format[2],Z=fixture(D),rels=gf(outputRows(Z,m),true).dep;
 let R=[0n];for(let x of rels)R=R.concat(R.map(y=>y^x));R.shift();R.sort((a,b)=>pc(a)-pc(b));
 let best=99,ex=null;
 for(let i=0;i<R.length;i++){if(pc(R[i])>=best)break;for(let j=i+1;j<R.length;j++){if(pc(R[j])>=best)break;let t=pc(R[i]|R[j]);if(t<best){best=t;ex=[ids(R[i]),ids(R[j])]}}}
 return [R.length,pc(R[0]),best,ex];
}


function smallD2(Z,m){
 let V=outputRows(Z,m), pairs=new Map(),d2=100,wit=null,L=new Map();
 function add(v){L.set(v.toString(),v);}
 V.forEach((v,i)=>{if(!v)add(bit(i));});
 for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){
  let t=(V[i]^V[j]).toString(),v=bit(i)|bit(j);
  if(!pairs.has(t))pairs.set(t,[]);pairs.get(t).push(v);
 }
 for(let [x,A] of pairs){
  if(x==='0')A.forEach(add);
  for(let i=0;i<V.length;i++)if(V[i].toString()===x)for(let v of A)if(!(v&bit(i)))add(v|bit(i));
  for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)add(A[i]^A[j]);
 }
 let R=[...L.values()].sort((a,b)=>pc(a)-pc(b));
 for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){let v=pc(R[i]|R[j]);if(v<d2){d2=v;wit=[ids(R[i]),ids(R[j])];}}
 // For union<=6 with d1>=3 two relations have weight<=4 unless weights (3, 5, <=5),
 // in which case sum of weights > 12 if second >=5. So complete to 6.
 let sets=new Set();for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){let v=R[i]|R[j];if(pc(v)===6)sets.add(v.toString());}
 let d1=Math.min(...R.map(pc));assert(d1>=3);
 let by={};for(let set of sets){let k=gf(ids(BigInt(set)).map(i=>V[i])).rank;by[k]=(by[k]??0)+1;}return {d1,n:R.length,d2,wit,boundary:sets.size,by};
}


function cutGeneral(Z,m,a,b,eta){
 let [keep,cv]=punch(a,b,m),dim=keep.length,pivot=ids(eta)[0], rest=Array.from({length:dim},(_,i)=>i).filter(i=>i!==pivot);
 let proj=x=>{let v=cv(x);if(v&bit(pivot))v^=eta;return pack(rest.map(j=>(v&bit(j))!==0n));};
 return fit(Z.map(([a,B])=>[a,B.map(proj)]),m-3);
}

const fs=require('node:fs');
const D=['3x2x3-r15-z-hk3','3x2x4-r20-z-hk4','3x2x5-r25-z-hk5','3x2x16-r79-gf2-binaryTerms16','3x2x17-r84-gf2-terms17'].map(f=>JSON.parse(fs.readFileSync(f+'.json')));
const H=fixture(D[3]);
const T=[[0,2,2],[1,1,2],[0,0,0,1]].map(a=>sum(a.map(i=>D[i])));
for(let c of [[1,3,4],[10,12,13]])T.push(cutAxis(H,16,c));
T.push(cutGeneral(H,16,14,15,515n));
for(let Z of T){assert(Z.length===65);verify(Z,13);assert(fibres(Z,13).deficits.length===0);}
console.log(T.map(z=>smallD2(z,13)),searchAxes(H,16),searchAxes(fixture(D[4]),17));
fs.writeFileSync('exact.in',writeInputs(T));fs.writeFileSync('axis.in',axisPairsInput(H));
```

### exact.cc

```cpp
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using u=uint64_t; using b=__uint128_t;
b read(){u x,y;cin>>x>>y;return b(x)|(b(y)<<64);}
unsigned par(b x){return __builtin_parityll(u(x)^u(x>>64));}
int main(){ int q;cin>>q;
for(int ii=0;ii<q;ii++){
 int m,n,f,k;cin>>m>>n>>f>>k;assert(n==64&&k<32);
 vector<b>M(m),G(n),K(k);for(auto& x:M)x=read();for(auto&x:G)x=read();for(auto&x:K)x=read();
 vector<pair<int,vector<b>>> F(f);for(auto &[a,L]:F){int l;cin>>a>>l;L.resize(l);for(auto&x:L)x=read();}
 b phi=0;u pass=0,cand=0,maxk=1ull<<k, full=0, mtest=0;
 for(u s=1;s<maxk;s++){
  phi^=K[__builtin_ctzll(s)];
  vector<int> act;u active=0;
  for(int j=0;j<n;j++)if(phi&G[j]){active|=1ull<<j;act.push_back(j);}
  auto proj=[&](b v){u r=0;for(int j:act)if(par(phi&G[j]&v))r|=1ull<<j;return r;};
  array<u,64> E{};u cov=0;
  auto push=[&](u v){cov|=v;while(v){int j=__builtin_ctzll(v);if(!E[j]){E[j]=v;break;}v^=E[j];}};
  for(auto &[a,L]:F){u first=0;bool got=false;for(b x:L){u v=proj(x);if(!par(phi&x))push(v);else if((active>>a)&1)push(v^(1ull<<a));else if(got)push(v^first);else first=v,got=true;}}
  if(cov!=active)continue;
  cand++;
  bool ok=true;for(b x:M){u v=proj(x);while(v){int j=__builtin_ctzll(v);if(!E[j])break;v^=E[j];}if(v){ok=false;break;}}
  if(ok){pass++;if(pass==1)cout<<"witness "<<ii<<" "<<u(phi)<<" "<<u(phi>>64)<<"\n";}
 }
 cout<<ii<<" k "<<k<<" hyperplanes "<<maxk-1<<" covered "<<cand<<" pass "<<pass<<endl;
}}
```

### axis.cc

```cpp
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
using namespace std;
using u=uint64_t;using B=__uint128_t;
B rd(){u l,h;cin>>l>>h;return B(l)|(B(h)<<64);}
int main(){int N;cin>>N;map<int,u> hist;int best=100;
for(int ii=0;ii<N;ii++){int a,b,r;cin>>a>>b>>r;array<array<B,9>,14> H;for(auto& x:H)for(auto& y:x)y=rd();
 array<B,9> V{};unsigned eta=0;
 for(unsigned l=1;l<(1u<<14);l++){int k=__builtin_ctz(l);eta^=1u<<k;for(int j=0;j<9;j++)V[j]^=H[k][j];
 array<B,9>P{};array<B,9>L{};int d=0;
 for(B v:V){for(int j=0;j<d&&v;j++)if(v&L[j])v^=P[j];if(v){P[d]=v;L[d]=v&-v;d++;}}
 // The pivot order is insertion order. Each later row has zero at all earlier pivot bits.
 int s=39+r-(9-d);hist[s]++;if(s<=65)cout<<"candidate "<<a<<" "<<b<<" "<<eta<<" "<<s<<"\n";if(s<best){best=s;cout<<"best "<<s<<" axes "<<a<<" "<<b<<" eta "<<eta<<" check "<<r<<" "<<d<<"\n";}
 }
}for(auto [k,v]:hist)cout<<k<<" "<<v<<"\n";
}
```


## Nachrechnung (Begleitchat)

**gerechnet.** `vorbereiten.js`, `exact.cc` und `axis.cc` liefen am 18.12. unverändert gegen die Bausteine bei Commit 5aae696, mit Node 22 und g++ 13, in unter einer Sekunde. Die Ausgaben decken sich mit dem Bericht:
- **Sechser-Rand:** 104, 104, 104, 10, 9, 9, jeweils mit Ausgaberang 4.
- **exact:** pass 0 in allen sechs Produktspannen.
- **Schnitt-Scan:** 7 / 554 / 89 000 / 1 876 399 Fälle mit Rang 65 / 66 / 67 / 68.
- **Kontrolle am 84er:** bester Rang 66.

Die Herleitungen sind nicht gegengelesen.
