Außerhalb der Stufen.

# F108-Spaltenschnitte: 482, 477 und 472 Produkte über jedem Körper mit mindestens drei Elementen

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| \(R_K(\langle3,2,98\rangle)\le482\), Schnitt \(\{36\}\). | hergeleitet; vollständige Brent-Prüfung in sechs Körpern | Unabhängige Nachrechnung; kein Exaktheitsanspruch. |
| \(R_K(\langle3,2,97\rangle)\le477\), Schnitt \(\{0,54\}\). | hergeleitet; vollständige Brent-Prüfung in sechs Körpern | Kein Ausschluss eines 476ers. |
| \(R_K(\langle3,2,96\rangle)\le472\), Schnitt \(\{0,1,54\}\). | hergeleitet; vollständige Brent-Prüfung in sechs Körpern | Kein Ausschluss eines 471ers. |
| Die Zwei- bzw. 46-Term-Relation für Breite 98 und die entsprechenden Relationen für 97/96 gelten symbolisch für alle zulässigen \((b,t)\). | gerechnet, Polynomialidentitäten über \(\mathbb Z[b,t]\) nach Wegmultiplizieren der Einheiten | Andere Vervollständigungsbasen haben andere Termnummern und Relationen. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main nach #1638](https://github.com/Justus42/matmul-rank-n2m/commit/fd67611d58f728db0b560939eac56f29c94f80bf). Gelesen: [Auftrag][order], [482er-Ausgangsbericht][old], [Produktraum/assemble][pr], [F108 und Körperparameter][end], [Satz B, insbesondere three_m_le][kb], [Farbtabelle und Satz A][ka]. Kein Lean-Neulauf, keine Änderung am Repo. Alle Spalten- und Termnummern sind nullbasiert.

**Übernommen (Quelle).** Vergleichszahlen im Auftrag: 483 bei Breite 98, 478 bei Breite 97 und 474 bei Breite 96. Die drei Schnitte sparen dagegen **1, 1 und 2 Produkte**, jeweils unter derselben Körperannahme. Die Aussage ist eine obere Schranke, keine Behauptung über den exakten Rang oder über externe Kataloge.

## 1. Welcher 486er und warum er universell gilt

**Übernommen (Quelle).** Ich benutze die Vervollständigung aus der Funktion assemble, nicht die Nummerierung des früheren F₃-Exports. Der F108-Kern hat 108 Terme und eine 99-dimensionale rechte Parametermenge. Für die geometrische Realisierung gelten \(b(b-1)t(t+1)\ne0\); die zulässigen Paare existieren in jedem Körper mit mindestens drei Elementen, auch in Charakteristik 2. Man nimmt \(b\notin\{0,1\}\) und \(t=1\) bei ungerader Charakteristik (auch in Charakteristik null) bzw. \(t=b\) bei Charakteristik 2. Jeder Kernterm \(i\) hat linke Ecken \(g_i,h_i,g_i+h_i\) und rechte Reihen \(r_i,s_i,r_i-s_i\) für die drei Farben 0,1,2. Der Sternoperator auf den Variablen \((r,s)\) hat Zeilen mit Koeffizienten \(0,\pm1\), unabhängig von \(b,t\).

**Gerechnet.** Die 117 Pivotwerte des Sternoperators bei der im Anhang angegebenen Eliminationsreihenfolge sind \(\pm1\); seine Ganzzahl-Gaußbasis ergibt 99 Spalten. Auch die Auswahl der 189 rechten Sternbasisvektoren hat nur Pivotwerte \(\pm1\). Der Anhang rekonstruiert beide Schritte über \(\mathbb Z\) und vergleicht **alle** rechten Faktoren mit der modularen Vorlage. Die Ausgabe des Kernterms wird über \(Q_i=g_i r_i^\mathsf T\) und die Sternmatrizen rekonstruiert. Dass diese Matrizen gemeinsam \(K^{3\times99}\) aufspannen, folgt aus [Satz B, three_m_le][kb]: \(\mathrm{rk}\Psi=216=2\ell\) für F108, also \(3\cdot99\le\dim\operatorname{termSpace}\). Die beiden Produkte der Farbtabelle pro Sternbasisvektor und die 108 Kernprodukte enthalten daher nach [Satz A][ka] alle Brent-Ausgabeformen in ihrem Produktraum \(P\). Es genügt nicht, dass die beiden Ränge für ein einziges \(b,t\) numerisch stimmen; dieser Schritt liefert die Aussage für alle Realisierungen.

## 2. Warum 4, 9 bzw. 14 Produktdimensionen wegfallen

**Hergeleitet.** Gruppiere einen Produktvektor als Element von \(K^3\otimes\operatorname{Mat}_{2\times2}(K)\otimes Y^*\), \(Y=K^{99}\). Die Multiplikationsformen sind \(M=K^3\otimes KI_2\otimes Y^*\subseteq P\). Im mittleren Quotienten nach \(KI_2\) verwende die drei Basisrichtungen \([S_0],[S_1],[S_2]\) mit
\[
S_0=\begin{pmatrix}1&1\\0&0\end{pmatrix},\qquad S_1=\begin{pmatrix}1&0\\-1&0\end{pmatrix},\qquad S_2=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]
Sie bilden auch in Charakteristik 2 eine Basis. Für ein Kernprodukt mit Ecken \(g,h,g+h\) und rechten Zeilen \(r,s\) sind die Quotientenkomponenten \(g\otimes s,\ -h\otimes r,\ (g+h)\otimes(r-s)\). Jede einzelne dieser Komponenten liegt bereits in \(P/M\): Das betreffende Ergänzungspaar liefert die zugehörige Sternbasis isoliert in genau dieser Farbe. Damit ist \(P/M\) die direkte Summe der drei farbigen Eckenspanne in den drei verschiedenen Quotientenrichtungen.

