Außerhalb der Stufen, ungeprüft, kein Status.

# Reye-127: Ausschlüsse, Suchfilter und nächster Angriff

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| 108 Produkte für ⟨4,2,17⟩ in Charakteristik ≠ 2,3 | Übernommen aus #1523; acht ausgeschriebene Verfahren unabhängig kontrahiert | Kein 127er und keine neue Behauptung zur Literaturpriorität |
| Zwei verlorene rechte Dimensionen erlauben bei ausgeglichenen Reye-Kernen höchstens zwei geradenweise Kürzungen | Hergeleitet, vollständiger Prosabeweisvorschlag §2 | Unabhängige Gegenlesung der genauen Schnitt- und Balancehypothesen |
| 48 Dreiecke und 64 Sechsermuster sind die minimalen Sperrmuster einer einzigen Gewichtsrichtung über F₁₀₀₀₇ | Exakte lineare Rangrechnung; ausführbarer Prüfkern §7 | Geometrische statt enumerative Charakterisierung, Felduniformität |
| Die drei 131er aus #1523 bestehen den gesamten Einrichtungsfilter | Exakte Schnittrechnung über F₁₀₀₀₇ | Erklärung der Abhängigkeit mit mehreren Gewichtsrichtungen |
| 89+38 scheitert an der Reye-Zweikanalvariante des 38ers für ⟨4,2,6⟩ | Endliche Profilrechnung und mathematische Filter §5 | Kein Ausschluss eines 38ers außerhalb dieses Modells |
| Der direkte Aufbau aus Graphgewichten bleibt bei Rang 130; der 95er-Pilot bei Rang 98 statt 100 | Messung, keine vollständige Suche | Kein Verfahren mit 127 Produkten für ⟨4,2,20⟩ |

