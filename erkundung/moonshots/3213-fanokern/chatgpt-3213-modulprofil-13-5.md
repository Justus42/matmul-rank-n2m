Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: Profil 13.5, Defektspur und Kürzung auf Breite 12

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen. Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| 13.5 hat genau drei numerisch mögliche Blockformen: 24 Paare, 24 Paare plus Einzelterm, oder 23 Paare plus Dreierblock | hergeleitet / nachgerechnet | Modulprofil 13.5, relativ zur Paarzerlegung und Fehlerfreiheit bei \(d=0\) |
| Im reinen Paarfall braucht ein 64er mindestens drei unabhängige Rahmenbeiträge zur gemeinsamen Defektklasse | hergeleitet | relativ zum Ausschluss der abstrakten Daten \((m,k)=(13,14)\) |
| Bei 13 defektfreien Klassen muss jedes Büschel an einem festen Paarpunkt in einem Rang-eins-Raum liegen | hergeleitet | relativ zum Ausschluss der abstrakten Daten \((m,k)=(12,13)\) |
| Zwei Rahmen können eine Klasse in allen drei Farben treffen, ohne Rang-eins-Vertreter; im Beispiel bleibt Rang 50 statt 64 | nachgerechnet | Modell mit 24 expliziten Paaren; keine vollständige Zerlegung |
| Der Rang bleibt 64 oder 65 | übernommen | kein vollständiger Ausschluss von 13.5 |

## 1. Profil und Blockformen