**Hergeleitet.** Streiche eine Spaltenmenge \(J\), \(U=\langle e_j:j\in J\rangle\subset Y^*\), wobei \(e_j\) die Koordinatenform ist. Dann liegen \(3|J|\) Dimensionen von \(M\) im Schnittkern. Dazu kommt jede farbige Quotientenrichtung, deren Rechtsvektor in \(U\) liegt: Man kann ihren Lift durch ein Element von \(M\) korrigieren, sodass er ebenfalls vollständig in \(U\) liegt. Explizit: Die mittlere Projektion hat einen linearen Schnitt; wenn ein Lift und der gewählte farbige Vertreter dieselbe Projektion haben, unterscheiden sie sich nur um ein Element von \(M\). Folglich sind \(h\) unabhängige solche Richtungen **zusätzlich** zu \(3|J|\) echte Verluste im Produktraum. Eine Basis der projizierten alten Produkte spannt weiterhin alle verlangten Ausgabeformen. Also reichen höchstens \(486-3|J|-h\) Produkte; eine Auswahl aus alten Produkten genügt, es werden keine neuen Faktoren gebraucht.

**Gerechnet / hergeleitet (98).** Beim alten Kernterm 1 ist \(s_1=e_{36}\). Daher ist seine Farbe-0-Ecke eine zusätzliche Richtung im Schnittkern. Sie ist nichtnull, weil \(g_1\) ein nichtnuller Sternvertreter ist. Damit \(h\ge1\), also \(486-3-1=482\).

**Gerechnet / hergeleitet (97).** Beim Kernterm 54 sind \(r_{54}=e_0,\ s_{54}=-e_{54}\). Alle drei Eckrichtungen sind nichtnull und sitzen in verschiedenen Farben. Alle haben Rechtsvektoren in \(\langle e_0,e_{54}\rangle\). Also \(h\ge3\) und \(486-6-3=477\).

**Gerechnet / hergeleitet (96).** Die Kernterme 54 und 55 sind die beiden Seiten desselben umgeleiteten Paars. Ihre rechten Reihen lauten \((e_0,-e_{54})\) und \((e_1,e_{54})\). Farbe 0 liefert eine gemeinsame Richtung (gleicher Stern und gleiche Rechtslinie). Farbe 1 liefert unabhängig \(e_0,e_1\), Farbe 2 unabhängig \(e_0+e_{54},e_1-e_{54}\). Unabhängigkeit der rechten Faktoren plus Nichtnullheit der linken genügt innerhalb jeder Farbe; zwischen den Farben ist die Summe direkt. Also \(h\ge1+2+2=5\), und \(486-9-5=472\). Die verwendeten rechten Unabhängigkeiten haben Minoren \(\pm1\); es gibt keine Ausnahme in Charakteristik 2 oder 3.

## 3. Feste symbolische Löschliste statt bloßem Rangargument

**Gerechnet.** Unter der assemble-Nummerierung funktionieren dieselben Löschindizes über allen fünf getesteten Primkörpern. Der symbolische Anhang rechnet die Beziehungen im Funktionenkörper \(\mathbb Q(b,t)\) nach und prüft, dass alle Nenner Einheiten in \(\mathbb Z[b,t,1/(b(b-1)t(t+1))]\) sind. Die ersten symbolisch nichtnullen Frame-Minoren sind bis auf Vorzeichen Produkte der vier erlaubten Faktoren; folglich wechselt die Frame-Normalisierung bei keiner zulässigen Spezialisierung. Die ganzzahligen Zähler und die auf diese Nenner beschränkten Identitäten machen die Spezialisierung auch in positiver Charakteristik gültig.

| Breite | Nullterme nach dem Schnitt | Übrige aufgelöste Relationen | Nenner der Relationskoeffizienten |
|---:|---|---|---|
| 98 | 146, 147 | \(p_{396}=p_1+p_{252}\); \(p_{469}\) aus 46 anderen Produkten | \(1,t\) |
| 97 | 54, 320, 321, 428, 429, 432, 433 | \(p_{356}\) aus 2, \(p_{469}\) aus 27 | \(1,t,t+1\) |
| 96 | 54, 55, 284, 285, 320, 321, 356, 357, 428, 429, 432, 433 | \(p_{469}\) aus 25, \(p_{481}\) aus 41 | \(1,t\) |

**Hergeleitet.** Dies beantwortet die Frage nach den zwei Relationen des ursprünglichen 482ers: Ja, beide Arten gelten in derselben aus dem Kern erzeugten, hier fest genormten Vervollständigung allgemein. Die Listen aus dem alten F₃-Export müssen nicht wörtlich gleich sein (andere Gaußbasis). Die symbolische Relationensammlung ist keine bloße Stichprobe. Für jedes \(p_i=\sum_j c_{ij}p_j\), das herausgenommen wird, addiert man \(c_{ij}C_i\) zu den behaltenen Ausgabefaktoren \(C_j\), nach Einschränkung der Ausgabe. Dies konserviert die **ganze** Brent-Identität, nicht nur einen Schnitt davon. Das erklärt den funktionskörperbasierten Zertifikatsweg: man kann entweder die gegebenen symbolischen Relationen auf eine F108-Vervollständigung anwenden oder die Ausgabeformen direkt in der behaltenen Produktliste lösen.

## 4. Explizite Zertifikate und Umfang der Suche