**Autor:** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Stand 17.12.2026. **Lesestand:** [Astra #1523, Head f3f36d0b74244bfd09afddefc6c22a589edc41c5](https://github.com/Justus42/matmul-rank-n2m/pull/1523), insbesondere die [Kerndaten](https://github.com/Justus42/matmul-rank-n2m/tree/f3f36d0b74244bfd09afddefc6c22a589edc41c5/erkundung/reye-42m/codex-astra-reye-127) und [Fable, §2–5](https://github.com/Justus42/matmul-rank-n2m/blob/f3f36d0b74244bfd09afddefc6c22a589edc41c5/erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md). Keine Repo-Änderung, kein Lean, keine Verbindung zur laufenden Einreichung.

## 1. Ziel und Status

**Übernommen (Quelle):** Für einen Satz-A-Kern mit ℓ Termen ist die Verfahrenslänge 8m−ℓ. Der ausgeglichene Suchtyp hat m=2ℓ−rk R, injektives Ψ und 4ℓ+D=4 rk R, wobei D die Summe der Sternränge ist. Das Ziel m=20 und ℓ=33 bedeutet also D=52, rk R=46 und rk Ψ=132. Die Kandidaten 33.local, 33.fast und 33.plant erfüllen die ersten beiden Ränge, haben aber rk Ψ=131. Die fehlende Dimension ist keine neue Obergrenze.

**Übernommen (Quelle):** Die Folge 32, 51, 70, 89, 108 für m=5,8,11,14,17 legt 127 bei m=20 nahe; sie ist kein Bauprinzip. Der 108er gilt in Charakteristik ≠2,3: Das rationale Verfahren reduziert außerhalb seiner Nennerprimteiler, und die fehlenden Charakteristiken außer 2,3 haben eigene Primkörperzeugen. Ich habe jedes der acht Verfahren unabhängig mit allen 18.496 Brent-Koeffizienten geprüft. Die Steigung 108/17 ist damit eine Obergrenze in diesem Körperbereich; 19/3 bleibt die hypothetische Grenze der Folge.

## 2. Die Zweiraum-Kürzungsbarriere

**Hergeleitet (Prosabeweis):** Sei ein gültiger, ausgeglichener Satz-A/B-Kern auf der gewöhnlichen Reye-Inzidenz gegeben. Bei einer **geradenweisen Kürzung** ersetzt man auf jeder Geraden den Gewichtsraum durch einen Unterraum; nach Basiswechsel werden die entsprechenden Koeffizienten für ρ und s entfernt. Der neue rechte Raum ist der Schnitt des alten Lösungsraums V=ker R mit diesen linearen Nullbedingungen. Außen an den Gewichten oder der Geometrie wird nichts geändert. Nehme an, dass auch der neue Kern ausgeglichen ist und die rechte Breite um genau zwei sinkt. Dann kann die Zahl der Kernterme nur um zwei sinken, insbesondere nicht um drei.

**Hergeleitet:** Die geschnittenen Funktionen auf V spannen einen Zweiraum Q⊂V*. Auf einer festen Geraden entspricht jedem nichttrivialen Koeffizientenfunktional f das Paar (ρ(f),s(f)) in V*. Dieses Paar ist unabhängig: ρ(f)=0 widerspricht (Z1); wenn s(f)=λρ(f) mit λ≠0, liegt gρ(f) bereits im Farbraum P₁; wenn s(f)=0, liegt gρ(f)=(g+h)ρ(f)−hρ(f) in P₂+P₃. Das benutzt denselben festen Rahmen g,h für alle Koeffizienten auf einer Geraden. Die Argumentation bleibt nach Skalarenweiterung gültig. Gäbe es mindestens zwei Kürzungen auf derselben Geraden, lägen die Paare für jeden Vektor eines mindestens zweidimensionalen Funktionalraums in Q². Über dem algebraischen Abschluss hätte die binäre Determinante auf einem zweidimensionalen Unterraum eine projektive Nullstelle (oder wäre identisch null). Das widerspricht der Unabhängigkeit. Pro Gerade also höchstens eine Kürzung.

**Hergeleitet:** An einem Stern c mit d_c entfernten Richtungen lebt jeder verlorene Anteil des alten Sternzeilenraums nur auf diesen d_c Koordinaten. Im alten Lösungsraum muss seine vorzeichenrichtige Auswertung null sein. Für jede abgeschnittene Gerade ist die betreffende Farbauswertung eine von ρ(f), s(f), ρ(f)−s(f), also nicht null. Daher verliert der Stern höchstens d_c−1, wenn d_c>0. Bei k Kürzungen und U der Vereinigung ihrer Sterne gilt folglich D_alt−D_neu ≤ 3k−|U|. Die beiden Gleichheitsbilanzen ergeben dagegen D_alt−D_neu=4k−8. Somit k+|U|≤8; drei verschiedene Reye-Geraden treffen bereits mindestens sechs Sterne (je zwei treffen sich in höchstens einem Stern). Damit k≤2. D_alt≥D_neu erzwingt k≥2.

**Abgrenzung:** Ein Übergang (ℓ,m)=(36,22)→(33,20) würde vier Sternrangpunkte verlieren müssen, kann aber höchstens drei verlieren. Dies verbietet diese Kürzung auch nach Basiswechsel und für beliebige geeignete neue Startkerne, nicht nur für die konkret getesteten Paarungen 89+51, 70+70 und 108+32. Es schließt weder einen 127er noch eine nicht ausgeglichene Zwischenkonstruktion, ein gleichzeitiges Ändern der Geradengewichtsräume oder einen nicht geradenweisen Schnitt aus. Insbesondere keine Ranguntergrenze für ⟨4,2,20⟩.

## 3. Einrichtungsfilter: mehr als Dreiecke

**Hergeleitet:** Sei U_l der Spann der Gewichte auf Gerade l. Haben Geraden T eine gemeinsame Richtung a≠0 in ⋂_{l∈T}U_l, so lässt sich jede Relation der eindimensionalen Version von Ψ auf T über diese Richtung in den vollen Kern heben: Schreibe a auf jeder Geraden in deren Gewichten und multipliziere die beiden Normalenvektoren der eindimensionalen Relation mit den jeweiligen Koeffizienten. Danach faktorisiert jede Sternsumme durch a und verschwindet. Die gehobene Relation ist nicht null. Die Folgerung nutzt keine graphische Herkunft der Gewichte.

**Exakte Rechnung:** Über F₁₀₀₀₇ sind die minimal abhängigen Geradenmengen der eindimensionalen Version 48 Dreiecke und 64 Sechsermuster. Ein Sechsermuster hat Rang 23 statt 24, und jede echte Teilmenge ist injektiv. Bei 48 dieser Muster verteilen sich die 18 Inzidenzen auf sechs Sterne vom Grad eins, drei vom Grad zwei und zwei vom Grad drei. Bei den übrigen 16 gibt es neun Sterne vom Grad zwei. In allen 64 Fällen hat jede der sechs Geraden im Graphen der paarweisen Schnitte Grad drei. Beispiel in der Astra-Nummerierung: {1,2,3,4,8,9}. Ein synthetischer geometrischer Beweis und die Übertragung auf andere Charakteristiken fehlen.

**Exakte Rechnung:** Für 33.local, 33.fast und 33.plant sind sämtliche 112 gemeinsamen Gewichtsschnitte trivial. Damit ist eine Relation mit nur einer Gewichtsrichtung in diesen drei Kernen ausgeschlossen. Die bekannte eindimensionale Ψ-Kernrelation in jedem Kandidaten ist damit nicht verwechselt: „eindimensionaler Kern“ bezeichnet die Zahl der Relationen, „eine Gewichtsrichtung“ den Rang ihrer Gewichtsanteile.

## 4. Reparaturen und Wachstum vom 108er

| Versuch | Ergebnis und genauer Geltungsbereich |
|---|---|
| Lokale Änderung der drei 131er | Keine Hebung der Kernrelation im Tangententest oder im exakten Test der quadratischen Terme unter den jeweils festgehaltenen Sternrängen. Das ist kein Ausschluss endlicher Umbauten. |
| Neue Gewichte in den zwölf alten Sternräumen | Der gesamte zulässige Pool hat in jedem der drei Kandidaten Rang 131. Auch ein oder zwei Termtausche erzwingen dieselben alten Sternräume. |
| Drei Termtausche | Für die drei modularen Ausgangskerne bei Sternrangsumme 52 vollständig geprüft, auch nach Feldweiterung mit den ursprünglichen Koeffizienten fest: keine Reparatur. |
| Vier und mehr | Alle Vierer-Löschungen geprüft: Nie verlieren zwei verschiedene alte Sterne zugleich Rang. Zwei Rangpunkte kann ein einzelner Stern verlieren. Die nachfolgenden Einfügungen waren Stichproben, kein Ausschluss größerer Reparaturen. |
| 108er in Gewichtshyperebene, fünf Ergänzungen | 3.312 verbundene Fünferpakete über genau acht Sternen geprüft, alle fünf neuen Terme mit nichtverschwindender sechster Komponente. Bei unveränderten 28 alten Gewichten helfen auch unterschiedliche neue Gewichte bei den vorgegebenen Rangbilanzen nicht: höchstens Rang 129. Andere Sternverteilungen sind nicht erfasst. |
| Alte Gewichte in die sechste Koordinate heben | Bei 432 gezielt gewählten Ergänzungen die jeweils geprüften linearen Räume von Hebungen vollständig getestet; gemeinsamer Kern der reduzierten Matrizen erzwingt weiterhin höchstens Rang 129. Nicht alle Ergänzungen oder alle denkbaren Rang-Erhaltungsmechanismen sind erfasst. |

**Prüfidee für den 108er:** Normalisiere die sechsten Komponenten der fünf neuen Gewichte auf eins. Die sechste Koordinate liefert über acht verbundene Sterne sieben R-Pivots. Bei unveränderten alten Gewichten müssen die Unterschiede der neuen Horizontalanteile je Stern im alten Sternspann liegen; horizontale R-Zyklen müssen in den alten R-Spaltenraum fallen. Beides sind lineare Bedingungen. Dann im Quotienten nach den 112 alten Ψ-Spalten die linearen Restriktionen auf den vertikalen Ψ-Kern testen. Beim beweglichen 108er wurde für jede gewählte Ergänzung zuerst ein fester vertikaler Restrangraum für R gewählt und anschließend auf dem linearen Raum der dafür zulässigen Hebungen geprüft. Die beiden Sätze von Tests haben daher unterschiedliche Reichweite.

## 5. Kleinere Bausteine und Graphgewichte

**Endliche Profilrechnung:** Ein 38er für ⟨4,2,6⟩ ließe sich mit dem 89er zu 127 addieren. Im ausgeglichenen Reye-Zweikanalmodell müsste er ℓ=10, rk R=14 und D=16 haben. Auf einer Geraden sind maximal zwei Gewichte unabhängig. Für jeden Stern mit s anliegenden Termen und größter Geradenvielfachheit d gilt nach Fables lokalen Vollheitsfiltern d≤k≤min(2,⌊2s/3⌋,s−d). Von 996.216 Geradenvielfachheiten (16 Einträge in {0,1,2}, Summe zehn) lassen 1.368 diese Rangbilanz grundsätzlich zu; es ergeben sich 14.400 Sternrangprofile. Für jedes Profil vereinige die Einzelgeraden an jedem Rang-eins-Stern in einer Äquivalenzklasse; Doppelgeraden belegen den ganzen Gewichtsraum. Bei 12.672 Profilen hat ein nomineller Rang-zwei-Stern dadurch tatsächlich nur Rang eins. Die verbleibenden 1.728 Profile erzwingen ein Dreieck mit gemeinsamer Gewichtsrichtung. Das ist ein Ausschluss dieses Modells, nicht des 38ers selbst.

**Messung:** Für 32+95 braucht man einen Reye-Kern bei m=15, ℓ=25, D=40, rk R=35 und rk Ψ=100. Der beste Pilot erfüllt die ersten Bilanzen, bleibt aber bei Ψ-Rang 98. Vier Läufe mit jeweils vier Millionen Vorschlägen; 1.840 Durchläufe bis zur globalen Rangbewertung. Keine Vollständigkeit.

**Messung:** Direkte gemeinsame Suche im 33-Term-Kern mit Gewichten e_i−e_j auf sieben Graphknoten (sechs unabhängige Gewichtskoordinaten). Die Dimension des Gewichtsraums jeder Geraden und jedes Sterns ist der Rang seines Graphen. Sind zwei Knoten einer Gewichtskomponente verbunden, liegt ihre Differenzrichtung im Geradenspann. So lässt sich der Einrichtungsfilter für alle 21 Differenzrichtungen vor der globalen Rangrechnung auswerten. Vier Läufe mit jeweils 2,5 Millionen Vorschlägen, 6.912 globale Bewertungen mit richtiger Breite (Wiederholungen möglich). Beste Kerne: D=52, rk R=46, rk Ψ=130. Drei der vier besten ausgegebenen Kerne bestehen anschließend auch den vollständigen Schnittfilter aus §3, nicht nur dessen 21 Richtungsprüfungen. Kein oberes Rangzeugnis.

## 6. Empfehlung für die Ablage und einen späteren Angriff

**Entscheidung:** Jetzt archivieren, die Palomar-Einreichung nicht aufhalten. Gegenlesung zuerst für §2 (insbesondere (Z1)→Unabhängigkeit des rechten Paares, die Sternzeilen beim Schnitt und beide Gleichheitsbilanzen). §3 danach unabhängig nachrechnen. Die älteren Einzelnotizen bleiben Rechenanhänge und brauchen nicht als neue Ergebnisse gezählt zu werden.

**Offen:** Wenn der Strang wieder aufgenommen wird, nicht noch einmal denselben 108er verlängern, die Zahl der Tausche blind erhöhen oder größere Einrichtungsfiguren suchen. Ein sinnvoller neuer Test: Für jede der drei echten 131er-Relationen die von ihren Termbeiträgen benötigte minimale Dimension im **Gewichtsraum** bestimmen, nach erlaubten Basiswechseln innerhalb jeder Geraden. Ein belastbares Zwischenziel ist ein Zweirichtungsmodell oder ein Ausschluss jeder solchen Darstellung. Erst aus einem reproduzierbaren Kopplungsmuster einen neuen direkten 33-Term-Kern entwerfen. Abbruch, wenn nur die bekannten Rangprofile reproduziert werden. Für einen etwaigen Kandidaten zuerst rk R=46, D=52, rk Ψ=132 prüfen, dann alle 25.600 Brent-Koeffizienten des ausgeschriebenen Verfahrens. Ergebnisse über F₁₀₀₀₇ getrennt von rationalen oder körperuniformen Ergebnissen melden.

## 7. Prüfkern zum Einrichtungsfilter

**Reproduktion:** Den JavaScript-Block als Datei reye-richtungsfilter.mjs speichern und mit Node.js ausführen. Für die Kandidatenprüfung optional die drei Dateien 33.local, 33.fast und 33.plant aus dem gepinnten Astra-Ordner als Kommandozeilenargumente angeben. Die letzte Protokollzeile jeder Datei wird gelesen. Es wird keine externe Bibliothek benötigt.

```javascript
import {readFileSync} from "node:fs";

const P=10007, mod=x=>(x%P+P)%P, inv=Array(P).fill(0);inv[1]=1;for(let i=2;i<P;i++)inv[i]=P-Math.floor(P/i)*inv[P%i]%P;
const zero=n=>Array(n).fill(0), tr=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>r[i]));
function lin(A,n=A[0]?.length??0){const B=Array(n);let r=0;for(let row of A){row=row.map(mod);for(let i=0;i<n;i++)if(row[i]){if(!B[i]){const v=inv[row[i]];for(let j=i;j<n;j++)row[j]=row[j]*v%P;B[i]=row;r++;break;}let a=row[i];for(let j=i;j<n;j++)row[j]=mod(row[j]-a*B[i][j]);}}return {r,B,ns(){let out=[];for(let j=0;j<n;j++)if(!B[j]){let v=zero(n);v[j]=1;for(let i=n-1;i>=0;i--)if(B[i]){let s=0;for(let h=i+1;h<n;h++)s+=B[i][h]*v[h];v[i]=mod(-s);}out.push(v);}return out;}}}
const S=[[0,1,2],[0,3,4],[0,5,6],[0,7,8],[9,1,4],[9,3,2],[9,7,6],[9,5,8],[10,1,6],[11,1,8],[11,3,6],[10,3,8],[10,7,4],[11,5,4],[11,7,2],[10,5,2]];
const pts=[[1,1,0,0],[1,0,1,0],[0,1,-1,0],[1,0,-1,0],[0,1,1,0],[0,1,0,-1],[1,0,0,1],[0,1,0,1],[1,0,0,-1],[1,-1,0,0],[0,0,1,-1],[0,0,1,1]];
const N=S.map(a=>lin([pts[a[0]],pts[a[1]]]).ns());

function psi1(l,w){return N[l].flatMap(n=>[0,1].map(a=>{let v=zero(288);for(let j=0;j<6;j++)for(let q=0;q<4;q++){v[S[l][a]*24+j*4+q]=w[j]*n[q];v[S[l][2]*24+j*4+q]=-w[j]*n[q];}return v;}));}

const lineSet = mask => S.map((_,i)=>i).filter(i=>(mask>>i)&1);
const rows = S.map((_,l)=>psi1(l,[1,0,0,0,0,0])
  .map(v=>v.filter((_,i)=>i%24<4)));
const good = new Uint8Array(1<<16); good[0]=1;
const bad=[];
for(let m=1;m<(1<<16);m++){
  let minimal=true;
  for(let u=m;u;u&=u-1) if(!good[m^(u&-u)]){minimal=false;break;}
  if(!minimal) continue;
  const ls=lineSet(m), r=lin(ls.flatMap(l=>rows[l]),48).r;
  if(r===4*ls.length) good[m]=1;
  else bad.push({ls, rank:r});
}
const count={};for(const x of bad){const n=x.ls.length;
  count[n]=(count[n]??0)+1;
  if(x.rank!==4*n-1)throw new Error("unexpected defect");
}
console.log("minimal forbidden:",count,"independent including empty:",good.reduce((a,b)=>a+b,0));
if(count[3]!==48||count[6]!==64||bad.length!==112)throw new Error("unexpected counts");
for(const file of process.argv.slice(2)){
  const a=readFileSync(file,"utf8").trim().split("\n").at(-1).split(/\s+/).map(Number);
  if(a.length!==245)throw new Error("expected an e=6, ell=33 log row");
  const L=a.slice(14,47);
  const W=Array.from({length:33},(_,i)=>a.slice(47+6*i,53+6*i));
  const A=S.map((_,l)=>lin(W.filter((_,i)=>L[i]===l),6).ns());
  const fails=bad.filter(({ls})=>lin(ls.flatMap(l=>A[l]),6).r<6);
  console.log(file,{rankPsi:lin(L.flatMap((l,i)=>psi1(l,W[i])),288).r,
    sharedDirectionObstructions:fails.length});
}
```

