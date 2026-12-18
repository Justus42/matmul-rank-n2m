Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus F108: Der 486er-Produktraum über 𝔽₃ lässt sich nicht verkürzen

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Der vollständige 486er ergibt im Astra-Schnitt \((\dim H_0,\dim H_1,\dim H_2)=(99,189,297)\). Die zweite Differenz ist 18 und sättigt die Brent-Ungleichung. | gerechnet; generische Rangableitung in Charakteristik null relativ zu Astra | Astra #1622 separat gegenlesen; keine Aussage über Sättigung der Kegelschnitt-Kodimension \(\tau\). |
| Die geprüfte Vervollständigung lässt sich nicht mit bis zu drei entfernten und jeweils einem Produkt weniger verkürzen. Bei vier entfernten Produkten lässt der Filter mit freier Ausgabe 36 Kandidaten übrig. | gerechnet modulo 1009 und hergeleitet | Für andere Vervollständigungsbasen ist die Liste neu zu bestimmen. |
| Über 𝔽₃ tragen genau die 63 vorhandenen linken Richtungen Rang-eins-Produkte im alten Produktraum; jeder Richtungsraum ist genau der Spann der alten Produkte dieser Richtung. | gerechnet, Vollerhebung über die 364 Punkte von \(\mathbb P^5(\mathbb F_3)\) | Unabhängig reproduzieren; keine Aussage über Körpererweiterungen. |
| **Jede 𝔽₃-Zerlegung, deren sämtliche Produktformen im alten 486er-Span liegen, benötigt mindestens 486 Produkte.** | hergeleitet relativ zur Vollerhebung | Kein Ausschluss eines 485ers mit neuen Produktformen außerhalb des Spanns. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand auf main: [c662b6f5beb40df1598a91e062a5ebadb31272ae][main]. Eingänge: [Astra #1622][astra], [F108 und Realisierung][end], [Kernrelationen][B], [Satz F][F], [Vervollständigung und Farbtabelle][A]. Kein Lean-Neubeweis, keine Repo-Änderung.

## 1. Was genau rekonstruiert wurde

**Gerechnet.** Die 108 Kernindizes sind 54 reine Atom-Geraden-Paare und 54 umgeleitete Terme aus 27 Paaren. Die Reihenfolge ist: zuerst Atom, dann Gerade für die reinen Indizes; anschließend Paar und Paarseite. Pro Kernterm werden \(g,h\) so skaliert, dass \(g+h\) der dritte Eckenvertreter ist. Der lineare Operator \(R\) hat für jedes Paar aus Stern und Atomgewicht eine Zeile. Auf den beiden Koeffizientensätzen \((\rho,s)\) wirken die drei Farben durch \(s,-\rho,\rho-s\). Er hat Rang 117. Eine Gaußbasis des Kerns liefert 99 rechte Spalten.

**Gerechnet.** In jedem Stern ergänze ich die Ecke mit einer aus ihren rechten Vektoren ausgewählten Gaußbasis. Die Summe der Sterndimensionen ist 189; jede Basisrichtung ergänzt zwei Produkte \(\sigma_j,\tau_j\) nach der Farbtabelle. Die 108 Ausgabematrizen \(g_i\otimes\rho_i\) und die 189 Sternbasismatrizen zusammen haben Rang 297. Damit erfüllt die Konstruktion (A1); (A2) ist gerade die Wahl der Sternbasen. Die 486 Produktformen sind beim Haupttest über 𝔽₃ linear unabhängig (Rang 486), ebenso in der assoziierten Rechnung modulo 1009. Es handelt sich nicht um einen Koeffizientenexport aus Lean: Ich wähle eine konkrete, nach Satz A zulässige Vervollständigung.

## 2. Astras zweite Differenz und die ersten Umbautests

**Gerechnet.** Am Schnitt \(p=(1,z)\), rechte Richtung \((-z,1)\), sei für jedes Produkt \(d_i=g_i+zh_i\) der linke Auswertungsvektor und \(v_i=s_i-z\rho_i\) der rechte. Dieselbe Notation wird auf Ergänzungsterme mit ihren zwei linken bzw. rechten Koeffizientenzeilen angewandt. Die gesuchten Ränge sind die Ränge der Listen \(v_i\), \(d_i\otimes v_i\), \(\nu_2(d_i)\otimes v_i\), mit \(\nu_2\) als Liste der sechs gewöhnlichen quadratischen Monome, ohne Faktor 2. Gegenüber Astras affinen Koordinaten ist dies nur eine zeilenweise Skalierung und links ein Basiswechsel. Drei Primkörper (1009, 10007, 65521), je die Parametersätze \((b,t,z)=(2,3,7),(7,11,13),(27,46,23)\), gaben \(99,189,297\). Der Anhang reproduziert den vollständigen Test für den ersten Satz.

**Hergeleitet.** Die beiden Produkte eines Ergänzungspaars haben proportionalen ersten und zweiten Schnittbeitrag. Daher \(\dim H_2\le108+189=297\). Die modulare Rechnung ergibt \(\dim H_1\ge189\) auch generisch in Charakteristik null: Die beim modularen Aufbau verwendeten Pivots sind dort nichtnull. Astras Ungleichung \(18\le\dim H_2-2\dim H_1+99\) pinnt beide Ränge fest. Die zweite Differenz ist also scharf. Das ist keine Berechnung von \(\tau\). Ein separater Test modulo 1009 fand für alle 36 Vereinigungen zweier Netzgeraden nur den Nullvektor im darauf getragenen rechten Auswertungsraum; andere Kegelschnitte wurden nicht vollständig untersucht.

**Gerechnet.** Für \(H_1\) reduziert man jedes Ergänzungspaar auf eine Zeile (297 Zeilen). Der Relationsraum dieser Liste hat Dimension 108. Die Projektionen dieses Relationsraums auf eine oder zwei gestrichene Koordinaten sind stets surjektiv. Bei drei Koordinaten gibt es genau 36 nichtsurjektive Projektionen; jede betrifft zwei Kernkoordinaten und eine Paar-Koordinate. So lässt sich direkt der Rangverlust in \(H_1\) nach beliebiger Löschung von höchstens drei vollständigen Zeilengruppen bestimmen. „Vollständig“ heißt: beide Produkte eines Ergänzungspaars oder das einzelne Kernprodukt. Ein einzelnes gelöschtes Paarprodukt ändert die komprimierte Zeile nicht. Die Unabhängigkeitszeugnisse für die ausgeschlossenen Teilmengen heben sich aus der Mod-1009-Rechnung in Charakteristik null.

**Hergeleitet.** Schreibe \(c\) für gelöschte Kerne, \(f\) für vollständig gelöschte Paare und \(s\) für einzeln gelöschte Paarhälften. Löscht man \(d=c+2f+s\) Produkte und fügt \(d-1\) neue hinzu, kann \(H_2\) höchstens \(297-(c+f)+(d-1)\) Dimensionen erreichen; die 297 komprimierten Zeilen von \(H_2\) waren unabhängig. Sei \(h\) der Rangverlust des *beibehaltenen* \(H_1\). Dann ist die neue zweite Differenz höchstens \(17+f+s+2h\), nötig sind 20. Wenn \(f=0\), sind die Ausgabekoeffizienten der entfernten Produkte unabhängig; daraus folgt separat kein Sparen (siehe unten). Für \(d\le3\) und \(f>0\) liegt die Obergrenze unter 20. Für \(d=4\) kann nur der Fall \(c=2,f=1,s=0,h=1\) übrig bleiben: Der Fall \(c=0,f=1,s=2\) scheitert an unabhängigen entfernten Ausgabekoeffizienten (die Differenz im vollständigen Paar hat einen nichtnullen Kernanteil). Die 36 gefundenen Dreier im komprimierten \(H_1\) stimmen mit den 36 Ergänzungsbasiskoordinaten überein, deren Ausgabedifferenz genau zwei Kernkoordinaten berührt: 27 umgeleitete und neun gewöhnliche Sterne. Bei diesen 36 sind die vier linken und die vier rechten Faktoren in der Rechnung jeweils unabhängig. Mit eingefrorenem übrigen Output ist folglich kein 4→3 möglich: Im Spann der vier Produktmatrizen sind wegen dieser beidseitigen Unabhängigkeit nur die vier Koordinatenlinien vom Rang eins, und keine liegt in der verlangten dreidimensionalen Hyperebene mit vier Nichtnullkoeffizienten.

**Hergeleitet.** Das Ausgaberang-Argument gilt auch bei freier Rekombination. Die 486 alten Produktformen sind unabhängig. Schneide den Spann der beibehaltenen Produkte heraus. Dann ist der Rang der in diesem Quotienten zu erzeugenden Matrixmultiplikationsformen genau der Rang der Ausgabekoeffizienten der entfernten Produkte. Er ist eine Untergrenze für die Zahl neuer Produkte, auch für Produkte außerhalb des alten Spanns.

## 3. Vollständiger Test des Produktraums über 𝔽₃

**Hergeleitet.** Bezeichne den alten Produktraum mit \(P\subset K^6\otimes K^{198}\), die 297-dimensionalen Ausgabescheiben der Matrixmultiplikation mit \(M\subseteq P\), und den Spann der alten Produkte mit linker Richtung \([a]\) mit \(P_a\). Für die gewählte Realisierung über 𝔽₃ gilt \(b=2,t=1\). Für jedes \([a]\) berechne ich den Faserraum \(P\cap(a\otimes K^{198})\). Dazu werden die Koeffizienten \(w\) der 486 alten Produkte als Unbekannte verwendet. Wähle eine Nichtnullkoordinate \(a_j\) und setze für die sechs Zeilen \(R_i(w)\) der \(6\times198\)-Produktmatrix die Gleichungen
\[
a_j R_i(w)-a_i R_j(w)=0 \qquad(i\ne j).
\]
Da die Produktliste unabhängig ist, ist die Kerndimension genau die Faserdimension. Die Rechnung ist vollständig: 351 normalisierte Richtungen mit nichtnuller erster Dreiergruppe und 13 mit erster Dreiergruppe null. Die Implementierung verarbeitet die Gleichungen der ersten Dreiergruppe zuerst und rechnet anschließend auf dem Zwischenkern weiter.

**Gerechnet.** Es gibt 63 vorhandene Richtungen. In jeder hat die Faser exakt die Dimension der Anzahl alter Produkte dieser Richtung; in allen übrigen 301 Richtungen ist sie null. Da \(P_a\) in der jeweiligen Faser liegt und die alten Produkte unabhängig sind, folgt \(P\cap(a\otimes K^{198})=P_a\) für alle 364 Richtungen. Insbesondere gibt es keine bloß übersehene zusätzliche Rang-eins-Kombination in einer schon bekannten Richtung. Die zusätzlich gerechneten Fünfer geben 48 neue Abhängigkeitsträger mit genau fünf Produkten aus jeweils einem kompletten Paar und drei Kernprodukten. Bei 24 ist der Rang-eins-Beitrag in ihrem Quotienten null, bei 24 ist er eins statt der nötigen vier. Die globale Faseraussage macht diese Einzeltests entbehrlich.

**Hergeleitet (blockweise voller Ausgaberang).** In der Ausgabebasis aus den \(Q_i\) und den Sternbasismatrizen ist der Koeffizientenvektor eines Kernprodukts \(e_i\). Für \(\sigma_j\) ist er \(e_j\) in der Sternkomponente; für \(\tau_j\) ist er dort ebenfalls \(e_j\), mit zusätzlichem Kernanteil aus der in Satz A ausgeschriebenen Eckenrekombination. Die beiden linken Faktoren eines Paars sind nicht proportional (alle drei Paare der linken Farbtabelle sind unabhängig). Daher trifft ein einzelner Richtungsblock jedes Paar höchstens einmal. Innerhalb des Blocks sind folglich sämtliche Ausgabekoeffizienten unabhängig: erst Projektion auf die verschiedenen Sternkoordinaten, danach auf die verbleibenden Kernkoordinaten. Gleichwertig: Die Projektion von \(M\) auf jede Komponente \(P_a\) in \(P=\bigoplus_a P_a\) ist surjektiv.

**Hergeleitet (globale Folgerung).** Jedes in \(P\) liegende nichtnullte Rang-eins-Produkt gehört zu genau einem \(P_a\). Eine aus solchen Produkten erzeugte Teilmenge, deren Spann \(M\) enthält, muss daher jede Komponente \(P_a\) vollständig erzeugen. Das verlangt insgesamt mindestens \(\sum_a \dim P_a=486\) Produkte. Das Argument gilt auch dann, wenn kein einziges altes Produkt festgehalten und der gesamte Output neu bestimmt wird. Zusätzlich: Eine kürzere Zerlegung kann nicht genau ein Produkt außerhalb von \(P\) haben. Modulo \(P\) wäre sein Koeffizient in jeder Ausgabescheibe null. Mindestens zwei außerhalb liegende Produkte und eine Abhängigkeit ihrer Klassen modulo \(P\) sind somit notwendig.

**Offen.** Kein Beweis \(R_{\mathbb F_3}(\langle3,2,99\rangle)\ge486\), keine Übertragung auf \(\overline{\mathbb F}_3\), \(\mathbb Q\) oder andere Realisierungen. Der relevante nächste Konstruktionsfilter ist eine gekoppelte Änderung außerhalb von \(P\), nicht eine weitere Umsortierung darin. Gegenlesereihenfolge: (1) Vervollständigungsbasis und Farben, (2) die 364 Faserkerne, (3) voller Ausgaberang pro Richtungsblock. Der Faser- und Blockschluss ist unabhängig von Astras neuer Ungleichung.

[main]: https://github.com/Justus42/matmul-rank-n2m/tree/c662b6f5beb40df1598a91e062a5ebadb31272ae
[astra]: https://github.com/Justus42/matmul-rank-n2m/pull/1622
[end]: https://github.com/Justus42/matmul-rank-n2m/blob/c662b6f5beb40df1598a91e062a5ebadb31272ae/lean/YangBounds/KernsatzEnd.lean
[B]: https://github.com/Justus42/matmul-rank-n2m/blob/c662b6f5beb40df1598a91e062a5ebadb31272ae/lean/YangBounds/KernsatzB.lean
[F]: https://github.com/Justus42/matmul-rank-n2m/blob/c662b6f5beb40df1598a91e062a5ebadb31272ae/lean/YangBounds/KernsatzF.lean
[A]: https://github.com/Justus42/matmul-rank-n2m/blob/c662b6f5beb40df1598a91e062a5ebadb31272ae/lean/YangBounds/KernsatzAlgebra.lean

## Anhang: Prüfer (Node.js)

**Gerechnet.** Den folgenden Block als check486.js speichern und vom Wurzelverzeichnis des genannten Repo-Commits mit „node check486.js lean/YangBounds/KernsatzEnd.lean“ starten. Keine Abhängigkeiten außer Node.js und der angegebenen Lean-Quelldatei; Lean selbst wird nicht ausgeführt. Die Zahlen werden mit modularer Ganzzahlarithmetik berechnet. Der Faserlauf kann deutlich länger dauern als der Mod-1009-Teil.

```js
'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const lean = fs.readFileSync(process.argv[2] || 'lean/YangBounds/KernsatzEnd.lean','utf8');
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
let star=pts.slice(), col=Array.from({length:9},(_,i)=>Math.floor(i/3));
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
 let E=echelon(99),k=col[j],a=star[j],S=[],basis=[];
 for(let [i,v] of T.entries())if(v.ids[k]===j){
 let [r,s]=B[i], d=k===0?s:k===1?r:r.map((x,h)=>mod(x-s[h]));
 S.push([i,d]);
 if(E.add(d)){basis.push(d);jins++;a1.add(vout(a,d));for(let [u,w] of [[U1[k],V1[k]],[U2[k],V2[k]]]){L.push(u.map(x=>a.map(y=>mod(x*y))));B.push(w.map(x=>d.map(y=>mod(x*y))));}}}
 let e=echelon(99+basis.length);basis.forEach((v,i)=>e.add(v.concat(basis.map((_,j)=>Number(j===i)))));
 let spans=basis.map(()=>[]), coeff=basis.map(()=>[]);
 for(let [i,r] of S){let v=r.concat(basis.map(()=>0));for(let j=0;j<99;j++)if(v[j]){let c=v[j];if(!e.bas[j])throw Error('span');for(let k=j;k<v.length;k++)v[k]=mod(v[k]-c*e.bas[j][k]);}for(let j=0;j<basis.length;j++)if(v[j+99]){spans[j].push(i);coeff[j].push(mod(-v[j+99]));}}
 for(let i=0;i<spans.length;i++)byJ.push({j,pair:byJ.length,sp:spans[i],coeff:coeff[i]});
}
return {L,B,byJ,a1:a1.rank(),R:E.rank()};};
const audit = (P,b,t,z,x0=[1,2,4])=>{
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
let star=pts.slice(), col=Array.from({length:9},(_,i)=>Math.floor(i/3));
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
 let E=echelon(99),k=col[j],a=star[j],S=[],basis=[];
 for(let [i,v] of T.entries())if(v.ids[k]===j){
 let [r,s]=B[i], d=k===0?s:k===1?r:r.map((x,h)=>mod(x-s[h]));
 S.push([i,d]);
 if(E.add(d)){basis.push(d);jins++;a1.add(vout(a,d));for(let [u,w] of [[U1[k],V1[k]],[U2[k],V2[k]]]){L.push(u.map(x=>a.map(y=>mod(x*y))));B.push(w.map(x=>d.map(y=>mod(x*y))));}}}
 let e=echelon(99+basis.length);basis.forEach((v,i)=>e.add(v.concat(basis.map((_,j)=>Number(j===i)))));
 let spans=basis.map(()=>[]);
 for(let [i,r] of S){let v=r.concat(basis.map(()=>0));for(let j=0;j<99;j++)if(v[j]){let c=v[j];if(!e.bas[j])throw Error('span');for(let k=j;k<v.length;k++)v[k]=mod(v[k]-c*e.bas[j][k]);}for(let j=0;j<basis.length;j++)if(v[j+99])spans[j].push(i);}
 for(let i=0;i<spans.length;i++)byJ.push({j,pair:byJ.length,sp:spans[i]});
}
let dirs=L.map(([g,h])=>g.map((x,i)=>mod(x+z*h[i]))), norm=dirs.map(d=>dot(d,x0));if(norm.some(x=>!x))return {badNorm:true};
let ids2=[...Array(108).keys(),...Array.from({length:189},(_,i)=>108+2*i)];
const rows=ids2.map(i=>{let [r,s]=B[i],v=s.map((x,j)=>mod(x-z*r[j]));return vout(dirs[i],v)});
const Ee=echelon(297);for(let j=0;j<297;j++)Ee.add(rows.map(v=>v[j]));
let rel=[];for(let i=0;i<297;i++)if(!Ee.bas[i]){let v=Array(297).fill(0);v[i]=1;for(let j=i-1;j>=0;j--)if(Ee.bas[j]){let d=0;for(let k=j+1;k<297;k++)d+=Ee.bas[j][k]*v[k];v[j]=mod(-d)}rel.push(v)}
const keys=new Map(), zeros=[];let proj=[];for(let j=0;j<297;j++){let v=rel.map(x=>x[j]);let first=v.find(x=>x);if(!first)zeros.push(j);else{let u=inv(first);v=v.map(x=>mod(x*u));let k=v.join(',');let l=keys.get(k)??[];l.push(j);keys.set(k,l)}proj.push(v);}
let tripleCount=0,samples=[],types=[0,0,0,0];
for(let i=0;i<297;i++){let p=proj[i],c=p.findIndex(x=>x);let seen=new Map();
for(let j=i+1;j<297;j++){let v=proj[j].map((x,k)=>mod(x-proj[j][c]*p[k]));let first=v.find(x=>x);if(!first)throw Error('pair');let u=inv(first), key=v.map(x=>mod(x*u)).join(',');let js=seen.get(key)??[];tripleCount+=js.length;for(let j0 of js){types[Number(i<108)+Number(j0<108)+Number(j<108)]++;if(samples.length<10)samples.push([i,j0,j]);}js.push(j);seen.set(key,js)}}
const H=[echelon(99),echelon(297),echelon(594)];
for(let i=0;i<L.length;i++){let d=dirs[i],v=B[i][1].map((x,j)=>mod(x-z*B[i][0][j]));let sq=d.flatMap((x,j)=>d.slice(j).map(y=>mod(x*y)));H[0].add(v);H[1].add(vout(d,v));H[2].add(vout(sq,v));}
let supHist={},cand=[];for(let j of byJ){supHist[j.sp.length]=(supHist[j.sp.length]??0)+1;if(j.sp.length===2){let [a,b]=j.sp,c=108+j.pair, A=proj[a], C=proj[c], i=A.findIndex(x=>x);let v=proj[b].map((x,k)=>mod(x-proj[b][i]*A[k])), w=C.map((x,k)=>mod(x-C[i]*A[k]));let h=v.findIndex(x=>x), yes=w.every((x,k)=>mod(x*v[h]-w[h]*v[k])===0);let ls=echelon(6),rs=echelon(198), ii=[a,b,108+2*j.pair,109+2*j.pair];for(let i of ii){ls.add(L[i].flat());rs.add(B[i].flat());}cand.push({j:j.j,pair:j.pair,sp:j.sp,yes,L:ls.rank(),B:rs.rank()});}}
let full=echelon(1188);for(let i=0;i<486;i++)full.add(vout(L[i].flat(),B[i].flat()));const hh=H.map(H=>H.rank());return {P,b,t,z,terms:T.length,R:E.rank(),U:U.length,jins,total:L.length,A1:a1.rank(),H:hh,dd:hh[2]-2*hh[1]+hh[0],zeros,collisions:[...keys.values()].filter(x=>x.length>1),kdim:rel.length,tripleCount,types,samples,supHist,cand,productRank:full.rank(),completionRank:(()=>{let C=echelon(297);rows.slice(108).forEach(v=>C.add(v));return C.rank()})(),points:(new Set(ids2.map(i=>{let v=dirs[i],u=inv(v.find(x=>x));return v.map(x=>mod(x*u)).join(',')}))).size};};
const f3 = ()=>{
const A=assemble(3,2,1,1);
const N=486, nr=198, mod=x=>(x%3+3)%3;
const C=A.L.map((ls,i)=>{let l=ls.flat(),b=A.B[i].flat();return l.flatMap(x=>b.map(y=>mod(x*y)))});
function kernel(rows,n){const p=Array(n);let free=[];for(let v of rows){for(let j=0;j<n;j++){let c=v[j];if(!c)continue;if(!p[j]){if(c===2)for(let k=j;k<n;k++)v[k]=(2*v[k])%3;p[j]=v;break}let z=p[j];for(let k=j;k<n;k++)v[k]=(v[k]+(3-c)*z[k])%3;}}for(let i=0;i<n;i++)if(!p[i])free.push(i);
return free.map(i=>{let v=new Uint8Array(n);v[i]=1;for(let j=i-1;j>=0;j--)if(p[j]){let d=0;for(let k=j+1;k<=i;k++)d+=p[j][k]*v[k];v[j]=mod(-d)}return v});}
function eq(data, i,j,a){return Array.from({length:nr},(_,k)=>Uint8Array.from(data,v=>mod(v[i*nr+k]-a*v[j*nr+k])));}
function combo(v,data,size){let u=new Int32Array(size);for(let i=0;i<v.length;i++)if(v[i]){let w=data[i],c=v[i];for(let j=0;j<size;j++)u[j]+=c*w[j];}return Uint8Array.from(u,x=>x%3)}
const checkH=[];
const sign=j=>j<9?(Math.floor(j/3)===1?2:1):(Math.floor((j-9)/9)===1?2:1);
const S=A.byJ.map(h=>h.sp.map((i,k)=>[i,mod(-sign(h.j)*h.coeff[k])]).concat([[108+2*h.pair,2],[109+2*h.pair,1]]));
function add(t){let z=new Map();for(let [s,c] of t)for(let [i,h] of S[s])z.set(i,mod((z.get(i)??0)+c*h));let u=[...z].filter(([i,h])=>h).sort(([i],[j])=>i-j);if(u.length>6)return;checkH.push({t,inds:u.map(x=>x[0]),coef:u.map(x=>x[1]),got:[],points:0});}
for(let i=0;i<189;i++){add([[i,1]]);for(let j=i+1;j<189;j++)for(let s of [1,2]){add([[i,1],[j,s]]);}}
const old=new Map();const key=v=>{let first=v.find(Boolean);return v.map(x=>mod(x*first)).join('');};
for(let i=0;i<N;i++){let k=key(A.L[i].flat());let xs=old.get(k)??[];xs.push(i);old.set(k,xs);}
let extra={}, byPoint={};
function check(P,coef){let k=key(P), l=(old.get(k)??[]).length, diff=coef.length-l;extra[diff]=(extra[diff]??0)+1;byPoint[k]=[l,coef.length];for(let h of checkH){let proj=coef.map(c=>h.inds.map(i=>c[i]));let K=kernel([Uint8Array.from(proj,v=>mod(v.reduce((s,x,i)=>s+x*h.coef[i],0)))],proj.length);let added=0;for(let kv of K){let v=combo(kv,proj,h.inds.length);if(v.some(Boolean)){h.got.push(v);added++;}}if(added)h.points++;}}
let stats={}, pd=(v)=>v.findIndex(x=>x);
for(let f=0;f<27;f++){let x=[f%3,Math.floor(f/3)%3,Math.floor(f/9)];let p=pd(x);if(p<0||x[p]!==1)continue;let rows=[];for(let i=0;i<3;i++)if(i!==p)rows.push(...eq(C,i,p,x[i]));let k=kernel(rows,N), D=k.map(v=>combo(v,C,6*nr));stats[k.length]=(stats[k.length]??0)+1;
 for(let f2=0;f2<27;f2++){let y=[f2%3,Math.floor(f2/3)%3,Math.floor(f2/9)], rr=[];for(let i=0;i<3;i++)rr.push(...eq(D,i+3,p,y[i]));let l=kernel(rr,k.length);if(l.length)check(x.concat(y),l.map(v=>combo(v,k,N)));}}
const zero=kernel(Array.from({length:3*nr},(_,i)=>Uint8Array.from(C,v=>v[i])),N), Dz=zero.map(v=>combo(v,C,6*nr));
for(let f=0;f<27;f++){let y=[f%3,Math.floor(f/3)%3,Math.floor(f/9)];let p=pd(y);if(p<0||y[p]!==1)continue;let rows=[];for(let i=0;i<3;i++)if(i!==p)rows.push(...eq(Dz,i+3,p+3,y[i]));let l=kernel(rows,zero.length);if(l.length)check([0,0,0].concat(y),l.map(v=>combo(v,zero,N)));}
let fullrank=N-kernel(Array.from({length:6*nr},(_,i)=>Uint8Array.from(C,v=>v[i])),N).length;
let counts={},success=[],newStats={};for(let h of checkH){let rank=h.inds.length-kernel(h.got,h.inds.length).length;let z=[h.inds.length,h.t.length,rank].join();counts[z]=(counts[z]??0)+1;if(rank===h.inds.length-1)success.push({t:h.t,inds:h.inds});}for(let [k,[l,d]] of Object.entries(byPoint))if(d>l)newStats[k]=[l,d];return {stats,fullrank,counts,extra,oldPoints:old.size,newStats,success};};
const r = audit(1009,2,3,7,[19,97,103]);
assert.deepEqual(r.H,[99,189,297]);
assert.deepEqual([r.terms,r.U,r.R,r.jins,r.A1,r.productRank],[108,99,117,189,297,486]);
assert.deepEqual(r.zeros,[]); assert.deepEqual(r.collisions,[]);
assert.deepEqual(r.types,[0,0,36,0]);
assert.equal(r.cand.length,36); assert.ok(r.cand.every(x=>x.yes&&x.L===4&&x.B===4));
console.log('Mod 1009:', JSON.stringify(r));
const q = f3();
assert.equal(q.fullrank,486); assert.equal(q.oldPoints,63);
assert.deepEqual(q.extra,{'0':63}); assert.deepEqual(q.newStats,{}); assert.deepEqual(q.success,[]);
console.log('F3:',JSON.stringify(q));
```


## Nachrechnung (Begleitchat)

**gerechnet.** Das Skript aus dem Anhang lief am 18.12. gegen `lean/YangBounds/KernsatzEnd.lean` bei Commit c662b6f, unter Node 22, in etwa 7 Sekunden. Alle Prüfungen (`assert`) bestanden:
- modulo 1009: H = (99, 189, 297), zweite Differenz 18, Produktrang 486, 36 Dreier vom Typ (2 Kern, 1 Paar);
- über F₃: voller Rang 486, genau 63 alte Richtungen, keine neue Richtung, keine Kürzung im Kandidatenfilter.

Die zweite Differenz 18 ist genau 2k für k = 5 · 99 − 486 = 9. Der 486er sättigt damit Astras Ungleichung aus `openrouter/astra-32m-obere-steigung.md` §2.