**Gerechnet.** Für jedes der drei Formate liegen explizite \(A,B,C\)-Listen über \(\mathbb F_3,\mathbb F_4,\mathbb F_5,\mathbb F_7,\mathbb F_{1009},\mathbb F_{65521}\) bei. Parameter in dieser Reihenfolge: \((2,1),(\alpha,\alpha),(2,3),(3,2),(23,37),(29,51)\); \(\alpha^2=\alpha+1\). Die Koeffizienten sind flach zeilenweise gespeichert (\(3\times2,2\times m,3\times m\)). Das separate Programm verify liest die tatsächlichen JSON-Listen und vergleicht alle \(36m^2\) Einträge mit dem Matrixmultiplikationstensor. Das sind 345 744, 338 724 und 331 776 Einträge pro Körper. Es benutzt weder die symbolischen Relationen noch eine Zufallsauswertung. In \(\mathbb F_4\) kodieren 0,1,2,3 die Werte \(0,1,\alpha,1+\alpha\).

**Gerechnet.** Kontrollsuche nur im fixierten Produktraum bei \(\mathbb F_{1009}\), \((b,t)=(23,37)\): Unter allen 4 851 Zwei-Koordinaten-Schnitten hatten 45 Rang 477 und 4 806 Rang 478. Unter den 156 849 Drei-Koordinaten-Schnitten hatten 27 Rang 472, 4 326 Rang 473 und 152 496 Rang 474. Hier wird der Rang des gesamten geschnittenen Produktraums gemessen, nicht die kleinste Teilmenge, die gerade den Ausgaberaum trifft. Für die konkrete Auswahl in §2 wurden beide besseren Ränge anschließend durch volle Brent-Prüfungen in sechs Körpern bestätigt. Keine Aussage über beliebige Unterräume oder über neue Faktoren; insbesondere ist mit dem Rangtest keine Optimalität der Schranken bewiesen.

**Offen.** Keine Ausnahme bei \(|K|\ge3\). Für \(\mathbb F_2\) existiert in dieser Familie kein zulässiges \((b,t)\); der Anhang liefert dafür kein Verfahren. Ein besserer nichtkoordinatenweiser Schnitt, ein kleinerer Auswahlspann oder ein Aufbau mit neuen Faktoren ist nicht ausgeschlossen.

[order]: https://github.com/Justus42/matmul-rank-n2m/blob/fd67611d58f728db0b560939eac56f29c94f80bf/erkundung/moonshots/auftrag-chatgpt-schnitt-allgemein.md
[old]: https://github.com/Justus42/matmul-rank-n2m/blob/fd67611d58f728db0b560939eac56f29c94f80bf/erkundung/moonshots/chatgpt-486er-schnitt-482-98.md
[pr]: https://github.com/Justus42/matmul-rank-n2m/blob/fd67611d58f728db0b560939eac56f29c94f80bf/erkundung/moonshots/chatgpt-486er-produktraum.md
[end]: https://github.com/Justus42/matmul-rank-n2m/blob/fd67611d58f728db0b560939eac56f29c94f80bf/lean/YangBounds/KernsatzEnd.lean
[kb]: https://github.com/Justus42/matmul-rank-n2m/blob/fd67611d58f728db0b560939eac56f29c94f80bf/lean/YangBounds/KernsatzB.lean
[ka]: https://github.com/Justus42/matmul-rank-n2m/blob/fd67611d58f728db0b560939eac56f29c94f80bf/lean/YangBounds/KernsatzAlgebra.lean

## Anhang: Programme

**Gerechnet.** Dateiblöcke in einem leeren Verzeichnis speichern; die gepinnte Datei KernsatzEnd.lean als F108.lean ablegen. Reihenfolge bei Node.js und Python mit SymPy: node multi.js; node prepare.js; python symbol-fast.py; node gf4.js; node bundle.js. Dann node verify.js zertifikate-*.json. Die beigelegte Datei relationen-symbolisch.json heißt bei der lokalen Erzeugung relations-symbolic.json. Die drei symbolischen Löschlisten enthalten keine vollständig ausmultiplizierten allgemeinen Ausgabematrizen; die sechs expliziten Spezialisierungen je Breite enthalten sie. Der optionale Rangscan node scan.js rechnet nur modulo 1009 und braucht länger; er ist für den Nachweis der drei Obergrenzen nicht erforderlich.

### assemble.js

