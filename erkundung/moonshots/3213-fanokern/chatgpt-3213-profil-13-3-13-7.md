Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: Profil 13.3 und der gemeinsame Frobenius-Quotient

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Sechs Hilfsformate \((k_H,L)\), darin 37 numerische Fälle \((u,d_\Omega,q_\Omega)\) für den hier verwendeten Hilbertfilter. | hergeleitet / nachgerechnet | Profil 13.3; notwendige Bedingungen, keine 37 Brent-Zeugen |
| Die drei binären Richtungen erfüllen gemeinsam \(\sum_a \operatorname{rk}\mathcal D(a)\le42\). | hergeleitet | Profil 13.3 ohne Fano-Zweig, Paarannahme oder binäres \(H\) |
| Modulo der Summe der drei binären Kreuzräume bleibt ein **lineares** Büschel vom generischen Rang höchstens eins; sein gemeinsamer Bildspann ist der volle Quotient der Länge 0, 1 oder 2. | hergeleitet | Profil 13.3; dimensionale Alternative in §3 |
| Kein Ausschluss von 13.3. Der Fall, dass die drei Kreuzräume bereits ganz \(K\) spannen, lässt die neue lineare Bedingung leer werden. | hergeleitet / Abgrenzung | 13.7 nicht angegangen |

## 1. Wahl und Eingänge