**Übernommen.** `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`, §§1–2: 13.5 hat \((v,g,d,e,h_*,n,s)=(4,1,0,0,3,4,0)\), also \((\ell,h,k)=(11,9,40)\) und Modulgleichheit \(k=51-\ell\). `erkundung/moonshots/3213-fanokern/chatgpt-3213-ausnahmegerade-hankel.md`, §1: Für die Zahl \(y\) der Rang-eins-Stellen, die Kernprojektion \(u\) und ihre Fasermodulhülle \(w\) gilt \(\lceil y/2\rceil\le u\le w\le 40+y-64\); die Zahl \(a\) der Einzelblöcke und die Zahl \(c\) der Dreierblöcke erfüllen \(a+c=2w-y\). `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0 (1)–(3): \(\dim S=24\) und die injektive Abbildung \(\Theta\) hat 15-dimensionale Quelle und Bild auf dem Rang-zwei-Träger.

**Hergeleitet / nachgerechnet.** Damit \(48\le y\le49\). Für \(y=48\) zwingt die Bilanz \(u=w=24\), also 24 Paare und 16 Rang-zwei-Terme. Für \(y=49\) gilt \(u=w=25\), also entweder 24 Paare plus Einzelterm oder 23 Paare plus Dreierblock, jeweils neben 15 Rang-zwei-Termen. Im Rest des Berichts geht es nur um den reinen Paarfall.

**Abgleich mit 28/36 (hergeleitet).** Die anderen globalen Restprofile sind 13.3 mit (ℓ,h,k) = (12,9,40) und 13.7 mit (11,8,41), beide mit Moduldefekt eins. Nur diese beiden kommen für eine echte feste Ausnahmegerade in Betracht. Der Abgleich verwirft für sich keines der 16 lokalen Breiten-/Kernprofile. 13.5 wird hier gerade deshalb getrennt behandelt.

## 2. Die gemeinsame Defektklasse

**Übernommen.** Die Farbkoordinaten aus `erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md`, §3. Schreibe \(Z=A\otimes Y^*\), \(\dim A=3\), \(\dim Y^*=13\). Die 24 einfachen Paarscheiben bilden eine Basis von \(E=E_0\oplus E_1\oplus E_2\le Z\), mit der Aufteilung nach Paarfarben. Die Produkte eines Paars sind der gewählte Rang-eins-Projektor und sein Komplement zur inneren Einheitsmatrix, jeweils auf derselben Paarscheibe. Für \(\alpha=(a,b)\), \(\beta=(f,g)\) lauten die drei Farbwerte \((a\otimes g,b\otimes f,(a+b)\otimes(f+g))\).

**Hergeleitet.** Nenne \(B\) den Spann der 48 Paarprodukte und \(T\) den echten Scheibenraum. Dann \(B\cap T=I_2\otimes E\) und \(\dim(B+T)=63\). Der Quotient nach \(B+T\) hat genau die Farbkoordinaten \(\bigoplus_c Z/E_c\): Die Projektion modulo \(T\) trennt die drei Nichtidentitätskoordinaten, und \(B\) bildet darin auf die drei \(E_c\) ab. Ein hypothetischer Kern mit 16 weiteren unabhängigen Produkten liegt somit in \(B+T\) plus einer einzigen binären Nichtnullklasse \(\omega\). Alle Produkte außerhalb \(B+T\) haben dieselbe Klasse.

**Hergeleitet.** Für jeden Rang-zwei-Linksfaktor \(\alpha\) ist die Gleichung für \(\beta\) linear. Ist die Faser über \(\omega\) nicht leer, so tragen zwei Vertreter derselben Faser modulo dem defektfreien Produktspann dieselbe Richtung bei. Ein Rahmen kann also höchstens eine Dimension hinzufügen. Für festes \(E\) und \(\omega\) ist der vollständige Test exakt: Der Spann der Paarprodukte und der zulässigen Kernprodukte muss die 64-dimensionale Rückhebung ganz füllen. Eine Basis, die die 48 Paarprodukte enthält, liefert dann Kandidatenprodukte; die Ausgaben folgen über die Koeffizientendarstellung von \(T\). Das allein sucht nicht nach \(E\).

**Hergeleitet.** Ein Linksfaktor vom Rang eins hat eine Nullfarbe und trägt die beiden übrigen Farbwerte auf demselben Punkt \(P\), mit unabhängig wählbaren Rechtsformen. Bei genau einer Nullfarbe gibt es deshalb einen solchen Vertreter genau dann, wenn die möglichen Punkte der beiden aktiven Farben sich schneiden. Bei zwei Nullfarben gibt es immer einen, sobald \(\omega\) von einem Rang-zwei-Rahmen getroffen wird. Ein solcher Vertreter ersetzt in einer vollständigen Zerlegung mindestens ein Rang-zwei-Produkt. Das ist eine Reduktion bei Minimierung der Rang-zwei-Zahl, kein eigenständiger Profilausschluss: Das Ergebnis eines Ersatzes muss nicht dasselbe Yang-Profil haben.

## 3. Warum mindestens drei Rahmenbeiträge nötig sind

**Übernommen.** `erkundung/a10-a12/opus-moonshot-a13-f2.md`, §4, plus `chatgpt-a13-restfall.md`, §§1–2: Die abstrakten binären 14er-Kerndaten bei Breite 13 sind ausgeschlossen. Opus' Abstieg und der letzte Ausschluss sind nicht vollständig unabhängig gegengelesen.

**Hergeleitet.** Die defektfreien Rang-zwei-Produkte liefern modulo \(B\) echte Diagonalklassen \(d=a\otimes f\bmod E\). Angenommen, 14 solcher Klassen wären unabhängig. Ein einfacher Tensor außerhalb von \(E+\langle d_1,\ldots,d_{14}\rangle\) existiert: Dieser Raum hat Dimension 38 und die einfachen Tensoren spannen den 39-dimensionalen Raum. Fügt man ihn in einer beliebigen Farbe zu \(E\) hinzu, bleiben die 14 Klassen unabhängig. Die Endpunkte liegen weiterhin in direkten Farbräumen. Das sind exakt die ausgeschlossenen abstrakten Daten, ohne einen neuen generischen Rahmen vorauszusetzen. Also ist der defektfreie Spann einschließlich \(B\) höchstens \(48+13=61\). Ein 64er braucht mindestens drei voneinander unabhängige Rahmenbeiträge. Treffen genau drei Rahmen die Klasse, so braucht der Rest genau 13 defektfreie Klassen und drei unabhängige Rahmenbeiträge.

## 4. Neuer Test: Symbolschnitt im engen Rest

**Übernommen.** `erkundung/a10-a12/codex-astra-a11-a12-f2.md`, §§3–5: Die abstrakten Daten bei Breite 12 mit 13 unabhängigen Geradenklassen, direkten Farbspannen und Farbrangsumme höchstens 23 sind ausgeschlossen. Der Ansatz unten benutzt nur diese abstrakte Aussage, nicht die Klassifikation anderer m=12-Profile.

**Hergeleitet.** Wähle im engen Rest einen 13-dimensionalen Raum \(C\le Z/E\) aus defektfreien Kernklassen und setze \(Q=(Z/E)/C\) (Dimension 2). Für \(u\in Y^*\) sei
\[
M_u:A\longrightarrow Q,\qquad P\longmapsto [P\otimes u].
\]
Für jede gepaarte rechte Richtung \(u\), d. h. \(P\otimes u\in E_c\) mit \(P\ne0\) für mindestens ein \(c\), muss \(\operatorname{rk}M_u\le1\) gelten. Beweis: Sei \(L=A\otimes u\), \(u\ne0\). Bei Rang zwei hat \(L\cap E\) exakt Dimension eins: Es enthält \(P\otimes u\) und ist im Kern von \(M_u|_L\). Außerdem schneidet das zweidimensionale Bild von \(L\) in \(Z/E\) den Raum \(C\) trivial. Kürzen wir rechts modulo \(\langle u\rangle\), bleiben die 13 Kernklassen daher unabhängig modulo dem Bild von \(E\). Dieses Bild hat Dimension 23 in \(A\otimes (Y^*/\langle u\rangle)\) der Dimension 36, also Kodimension 13. Weil der einzige Verlust \(L\cap E=\langle P\otimes u\rangle\) in **einer** Farbe liegt, bleiben die drei Farbbilder direkt. Die Endpunkte und die Geradenklassen projizieren kompatibel. Ein verschwindender Endpunkt einer behaltenen Stelle würde auch deren Klasse vernichten, was die Unabhängigkeit ausschließt. Damit entstehen die verbotenen abstrakten 13er-Daten bei Breite 12.

**Hergeleitet.** Für festen \((P,c)\) ist \(D_{Pc}=\{u:P\otimes u\in E_c\}\) linear. Die \(M_u\) mit \(u\in D_{Pc}\) faktorisieren durch \(A/\langle P\rangle\) und bilden einen linearen Raum aus singulären \(2\times2\)-Matrizen. Ein solcher Raum hat ein gemeinsames Bild in einer Geraden oder einen gemeinsamen eindimensionalen Kern: Bei zwei Rang-eins-Matrizen mit unabhängigen Bildern muss wegen der Rang-eins-Summe die Rechtsform übereinstimmen; jede weitere Matrix muss sich an beiden messen lassen. Falls es kein solches Paar gibt, ist das Bild gemeinsam. Der Prüfer zählt dies auch über \(\mathbb F_2\) nach. In \(A\) bedeutet der gemeinsame Kern eine feste Ebene durch \(P\).

**Grenze.** Der neue Test koppelt die Paarräume an den **tatsächlichen** gemeinsamen 13-dimensionalen Kernraum \(C\). Er beschränkt nicht allein anhand der Farbdimensionen, welche \(C\) zugleich mit drei unabhängigen Rahmenbeiträgen vorkommen. Für weniger als 13 defektfreie Klassen greift dieser Schnitt nicht in der angegebenen Form; dann sind mindestens vier Rahmenbeiträge nötig. Die beiden nicht rein gepaarten Formen aus §1 sind durch diese Untersuchung ebenfalls nicht ausgeschlossen.

## Anhang: exakt gerechnete Kontrollen

Das Modell hat Rang 24 in der Summe der Farbräume, 48 unabhängige Paarprodukte, eine gemeinsame Klasse mit drei aktiven Farben, keinen Rang-eins-Linksvertreter und genau die beiden angegebenen Rang-zwei-Rahmen. Rang des defektfreien Produktspanns einschließlich Paare: 49; Rang nach Aufnahme aller Produkte über der Klasse: 50. Die zweite Kontrolle zählt 16 Räume aus singulären binären 2×2-Matrizen, einschließlich des Nullraums; Dimension höchstens zwei.

Den folgenden Block als `pruefer.js` speichern und mit `node pruefer.js` starten. BigInt hält sämtliche Rangoperationen exakt. Die Funktion `text` wird nur für die Ausgabe verwendet.

```js
const text = console.log;
const bit=i=>1n<<BigInt(i);
function red(B,v,tag=0n,insert=false){while(v){let i=v.toString(2).length-1;if(B[i]){v^=B[i][0];tag^=B[i][1]}else if(insert){B[i]=[v,tag];return [v,tag]}else{let tail=0n;for(let j=i;j>=0;j--)if(v&bit(j)){if(B[j]){v^=B[j][0];tag^=B[j][1]}else{v^=bit(j);tail^=bit(j)}}return [tail,tag]}}return [0n,tag]}
const basis=xs=>{let b=[];for(let v of xs)red(b,v,0n,true);return b};
const rk=xs=>basis(xs).filter(Boolean).length;
function z(a,b){return (a&1?b:0n)^(a&2?b<<13n:0n)^(a&4?b<<26n:0n)}
function p(a,b,f,g){return [z(a,g),z(b,f),z(a^b,f^g)]}
function prod(a,b,f,g){return z(a,f)^(z(a,g)<<39n)^(z(b,f)<<78n)^(z(b,g)<<117n)}
const f=1n,g=2n,h=4n; 
const er=[[z(3,g)],[z(1,f),z(3,h)],[z(2,f^g),z(1,h)]];
// A=(1,2), B=(2,3). p_c differences are respectively 3*g, 1*f+3*h, 2*(f+g)+1*h.
// Extend to 8 per color by dummy pure coordinates, using no repeats.
let dummy=0;for(let c=0;c<3;c++)while(er[c].length<8){er[c].push(z(1<<(dummy%3),bit(3+Math.floor(dummy/3))));dummy++}
const eb=er.map(basis);
function col(a,b,f,g){return p(a,b,f,g).reduce((v,w,c)=>v^(red(eb[c],w)[0]<<BigInt(c*39)),0n)}
const defect=col(1,2,f,g);
if(!defect||defect!==col(2,3,f^h,g))throw Error("defect");
let pair=[];for(let c=0;c<3;c++)for(let v of er[c]){let I=v^(v<<117n),pr=c===0?v^(v<<39n):c===1?(v<<78n)^(v<<117n):v;pair.push(pr,I^pr)}
let clean=[...pair], plus=[], classes=[], rank1=0;
for(let a=0;a<8;a++)for(let b=0;b<8;b++){
 if(!a&&!b)continue;let r=a&&b&&a!==b?2:1, L=[],ker=[];
 for(let i=0;i<26;i++){let f=i<13?bit(i):0n,g=i>=13?bit(i-13):0n;let [v,t]=red(L,col(a,b,f,g),bit(i),true);if(!v)ker.push(t)}
 let [v,t]=red(L,defect);
 if(!v){if(r===1)rank1++;else{classes.push([a,b]);plus.push(prod(a,b,t&8191n,t>>13n));}}
 if(r===2)for(let t of ker)clean.push(prod(a,b,t&8191n,t>>13n))
}
text({directRank:rk(er.flat()),pairsRank:rk(pair),activeColors:[0,1,2].filter(c=>defect & (((1n<<39n)-1n)<<BigInt(c*39))),rank1,classes,cleanRank:rk(clean),augmentedRank:rk([...clean,...plus])});

const spans=new Map([[0,[0]]]);
for(let v=1;v<16;++v)for(let [m,s] of [...spans]){
 if(s.includes(v))continue;
 const t=[...s,...s.map(w=>w^v)].sort((a,b)=>a-b);
 spans.set(t.reduce((z,x)=>z|(1<<x),0)&~1,t);
}
const mat=(M,v)=>((v&1)?M&3:0)^((v&2)?M>>2:0);
const admissible=[...spans.values()].filter(S=>S.every(M=>new Set([1,2,3].map(v=>mat(M,v))).size<=2));
for(const S of admissible){
 const image=new Set(S.flatMap(M=>[1,2,3].map(v=>mat(M,v))).filter(Boolean));
 const commonKernel=[1,2,3].some(v=>S.every(M=>mat(M,v)===0));
 if(image.size>1&&!commonKernel)throw Error("singular pencil");
}
text({singularSpaces:admissible.length,maxDimension:Math.max(...admissible.map(S=>Math.log2(S.length)))});

```