```js
const lean=require('fs').readFileSync(__dirname+'/F108.lean','utf8');
const assemble = (P,b,t,z,x0=[1,2,4])=>{
const mod=x=>((x%P)+P)%P, inv=x=>{let y=mod(x),a=1,k=P-2;if(!y)throw Error('zero');while(k){if(k%2)a=mod(a*y);y=mod(y*y);k=Math.floor(k/2)}return a}, dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),cross=(a,b)=>a.map((_,i)=>mod(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]));
function echelon(n){const bas=Array(n);let r=0;return {bas,rank:()=>r,add(v){v=v.map(mod);for(let i=0;i<n;i++){let c=v[i];if(!c)continue;if(!bas[i]){let u=inv(c);for(let j=i;j<n;j++)v[j]=mod(v[j]*u);bas[i]=v;r++;return true}for(let j=i;j<n;j++)v[j]=mod(v[j]-c*bas[i][j])}return false}}}
const sE=lean.split("def F108 :")[1].split("  redir_eq")[0];
const tri=[...sE.split("  valid")[0].matchAll(/\.inl \((\d), (\d), (\d)\)/g)].map(m=>m.slice(1).map(Number));
const red=[...sE.split("  red :=")[1].split("  line :=")[0].matchAll(/!\[(\d+), (\d+)\]/g)].map(m=>m.slice(1).map(Number));
const lns=[...sE.split("  line :=")[1].matchAll(/!\[\((\d), (\d)\), \((\d), (\d)\)\]/g)].map(m=>[3*Number(m[1])+Number(m[2]),3*Number(m[3])+Number(m[4])]);
const pts=[[1,0,0],[0,0,1],[b,b+t*(b-1),t],[0,1,0],[b,1,-1],[1,1,t],[1,1,0],[0,1,-1],[b,1,t]], nrms=[[0,0,1],[0,1,1],[0,t,-1],[1,-1,0],[1,0,0],[1,-b,0],[1,-1,b-1],[-1-t,1,1],[t,0,-b]];
const ids=l=>{let i=Math.floor(l/3),j=l%3;return [i,3+(j-i+3)%3,6+j]};
for(let l=0;l<9;l++)for(let j=0;j<9;j++)if((dot(nrms[l],pts[j])===0)!==ids(l).includes(j))throw Error("faithfulness");
let T=[];for(let i=0;i<18;i++)for(let l=0;l<9;l++)if(ids(l).every((j,k)=>j%3!==tri[i][k]))T.push({ids:ids(l),wt:[i]});
const baseT=T.map(v=>v.ids.slice()); let star=pts.slice(), col=Array.from({length:9},(_,i)=>Math.floor(i/3));
for(let j=0;j<27;j++){star.push(cross(nrms[lns[j][0]],nrms[lns[j][1]]));col.push(Math.floor(j/9));for(let l of lns[j]){let a=ids(l);a[col[9+j]]=9+j;T.push({ids:a,wt:red[j]})}}
const cc=[[],[],[]], R=new Map(), E=echelon(216);
for(let [i,v] of T.entries()){
 const [a,b,c]=v.ids.map(j=>star[j]);let found=false;
 for(let h=0;h<3&&!found;h++)for(let k=h+1;k<3&&!found;k++){let d=mod(a[h]*b[k]-a[k]*b[h]);if(!d)continue;let A=mod((c[h]*b[k]-c[k]*b[h])*inv(d)), B=mod((a[h]*c[k]-a[k]*c[h])*inv(d));v.g=a.map(x=>mod(A*x)); v.h=b.map(x=>mod(B*x));if(!A||!B||c.some((x,j)=>mod(x-v.g[j]-v.h[j])))throw Error('frame');found=true;}
 if(!found)throw Error('dependent');
 for(let k=0;k<3;k++)for(let at of v.wt){let key=v.ids[k]+','+at;let row=R.get(key)??Array(216).fill(0);if(k!==0)row[i]=k===1?-1:1;if(k!==1)row[i+108]=k===0?1:-1;R.set(key,row);}
}
for(const row of R.values())E.add(row);
const U=[];for(let i=0;i<216;i++)if(!E.bas[i]){let v=Array(216).fill(0);v[i]=1;for(let j=i-1;j>=0;j--)if(E.bas[j]){let d=0;for(let k=j+1;k<216;k++)d+=E.bas[j][k]*v[k];v[j]=mod(-d)}U.push(v)}
const L=[],B=[];const a1=echelon(3*99);const vout=(a,b)=>a.flatMap(x=>b.map(y=>mod(x*y)));
for(let [i,v] of T.entries()){let r=U.map(u=>u[i]),s=U.map(u=>u[i+108]);L.push([v.g,v.h]);B.push([r,s]);a1.add(vout(v.g,r));}
let jins=0;const U1=[[1,0],[1,-1],[1,0]], U2=[[-1,1],[0,1],[0,1]], V1=[[1,1],[1,0],[1,0]], V2=[[0,1],[1,1],[0,1]];
let byJ=[];
for(let j=0;j<36;j++){
 let E=echelon(99),k=col[j],a=star[j],S=[],basis=[],witness=[];
 for(let [i,v] of T.entries())if(v.ids[k]===j){
 let [r,s]=B[i], d=k===0?s:k===1?r:r.map((x,h)=>mod(x-s[h]));
 S.push([i,d]);
 if(E.add(d)){witness.push(i);basis.push(d);jins++;a1.add(vout(a,d));for(let [u,w] of [[U1[k],V1[k]],[U2[k],V2[k]]]){L.push(u.map(x=>a.map(y=>mod(x*y))));B.push(w.map(x=>d.map(y=>mod(x*y))));}}}
 let e=echelon(99+basis.length);basis.forEach((v,i)=>e.add(v.concat(basis.map((_,j)=>Number(j===i)))));
 let spans=basis.map(()=>[]), coeff=basis.map(()=>[]);
 for(let [i,r] of S){let v=r.concat(basis.map(()=>0));for(let j=0;j<99;j++)if(v[j]){let c=v[j];if(!e.bas[j])throw Error('span');for(let k=j;k<v.length;k++)v[k]=mod(v[k]-c*e.bas[j][k]);}for(let j=0;j<basis.length;j++)if(v[j+99]){spans[j].push(i);coeff[j].push(mod(-v[j+99]));}}
 for(let i=0;i<spans.length;i++)byJ.push({j,pair:byJ.length,sp:spans[i],coeff:coeff[i],witness:witness[i]});
}
return {L,B,byJ,a1:a1.rank(),R:E.rank(), Rrows:[...R.values()], U, T:T.map(v=>v.ids), red, lns, col};};

module.exports=assemble;
```

### fit.js