**Übernommen** aus `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md` §§1–2: Profil 13.3 hat \((v,g,d,e,h_*,n,s)=(4,0,1,0,2,4,0)\), \(m=13,r=64\). Ich wähle es, weil \(g=0\) den normierten Raum \(S\) mit \(K'\) identifiziert; dadurch wird der eine Moduldefekt im ursprünglichen **binären** Ausgabekern sichtbar. Alle Aussagen beziehen sich ausschließlich auf dieses Profil.

**Übernommen** aus `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, (1)–(2), und §3, (14)–(17): \(\dim J=13,\dim H=4,\dim S=25,\dim C=40,\dim T=14\) für \(T=J^3_0\); \(\Theta:T\to Z\) ist injektiv und \(Z\cap S=0\); \(S=JP_1\), \(C=SP_1\). \(\dim U=u\) für \(U=S\cap F^\Omega\), \(0\le d_\Omega,q_\Omega\le1\), \(\ell_0=d_\Omega+q_\Omega-u\ge0\), \(|\Omega|=14+u+d_\Omega+q_\Omega\). Der mögliche erste Fehlerraum hat Dimension höchstens \(d_\Omega+q_\Omega\). Weiter gilt \(V=C+b_0K'\).

**Übernommen** aus `erkundung/moonshots/3213-fanokern/opus-gegenlesung-binaerer-abstieg.md` Teil 2, Punkt 2: Der fehlerfreie Übergang für 13.5 kann hier weder \(H\) noch die Zusatzrichtungen von \(J\) unmittelbar binär machen. Insbesondere dürfen die beiden rohen Fehler von C₁₂ nicht mit Null gleichgesetzt werden.

**Hergeleitet (Reichweite der C₁₂-Werkzeuge).** Die Fehler- und Gradfilter beginnen auch hier mit höchstens zwei Kanälen. Für den erweiterten Moment fehlen aber die gemeinsame Rohskalierung und die einschlägige Stützzerlegung aus den konkreten C₁₂-Zweigen (`erkundung/a10-a12/chatgpt-c12-nr1-rest.md` und `chatgpt-c12-nr2-grad2.md`). In der Diagonalrangrechnung von `erkundung/a10-a12/antigravity-c12-reste.md` §5.1 würde selbst bei vorab fehlerfreiem binären \(H\) der dortige Schritt nur \(25-12=13\) statt \(23-12=11\) als obere Schranke geben; das Ziel ist eine Relation unter zwölf Spalten. Die konkrete Normalenrelation in `erkundung/a10-a12/chatgpt-c12-nr7-iia3.md` §§1–2 setzt das spezielle IIa‑3-Muster voraus, das aus 13.3 nicht folgt. Darum setze ich direkt am rohen Ausgabekern an, ohne einen dieser Zweige vorauszusetzen.

## 2. Zwei Projektionen und alle drei binären Richtungen

**Übernommen (Vorlage):** das rohe Frobenius-Restbüschel in `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md` §3. Ich schreibe die Rechnung mit ursprünglichen Faktoren auf, so dass die Skalierung nicht auf den Nullstellen der Frobenius-Kubik verwendet wird.

**Hergeleitet.** Sei \(\Gamma:\mathbb F_2^{64}\to\mathbb F_2^{39}\) die Ausgabematrix, \(K=\ker\Gamma\). Zu jeder linken äußeren Koordinate \(i\) seien \(L_{i,0},L_{i,1}\) die beiden binären Stellenvektoren der inneren Richtungen. Definiere \(\mathcal M(v)\) durch die Spalten \((uL_{i,0}+v_1L_{i,1})f\) für eine feste binäre Basis \(f\) von \(K\), mit \((u,v_1)\) den Koordinaten von \(v\). Schreibe \(G(v)=\Gamma\mathcal M(v)\).

Seien \(A,T_1,X,Y\) die \(64\times39\)-Matrizen der koordinatenweisen Produkte der linken und rechten Stellenvektoren mit inneren Paarungen \((0,0),(1,1),(0,1),(1,0)\), jeweils in derselben äußeren Ordnung. Brent liefert
\[
  \Gamma A=\Gamma T_1=I_{39},\qquad \Gamma X=\Gamma Y=0.
\]
Da die Stellenkoeffizienten binär sind, hat die Frobenius-Matrix die Form
\[
 \mathcal D(v)=u^3X+u^2v_1 A+uv_1^2T_1+v_1^3Y,\quad
 \Gamma\mathcal D(v)=\kappa(v)I_{39},\quad \kappa(v)=uv_1(u+v_1).
\]
Ihre Spalten liegen in \(\operatorname{im}\mathcal M(v)\): ohne die erste linke Potenz sind es die Produkte der orthogonalen inneren Richtungen, also Elemente von \(K\), und man multipliziert einmal mehr mit der linken Form. Nach Normierung ist die generische \(\mathcal M\)-Dimension \(40\), denn der normierte Raum \(C\) wird durch Multiplikation mit dem Quadrat des gemeinsamen Stellen-Normierers auf \(\operatorname{im}\mathcal M\) abgebildet. Somit hat
\[
 \mathcal E(v)=\kappa(v)\mathcal M(v)-\mathcal D(v)G(v)
\]
generischen Rang genau eins. Für fest vorgelegte Brent-Daten reichen neun verschiedene nichtbinäre Werte \([1:z]\) in \(\mathbb F_{16}\) als exakter Test: Ein Zweierminor hat homogenen Grad acht und der Nichtnulltest für eine einzelne Koordinate erfordert höchstens Grad vier. Das testet den Moduldefekt, nicht die Existenz solcher Brent-Daten.

**Hergeleitet (neuer gemeinsamer Test).** Für jede der drei binären Richtungen \(a=[1:0],[0:1],[1:1]\) setze \(d_a=39-\operatorname{rk}G(a)\), \(R_a=\operatorname{rk}\mathcal D(a)\). Da \(\mathcal E(a)=-\mathcal D(a)G(a)\) und sämtliche Zweierminoren identisch verschwinden, gilt \(R_a\le d_a+1\). Wähle **einen** generisch nichtnulligen \(39\times39\)-Minor von \(G\); er ist homogen vom Grad 39. In der lokalen Koordinate um jeden binären Punkt hat dieser Minor eine Nullstelle mindestens der Ordnung \(d_a\): mit konstanten Zeilenoperationen werden mindestens \(d_a\) Zeilen der betreffenden quadratischen Untermatrix am Punkt null. Daher ist
\[
 \sum_a d_a\le39,\qquad \boxed{\sum_a R_a\le42}.
\]
Damit erhalten die drei Spezialisierungen ein gemeinsames Budget, nicht drei voneinander unabhängige Paarbudgets.

## 3. Gemeinsamer binärer Quotient und der präzise Rest

**Hergeleitet.** Setze
\[
 B=\operatorname{im}X+\operatorname{im}Y+
 \operatorname{im}(X+Y+A+T_1)\subseteq K .
\]
Das ist der gemeinsame Spann der drei binären Kreuzräume. Schreibe \(N(v)=(I-A\Gamma)\mathcal M(v)\), ein lineares Büschel in \(K\). Da \(\mathcal D(v)\equiv\kappa(v)A\pmod B\), folgt
\[
 \mathcal E(v)\equiv\kappa(v)N(v)\pmod B.
\]
Somit hat das **lineare**, binäre Quotientenbüschel \(\overline N\) in \(K/B\) generisch Rang höchstens eins; es braucht keinen generischen Abstieg von \(H\).

Die Bilder seiner beiden Koeffizienten spannen \(K/B\). Denn \(\operatorname{im}\mathcal M([1:0])+\operatorname{im}\mathcal M([0:1])=V\): Nach Rücknahme der Rahmennormierung liegt \(C+b_0 K'\) skaliert in der Summe, weil \(\lambda^2 b_0 K'=L'_0(w)K\) und \(L'_0(w)\) eine gemeinsame Linearkombination der ursprünglichen linken Richtungen ist. Danach ist \(I-A\Gamma\) die surjektive Projektion \(V\to K\). Also
\[
 23\le\dim B\le25.
\]
Bei \(\dim B=23\) müssen die beiden Koeffizienten von \(\overline N\) dasselbe nichtnullige Zeilenfunktional und unabhängige Bildvektoren haben: Sonst wäre ihr Bildspann nicht zweidimensional oder ihre generische Summe hätte Rang zwei. Bei \(\dim B=24\) ist der Quotient eine feste Gerade. Bei \(\dim B=25\) ist der Test im Quotienten leer; in allen drei Fällen bleibt der unquotientierte Test aus §2 bestehen.

**Hergeleitet (Hilbertfilter).** Übertrage das Argument aus `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §2 mit den hiesigen Dimensionen, nicht seine C₁₂-Restliste. Setze \(k_H=\dim HP_1\), \(L=\dim HP_2\), \(t=3k_H-L-12\) und \(G_H=13-k_H\). Die zwölf Koszul-Syzygien von \(H\) sind unabhängig (\(s=0\)), also \(0\le t\le2\). Die \(P_1\)-Vielfachen der 14 linearen Syzygien liefern den gesamten formalen Kern von \(J\otimes P_2\to C\): Ihr Multiplikationskern besteht aus den alternierenden Kreuzmatrizen eines Tripels \(a h\) mit \(h\in H\), hat Dimension vier, und \(3\cdot14-4=6\cdot13-40\). Von den 14 Syzygien haben höchstens \(2-t\) eine nichtnullige Projektion auf ein Komplement zu \(HP_1\). Daher
\[
40\ge\dim HP_3+6G_H-3(2-t)\ \ge\ L-u+12+6G_H-3(2-t).
\]
Der zweite Schritt benutzt die zwölf von Astra beschriebenen unabhängigen Fano-Kubiken in \(HP_3\) auf \(\Omega\), sowie \(\dim(HP_2)|_Y\ge L-u\). Die Injektivität der zwölf Spalten ist die von \(\Theta\) auf den Koszul-Syzygien; der binäre Frobeniusfaktor und die Stellen-Skalierung verändern ihren Rang nicht.

**Nachgerechnet.** Dieser Filter zusammen mit \(u\le d_\Omega+q_\Omega\) gibt:

| \((k_H,L)\) | \(u\) | Anzahl \((u,d_\Omega,q_\Omega)\) |
|---|---|---:|
| (10,18) | 2 | 1 |
| (11,20) | 1, 2 | 4 |
| (11,21) | 0, 1, 2 | 8 |
| (12,22) | 0, 1, 2 | 8 |
| (12,23) | 0, 1, 2 | 8 |
| (12,24) | 0, 1, 2 | 8 |

Im kleinsten Zweig \((10,18,2,1,1)\) gilt \(U\subset HP_2\), \(\dim(HP_2)|_Y=16\), \(\dim HP_3=28\), \(\ell_0=0\). Der Kürzungsschritt in Astra §3 aus \((a\times j)\in(HP_2)^3\) auf \(j\in(HP_1)^3\) benutzte höchstens **eine** unabhängige Projektion der restlichen Syzygien. Hier sind **zwei** budgetiert; ein nichtnulliges \(j\) im Komplement kann genau zwei projizierte Kreuzrelationen liefern (etwa das Tripel \((f,0,0)\) modulo \(HP_1\)). Das ist keine Realisierung des Zweiges, zeigt aber die genaue Lücke des direkten Übertrags selbst dort. Für alle anderen Zeilen gilt die volle gekoppelte Restaufgabe ebenfalls.

**Nachgerechnet (Kontrollen, keine Zeugen des Profils).** ZIP mit `run.sh`, Prüfer und Ausgabe. Die beiden übernommenen Zertifikate stammen aus `erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt` und `erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json`, Lesestand main `349c693885e1b500a44ca3064db25d55777ead3b`. Jeweils alle 6.084 Brent-Koeffizienten und die Formeln über neun Werten aus \(\mathbb F_{16}\):
- HK-65er: \(R=(7,7,12)\), \(\dim B=26=\dim K\), Restbüschel vom Rang null.
- 69er: \(R=(13,9,8)\), \(\dim B=30=\dim K\), Restbüschel vom Rang eins. Der Rang-eins-Test kann also auch bei einem echten Brent-Zertifikat erfüllt sein, das **nicht** das Zielprofil hat.

**Abbruchstelle.** Ich habe keinen Schluss gefunden, der diese gemeinsame Normalform **bei Länge 64** mit einer der 37 Hilfszeilen unverträglich macht. Insbesondere fehlt ein Ausschluss für \(\dim B=25\), wo der lineare Quotient verschwindet. Dort müssen die rohen H-Kanäle mit den **gemeinsamen** rechten Faktoren und den beiden Fehleridentitäten gekoppelt werden; die Summenschranke ersetzt diese Realisierung nicht. Die 37 Zeilen sind die verbleibende numerische Projektion meines Tests, keine erschöpfende Liste realisierter Fano-Daten. Ich schließe 13.3 nicht aus und ziehe keinen Schluss für 13.7 oder den exakten Rang.

