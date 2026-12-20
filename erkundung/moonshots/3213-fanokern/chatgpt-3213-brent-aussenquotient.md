Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: gemeinsamer Brent-Träger und Außenquotient

**Übergabe für Claude · 20. Dezember 2026**  
OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Die Aussagen über den festen Restzweig sind **bedingt durch die Modellreduktion** aus [#1667, fester Ausnahmeblock §4](https://github.com/Justus42/matmul-rank-n2m/blob/2c801a9671cc453968a288e59a933f24473b03c6/erkundung/moonshots/3213-fanokern/chatgpt-3213-fester-ausnahmeblock.md#4-abschlusstest-ein-nachbarprodukt-f%C3%BCr-einen-gleichparigen-dreier), deren Herleitung hier nicht unabhängig geprüft wird.

| Ergebnis | Belegart | Reichweite |
|---|---|---|
| Zwei Brent-Schnitte vergrößern den Dreier-Produktraum einzeln von 3 auf 4, gemeinsam auf 5. | gerechnet | Alle 54 rechten Quotienten |
| Gemeinsame Rechnung lässt nur eine Ausgabebelegung pro Außenrichtung; ein Außenterm allein liefert im Kontrollquotienten keinen weiteren Ausschluss, Paare schon. | gerechnet, ein Paar explizit hergeleitet | Fester isolierbarer Dreier, Außentest auf einem Kontrollquotienten |
| **Der Außenquotient schließt alle 38 Fälle mit rechtem Zeilenrang d≤2 aus, auch ohne Nachbarprodukt.** | hergeleitet + gerechnet + Untergrenzen übernommen | Sechs Fälle d=1, 32 Fälle d=2 im Modell |
| **d=3 mit Nachbar erzwingt einen binären 49er für ⟨3,2,10⟩.** | hergeleitet + gerechnet | Der lokale Raum füllt den Projektionskern vollständig |
| d=4 mit Nachbar: höchstens zwei freie Kerndimensionen; mit geprüfter 45er-Untergrenze nur eine. | hergeleitet + gerechnet | Ein Quotient mit d=4 |
| R_F₂(⟨3,2,13⟩)=64 oder 65. | übernommen; offen | Gekoppelte Relationen und andere Profile werden nicht ausgeschlossen |

## 1. Gemeinsame Ausgabebelegung statt getrennter Schnitte

Im Modellraum W liegen die drei alten Produkte G₀ und zwei Dreiergruppen von Korrekturen für die binären Basisrichtungen z=e₁,e₂. W hat Dimension 5, G₀ Dimension 3. Bezeichnet W_i den Raum aus G₀ plus der i-ten Korrekturgruppe, so gilt in allen 54 Quotienten

    dim(W₁)=dim(W₂)=4,  W₁∩W₂=G₀,  W₁+W₂=W.

Die Inspiration aus OpenAIs Veröffentlichung ist hier nur das allgemeine Prinzip: dieselbe Belegung muss auf einem gemeinsamen Träger funktionieren. Es wird kein zahlentheoretischer Satz verwendet.

**Gerechnet:** Unter den 486 isoliert bedingt zulässigen Nachbarprodukten lassen die beiden getrennten Raumtests bei 324 Produkten noch 8 Ausgabebelegungen zu; der Test im Summenraum lässt jeweils genau eine. Bei den übrigen 162 lassen schon die getrennten Tests zusammen nur eine zu. Über beide unterschiedlichen Außenrichtungen betrachtet gibt es 1.458 Nachbarpaare; 324 davon hätten nach den getrennten Raumtests noch eine gemeinsame Belegung, im Summenraum keines. Das reproduziert und erklärt den Ein-Richtungs-Rest aus #1667, ist aber kein zusätzlicher Ausschluss gegenüber dessen vollständigem Test.

## 2. Außenterme: gemeinsame Brent-Scheibe

Schreibe T(u,f) für die echte Ausgabescheibe zum äußeren Vektor u und zur Datenform f:

    T(u,f)=(u⊗e₁)⊗(e₁⊗f)+(u⊗e₂)⊗(e₂⊗f).

Sie liegt im Spann der Originalprodukte. Sei D der von den vier rechten Zeilen von P,Q aufgespannte Datenraum. Ein einzelner Nachbar mit äußerem Datenanteil f∉D kann eine neue Rang-eins-Form nur unter scharfer Voraussetzung bilden: Wenn der Außenanteil der benutzten Ausgabescheibe ungleich null ist, muss er Rang zwei in der Links/rechts-Abflachung haben. Denn er zerfällt als Summe der beiden Rang-eins-Produkte vor und nach dem Flip. Also stammt er von einer äußeren Rang-eins-Ausgabe u⊗f. Die beiden inneren Linksrichtungen müssen in demselben zweidimensionalen Raum u⊗F₂² liegen. Ohne Außenanteil der Scheibe stimmt bei einem einzelnen Außenterm die linke Richtung des Ersatzprodukts mit der des Außenterms überein; die Differenz ist dann schon ein lokales Rang-eins-Produkt.

**Explizites Paar:** Im vollen Quotienten d=4 nehme A=I, B=J mit Spalten (e₂,e₁+e₂), C=J²; die rechten Aggregate sind P,Q,P+Q. Bei u=u₁=e₁ wähle den in #1667 zulässigen lokalen Nachbarn mit innerer Richtung e₁ und rechter Form P+Q (Restbelegung 53). Betrachte zwei weitere hypothetische Originalterme

    g₁=(u₁⊗e₁)⊗(e₁⊗f),
    g₂=(u₁⊗e₂)⊗(Q+e₂⊗f),        f∉D.

Dann ist g₁+g₂+T(u₁,f)=(u₁⊗e₂)⊗Q im Produktspann. Dieser Ausdruck hat äußeren Rang eins. Ist seine Entwicklungskoordinate am alten B-Term ungleich null, ersetzt er B. Andernfalls hat seine Summe mit B die Entwicklungskoordinate 1 am alten B-Term; diese Summe ist ebenfalls ein Rang-eins-Produkt, weil J+(u₁⊗e₂) linken Rang eins hat und die rechte Form Q gleich bleibt. Das Paar ist also unabhängig von der Wahl des Koeffizienten unzulässig.

**Gerechnet:** Für diesen einen Kontrollquotienten, den fest gewählten lokalen Nachbarn und ein festes f wurden alle 4.608 Außenterme mit Außenanteil e₁⊗f, e₂⊗f oder (e₁+e₂)⊗f getestet, bei denen die innere linke Richtung mit dem äußeren rechten Anteilsvektor zu 1 paart. Alle bestehen einzeln. Von 3.535.104 ungeordneten Paaren mit derselben Außenrichtung und verschiedenen Nebenklassen modulo dem Raum aus W, Nachbar und echten Ausgabescheiben fallen 15.744. Angelegt wurden die echten Scheiben in den beiden äußeren Richtungen von H auf D+⟨f⟩ und dieselben unbekannten alten Entwicklungskoeffizienten für alle getesteten Rang-eins-Produkte. Das ist eine notwendige Bedingung, kein vollständiger Brent-Test. Die Methode sagt nicht, dass die echte Zerlegung ein verbotenes Paar enthalten muss.

## 3. Der neue Angriff: Dimensionsbudget im Außenquotienten

**Hergeleitet.** Sei E der Spann der Links/rechts-Produkte einer hypothetischen minimalen Zerlegung der Länge 64; die 64 Produkte sind unabhängig, weil sich sonst ein Produkt durch Umverteilung der Ausgaben einsparen ließe. Projiziere den rechten Datenraum F₂¹³ nach F₂¹³/D, gleichzeitig in beiden inneren Zeilen. Dann ist π(E) von projizierten Rang-eins-Produkten erzeugt, und die projizierten echten Ausgabescheiben sind exakt die von ⟨3,2,13−d⟩. Wähle eine Basis von π(E) aus den projizierten Originalprodukten. Schreibt man jede projizierte Ausgabescheibe in dieser Basis, erhält man einen Algorithmus der Länge dim π(E); die Ausgabekoeffizienten sind dabei die Entwicklungskoeffizienten der jeweiligen Scheiben. Damit gilt

    R_F₂(⟨3,2,13−d⟩) ≤ dim π(E) = 64−dim ker(π|E).

**Übernommen:** [Rangkatalog, Zeilen für m=9–12](https://github.com/Justus42/matmul-rank-n2m/blob/main/README.md#ranks-and-bounds): untere Schranken 44, 49, 54, 59 über F₂. Für m=10,11 stammt die Unterseite aus B‑043, für m=12 aus B‑036; siehe auch [die Standdatei](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/stand.yml). Bei m=9 verwenden wir für die Bilanz konservativ 44. Wenn die gesondert untersuchte 45er-Untergrenze freigegeben wird, verschärft sich nur das d=4-Budget um eins.

Der frühere Test nur auf Rang-eins-Ersatz mit Ausgabescheiben in H schloss drei der sechs d=1-Fälle aus. Das Dimensionsbudget unten erfasst alle sechs und braucht dort weder die Ausgabebelegung noch einen Nachbarn.

**Entscheidender Punkt:** Zum lokalen W und den Scheiben T(H,D) müssen **auch die d echten Scheiben in der dritten Außenrichtung** addiert werden. Sie sind von den bisherigen Vektoren unabhängig, weil deren linke Außenrichtung in H liegt. Alle liegen im Kern der rechten Projektion. Für einen vorhandenen bedingt zulässigen Nachbarn kann zudem das Nachbarprodukt selbst addiert werden; es ist von W+T(F₂³,D) unabhängig (gerechnet in allen neun Möglichkeiten je Quotient für d≥2).

| d | Quotienten | untere Rangschranke außen | Kernbudget | Dimension garantiert, ohne Nachbar | mit Nachbar |
|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 59 | 5 | 6 oder 8 | nicht nötig |
| 2 | 32 | 54 | 10 | 11 | nicht nötig |
| 3 | 15 | 49 | 15 | 14 | 15 |
| 4 | 1 | 44 | 20 | 17 | 18 |

Damit fallen d=1 und d=2. Für d=3 mit Nachbar gilt **Gleichheit**: E∩ker π ist exakt der bekannte 15er-Raum. Jede aufgehobene Kombination von tatsächlichen Außentermen und echten Scheiben muss dort landen. Die 49 Basisprodukte von π(E) geben zugleich einen binären 49er der Breite zehn. Das ist keine neue unbedingte Obergrenze für Breite zehn; es ist eine notwendige Folge dieses Zweigs eines hypothetischen 64ers. In d=4 bleiben mit einem Nachbarn konservativ höchstens zwei Dimensionen oberhalb des bekannten 18er-Raums; bei einer 45er-Untergrenze bleibt höchstens eine.

**Zusatztest:** Alle echten Teilräume D'⊊D wurden geprüft, indem der bekannte Raum nach F₂¹³/D' projiziert und sein Kern neu gemessen wurde. Kein zusätzlicher Ausschluss bei d=3 oder d=4. Mit Nachbar waren die größten Kerndimensionen bei d=3 für dim D'=1,2 höchstens 5,8; bei d=4 für dim D'=1,2,3 höchstens 3,8,11. Diese Unterraumtests versprechen ohne neue zusätzliche Vektoren keinen weiteren Abschluss.

## 4. Gegenleseauftrag und Stopp

1. **Zuerst Modellvoraussetzungen:** Isolierbarkeit des Dreiers; W sitzt im tatsächlichen Produktraum; Nachbar meint tatsächlich vorhandenen Originalterm. Die Aussage gilt nicht schon für einen beliebigen Dreier gekoppelter Rechtsrelationen.
2. **Dann kurzer Kernsatz:** Projektion auf beiden rechten Innenzeilen mit demselben Datenquotienten; Basis aus projizierten Originalprodukten; T(F₂³,D) zählt einschließlich der dritten Außenrichtung. Die Zahlen in §§1–3 mit dem Programm prüfen.
3. **Danach nur ein nächster Hebel:** Im gesättigten d=3-Zweig einen echten Außenfold außerhalb des bekannten 15er-Raums erzwingen oder den erzwungenen binären 49er der Breite zehn unabhängig ausschließen. Für d=4 wären konservativ drei unabhängige neue Kernklassen nötig, mit der 45er-Untergrenze zwei. Kein weiterer lokaler Ein-Term-Scan.

## Anhang: Eigenständiger Dimensions- und Quotientenprüfer (Node.js)

Vektoren werden binär gepackt. Zuerst werden die 54 Quotienten erzeugt; danach werden Schnittmaße, Kernbudgets und die Teilraumtests reproduziert. Das explizite Außentermpaar in §2 lässt sich direkt an der dortigen Identität prüfen. Der zweite Programmteil reproduziert die Außenscan-Zähler.

~~~js
'use strict';
const assert=require('node:assert/strict');
const P=33,Q=132,F=[[1,2],[2,3],[3,1]];
const outer=(u,x)=>((x&1)?u:0)^((x&2)?u<<2:0);
const dot=(A,z)=>((z&1)?A[0]:0)^((z&2)?A[1]:0);
function tensor(a,b){let w=0n;for(let i=0;i<4;i++)if(a>>i&1)w^=BigInt(b)<<(8n*BigInt(i));return w;}
function sym(A,C,z,k) {
  const x=dot(A,z), y=dot(C,z);
  const a=((x&1)&(A[k]&1))^((y&1)&(C[k]&1));
  const b=((x&1)&(A[k]>>1))^((y&1)&(C[k]>>1));
  const e=((x>>1)&(A[k]>>1))^((y>>1)&(C[k]>>1));
  return [a^b,e^b,b];
}
const right=[P,Q,P^Q];
const gens=F.map(([a,b],i)=>tensor(a|b<<2,right[i]));
for(const z of [1,2])for(let u=1;u<=3;u++){
  const shape=A=>sym(A,F[2],z,0)[u-1]|sym(A,F[2],z,1)[u-1]<<1;
  let w=0n;
  for(const [A,b] of [[F[0],P],[F[1],Q]])for(let k=0;k<2;k++)
    w^=tensor(outer(u,shape(A)),b&(15<<(4*k)));
  gens.push(w);
}
function subs(X) {
 const L=[[0]],S=new Set(['0']);
 for(const a of L)for(const x of X)if(!a.includes(x)){
  const b=a.concat(a.map(y=>y^x)).sort((u,v)=>u-v),k=b.join();
  if(!S.has(k)){S.add(k);L.push(b);}
 }return L;
}
const quotient=V=>{const f=x=>Math.min(...V.map(y=>x^y));return [f,
 x=>Array.from({length:6},(_,i)=>{
 const a=Number(x>>(8n*BigInt(i))&255n);
 return BigInt(f(a&15)|(f(a>>4)<<4))<<(8n*BigInt(i));
 }).reduce((y,z)=>y^z,0n)];};
function rank(g){
 const h=[];
 for(let x of g)while(x){const j=x.toString(2).length-1;if(!h[j]){h[j]=x;break;}x^=h[j];}
 return h.filter(Boolean).length;
}
const hist={}, maxima=[0,0,0,0,0], caps=[0,5,10,15,20];
for(const V of subs([...Array(16).keys()])){
 const [f,cut]=quotient(V), R=right.map(x=>f(x&15)|(f(x>>4)<<4));
 if(!R[0]||!R[1]||R[0]===R[1])continue;
 const G=gens.map(cut), old=G.slice(0,3);
 assert.deepEqual([rank(old),rank(G.slice(0,6)),rank(old.concat(G.slice(6))),rank(G)],[3,4,4,5]);
 const ambient=[...new Set([...Array(16).keys()].map(f))],
   d=Math.log2(ambient.length);
 const T=ambient.flatMap(x=>[1,2,4].map(u=>u===4?
  (BigInt(x)<<32n)^(BigInt(x)<<44n):
  tensor(outer(u,1),x)^tensor(outer(u,2),x<<4)));
 const W=G.concat(T), D=rank(W);
 const h=hist[d]??={};h[D]=(h[D]??0)+1;
 const triples=[[1,2,1],[1,0,2],[1,1,3],[2,0,1],[2,1,2],[2,2,3],
                [3,1,1],[3,2,2],[3,0,3]];
 if(d>=2)for(const [u,i,x] of triples){
   const K=W.concat(tensor(outer(u,x),R[i])), dim=rank(K);
   assert.equal(dim,D+1);
   if(d<3)continue;
   for(const V0 of subs(ambient)){
     const k=Math.log2(V0.length);if(!k||k===d)continue;
     const a=dim-rank(K.map(quotient(V0)[1]));
     maxima[k]=Math.max(maxima[k],a);assert(a<=caps[k]);
   }
 }
}
assert.deepEqual(hist,{1:{6:3,8:3},2:{11:32},3:{14:15},4:{17:1}});
assert.deepEqual(maxima,[0,5,8,11,0]);
console.log({hist,maxima});
{

 // Fester Außenscan: d=4, Nachbar (u1,e1,P+Q), Belegung 53.
 const liftRight=x=>(x&15)|((x>>4)<<5);
 function lift(x){let y=0n;for(let i=0;i<4;i++)y|=BigInt(liftRight(Number(x>>(8n*BigInt(i))&255n)))<<(10n*BigInt(i));return y;}
 function p10(a,b){let w=0n;for(let i=0;i<4;i++)if(a>>i&1)w|=BigInt(b)<<(10n*BigInt(i));return w;}
 const base=[], links=[];
 function red(x){let m=0;for(let i=39;i>=0;i--)if(base[i]&&(x>>BigInt(i)&1n)){x^=base[i][0];m^=base[i][1];}return [x,m];}
 function add(x,m){const [y,n]=red(x);if(y)base[y.toString(2).length-1]=[y,n^m];else links.push(n^m);}
 const h=53, label=[1,2,4];
 for(const z of [1,2])for(let u=0;u<3;u++){
   label.push(F.reduce((m,A,i)=>{
     const x=h>>(3*(z-1)+i)&1;
     return m|((u===2?x:(dot(A,z)>>u&1)^x)<<i);
   },0));
 }
 gens.forEach((g,i)=>add(lift(g),label[i]));
 add(p10(outer(1,1),liftRight(P^Q)),0);
 for(let f=0;f<5;f++)for(let u=1;u<=2;u++)
   add(p10(outer(u,1),1<<f)^p10(outer(u,2),1<<(f+5)),1<<(3+2*f+u-1));
 const fibers=new Map();
 for(let u=1;u<=3;u++)for(let z=1;z<=3;z++)for(let b=1;b<1024;b++){
   const [key,m]=red(p10(outer(u,z),b));
   if(!fibers.has(key))fibers.set(key,[]);
   fibers.get(key).push(m);
 }
 const root=links.concat(fibers.get(0n)||[]);
 function compatible(a,b){
   const eq=root.slice();
   if(a)for(const m of fibers.get(a.key)||[])eq.push(m^a.m);
   if(b){
     for(const m of fibers.get(b.key)||[])eq.push(m^b.m);
     for(const m of fibers.get(a.key^b.key)||[])eq.push(m^a.m^b.m);
   }
   const H=[];
   for(let x of eq){
     while(x>>3){let i=31-Math.clz32(x);if(H[i])x^=H[i];else{H[i]=x;break;}}
     if(x&&!(x>>3))return false;
   }
   return true;
 }
 const cand=[[],[],[]];
 for(let u=1;u<=3;u++)for(let z=1;z<=3;z++)for(let beta=1;beta<=3;beta++){
   if(![1,2].includes(z&beta))continue;
   for(let a=0;a<256;a++){
     const b=liftRight(a)|((beta&1)?16:0)|((beta&2)?512:0);
     const [key,m]=red(p10(outer(u,z),b));
     const c={key,m};assert(compatible(c));cand[u-1].push(c);
   }
 }
 let n=0,fail=0;
 for(const A of cand)for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){
   if(A[i].key===A[j].key)continue;
   n++;if(!compatible(A[i],A[j]))fail++;
 }
 assert.deepEqual([cand.flat().length,n,fail],[4608,3535104,15744]);
 console.log({singles:cand.flat().length,pairs:n,fail});
}
~~~

**Nebenklassen-Rechnung für den Außenscan (Rezept):** Verwende d=4, f als fünften Datenvektor; packe jede rechte Matrix in zwei 5-Bit-Zeilen. Erzeuge eine binäre Basis von W, dem Nachbarn (u₁,e₁,P+Q), und T(u,f_j) für u=e₁,e₂ und alle fünf Datenbasisvektoren f_j. Auf W gelten die Koeffizienten der Belegung 53, auf dem Nachbarn null, auf jeder echten Scheibe zunächst eine freie Variable in F₂³. Reduziere jedes der 9·(2¹⁰−1) Produkte mit linkem Rang eins modulo diesem Basisraum; speichere je Nebenklasse den Ausdruck für seine Entwicklungskoeffizienten an den drei alten Produkten. Für einen neuen Außenterm a sind die Nebenklassen 0 und a zu prüfen; für ein Paar a,b zusätzlich b und a+b. In jeder Klasse muss der Ausdruck nach Addition der passenden neuen Terme (deren alte Koeffizienten null sind) verschwinden. Reduktion der so gewonnenen Gleichungen über F₂ ergibt den Berichtszähler. Kandidaten: alle 3 äußeren Richtungen, 6 Paare innerer Richtungen und äußerer rechter Koeffizienten mit Skalarprodukt 1, und 256 rechte Innenanteile. Paare: ungeordnet, gleiche äußere Richtung, verschiedene Nebenklassen. Die Zählung prüft keine Aussage über das Auftreten dieser Kandidaten in einem echten 64er.