```js
const fs=require('fs'), assert=require('node:assert/strict'),assemble=require('./assemble.js');
function ar(p){
const mod=x=>((x%p)+p)%p,inv=x=>{let a=1,k=p-2;x=mod(x);assert(x);while(k){if(k%2)a=mod(a*x);x=mod(x*x);k=Math.floor(k/2)}return a};
function bas(n, nt=0){let B=Array(n),V=Array(n),I=[];return {B,V,I,reduce(x,id=-1,insert=false){let v=Int32Array.from(x,mod),c=new Int32Array(nt);if(id>=0&&nt)c[id]=1;
for(let j=0;j<n;j++){let h=v[j];if(!h)continue;if(!B[j]){if(!insert)return null;h=inv(h);for(let k=j;k<n;k++)v[k]=mod(v[k]*h);for(let k=0;k<nt;k++)c[k]=mod(c[k]*h);B[j]=v;V[j]=c;I.push(id);return null}let w=B[j];for(let k=j;k<n;k++)if(w[k])v[k]=mod(v[k]-h*w[k]);let d=V[j];for(let k=0;k<nt;k++)if(d[k])c[k]=mod(c[k]-h*d[k]);}return c;}}}
return {mod,inv,bas};}
function fit(p,b,t,cut,output=true){
let {mod,bas}=ar(p),{L,B,a1}=assemble(p,b,t,1);assert.equal(L.length,486);assert.equal(a1,297);
let H=bas(99);for(let v of cut){let w=Array.isArray(v)?v:Array.from({length:99},(_,j)=>Number(j===v));H.reduce(w,H.I.length,true);}
let keep=Array.from({length:99},(_,i)=>i).filter(i=>!H.B[i]), m=keep.length,n=12*m;
let restriction=keep.map(i=>{let v=Array(99).fill(0);v[i]=1;for(let j=i-1;j>=0;j--)if(H.B[j])v[j]=mod(-H.B[j].reduce((s,c,k)=>s+c*v[k],0));return v;});
const project=u=>restriction.map(v=>mod(u.reduce((s,c,j)=>s+c*v[j],0)));
L=L.map(x=>x[0].map((_,i)=>[x[0][i],x[1][i]]).flat());B=B.map(x=>x.flatMap(project));
let E=bas(n,output?486:0),removed={};for(let i=0;i<486;i++){let c=E.reduce(L[i].flatMap(a=>B[i].map(b=>a*b)),i,true);if(c&&output)removed[i]=[...c].flatMap((a,k)=>a&&k!==i?[[k,mod(-a)]]:[]);}
if(!output)return E.I.length;
let C=Array.from({length:486},()=>Array(3*m).fill(0));
for(let i=0;i<3;i++)for(let j=0;j<m;j++){let v=new Int32Array(n);v[(2*i)*2*m+j]=1;v[(2*i+1)*2*m+m+j]=1;let c=E.reduce(v);assert(c,'missing output');for(let k of E.I)C[k][i*m+j]=mod(-c[k]);}
let terms=E.I.map(i=>[L[i],B[i],C[i]]);
function verify(terms,m,p){const n=6*2*m*3*m,S=new Float64Array(n);for(let [A,B,C] of terms)for(let a=0;a<6;a++)if(A[a])for(let b=0;b<2*m;b++)if(B[b]){let h=(a*2*m+b)*3*m, s=A[a]*B[b];for(let c=0;c<3*m;c++)if(C[c])S[h+c]=(S[h+c]+s*C[c])%p;}for(let a=0;a<6;a++)for(let b=0;b<2*m;b++)for(let c=0;c<3*m;c++)assert.equal(S[(a*2*m+b)*3*m+c]%p,Number((a%2===Math.floor(b/m))&&(Math.floor(a/2)===Math.floor(c/m))&&(b%m===c%m)),[a,b,c].join(','));return n}
let checked=verify(terms,m,p);
return {field:p,parameters:{b,t},format:[3,2,m],cut_rows:cut, right_input_basis:restriction,encoding:'A,B,C flat row-major',retained_old_products:E.I,removed_old_products:removed,checked,terms};
}
if(require.main===module){let [p,b,t,...cut]=process.argv.slice(2).map(Number);let d=fit(p,b,t,cut);console.log(d.field,d.parameters,d.format, d.terms.length,d.checked,Object.entries(d.removed_old_products).map(([k,v])=>[k,v.length,v.length<4?v:[]]));fs.writeFileSync('matmul-3-2-'+d.format[2]+'-'+d.terms.length+'-gf'+p+'.json',JSON.stringify(d));}
module.exports={fit,ar};
```

### multi.js

```js
const fs=require('fs'),{fit}=require('./fit'),assemble=require('./assemble');
for(let [p,b,t] of [[3,2,1],[5,2,3],[7,3,2],[1009,23,37],[65521,29,51]])for(let cut of [[36],[0,54],[0,1,54]]){
let d=fit(p,b,t,cut);
console.log(p,d.parameters,d.format[2],d.terms.length,d.checked);
fs.writeFileSync('matmul-3-2-'+d.format[2]+'-'+d.terms.length+'-gf'+p+'.json',JSON.stringify(d));}
```

### prepare.js

```js
const fs=require('fs'),f=require('./assemble');
let S=f(1009,23,37,1), sym=x=>x>504?x-1009:x;
S.B=S.B.map(v=>v.map(r=>r.map(sym))); S.U=S.U.map(v=>v.map(sym));
delete S.L; delete S.byJ_unused;
fs.writeFileSync('symbol-in.json',JSON.stringify(S));
```

### symbol-fast.py

