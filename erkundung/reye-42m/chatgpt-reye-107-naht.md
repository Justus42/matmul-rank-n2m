Außerhalb der Stufen, ungeprüft, kein Status.

# Reye 89 → 107: Die kleine Naht fällt im Brent-Quotienten

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Ein oder zwei veränderte alte rechte Kernpaare reichen nicht, wenn die übrigen Paare mit ihren Farben und linken Faktoren unverändert im alten 14-Spalten-Raum bleiben. | hergeleitet, mit exakter Löschungsrechnung | unabhängige Gegenlesung |
| Der Test gilt unabhängig davon, wie die sechs neuen Gewichte horizontal und vertikal gekoppelt werden. | hergeleitet | keine Aussage bei mehr veränderten alten Paaren oder anderer Bauart |
| Eine erfolgreiche Naht muss mindestens zwei Dimensionen aus den alten Farbräumen freigeben. | hergeleitet | eine solche Naht mit voller Brent-Ausgabe bauen |

**übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: `ae8d46feab3b80fe171a34149635131e03a61995`. Eingänge: Fables Kernsatz (§2 im [4D-Bericht](https://github.com/Justus42/matmul-rank-n2m/blob/ae8d46feab3b80fe171a34149635131e03a61995/erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md)), rationaler 89er und seine F₅-Datei (Links unten) sowie [Yang, Satz 1](https://arxiv.org/html/2609.14393v3#Thmtheorem1): \(R(\langle4,2,3\rangle)=R(\langle3,2,4\rangle)\ge20\) über jedem Körper. Keine Repo-Änderung. Abbruch nach dieser Nahtprüfung.

## 1. Kernsatz mit Defekt

**hergeleitet.** Für eine gefärbte Familie von \(\ell\) Kerntermen und Farbräumen \(P_1,P_2,P_3\) setze \(P=\sum P_i\), \(a=\ell-\dim\langle Q_t\bmod P\rangle\) und \(b=\sum\dim P_i-\dim P\). Dann gilt
\[
 R(\langle n,2,m\rangle)\le 2nm-\ell+a+b .
\]
Wähle \(\ell-a\) Kernterme, deren \(Q_t\) modulo \(P\) unabhängig sind; die Farbräume der gewählten Terme haben einen Summendefekt \(b'\le b\). Wähle je Farbe eine Basis aus ihren Rang-eins-Erzeugern und dann aus deren Vereinigung eine gemeinsame Basis. Für die gemeinsame Basis und die zusätzlich gewählten Rang-eins-Matrizen zur Ergänzung benutzt man Fables Produktpaare, für die gewählten Kernterme je ein Produkt. Für jeden der \(b'\) verworfenen farbigen Erzeuger benötigt man nur **ein** Zusatzprodukt: \(\tau^k\) des Erzeugers in seiner ursprünglichen Farbe, nicht dessen \(\sigma^k\). Denn \(\tau^k\) ist der einzige fehlende Korrekturterm in Fables Kernidentität. Das gibt \(2nm-(\ell-a)+b'\) Produkte. Kein Schluss von einer bloßen lokalen Rangbilanz auf Brent.

## 2. Die Mindestkosten der Naht

**hergeleitet.** Ein ausgeglichener 107er hätte \(29\) Kernterme auf 17 Spalten: 23 alte und sechs neue. Fixiere \(23-t\) alte Kernterme vollständig (linke Rahmen, Farben und rechte Paare im selben 14-Spalten-Raum). Die übrigen \(t\) alten und die sechs neuen dürfen sich beliebig ändern. Sei \(\delta_P\) der gemeinsame Dimensionsverlust der **alten** drei Farbräume beim Entfernen der \(t\) betroffenen Terme, also die Summe der drei Verluste. Die festen Terme spannen im alten 56-dimensionalen Ausgabestreifen den Raum \(G_0\) der Kodimension \(d=t+\delta_P\): Ihre \(23-t\) Kernmatrizen bleiben unabhängig und die alten Farbräume waren direkt und zusammen mit allen Kernmatrizen vollständig.

**hergeleitet.** Im hypothetischen 107er sind die Kernmatrizen und die drei Farbräume wieder direkt. Quotientiere zuerst nach \(G_0\), der sich selbst in diese vier Gruppen zerlegt. Es bleiben \(6+t\) freie Kernrichtungen unabhängig modulo den drei restlichen Farbräumen. Projiziere danach auf die drei neuen rechten Spalten. Je ein möglicher Abhängigkeitsgrad \(a\) (Kernrichtungen) oder \(b\) (Farbüberschneidungen) verbraucht eine Dimension des höchstens \(d\)-dimensionalen Projektionskerns. Formal ist \(a+b=(6+t)+\sum\dim P_i^{\rm proj}-\dim G^{\rm proj}\le d\), weil die projizierten Einzel-Farbräume höchstens ihre Dimensionen modulo \(G_0\) besitzen. Mit §1 entstünde also eine Zerlegung von \(\langle4,2,3\rangle\) der Länge
\[
24-(6+t)+d =18+\delta_P
\]
oder kürzer. Yangs Untergrenze verlangt \(\delta_P\ge2\).

**gerechnet.** Löschen eines alten Terms lässt in beiden geprüften 89ern alle alten Farbräume unverändert; Löschen zweier Termindizes verliert höchstens eine Dimension. Über F₅ ergeben die 253 Paare \(247\) Verluste 0 und \(6\) Verluste 1; beim rationalen Schema modulo 11 sind es \(243\) bzw. \(10\). Für die rationalen **unverkürzten** Farbräume stimmt die Summe 33 vor und nach Reduktion überein: modulo 11 werden 33 erreicht, und \(3\ell-D=69-36=33\) ist die obere Schranke aus den Gewichtsrängen. Damit sind die modularen Löschungsverluste obere Schranken der rationalen Verluste. Die 12 Sterne summieren sich innerhalb jeder Farbe direkt, weil die vier Reye-Punkte einer Farbe eine Basis bilden. Es wurden alle Nenner für die Reduktion invertiert, ohne Null im Nenner.

**offen.** Dies schließt eine Ein-Term- oder Zwei-Term-Naht mit festgehaltenen übrigen rechten Paaren aus, nicht die bloße Änderung eines Gewichtes bei gleichzeitigem globalen Umbau der rechten Faktoren. Auch ein nicht ausgeglichener Ansatz oder ein 107er ohne diese Kernstruktur bleibt offen. Der geplante Probe-Schuss endet hier; keine Suche nach Tripeln. Die vorherigen Filter („stumme Hebung“ nur Gewichtsbasiswechsel, Rang-eins-Kopplung unmöglich, rein geradenweises Schachteln kostet mindestens 20 Produkte pro +3) bleiben getrennte Aussagen.

## Anhang: Rechenvorschrift

**übernommen (Quelle).** Koeffizientendateien: [rationaler 89er](https://github.com/Justus42/matmul-rank-n2m/blob/ae8d46feab3b80fe171a34149635131e03a61995/erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/reye_4x2x14_r89_q.json) und [89er über F₅](https://github.com/Justus42/matmul-rank-n2m/blob/ae8d46feab3b80fe171a34149635131e03a61995/erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/reye_4x2x14_r89_gf5.json). Die ersten 23 Zeilen sind die Kernterme. Ordne jeder die drei Sternschlüssel (Farbe, projektive Normalisierung von \(g,h,g+h\)) zu. Zeilen im Stern sind \(s,-\rho,\rho-s\) aus dem jeweiligen rechten Termpaar. Für jedes gelöschte Paar ist die Summe der zwölf lokalen Rangverluste die behauptete Zahl.

**gerechnet.** Aufruf: `node check.js reye_4x2x14_r89_q.json reye_4x2x14_r89_gf5.json`.

```js
const fs = require("node:fs");
const mod = (x,p) => (x%p+p)%p;
function inv(x,p) {
  for (let i=1;i<p;i++) if (mod(x*i,p)===1) return i;
  throw Error("non-invertible: "+x);
}
function c(x,p) {
  const [a,b] = String(x).split("/").map(Number);
  return mod(a*inv(b??1,p),p);
}
function rk(rows,p,m) {
  const b = Array(m).fill(null);
  let rank=0;
  for (const z of rows) {
    const x=z.slice();
    for(let i=0;i<m;i++) if(x[i]) {
      if(b[i]) {
        const a=x[i];
        for(let j=i;j<m;j++) x[j]=mod(x[j]-a*b[i][j],p);
      } else {
        const d=inv(x[i],p);b[i]=x.map(t=>mod(d*t,p));rank++;break;
      }
    }
  }
  return rank;
}
function check(file,p) {
  const {m,terms,meta}=JSON.parse(fs.readFileSync(file,"utf8"));
  const n=meta.lines.length, stars=new Map();
  if(n!==23||m!==14) throw Error("wrong block");
  for(let t=0;t<n;t++) {
    const a=terms[t].alpha.map(r=>r.map(x=>c(x,p)));
    const [r,s]=terms[t].beta.map(z=>z.map(x=>c(x,p)));
    const ys=[s,r.map(x=>mod(-x,p)),r.map((x,i)=>mod(x-s[i],p))];
    for(let k=0;k<3;k++){
      const pt=a.map(v=>k<2?v[k]:mod(v[0]+v[1],p));
      const d=inv(pt.find(Boolean),p);
      const key=k+":"+pt.map(v=>mod(v*d,p)).join(",");
      if(!stars.has(key)) stars.set(key,[]);
      stars.get(key).push([t,ys[k]]);
    }
  }
  const groups=[...stars.values()].map(g=>[g,rk(g.map(z=>z[1]),p,m)]);
  const loss=(i,j)=>groups.reduce((z,[g,k])=>z+k-rk(g.filter(a=>a[0]!==i&&a[0]!==j).map(a=>a[1]),p,m),0);
  const hist={};
  for(let i=0;i<n;i++){
    if(loss(i,-1)!==0) throw Error("nonzero individual loss");
    for(let j=i+1;j<n;j++){const v=loss(i,j);hist[v]=(hist[v]??0)+1;}
  }
  console.log({p,stars:stars.size,initial:groups.reduce((s,g)=>s+g[1],0),hist});
}
check(process.argv[2],11);
check(process.argv[3],5);
```


## Nachrechnung (Begleitchat)

**gerechnet.** `check.js` lief am 19.12. unverändert gegen beide 89er-Dateien bei ae8d46f. Ergebnis: modulo 11 Verluste 0/1 = 243/10, über F₅ 247/6, jeweils 12 Sterne und Summe 33. Das stimmt mit dem Bericht überein. Die Herleitung §§1–2 ist nicht gegengelesen.
