Außerhalb der Stufen, kein Status.

# 481/98: Ein einzelner Ausnahmeterm reicht im F108-Netz nicht

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Bei \(T=18,n=107,j=187,d=26,\sigma=h=b=0\) mit genau einem Ausnahmeterm müssen alle zusätzlichen Gewichtsräume bereits von den 52 gewöhnlichen Umleitungen ausgeschöpft werden. | hergeleitet | Keine Aussage bei geändertem Gewichtsbudget. |
| **(a) Ein alter und zwei zusätzliche Sterne**: Der Term kann kein nichtnulltes Gewicht haben. | hergeleitet; Inzidenzen exakt gerechnet | Andere Netze oder mehr als ein Ausnahmeterm nicht ausgeschlossen. |
| **(b) Drei zusätzliche Sterne**: Derselbe Schnitt zweier verschiedenfarbiger Gewichtsräume schließt den Term aus. | hergeleitet | Wie (a). |
| **(c) Drei alte Sterne** außerhalb der 54 reinen Terme: Der Term liefert modulo den reinen Normalenspalten keinen neuen Rang. | hergeleitet | Keine Aussage über andere Vervollständigungsmethoden. |
| Die Spannbedingung (3) und voller Normalenrang \(214\) sind in diesem Ein-Ausnahme-Modell nicht gleichzeitig erreichbar. | hergeleitet relativ zu Astras §3 und Modell | Kein allgemeiner Ausschluss eines 481ers bei Breite 98. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main bei 91db79a510c5e9e712088cd8a38f582bef539fc9][main], nach Merge [#1633][pr]. Gelesen: [Auftrag][auftrag], [Astra §§1–5, 8][astra], [Produktraum][prod], [Außenraum][auss] und [F108 in KernsatzEnd.lean][f108]. Keine Repo-Änderung. Ich benutze die Zielwerte und den Normalenrangtest als Eingänge. Keine Gegenlesung der allgemeinen Schranke für andere Dreiecksnetze; der folgende Gleichheitszwang ist auf das F108-Neun-Punkte-Netz spezialisiert.

## 1. Modell und Ausschöpfung

**Übernommen (Quelle: Astra §§1–4, 8.3–8.4).** Die neun alten Sterne sind die Punkte eines treuen 3-Netzes, drei je Farbe. Je zwei alte Punkte verschiedener Farbe bestimmen eine der neun Netzgeraden. Das zu Atom \(t\) gehörige Set \(P_t\) sind die sechs alten Punkte außerhalb seines fehlenden, nichtkollinearen Dreiertripels. Es gibt genau die 18 F108-Atome, und die 54 reinen Seitenterme mit Gewichten \(e_t\) bleiben vorhanden. Für jeden Term muss jede nichtnullte Atomkoordinate sämtliche alten Sterne des Terms in \(P_t\) haben. Ein Term hat pro Farbe einen Stern, drei geometrisch verschiedene kollineare Punkte und zwei Normalenspalten. Zusätzliche Sterne dürfen geometrisch zusammenfallen, sofern sie nicht im selben Term verwendet werden. Unter \(b=0\) misst der Gewichtsoperator sämtliche lokalen Normalenbedingungen. Unter \(h=0\) verlangt die Spannbedingung nach Astra §3.2 einen injektiven Normalenoperator.

**Hergeleitet.** Angenommen, mit genau einem Ausnahmeterm wäre dieser Operator injektiv. Für einen zusätzlichen Stern \(v\) von Farbe \(k\) und eine Gerade \(L\) sei \(W_{v,L}\) der Spann der Gewichte der gewöhnlichen Terme an \(v\) auf \(L\). Setze \(W_v^{\rm ord}=\sum_L W_{v,L}\) und \(W_v\) als Gewichtsraum aller Terme an \(v\). Bei gewöhnlichen Termen auf \(L\) sind beide alten Endpunkte durch \(L,k\) bestimmt. Ihre Gruppenspalten hängen von zwei frei summierbaren Gewichtsvektoren in \(W_{v,L}\) ab und liefern höchstens \(2\dim W_{v,L}\) Dimensionen.

**Hergeleitet.** Eine feste Atomkoordinate kann an einem zusätzlichen Stern gewöhnlich auf höchstens zwei verschiedenen Geraden auftreten. Denn \(P_t\) enthält pro anderer Farbe zwei alte Punkte, und zwei verschiedene Geraden durch \(v\) können keinen dieser alten Endpunkte teilen: Sonst wäre er mit \(v\) identisch, was der Termdefinition widerspricht. Wähle eine Informationsmenge \(I_v\) von Atomkoordinaten, die auf \(W_v^{\rm ord}\) bijektiv auf den Koordinatenraum abbildet. Für jede Gerade zählt man höchstens die auf \(W_{v,L}\) aktiven Koordinaten aus \(I_v\). Insgesamt
\[
214
\le108+2\sum_{v,L}\dim W_{v,L}+2
\le108+4\sum_v\dim W_v^{\rm ord}+2
\le108+4\cdot26+2=214 .
\]
Alle Schritte sind daher Gleichheiten. Insbesondere \(W_v^{\rm ord}=W_v\) für jeden zusätzlichen Stern. Kein neuer Stern kann die Ausnahme mit einer Gewichtsdimension versorgen, die nicht schon von gewöhnlichen Termen getragen wird.

**Hergeleitet (die entscheidende Gleichheit).** Unter der Projektion auf \(I_v\) ist \(W_{v,L}\) nun der *volle* Koordinatenteilraum auf seinen dort aktiven Koordinaten. Jede Koordinate aus \(I_v\) kommt auf genau zwei Geraden vor. Der eindeutige Rücklift eines Standardbasisvektors liegt folglich in den beiden zugehörigen \(W_{v,L}\) und \(W_{v,M}\). Diese Rücklifte bilden eine Basis von \(W_v\). Hier wird weder \(\dim W_v=1\) vorausgesetzt noch eine vorab gegebene Paarzerlegung.

**Hergeleitet.** Kein \(W_{v,L}\) darf einen Nichtnullvektor \(w\) enthalten, der nur solche Atome trägt, für die \(L\) eine reine Seite ist. Sonst wähle in der Gruppe auf \(L\) aggregierte Koeffizienten \(w,-w,0\) an den zwei alten Sternen und am zusätzlichen Stern. Das geht, weil die Gewichte der Gruppe \(W_{v,L}\) aufspannen und die Koeffizienten eines Terms nur Summe null haben müssen. Das resultierende Normalenbild liegt im Spann der reinen Terme: Für jedes Atom im Träger transportiert sein reiner Seitenterm dieselbe Normale zwischen denselben alten Sternen. Das ergibt eine nichttriviale Abhängigkeit zwischen gewöhnlichen und reinen Spalten. Insbesondere muss jeder oben konstruierte Rücklift auf **beiden** Geraden wenigstens eine nichtreine Atomkomponente haben.

## 2. Die erzwungene farbige Paarung

**Hergeleitet.** Fixiere ein Paar verschiedener Geraden \(L,M\) desselben neuen Sterns der Farbe \(k\), für das ein solcher Rücklift existiert. Die beiden alten Endpunkte einer gegebenen anderen Farbe sind verschieden. Jedes Atom im Träger hat daher in dieser Farbe als fehlenden Punkt den jeweils verbleibenden dritten. Mit den zwei fehlenden Punkten der beiden anderen Farben fest gibt es genau zwei nichtkollineare fehlende Tripel. Nenne diese zwei Atome \(t,t'\); sie unterscheiden sich nur bei der fehlenden Koordinate der Farbe \(k\).

**Hergeleitet.** Aus den je zwei verbleibenden alten Punkten der beiden anderen Farben kann man die Endpunkte auf genau zwei Weisen zu Geradenpaaren verbinden. In den zyklischen Z3-Indizes des Netzes haben die beiden dritten Punkte der Farbe \(k\) entweder denselben Index, oder zwei verschiedene Indizes. Genau eine der beiden Paarungen hat denselben Index, und zwar den Index des kollinearen *fehlenden* Tripels (das keines der beiden Atome ist). Auf diesen beiden Geraden sind beide Atome rein. Die andere Paarung benutzt als dritte Punkte gerade die beiden fehlenden \(k\)-Punkte von \(t,t'\). Dort ist je ein Atom rein und das andere nichtrein, mit vertauschten Rollen. Dies lässt sich aus der Netzgleichung \(i_C=i_A+i_B\) ablesen und wird im Anhang für alle Farben vollständig aufgezählt.

**Hergeleitet.** Die Bedingung aus §1 erzwingt die zweite Paarung und beide Atomkoeffizienten \(\ne0\). Damit liegt jeder Rücklift auf einem festen Supportpaar \(\{t,t'\}\), und dieses Paar erzwingt genau zwei bestimmte Geraden, also genau einen geometrischen Schnittpunkt \(p_v\). Für eine feste Farbe bilden diese neun Supportpaare ein Matching der 18 Atome. Ein Vektor in \(W_v\) hat daher einen Träger, der unter dem zugehörigen Partner involutionsstabil ist. Insbesondere kann man bei festem \(v\) nicht durch eine Linearkombination ein halbes Paar übrig lassen: Die Paarträger sind disjunkt; auch zwei unabhängige Rücklifte desselben Paars sind ausgeschlossen, da eine Linearkombination dann eine der beiden auf einer Seite nötigen nichtreinen Komponenten verlieren würde.

## 3. Zwei Farben können kein Gewicht teilen

**Hergeleitet.** Nehme an, \(0\ne w\in W_v\cap W_{v'}\) für zusätzliche Sterne verschiedener Farben \(k,k'\). Sein Träger ist unter beiden Partnerabbildungen abgeschlossen. Diese Partner erhalten den fehlenden Index \(a\) der dritten Farbe \(\ell\). Bei festem \(a\) liegen genau sechs nichtkollineare Tripel vor. Die zwei Matchings bilden darauf einen Sechszyklus: Beide sind fixpunktfrei, und kein Paar kann zu beiden gehören, da die beiden erlaubten Koordinatenwechsel verschieden sind. In einer 2-regulären alternierenden Vereinigung auf sechs Ecken ist damit nur ein Sechszyklus möglich. Ein nichtleerer Trägeranteil muss alle sechs Atome enthalten.

**Gerechnet.** Die drei Paare der Farbe \(k\) in diesem Sechszyklus besitzen zusammen **sechs verschiedene erzwungene Netzgeraden**. Es sind genau die drei durch den einen alten Punkt der Farbe \(\ell\) ungleich \(a\) und die drei durch den anderen. Das Prüfschema bestätigt dies für alle 18 geordneten Farbkombinationen und fehlenden Indizes. Die beiden Büschel haben verschiedene Mittelpunkte, da die Realisierung treu ist. Die sechs Geraden können folglich nicht an demselben \(v\) liegen. (Diese Aussage ist rein kombinatorisch, nicht abhängig von einem Stichprobenkörper.) Dies widerspricht der Anwesenheit der drei Paarträger in \(W_v\). Also
\[
W_v\cap W_{v'}=0
\qquad\text{bei verschiedenen Farben.}
\]

**Hergeleitet (Abbruch).** Sowohl Typ (a) als auch Typ (b) besitzt zwei zusätzliche Sterne verschiedener Farbe. Sein Gewicht liegt in beiden vollen Gewichtsräumen und ist damit null. Ein Nullgewicht ergibt bei \(b=0\) zwei Nullspalten und ist mit Rang 214 unvereinbar. Auch ein dritter Typ aus drei alten Sternen hilft nicht: Die drei alten Punkte sind die auf einer Netzgeraden liegenden Punkte; für jedes Atom im Gewichtsträger ist sie eine reine Seite. Beide Normalenspalten liegen im Spann der 54 reinen Terme. Das schließt die Ein-Ausnahme-Variante aus, ohne eine rechte Basis konstruieren oder Brent nachrechnen zu müssen.

**Offen.** Der Beweis nutzt exakt 52 gewöhnliche Terme und die Ausschöpfung von \(d=26\) bei \(b=h=\sigma=0\); er schließt nicht mehrere Ausnahmeterme aus, die gewöhnliche Kapazität zurücklassen, oder ein anderes Netz mit anderen alten Gewichtsräumen. Er sagt nichts über eine allgemeine Untergrenze für ⟨3,2,98⟩. Falls 481/98 das nächste Ziel bleibt, wäre ein verändertes Netz bzw. ein gemeinsamer Umbau mit mehr als einer Ausnahme der richtige Prüfpunkt, nicht das erneute Anordnen einer einzigen Ausnahme im alten Gerüst.

[main]: https://github.com/Justus42/matmul-rank-n2m/tree/91db79a510c5e9e712088cd8a38f582bef539fc9
[pr]: https://github.com/Justus42/matmul-rank-n2m/pull/1633
[auftrag]: https://github.com/Justus42/matmul-rank-n2m/blob/91db79a510c5e9e712088cd8a38f582bef539fc9/erkundung/moonshots/auftrag-chatgpt-ausnahmeterm-481-98.md
[astra]: https://github.com/Justus42/matmul-rank-n2m/blob/91db79a510c5e9e712088cd8a38f582bef539fc9/erkundung/moonshots/openrouter/astra-32m-dichte-netze.md
[prod]: https://github.com/Justus42/matmul-rank-n2m/blob/91db79a510c5e9e712088cd8a38f582bef539fc9/erkundung/moonshots/chatgpt-486er-produktraum.md
[auss]: https://github.com/Justus42/matmul-rank-n2m/blob/91db79a510c5e9e712088cd8a38f582bef539fc9/erkundung/moonshots/chatgpt-486er-aussenraum.md
[f108]: https://github.com/Justus42/matmul-rank-n2m/blob/91db79a510c5e9e712088cd8a38f582bef539fc9/lean/YangBounds/KernsatzEnd.lean

## Anhang: Inzidenzprüfer

**Gerechnet.** Block als check481.js speichern; Aufruf auf gepinntem Repo-Stand: „node check481.js lean/YangBounds/KernsatzEnd.lean“. Der Prüfer testet die 27 Paare gegen Lean, alle 18 Nichtkonkurrenzfälle und alle neun Sechszyklen. Unabhängig von Koeffizientenspezialisierungen; kein Lean erforderlich. Der Prüfer ist erfolgreich gelaufen.

```js
'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const lean = fs.readFileSync(process.argv[2] || 'lean/YangBounds/KernsatzEnd.lean','utf8');
const f = lean.split('def F108 :')[1].split('  redir_eq')[0];
const tri = [...f.split('  valid')[0].matchAll(/\.inl \((\d), (\d), (\d)\)/g)].map(m=>m.slice(1).map(Number));
const red = [...f.split('  red :=')[1].split('  line :=')[0].matchAll(/!\[(\d+), (\d+)\]/g)].map(m=>m.slice(1).map(Number));
const lines = [...f.split('  line :=')[1].matchAll(/!\[\((\d), (\d)\), \((\d), (\d)\)\]/g)].map(m=>[3*Number(m[1])+Number(m[2]),3*Number(m[3])+Number(m[4])]);
const K = [0,1,2], N = [...Array(9).keys()];
function at(i){return [Math.floor(i/3),(i%3-Math.floor(i/3)+3)%3,i%3];}
function label(p){return p.slice().sort((a,b)=>a-b).join(',');}
function isPure(t,l){return K.every(k=>tri[t][k]!==at(l)[k]);}
assert.equal(tri.length,18);
assert.equal(new Set(tri.map(t=>t.join(','))).size,18);
assert(tri.every(t=>!N.some(l=>at(l).every((a,i)=>a===t[i]))));
assert.equal(red.length,27);
const slots=K.map(()=>new Map()), eliminated=[0,0,0], eligible=[0,0,0];
for(let k of K)for(let l of N)for(let m of N)if(l<m){
 const c=K.filter(j=>k!==j);
 if(c.some(j=>at(l)[j]===at(m)[j]))continue;
 const ts=tri.flatMap((t,i)=>c.every(j=>t[j]!==at(l)[j]&&t[j]!==at(m)[j])?[i]:[]);
 assert.equal(ts.length,2);
 const useful=[l,m].map(x=>ts.filter(t=>!isPure(t,x)));
 if(useful.some(x=>x.length===0)){
  assert(useful.every(x=>x.length===0));
  assert.equal(at(l)[k],at(m)[k]);
  eliminated[k]++;continue;
 }
 assert.deepEqual(useful.map(x=>x.length),[1,1]);
 assert.notEqual(useful[0][0],useful[1][0]);
 assert(!slots[k].has(label(ts)));
 slots[k].set(label(ts),[l,m]);eligible[k]++;
}
assert.deepEqual(eliminated,[9,9,9]);
assert.deepEqual(eligible,[9,9,9]);
for(let i=0;i<27;i++)assert.equal(label(slots[Math.floor(i/9)].get(label(red[i]))),label(lines[i]));
console.log('Paarung: zugelassen',eligible,'beide Seiten rein',eliminated);
let checks=0;
for(let k of K)for(let j of K)if(k!==j)for(let a of K){
 const E=[...slots[k]].filter(([e])=>tri[e.split(',').map(Number)[0]][j]===a);
 assert.equal(E.length,3);
 const U=new Set(E.flatMap(([,l])=>l));assert.equal(U.size,6);
 const expect=N.filter(l=>at(l)[j]!==a);
 assert.equal(label([...U]),label(expect));
 checks++;
}
console.log('Konkurrierende Sechserbüschel ausgeschlossen:',checks);
let cycles=0;
for(let k of K)for(let l of K)if(k<l){
 let mate=[k,l].map(x=>new Map([...slots[x].keys()].flatMap(e=>{let [a,b]=e.split(',').map(Number);return [[a,b],[b,a]]})));
 const j=K.find(x=>x!==k&&x!==l);
 for(let a of K){
  let G=tri.flatMap((t,i)=>t[j]===a?[i]:[]);assert.equal(G.length,6);
  let U=[G[0]],seen=new Set(U);
  for(let t of U)for(let m of mate){let v=m.get(t);assert(G.includes(v));if(!seen.has(v)){seen.add(v);U.push(v);}}
  assert.equal(seen.size,6);cycles++;
 }
}
console.log('Zweifarbige Sechszyklen:',cycles);
```


## Nachrechnung (Begleitchat)

**gerechnet.** `check481.js` aus dem Anhang lief am 18.12. unverändert gegen `lean/YangBounds/KernsatzEnd.lean` bei Commit 91db79a, unter Node 22. Alle Prüfungen (`assert`) wurden bestanden. Ausgabe: Paarung zugelassen [9, 9, 9], beide Seiten rein [9, 9, 9]; 18 konkurrierende Sechserbüschel ausgeschlossen; 9 zweifarbige Sechszyklen. Die Herleitung in §§1–3 ist nicht gegengelesen.