```python
import json
from itertools import combinations
from sympy import QQ, factor
from sympy.polys.fields import field
F,b,t=field('b,t',QQ)
S=json.load(open('symbol-in.json'))
r=S['Rrows'];piv={}
for row in r:
    w=list(row)
    for i in range(len(w)):
        c=w[i]
        if not c: continue
        if i not in piv:
            assert abs(c)==1,(i,c)
            piv[i]=[x*c for x in w];break
        w=[x-c*y for x,y in zip(w,piv[i])]
U=[]
for i in range(216):
    if i in piv: continue
    v=[0]*216;v[i]=1
    for j in range(i-1,-1,-1):
        if j in piv:v[j]=-sum(x*y for x,y in zip(piv[j][j+1:],v[j+1:]))
    U.append(v)
assert U==S['U'] and len(U)==99
R=lambda i: [u[i] for u in U]
A=lambda i: [R(i),R(i+108)]
minus=lambda x,y:[a-b for a,b in zip(x,y)]
# Rebuild the completion over Z, not by lifting field values.
uni=[]
for j,k in enumerate(S['col']):
    E={}
    for i,ids in enumerate(S['T']):
        if ids[k]!=j:continue
        r,s=A(i)
        src=[s,r,minus(r,s)][k]
        v=src.copy()
        for h in range(99):
            c=v[h]
            if not c:continue
            if h not in E:
                assert abs(c)==1,(j,i,h,c)
                E[h]=[x*c for x in v];uni.append((j,i,src));break
            v=[x-c*y for x,y in zip(v,E[h])]
assert len(uni)==189
assert [(j,i) for j,i,_ in uni]==[(x['j'],x['witness']) for x in S['byJ']]
V1=[[1,1],[1,0],[1,0]];V2=[[0,1],[1,1],[0,1]]
BR=[A(i) for i in range(108)]
for j,i,d in uni:
    k=S['col'][j]
    for v in [V1[k],V2[k]]:
        BR.append([[c*x for x in d] for c in v])
assert BR==S['B']
rr,ss=A(18);d=A(1)[1]
r,s=A(54);w,s_=A(55)
assert (s==s_ or s==[-x for x in s_]) and d==[int(i==36) for i in range(99)]
# Primitive small minors certify independence over any field.
def unit_minor(rows):
    for js in combinations(range(99),len(rows)):
        a=[[r[j] for j in js] for r in rows]
        D=a[0][0]*a[1][1]-a[0][1]*a[1][0] if len(a)==2 else (
            a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
        if abs(D)==1:return js,D
    raise AssertionError('no unit minor')
def sparse(v):return [[i,x] for i,x in enumerate(v) if x]
for desc,rows in [('97', [r,s]),('96',[r,s,w]),('96color1',[r,w]),('96color2',[minus(r,s),minus(w,s)])]:
    print(desc,[sparse(x) for x in rows],unit_minor(rows))
pts=[[1,0,0],[0,0,1],[b,b+t*(b-1),t],[0,1,0],[b,1,-1],[1,1,t],[1,1,0],[0,1,-1],[b,1,t]]
nr=[[0,0,1],[0,1,1],[0,t,-1],[1,-1,0],[1,0,0],[1,-b,0],[1,-1,b-1],[-1-t,1,1],[t,0,-b]]
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
pts+= [cross(nr[i],nr[j]) for i,j in S['lns']]
L=[];minors=[]
for ids in S['T']:
    x,y,z=[pts[i] for i in ids]
    for j,k in combinations(range(3),2):
        delta=F(x[j]*y[k]-x[k]*y[j])
        if delta:break
    else: raise AssertionError('zero minors')
    minors.append(delta)
    g=[F(a)*(z[j]*y[k]-z[k]*y[j])/delta for a in x]
    h=[F(a)*(x[j]*z[k]-x[k]*z[j])/delta for a in y]
    assert [a+c for a,c in zip(g,h)]==z
    L.append([a for gh in zip(g,h) for a in gh])
U1=[[1,0],[1,-1],[1,0]];U2=[[-1,1],[0,1],[0,1]]
for J in S['byJ']:
    j=J['j']; k=S['col'][j]
    for vec in (U1[k],U2[k]):L.append([F(a*u) for a in pts[j] for u in vec])
def axpy(w,x,c):
    for j,y in x.items():
        z=w.get(j,F.zero)+c*y
        if z:w[j]=z
        else:w.pop(j,None)
def build_pivots(indices):
    piv={}
    def reduce(w,x):
        while w:
            j=min(w);c=w[j]
            if j not in piv:return j,c
            a,b=piv[j];axpy(w,a,-c);axpy(x,b,-c)
        return None,None
    for i in indices:
        w=products[i].copy(); x={i:F.one}
        j,c=reduce(w,x)
        assert j is not None
        piv[j]=({k:q/c for k,q in w.items()},{k:q/c for k,q in x.items()})
    return piv,reduce
def symbolic(target,indices):
    _,reduce=build_pivots(indices)
    x={target:F.one}
    assert reduce(products[target].copy(),x)==(None,None)
    return {i:-v for i,v in sorted(x.items()) if i!=target}
out={'parameters':['b','t'],'nonzero':['b','b-1','t','t+1'],'cuts':{}}
for m,pcount,cut in [(98,482,[36]),(97,477,[0,54]),(96,472,[0,1,54])]:
    def load_cert(p):return json.load(open(f'matmul-3-2-{m}-{pcount}-gf{p}.json'))
    D=load_cert(1009);D2=load_cert(65521)
    assert D['retained_old_products']==D2['retained_old_products']
    support={int(i):sorted(set(j for j,_ in v)|set(j for j,_ in D2['removed_old_products'][i])) for i,v in D['removed_old_products'].items()}
    assert len(support)==486-pcount
    products={}
    for i in range(486):
        B=[x for row in BR[i] for j,x in enumerate(row) if j not in cut]
        products[i]={2*m*k+j:v*x for k,v in enumerate(L[i]) if v for j,x in enumerate(B) if x}
    dd={}
    for i,support_i in support.items():
        c=symbolic(i,support_i)
        dd[i]=[[k,str(factor(x.numer.as_expr())),str(factor(x.denom.as_expr()))] for k,x in c.items()]
    for i,rels in dd.items():
        check={}
        for j,c in symbolic(i,support[i]).items():axpy(check,products[j],c)
        assert check==products[i]
    from sympy import factor_list,symbols
    sb,st=symbols('b t')
    def require_unit(f):
        for c in f.numer.coeffs(): assert c.denominator==1
        k, factors=factor_list(f.denom.as_expr())
        assert k in (-1,1) and all(z in (sb,sb-1,st,st+1) for z,_ in factors),f
    for row in L:
        for f in row:require_unit(f)
    for i in support:
        for c in symbolic(i,support[i]).values():require_unit(c)
    out['cuts'][m]={'columns':cut,'retained_old_products':D['retained_old_products'],'removed_old_products':dd}
    print(m,[(i,len(c)) for i,c in dd.items()], 'denominators', sorted({v[2] for c in dd.values() for v in c}))
if __name__=='__main__':
    exec(open('gf4-specialize.py').read())
print('frame minors',sorted({str(factor(x.as_expr())) for x in minors}))
print('frame denominators', sorted({str(factor(x.denom.as_expr())) for row in L for x in row}))
json.dump(out,open('relations-symbolic.json','w'),indent=2)
```

### gf4-specialize.py

```python
M=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
def ev(P):
    value=0
    for (i,j),c in P.terms():
        assert c.denominator==1
        if c.numerator%2:value^=[1,2,3][(i+j)%3]
    return value
data=[]
for i in range(486):
    left=[]
    for f in L[i]:
        a,z=ev(f.numer),ev(f.denom)
        assert z
        left.append(M[a][[0,1,3,2][z]])
    data.append([left,[[x%2 for x in row] for row in BR[i]]])
json.dump(data,open('raw-gf4.json','w'))
```

### gf4.js

```js
const assert=require('node:assert/strict'),fs=require('fs'),verify=require('./verify');
const T=require('./raw-gf4.json'),mul=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]],inv=[0,1,3,2];
for(let cut of [[36],[0,54],[0,1,54]]){
 const m=99-cut.length,n=12*m,P=Array(n),V=Array(n),ids=[],removed={};
 const R=T.map(([a,b])=>[a,b.flatMap(row=>row.filter((_,k)=>!cut.includes(k)))]);
 function reduce(v,i=-1){
  const c=new Uint8Array(486); if(i>=0)c[i]=1;
  for(let k=0;k<n;k++){
   let f=v[k]; if(!f)continue;
   if(!P[k]){
    assert(i>=0,'missing output');
    let t=mul[inv[f]];P[k]=v.map(x=>t[x]);V[k]=c.map(x=>t[x]);ids.push(i);return null;
   }
   let t=mul[f],w=P[k],d=V[k];
   for(let j=k;j<n;j++)v[j]^=t[w[j]];
   for(let j=0;j<486;j++)c[j]^=t[d[j]];
  }
  return c;
 }
 R.forEach(([a,b],i)=>{let c=reduce(Uint8Array.from(a.flatMap(x=>b.map(y=>mul[x][y]))),i);if(c)removed[i]=[...c].flatMap((f,j)=>f&&j!==i?[[j,f]]:[]);});
 let C=R.map(()=>Array(3*m).fill(0));
 for(let row=0;row<3;row++)for(let j=0;j<m;j++){
  const z=new Uint8Array(n);z[(2*row)*2*m+j]=1;z[(2*row+1)*2*m+m+j]=1;
  const c=reduce(z); ids.forEach(i=>{C[i][row*m+j]=c[i]});
 }
 const out={field:4,field_model:'F2[alpha]/(alpha^2+alpha+1); encoding 0,1,2=alpha,3=alpha+1',parameters:{b:2,t:2},format:[3,2,m],zero_based_removed_columns:cut,encoding:'A,B,C flat row-major',retained_old_products:ids,removed_old_products:removed,terms:ids.map(i=>[...R[i],C[i]])};
 out.checked=verify(out);console.log(out.format,ids.length,out.checked);
 fs.writeFileSync('matmul-3-2-'+m+'-'+ids.length+'-gf4.json',JSON.stringify(out));
}
```

### verify.js

```js
const assert=require('node:assert/strict'),fs=require('fs');
const MUL=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]];
function verify(d){
 const m=d.format[2],p=d.field,ext=p===4,n=36*m*m;
 assert.deepEqual(d.format,[3,2,m]);
 const S=new Int32Array(n);
 for(const [A,B,C] of d.terms){
   assert.deepEqual([A.length,B.length,C.length],[6,2*m,3*m]);
   assert(A.concat(B,C).every(x=>Number.isInteger(x)&&0<=x&&x<p));
   const xs=C.flatMap((c,j)=>c?[[j,c]]:[]);
   for(let a=0;a<6;a++)if(A[a]) for(let b=0;b<2*m;b++)if(B[b]){
     const h=(a*2*m+b)*3*m, s=ext?MUL[A[a]][B[b]]:A[a]*B[b]%p;
     for(const [j,c] of xs)S[h+j]=ext?S[h+j]^MUL[s][c]:(S[h+j]+s*c)%p;
   }
 }
 for(let a=0;a<6;a++)for(let b=0;b<2*m;b++)for(let c=0;c<3*m;c++){
   const tar=Number((a%2===Math.floor(b/m))&&(Math.floor(a/2)===Math.floor(c/m))&&(b%m===c%m));
   assert.equal(S[(a*2*m+b)*3*m+c],tar,'Brent '+[a,b,c]);
 }
 return n;
}
if(require.main===module)for(const path of process.argv.slice(2)){
 const data=JSON.parse(fs.readFileSync(path,'utf8'));
 for(let d of data.certificates??[data])console.log(path,d.field,d.format[2],d.terms.length,verify(d));
}
module.exports=verify;
```

### bundle.js

```js
const fs=require('fs'),verify=require('./verify');
for(const [m,len] of [[98,482],[97,477],[96,472]]){
 const certificates=[3,4,5,7,1009,65521].map(p=>JSON.parse(fs.readFileSync('matmul-3-2-'+m+'-'+len+'-gf'+p+'.json','utf8')));
 for(let c of certificates)if(verify(c)!==c.checked||c.terms.length!==len)throw Error('wrong count');
 fs.writeFileSync('zertifikate-'+m+'-'+len+'.json',JSON.stringify({format:[3,2,m],products:len,certificates}));
}
```

### scan.js

```js
const {ar,fit}=require('./fit'),assemble=require('./assemble');
const p=1009,b=23,t=37,{bas,mod}=ar(p),D=assemble(p,b,t,1);
let E=[0,1,2].map(()=>bas(297));
for(let i=0;i<486;i++){let [g,h]=D.L[i],[r,s]=D.B[i];
let X=g.flatMap(a=>s.map(b=>a*b)),Y=h.flatMap(a=>r.map(b=>-a*b)),Z=g.flatMap((a,k)=>r.map((v,j)=>a*v-h[k]*s[j]));
E[0].reduce(X,i,true);E[1].reduce(Y,i,true);E[2].reduce(Z.map((z,k)=>z-X[k]-Y[k]),i,true);}
function parity(B){let n=B.length; return Array.from({length:n},(_,i)=>i).filter(i=>!B[i]).map(i=>{let v=Array(n).fill(0);v[i]=1;for(let j=i-1;j>=0;j--)if(B[j])v[j]=mod(-B[j].reduce((s,c,k)=>s+c*v[k],0));return v;});}
let H=E.map(e=>parity(e.B));console.log('color rank',E.map(e=>e.I.length)); 
// Precompute every short row-space, so pairs and triples only need ranks of sums.
let cols=H.map(h=>Array.from({length:99},(_,i)=>[0,1,2].map(j=>h.map(v=>v[99*j+i]))));
let shells=cols.map(group=>group.map(rs=>{let e=bas(rs[0].length);rs.forEach((v,i)=>e.reduce(v,i,true));return e.B.filter(Boolean);}));
function score(ids){return 486-12*ids.length+shells.reduce((sum,g)=>{let e=bas(234);for(let i of ids)for(let v of g[i])e.reduce(v,0,true);return sum+e.I.length;},0);}
let L=[];for(let i=0;i<99;i++)L.push([score([i]),i]);L.sort((a,b)=>a[0]-b[0]); console.log('best axes',L.slice(0,20));
let J=L.filter(x=>x[0]<=483).map(x=>x[1]).sort((a,b)=>a-b), R=[{},{}], examples=[{},{}]; console.log('shortlist',J.length);
function save(ix,ids){let s=score(ids);R[ix][s]=(R[ix][s]||0)+1;let a=examples[ix][s]??=[];if(a.length<12)a.push(ids);}
for(let u=0;u<J.length;u++)for(let v=u+1;v<J.length;v++){save(0,[J[u],J[v]]);for(let w=v+1;w<J.length;w++)save(1,[J[u],J[v],J[w]]);}
console.log(JSON.stringify({R,examples}));
```


## Nachrechnung (Begleitchat)

**gerechnet.** Am 18.12. hat ein eigenes Python-Programm (numpy, unabhängig von Dots `verify.js`) alle 18 Zertifikate in `zertifikate-98-482.json`, `zertifikate-97-477.json` und `zertifikate-96-472.json` gegen den vollständigen Matrixmultiplikationstensor geprüft. Geprüft wurden je 6 Körper (F₃, F₄ mit eigener Multiplikationstafel, F₅, F₇, F₁₀₀₉, F₆₅₅₂₁) und alle 36m² Einträge. Ergebnis: keine Verletzung, kein Nullfaktor, Termzahlen 482, 477 und 472. Die symbolische Rechnung über ℚ(b, t) (`relationen-symbolisch.json`, `symbol-fast.py`) ist nicht nachgerechnet. Der Schluss auf jeden Körper mit mindestens drei Elementen beruht also auf Dots Herleitung §§1–3 plus sechs geprüften Körpern, darunter einer der Charakteristik 2.

**Korrektur der Vergleichszahl (Begleitchat).** Der Auftrag nannte für m = 96 den bisherigen Wert 474. Richtig ist 473: Aus B-043 folgt 5m − ⌊2m/25⌋ = 480 − 7 = 473 (5m − ⌊m/16⌋ gibt 474). Die drei Schnitte sparen also gegenüber den bisher registrierten Werten **je ein** Produkt:

| m | bisher (B-043, Körper mit ≥ 3 Elementen) | Dot |
|---:|---:|---:|
| 98 | 483 | 482 |
| 97 | 478 | 477 |
| 96 | 473 | 472 |
