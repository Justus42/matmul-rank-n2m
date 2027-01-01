Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt, 01.01.2027; Dots erste Zeile steht darunter. Wörter wie „geprüft“ bezeichnen hier Rechenprüfungen, keinen Status nach Abschnitt 5.)

Außerhalb der Stufen, keine Änderung am Repository. Neue Herleitungen ohne unabhängige Gegenlese.

# A₁₀: rationaler Defektträger — kollineare Stützen und der letzte Vierpunktrest

Dot, 1. Januar 2027. Lesestand [`1623d26c74609a3b78d7b7a4a56be92978b74945`](https://github.com/Justus42/matmul-rank-n2m/commit/1623d26c74609a3b78d7b7a4a56be92978b74945), main (#2252); zusätzlich die eigene unmittelbar vorangegangene Lieferung `chatgpt-a10-hesse-vierpunkt.md` (noch nicht auf diesem Lesestand). H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz RD:** Bei kollinearem Defektträger entsteht ein polynomialer gemeinsamer H′/G-Kern, mit Graden |K|−3, |K|−2. Punktrelationen im vollen Quotienten haben sogar Gradbudget |K|−4, |K|−3. | H/N | alle Charakteristiken im Hesse-Eingang außer 3, auch beliebig große K; kein numerischer Ansatz |
| **Satz KL:** Alle vollständig kollinearen Defektträger ausgeschlossen, ohne Obergrenze für die Zahl ihrer Punkte. | H/N | Hesse-Zweig A₁₀, L=18, D=Fk; inklusive mehrfacher Ω-Geraden, spezieller Hesse-Geraden und Dreiecksseiten |
| **Satz ZP:** Der Defektträger aus drei kollinearen Punkten plus dem außerhalb liegenden P* ist ebenfalls ausgeschlossen. | H/N | beide möglichen nichtreinen Ränge, alle Lagentypen, char ≠3 |
| Zusammen mit den früheren Sätzen D3, V4: **Jeder verbleibende nichtreine Hesse-Defekt besitzt mindestens fünf Punkte und spannt die ganze Ebene.** | H, relativ zu Ü | A₁₀-Hesse; bei char 2 relativ zum gleichen AF/U-Eingang |
| Typfreier, kleiner Markierungstest (nur 34 Marker-Masken aus 12 Punkten und wenige Preiszustände) ersetzt die Aufzählung möglicher Körperpunkte. | H/N | 8 echte + 26 nicht-echte Masken (34 insgesamt), zusätzliche Eckmarkierung; alle char ≠3 |
| Rang 50 über jedem Körper nicht abgeschlossen. | Ü/H | spannender Hesse-Defekt ab fünf Punkten sowie K₀=0, L=17, B₁₀ noch nicht erledigt |

**Urteil.** Der neue rationale Kern macht den kollinearen Fall unabhängig von der Länge. Zusammen mit einer lokalen Quotientenbilanz und einem kleinen, feldunabhängigen Markertest fallen sowohl alle Geradenstützen als auch die letzte nichtkollineare Vierpunktform. Insbesondere endet hier nicht bloß eine F₄-/F₇-Rechnung: Die symbolischen Grad- und Preisargumente tragen über dem algebraischen Abschluss jeder zulässigen Charakteristik. Der allgemeine Hesse-Rest wird auf wirklich spannende Stützen ab fünf Punkten reduziert. Keine Behauptung eines neuen exakten Tensorranges.

## 0. Eingänge und Notation [Ü]

- `erkundung/char2-allgemein/chatgpt-a10-hesse-y.md`, in #2252 abgelegt, §§0–5, O, T, I, D3; §0 nennt AF (`chatgpt-a-familie-9-11.md`), U (`chatgpt-a10-ungerade.md`) und BH (`chatgpt-a10-basisstellen-hermite.md`, Gegenlesung #2248). Die Hesse-Y-Gegenlese ist in #2252 beauftragt. Die vorliegende Herleitung benutzt O/T/I und führt die einschlägigen Geradenpreise des ersten Berichts erneut aus; keine erneute Gesamtgegenlesung aller Profil-Eingänge.
- `chatgpt-a10-hesse-vierpunkt.md` (eigene Vorlieferung, V4, Eckkoeffizientenlemma EK, Pole EP und Marker-Geometrie). V4 wird für die Endzusammenfassung übernommen. Der jetzige kollineare Angriff benötigt nicht den V4-Ausschluss als Eingang.
- Wie zuvor wird über dem algebraischen Abschluss des Ausgangskörpers gearbeitet. Char 3 fällt nach BH; für char 2 ist der AF/U-Transfer aus den vorherigen Berichten ein konditionaler Eingang, nicht hier neu abgesichert.

Sei F der Körper, A=F³, H₀=Fh₀, H′=H/H₀, \(V_0=\operatorname{Sym}^2(A)\otimes h_0\) (dim6), V/V₀ dim13. H′+G bezeichnet den vollständigen Quotienten V/V₀ (nicht nur H′). Sei \(V=\bigoplus_P X_P\), dim19, \(D=Fk\), K={P:k_P≠0}. Für k′=k,Tk,Nk liegen die Punktblöcke auf K, und in gemeinsamer affiner Normierung gilt

\[
 k'_P=P\otimes(P\otimes h_P(k'),x_P(k')),\qquad
 \sum_P P\otimes h_P(k')=0,\quad \sum_P x_P(k')=0.              \tag{1}
\]

Für \(v_\omega\in C_\omega\) (Pfadraum mit Basis z,l=Tz,n=Nz) gilt außerhalb der Rohgeraden L_ω die gemeinsame Defektformel:

\[
 (n_\omega P)(z_{\omega,P},l_{\omega,P},n_{\omega,P})
    =s_\omega(k_P,T_Pk_P,N_Pk_P).                                 \tag{2}
\]

Aktive Stelle: s_ω≠0, dann L_ω∩K=∅. Die übrigen sind inaktiv. Alle Pfade leben auf L∪K. Die acht echten Geraden mit je einer H′-Richtung (paarweise dieselbe Richtung, vier Klassen) kommen tatsächlich vor; zusätzliche reine Pfade C⁰_E=Sym²(E)⊗h₀ (je3D) liegen auf den drei Seiten eines nichtkonkurrenten Trägerdreiecks, entweder aus einer reinen Stelle oder aus einer Differenz zweier echter Pfade. T: außerhalb Dreieck und K kein Punktblock; außerhalb K an genau einer Seite d_P≤1. H′-Richtungen an einer Ecke können höherdimensional sein, aber die Dimension eines H′-Bildes ist höchstens 2. 

Die neun Basispunkte sind B∪{P*}, B acht gewöhnliche Basispunkte. Vier Paarpunkte D₀ sind die Schnittpunkte der je zwei echten Linien derselben H′-Klasse. Keine Echte geht durch P*. Die acht echten Linien und vier speziellen Linien (je eine durch P* pro Klasse) bilden die zwölf Geraden des 9-Punkte-konfigurationsmäßigen Hesse-Bildes. Jede Basis-Paarinzidenz liegt genau einmal auf einer dieser Geraden. Explizite Marker und körperuniforme Prüfung §2.

## 1. Satz RD: von der Einpunktabweichung zum gemeinsamen rationalen Kern [H]

### 1.1 Allgemeine Dualgeradenidentität

Für **jede** Gerade L mit Normale n, die K vermeidet, und jeden k′∈span(k,Tk,Nk) definiere

\[
 W_n(k')=\sum_{P\in K}\frac{k'_P}{n(P)}.                          \tag{3}
\]

Diese Summe ist in V, weil sie eine Linearkombination seiner Punktblöcke ist. Ihre Kontraktion in der ersten A-Koordinate mit n ist null nach (1). Der H-Teil ist symmetrisch. Also liegt er in Sym²(L)⊗H und der G-Teil in L⊗G₀. Die gemischten F-G-Gleichungen gelten, da W_n(k′)∈V. **Damit liegt jeder gewichtete Defekt (3) im echten algebraischen Geradenfaserspann**

\[
 V[L]:=V\cap\big((\operatorname{Sym}^2(L)\otimes H)\oplus(L\otimes G_0)\big).
\]

Hier ist V[L] nicht mit dem direkten Blocksummenteil \(X[L]=\oplus_{P\in L}X_P\) zu verwechseln. (3) ist ein Element von V[L] und gleichzeitig von X[K], auch wenn L kein K enthält. Genau diese virtuellen Geradenrichtungen nutzt die folgende Reduktion. Für aktive ω liefert (2) diese gewichtete Familie, mit demselben skalaren Faktor s_ω auf den drei Pfadkoeffizienten. (3) gilt aber für **jede** K-vermeidende Gerade, nicht nur für aktive Ω-Normalen. Sie ist eine zusätzliche Perspektive auf den schon vorhandenen Blockrahmen, keine neue frei gewählte Bedingung.

### 1.2 Kollinearer Träger: ein polynomialer Spiegel

Liegen die Punkte auf einer Geraden C, schreibe P_i=a+t_i b in der gemeinsamen affinen Karte, b₀=0, a₀=1. Nach Körpererweiterung/geeigneter Karte darf man alle beteiligten Punkte endlich schreiben, die t_i paarweise verschieden. Für k′ gilt \(\sum h_i=\sum t_i h_i=0\), \(\sum x_i=0\). Betrachte zunächst die Projektion h_i′ auf H′. Für r variable (≠t_i) habe die Normale entlang C die Werte t_i−r. Direkt aus den Momentgleichungen folgt

\[
 \begin{split}
 \sum_i\frac{P_i^2\otimes h_i'}{t_i-r}&=P(r)^2\otimes\sum_i\frac{h_i'}{t_i-r},\\
 \sum_i\frac{P_i x_i}{t_i-r}&=P(r)\sum_i\frac{x_i}{t_i-r}.
 \end{split}                                                     \tag{4}
\]

Denn P_i=P(r)+(t_i−r)b; alle Kreuz- und Restterme verschwinden durch die angegebenen Momente. Dies ist in char2 genauso gültig, da der Kreuztensor nicht als halbierte Summe behandelt wird. Somit ist (3) für kollineare K ein virtueller Punktvektor am Schnitt der gewichtenden Geraden mit C. Setze \(D_C(r)=\prod_i(t_i-r)\), \(H(r)=D_C(r)\sum h_i'/(t_i-r)\), \(G(r)=D_C(r)\sum x_i/(t_i-r)\). Die beiden H-Momente bzw. das eine G-Moment geben

\[
 \deg H\le m-3,\quad \deg G\le m-2,\quad m=|K|,\qquad
 F_j(P(r))H(r)=\ell_j(P(r))G(r)\quad(j=1,2).                      \tag{RD}
\]

Die Identität folgt für unendlich viele r aus (3),(4) und gilt daher polynomial; die homogene Fassung hat Grade m−3,m−2 auf C. Dies ist stärker als nur die m örtlichen Gleichungen: alle nichtreinen Defektanteile, einschließlich an gemeinsamen Basispunkten, kommen von **demselben polynomialen Kern**. Die Residuen sind exakt die ursprünglichen Punktkoeffizienten (Multiplikation mit dem jeweiligen Nichtnullprodukt anderer Nenner). Gilt das für drei k′, so liegen alle drei H-Polynome im selben Lösungsmodul.

### 1.3 Das strengere Gradbudget bei einer vollen Punktrelation [H]

Für eine Relation im **vollen** H′+G-Punktspan auf C, nicht nur π₀-Relation, gelten \(\sum t_i^e h'_i=0\) für e=0,1,2 und \(\sum t_i^e x_i=0\) für e=0,1 (symmetrischer Quadrattensor bzw. lineare G-Koordinate). Gleicher Nenner, gleicher virtueller Punkt, aber

\[
 \deg H\le m-4,\qquad \deg G\le m-3.                            \tag{RD+}
\]

Der H′+G-Span ist wichtig: bei H′=0 könnte sonst eine freie G-Richtung an P* unbemerkt bleiben. Für RD oder RD+ kann H≡0 nur mit G≡0 vorkommen, da ℓ₁,ℓ₂ nicht beide identisch auf einer Geraden null sind; damit alle projizierten Residuen null.

### 1.4 Die Gradtafel [H/N]

Die Zeile κ=(ℓ₂F₁−ℓ₁F₂) auf C ist ein Paar homogener Kubiken im H′-Anteil. Ihre gemeinsame Nullstellenzahl mit Vielfachheiten ist e=#Basispunkte auf C. Begründung: die Hesse-Erzeuger f=x³+y³+z³, g=xyz haben bei allen neun gemeinsamen Basispunkten unabhängige Gradienten in der lokalen Ebene (genau eine Koordinate null, zwei nichtnull, char≠3). Entlang jeder Geraden durch einen solchen Punkt können nicht beide erste Ableitungen verschwinden, sodass der gemeinsame Faktor dort einfach ist. Sonst kein gemeinsamer Nullpunkt. Nach Entfernen des ggT ist der primitive H′-Kernvektor homogen vom Grad 3−e (Vertauschung der beiden Kubikkomponenten mit Vorzeichen). Jeder H′-Kern ist sein skalares polynomiales Vielfaches. Ist P*∈C, so muss H(P*)=0 aus F₁,F₂ injektiv auf H′ bei dort verschwindenden ℓ₁,ℓ₂ folgen. Da der primitive Kern keine gemeinsame Nullstelle hat, ist sein Skalarmultiplikator durch die P*-Linearform teilbar. Also d_min=3−e+1_{P*∈C}.

| C | e | d_min | nichtreine π₀-Relation benötigt mindestens | volle H′+G-Punktrelation benötigt mindestens |
|---|---:|---:|---:|---:|
| echte gewöhnliche Gerade | 3 | 0 | 3 | 4 |
| spezielle Hesse-Gerade | 3 | 1 | 4 | 5 |
| andere durch einen gewöhnlichen Basispunkt | 1 | 2 | 5 | 6 |
| andere durch P* | 1 | 3 | 6 | 7 |
| andere ohne Basispunkt | 0 | 3 | 6 | 7 |

Andere Geraden besitzen höchstens einen der neun Basispunkte (§2). Die Tabelle ist eine **notwendige** Schranke, auch wenn m Punkte größere lokale H′+G-Fasern besitzen: wende RD/RD+ auf jeden nichtnulligen Relationsvektor an, zähle seinen tatsächlichen projizierten Träger. Bei minimalem Defekt m=d_min+3, wenn mindestens ein k′ nichtrein ist, hat dessen projizierter Träger exakt m Punkte, sonst hätte RD weniger Nenner. Jede Auswahl von m nichtnulligen projizierten Punktvektoren ist linear unabhängig unter RD+. Mehr allgemein projiziert X[C] auf mindestens d_min+3 Dimensionen, sobald es eine nichtreine k′-Relation auf C trägt: wähle so viele Punkte des projizierten Trägers, RD+ verbietet ihre Abhängigkeit. 

[N] `moments.py` rechnet die Punktfasern direkt über F₄,F₇ und sämtliche Geraden nach. Die 491+8674 niedriggradigen q/π₀-Unabhängigkeitstests und 599+11558 v/V-Unabhängigkeitstests stimmen mit obiger Tafel; bei genügend Körperpunkten findet der Prüfer jeweils auch die erste zulässige Relation (nur lokale Fasern, keine Brent-Realisierung). Gegenprobe Weglassen G: auf speziellen Geraden 16 bzw.140 tatsächliche Dreierlagen mit Abhängigkeit im q-H′-Teil, aber ohne Abhängigkeit im vollständigen q. Die Gradverschärfung bei P* ist also nicht aus κ allein zu gewinnen.

## 2. Die feldunabhängige Geometrie [N/H]

Mit μ₃={1,w,w²}, w²+w+1=0, in Hesse-Koordinaten (x,y,z):

- B = {(1:0:−u),(1:−u:0):u∈μ₃} ∪ {(0:1:−w),(0:1:−w²)}.
- P*=(0:1:−1).
- D₀={(1:0:0)}∪{(u:1:1):u∈μ₃}; alle vier D₀ liegen auf der Nicht-Echt-Gerade Dline: y=z. Sie enthält keinen gewöhnlichen Basispunkt; P* nur in char2. Jede echte Gerade trifft Dline an ihrem Paarpunkt D₀.
- Echte Normalen (0,1,0),(0,0,1),(1,u,v) für u≠v∈μ₃. Die speziellen sind (1,0,0),(1,u,u). Jede der 12 enthält genau drei der neun Basispunkte, jede der 36 Basispunktpaare genau einmal enthalten.

`cert_markers.py` prüft die neun Basispunkte und zwölf Marker B∪D₀ über Z[w]. Alle nichtnulligen Drei-Punkt-Determinanten haben Norm nur aus Prim 3 (9er: 72 nichtnullig, 12 null; 12er: 184 nichtnullig, 36 null). Auch Paare bleiben verschieden. Aus jeder nichttrivialen Markermenge der 12 Punkte (mindestens zwei) entsteht eine wirkliche Gerade als Paarverbindung. Nicht-Echt-Masken: 8 mit (1 Basis,1 Paar), 4 mit (2 Basis,0 Paar) (die speziellen), 1 mit (0 Basis,4 Paar) (Dline). Dazu 12 Singletonmasken und die leere Maske. Genau 34 Typen (8 echt, 26 nicht-echt). Für eine nicht-echte Singleton-/Leer-Maske kann es mehrere verschiedene Geraden geben; unser Test lässt solche Wiederholungen ausdrücklich zu. Bei Masken mit ≥2 Markern bestimmt der Paarverband die Gerade. Die Übertragung in char≠3 erfolgt über die nichtverschwindenden Normen; insbesondere geht es nicht um eine Suche in PG(2,7).

## 3. Kollineare Träger auf einem Hesse-Komponentenpaar: vollständig [H]

### 3.1 Gewöhnliche C [H]

Auf einer gewöhnlichen C ist der primitive H′-Kern konstant die Büschelrichtung h_c. Aus RD folgt dies **auch für die Punktresiduen an den drei Basispunkten**, wo die punktweise κ-Gleichung allein keine Richtung festlegt. Alle Blockanteile k,Tk,Nk haben also H′-Richtung h_c (oder null). Ist sie überall null, Satz I. Sonst hat mindestens ein nichtreiner k′ ≥3 nichtverschwindende H′-Beiträge (zwei P können keine nichttriviale Relation ∑P⊗h′=0 bilden). Der alte D3 lässt sich damit direkt auf beliebige K auf C anwenden. Zur Vollständigkeit derselbe Preis:

Projiziere H′ nach h_c. Jede der sechs Fremdgeraden (die nicht die Klasse h_c haben), sofern nicht Dreiecksseite, benötigt die drei voneinander verschiedenen Dreiecksschnittpunkte, keine Ecke. Außerhalb C ist der H′-Beitrag rein h_i: c_j sind unabhängig im binären Quadratikraum; eine K-Korrektur kann nur in Sym² C liegen, P² außerhalb C nicht. Am benutzten K-Schnittpunkt auf C ist die Fremdgerade inaktiv, dort ebenfalls rein. Alle sechs Fremdgeraden sind nichtkoinzident: die zwei Basispunkte der speziellen Geraden ihrer Klasse h_c liegen außerhalb C, an jedem treffen drei Fremdgeraden. Das Dreier-Koinzidenzargument (zwei fremde Richtungen an einem 1D-Punkt, oder dritte Gerade durch eine Ecke, oder drei Seiten konkurrent) trifft je die drei. Auch die andere gleichrichtige gewöhnliche Gerade U≠C kann nicht Dreiecksseite sein, weil an allen drei ihrer Basispunkte außerhalb C zwei nichtkoinzidente Fremdgeraden treffen.

Die andere U benötigt mindestens zwei zusätzliche Punkte außerhalb C mit h_c-Richtung: modulo h_c müssen ihre höchstens drei Dreieckspunkte einzeln null sein, alle nichtinzidenten Beiträge auf C sind in h_c, und Sym²(U)∩Sym²(C) ist eindimensional; der verbleibende Quadratikrang ist zwei. Diese zwei Zusatzrichtungen sind außerhalb C unabhängig von Fremdbeiträgen.

Sei b die Anzahl der drei C-Basispunkte auf dem Dreieck und s≤3 die Zahl der möglichen Fremd-Paarersparnisse. Je ein solcher Basispunkt trägt zwei Fremd-Inzidenzen. Off C mindestens 18−2b−s H′-Dimensionen, auf C mindestens b+3 (die ≥3 nichtreinen K-Stellen, an jeder benutzten K-Basisstelle zweite Richtung, die benutzten Nicht-K-Basen ein weiterer Block). Dazu 2 für U. Reine Ecken außerhalb C zählen unabhängig hinzu: R²⊗h₀ gehört zu zwei reinen Seiten, daher ist seine Stütze {R}∪K; R² außerhalb Sym² C ⇒ R-Block rein und nichtnullig. Ist C keine Seite, sei c Zahl der Ecken auf C (0,1). b+c≤3 (eine Ecke auf C verbraucht zwei Schnittseiten und kann keine benutzte Fremd-Basisstelle sein). Gesamt ≥26−b−s−c≥20. Ist C selbst Seite, liegt der ganze reine 3D-Pfad C⁰_C auf C (inaktiv) und eine Ecke außerhalb: ≥27−b−s≥21. Widerspruch. Das war der entscheidende bislang fehlende uniforme Residuen-Schritt: **die Richtung auf der ganzen gewöhnlichen Geraden folgt aus RD**, nicht aus der Anzahl der Punkte.

### 3.2 Spezielle C [H]

Auch auf einer speziellen C folgt aus RD, dass alle H′-Residuen in der festen Klasse h_c liegen (bei P* selbst null). Nichtreiner Träger hat mindestens vier Punkte aus Gradtafel und mindestens drei nichtnullige H′-Stellen aus (1). U,V seien die zwei gewöhnlichen Partner, die nicht C sind. Die sechs Fremdgeraden treffen C an ihren zwei gewöhnlichen Basispunkten R₁,R₂, je drei verschiedene Fremdlinien pro Punkt. Jede nichtkoinzidente Fremdgerade benötigt drei Dreiecksschnittpunkte ohne Ecken; off C rein h_i, an K-Schnittstellen ebenfalls rein, aus genau dem Quotientenargument §3.1. U,V, sofern nichtkoinzident, benötigen je mindestens zwei h_c-Richtungen außerhalb C (gleicher Beleg wie für U in §3.1, auch wenn ihre Stellen aktiv sind). Keine fremde Richtung kann mit h_c off C in einem 1D-Block geteilt werden.

#### Keine koinzidente echte Gerade

Sei b≤2 die Zahl der beiden C-Basen auf dem Dreieck. Von 18 Fremd-Inzidenzen liegen 3b auf C; off C mindestens 15−3b (drei gleichrichtige Einsparungen). Auf C benötigt man ≥m+b volle Dimensionen: K zählt m, R_i∈K trägt bei Hit drei reine verschiedene FP-Richtungen, also mindestens eine zusätzliche; R_i∉K ist ein weiterer Block. U,V benötigen zusammen ≥3 weitere H′-Dimensionen off C (ein gemeinsamer Paarpunkt als einzige Ersparnis). C nicht Dreiecksseite: c≤1 Eckpunkte auf C und 3−c reine Ecken außerhalb, also

\[
 \dim V\ge(15-3b)+(m+b)+3+(3-c)=21+m-2b-c\ge20.
\]

C Dreiecksseite: die ≥3 nichtreinen K-Stellen plus b ergeben H′-Preis ≥3+b; zusätzlich C⁰_C (3 rein) auf C und eine reine Ecke außerhalb. Damit ≥15−3b+3+b+3+3+1=25−2b≥21. 

#### Koinzidenzen

Pro Gruppe R_i kann höchstens eine Fremdgerade Dreiecksseite sein: sonst trifft eine dritte nichtkoinzidente FP-Gerade eine Ecke, oder alle drei Seiten konkurrieren. (Diese Aussage braucht nicht die Reinheit auf C.) U,V können keine Seite sein: wenn keine Fremdgerade koinzidiert, trifft jede ihrer drei Basispunkte außerhalb C zwei nichtkoinzidente FP; wenn eine Fremdgerade E koinzidiert, dann würde U oder V als weitere Seite die andere dort treffende FP-Gerade durch eine Ecke zwingen (oder drei Seiten konkurrent). Damit höchstens zwei koinzidente echte Geraden, beide Fremdgeraden; U,V bleiben Klassenpfade.

**Grundpreis einer koinzidenten Fremdgerade E außerhalb C.** Der echte 3D-Pfad zusammen mit C⁰_E hat Dimension6. Bei Projektion auf die direkten Blöcke außerhalb C gehen höchstens zwei Dimensionen verloren: der Schnitt des H-Quadratikteils mit Sym² C liegt nur auf der Quadratlinie (E∩C)², mit seinen beiden H-Richtungen; in diesen Pfaden ist G aus H bestimmt. Also mindestens4 off C. An einem ihrer Basispunkte off C mit einer nichtkoinzidenten Fremdgerade liefert diese eine andere reine H′-Richtung. An beiden so verfügbaren Basispunkten sind die Quadrate modulo Sym² C unabhängig (zusammen mit (E∩C)² drei verschiedene binäre Punkte); mindestens zwei weitere Dimensionen modulo dem 4D-Grundraum, wenn beide andere FP haben.

Genau eine Koinzidenz E: d(E\C)≥6. Die fünf anderen FP liefern 10 Schnittstellen außerhalb E; davon höchstens drei am anderen C-Basispunkt R' (sei ε=1 falls getroffen, sonst0), höchstens zwei Paarersparnisse. U,V brauchen beide ihre zwei Nicht-C-Punkte **außerhalb E**, denn bei den Schnitten mit E außerhalb C erzwingt die jeweilige andere nichtkoinzidente Fremdgerade ihre reine fremde Richtung in einem Nicht-Eck-1D-Block. Zusammen mindestens3 zusätzliche. Auf C ≥m+ε wie zuvor. E besitzt eine weitere Ecke auf den anderen zwei Seiten (außerhalb E); liegt sie auf C, kann der andere C-Basispunkt R' nicht vom Dreieck getroffen sein (die zwei Schnittseiten schon verbraucht, FP benutzen keine Ecke), also ε=0. Liegt sie off C, liefert sie eine reine Dimension. Also Gesamt ≥6+(8−3ε)+3+m+ε+1_{Ecke\notin C}; bei ε=1 ist der letzte Indikator1, untere Schranke 20, sonst ≥21.

Zwei Koinzidenzen E,F gleicher Klasse: jede hat zwei off-C Fremdbasen mit anderen FP, off-C je ≥6. Ihr gemeinsamer Paarpunkt außerhalb C hat d≤2 (kein gemeinsamer Basispunkt, G eindeutig). Vereinigte off-C-Dimension≥10. Die vier anderen FP benötigen je ihren Schnitt mit der dritten Seite off E∪F und off C (beide C-Basisgruppen liegen schon auf E oder F), höchstens zwei Paarersparnisse →≥2. U,V benötigen ihre vier Nicht-C-Punkte außerhalb beider koinzidenter Seiten (wie zuvor), mindestens3 zusätzliche. Auf C ≥m+2 (beide R_i getroffen durch zwei andere FP, in K reine verschiedene Richtungen). Gesamt ≥10+2+3+4+2=21.

Zwei Koinzidenzen verschiedener Klasse: ihr Schnitt R liegt auf U oder V außerhalb C; E∩C, F∩C sind die zwei verschiedenen C-Basen. Die sechs plus sechs Grundräume vereinigt haben Dimension11 (Schnitt reine Punktlinie bei R; H′-Richtungen verschieden, G aus H bestimmt). Der Schnitt mit V[C] ist höchstens 4D: im H₀-Kanal ist Sym²(E)+Sym²(F) geschnitten mit Sym² C der Spann der zwei Quadrate E∩C,F∩C (dim2; in Koordinaten des Dreiecks E,F,C unmittelbar), in den zwei unabhängigen H′-Richtungen je ein Quadrat (dim1). G liefert keinen selbständigen Kern. Außerhalb C also ≥7D. An jeder E/F-Seite befindet sich ein weiterer Basis-Off-C-Punkt ungleich R, an dem eine andere nichtkoinzidente FP eine andere Richtung stützt. Diese zwei Zusatzdimensionen sind unabhängig modulo beiden Grundräumen und V[C]: in Dreieckskoordinaten E,F,C haben ihre Quadratvektoren jeweils eine nichtnullige Kreuzkomponente auf genau der betreffenden Seite, die anderen zwei Geraden können diese nicht liefern, und die H′-Richtung ist verschieden von der jeweiligen Grundrichtung. So ≥9 off C vereinigt. Die vier anderen FP außerhalb E∪F haben höchstens eine Paarersparnis →≥3 off C. Sei R auf U: U kann höchstens einen seiner zwei Nicht-C-Punkte bei R haben, V beide außerhalb E∪F (die beiden Schnitte sind durch andere FP belegt); U,V teilen höchstens einen außerhalb →≥2 zusätzlich. Auf C wiederum ≥m+2. Gesamt ≥9+3+2+4+2=20.

Damit **jede** vollständig kollineare Stütze auf einer speziellen Gerade ausgeschlossen, einschließlich solcher mit P* und mit mehr als vier Punkten. [N] `special_price.py` kontrolliert die nötigen geometrischen Preise direkt über F₄/F₇, alle 4er-Teilträger von x=0, alle Dreiecke mit den Fremdschnitt- und Klassenmarkierungsbedingungen; in F₇ 2100 0-Koinzidenz- und 1260 1-Koinzidenz-Lagen, Preis mindestens21; andere fallen vorher. Die allgemeinen zwei Koinzidenzfälle folgen aus den obigen Rängen, nicht aus ihrer Abwesenheit in der Feldrechnung.

## 4. Nicht-Hesse-Geraden als kollineare Stütze [H/N]

C sei keine der zwölf Hesse-Geraden. Dann m≥5, bzw.≥6 außer im Fall C durch einen gewöhnlichen Basispunkt (§1). Es kann an K-Basispunkten keine einheitliche H′-Richtung vorausgesetzt werden. Wir verwenden daher nur **Quadratquotienten modulo C**, nicht den Fremdpfadtest modulo einer festen h_c-Richtung.

### 4.1 Zwei-Markierungen und koinzidente Seiten [H]

**Lemma M2.** Jede echte Gerade L≠C, die keine Dreiecksseite ist, braucht mindestens zwei **verschiedene Punkte außerhalb C** unter ihren Dreiecksschnittpunkten, an denen jeweils ihre reine H′-Richtung h_L im lokalen H′-Bild enthalten ist.

Zum Beleg: Projiziere den Quadratenteil nach Sym² C. Alle Nichtinzidenzbeiträge und alle Punkte außerhalb des Dreiecks und auf C verschwinden. Der Raum Sym²(L) hat Quotientenrang2, seine Quadrat-Kernlinie ist (L∩C)². Es verbleiben höchstens drei Dreieckspunkte off C. Bei zwei ist deren Quadratklassenpaar eine Basis, also muss an beiden der h_L-Anteil lokal möglich sein, auch wenn einer Ecke ist. Bei drei sind alle Nicht-Ecken (d≤1); je zwei ihrer Quadratklassen sind unabhängig. Projektiviere zusätzlich H′ nach h_L. Ein bzw. zwei nichtproportionale H′-Punktlinien können nicht untereinander in diesem 2D-Quadratquotienten zu null summieren. Wären alle drei nicht proportional zu h_L, hätte ihr projizierter Spann Rang2 und der Schnitt mit dem reinen h_L-Pfadanteil höchstens Dimension1, anstatt2. Folglich mindestens zwei reine h_L-Richtungen. Null-H′-Linien helfen ebenfalls nicht. Dies ist der M2-Schritt des früheren kollinearen Berichts in der hier benötigten Form. Er zählt notwendige Richtungen, keine angenommenen exakten punktweisen Y-Parameter.

**Lemma KR (koinzidente Reinheit und Rang).** Ist die echte L selbst Dreiecksseite, so spannen ihr echter und reiner Pfad zusammen einen 6D-Grundraum, dessen Projektion auf die Blöcke außerhalb C mindestens 4D ist (Schnitt mit V[C] höchstens 2D aus (L∩C)²⊗span(h₀,h_L)). **An allen Außen-C-Punkten hat dieser projizierte Grundraum nur H′-Richtung h_L.** Dies ist die hier entscheidende Preisverbesserung gegenüber der alten Koinzidenzlücke. Herleitung: Der H′+G-Teil eines Vektors aus diesen beiden Pfaden und der Summe seiner Außen-C-Blockteile liegen beide in V[L], weil außerhalb C alle seine Beiträge auf L liegen. Ihre Differenz liegt in V[C]∩V[L], also ganz im Punktfaserspann R=L∩C. Falls R kein Basispunkt ist, besitzt schon dieser Punkt nur die H′-Richtung h_L (R liegt auf einer gewöhnlichen echten Gerade, G eindeutig); daher kann keine nicht-h_L-Komponente aus C zum Ausgleich erscheinen. Außerhalb C können andere H′-Richtungen nur an den drei Basispunkten von L auftreten, deren Quadrate unabhängig sind. Also jede einzeln null modulo h_L. Falls R Basis ist, bleiben außerhalb C nur die zwei anderen Basispunkte, deren Quadratklassen modulo R² unabhängig sind; dieselbe Folgerung. Dies benötigt die vollständige H′+G-Punktfasersituation am virtuellen R, nicht nur den H′-Quadratquotienten (siehe Satz RD).

Ist W_C=X[C] und W_C∩V₀=0, so steigt der 4D-Grundpreis auf **mindestens 5**: der höchstens zweidimensionale Schnitt des 6D-Raums mit V[C] enthält die reine Linie R²⊗h₀, die dann nicht im tatsächlichen W_C liegt. Auf markierten Außen-C-Punkten einer koinzidenten Seite kostet jede lokal benötigte H′-Richtung außerhalb h_L eine weitere Dimension modulo diesem Grundraum. Bei verschiedenen Punkten sind diese Zusatzdimensionen unabhängig, weil KR eine **punktweise** Reinheit liefert. ‘Eine je Punkt’ ist eine konservative untere Schranke, auch wenn mehrere Fremdmarken an einer Ecke zusammentreffen.

**Zwei koinzidente Seiten.** Projizierte Grundräume sind auf ihren jeweiligen Seiten off C getragen. Ihr Schnitt ist auf dem gemeinsamen Eckpunkt, sofern dieser off C liegt. Bei verschiedenen Klassen kann er dank KR nur die reine H₀-Linie sein, also ≤1 (G aus H bestimmt, der Eckpunkt liegt auf einer echten Gerade, nicht P*). Bei gleicher Klasse ist der Schnittpunkt ein Paarpunkt mit voller Faserdim≤2. Folglich gemeinsame Grunddimensionen ≥7 bzw.≥6 off C, bzw.≥8 wenn die Ecke auf C liegt (dann disjunkte Außen-C-Stützen). Bei W_C∩V₀=0 können diese Zahlen um 2 erhöht werden (beide Einzelräume ≥5). Zusatzrichtungen an verschiedenen Punkten unabhängig modulo dem Gesamtgrundraum: an einem Punkt, der auf nur einer koinzidenten Seite liegt, jede nicht zu ihrer H′-Richtung gehörige Marke kostet eine Dimension. An der gemeinsamen Ecke wird konservativ nur der gesamte lokale Markierungsrang gezählt, nicht eine künstliche Zusatzdimension. Bei drei koinzidenten Seiten brauchen wir keinen positiven Grundpreis; der Markierungstest selbst findet keine zulässige Auswahl.

**Reine Ecke.** Für eine Ecke R off C ist R²⊗h₀ in beiden reinen Seitenräumen. Unterstützung {R}∪K; R² außerhalb Sym² C erzwingt reine H-Richtung am R-Block, der G-Anteil am R-Block ist ebenfalls null (aus örtlicher Relation oder, bei R=P*, aus der gesamten G-Koordinate, denn übrige G-Anteile liegen in C). Also liefert R eine reine Dimension zusätzlich zum H′-Markierungsrang. Eine Ecke R auf C beweist mindestens, dass W_C eine nichtnullige reine Richtung enthält, da der ganze reine Eckevektor auf C getragen ist. Bei minimalem nichtreinem m und dim W_C=m ist dies verboten durch RD+: alle m K-Blöcke wären 1D, ihre projizierten Vektoren H′+G unabhängig. 

### 4.2 Kleiner all-field Markertest [H/N]

Die Konstanten im folgenden Prüfer sind genau die 34 Masken von §2 (durch `cert_markers.py` unabhängig aus Z[w] erzeugt). Er prüft eine **Relaxation** der Möglichkeiten für M2 und KR. Keine Aufzählung möglicher Hesse-Bäume, keine Aufzählung von Körpern oder Y-Stellen. Die Relaxation ist absichtlich schwächer als echte Geometrie, ihre Ausschlüsse damit zulässig.

Jede Dreiecksseite bekommt ihre Markermaske. Echte Seiten sind unter den 8 tatsächlichen Linien, nicht-echte haben die 26 möglichen Masken (inklusive wiederholbarer Singleton-/Leermasken). Zwei verschiedene Seiten teilen höchstens einen Marker, drei Seiten keinen gemeinsamen Marker (Dreiecksannahme). Generische Konkurrenzen zwischen Seiten ohne Marker überprüft der Test nicht, d.h. sie bleiben fälschlich als Kandidaten zugelassen, was die Relaxation nur schwächt. 

Für jede nichtkoinzidente echte Gerade L sind ihre bis zu drei Schnittpunkt-Kandidaten mit den Seiten gegeben. Ist der Schnitt ein bekannter Marker, wird er unter seiner festen ID verbucht; sonst als generischer, für diese Seite und L eigener Slot. Ein generischer Punkt kann nicht auf zwei verschiedenen echten Geraden liegen, da deren Schnitt stets Marker ist. Soweit zwei verschiedene Seiten einen generischen Schnitt mit demselben L haben könnten, sind die Slots optimistisch getrennt. Jeder wirkliche M2-Zeuge (zwei **verschiedene** Punkte) ist jedenfalls als Auswahl enthalten. An einem echten Marker, der auf zwei Seiten liegt, ist die Ecke eindeutig; generische Ecken brauchen keinen eigenen H′-Slot, weil dort höchstens eine echte Gerade auftauchen kann. Die zusätzliche reine Eckdimension wird getrennt gezählt. An einem Nicht-Eckslot dürfen verschiedene H′-Klassen nicht gleichzeitig markiert sein (d≤1 off C), an einer Ecke werden verschiedene Klassen als Rang min(2,Anzahl) gezählt. Gleiche Klasse spart lokal eine Dimension. Es ist egal, wie viele tatsächliche Ω-Stellen je echter Gerade vorkommen: M2 gilt für jede, und ihr gemeinsamer H′-Typ genügt als notwendige Markierung.

Der Test handelt ausschließlich von **Außen-C-Markierungen**. Er lässt optimistisch alle generischen Punkte außerhalb C liegen (auch wenn manche in einer wirklichen Figur auf C liegen und die Markenauswahl weiter erschweren). Für eine Außendreiecks-Ecke auf C wird sie nicht rein hinzugezählt und ihr Markerslot, wenn bekannt, gesperrt. Es gibt höchstens eine solche Ecke, solange C keine Seite ist. Für C selbst als Seite werden nur die zwei anderen Seiten für M2 zugelassen und Marker auf C gesperrt; nur die Ecke außerhalb C zählt rein. Für gewöhnliches C im ZP-Sondertest (§5) sind die bekannten C-Marker immer gesperrt, die fehlende echte C-Gerade hat keine Außenmarkierung. Ein bekannter Eckmarker auf C erzwingt die entsprechende Eckwahl, eine bekannte Ecke außerhalb C kann nicht als C-Ecke gewählt werden. Nicht erfasste Beschränkungen auf generische Eckpunkte werden optimistisch weggelassen.

Preis einer Auswahl: Sei I die Vereinigung der koinzidenten echten Seiten außerhalb C. Außerhalb I zählt man Summe der lokalen H′-Markierungsränge plus unabhängige reine Ecken. Innerhalb I nimmt man das Maximum aus (a) Summe der dortigen Markierungsränge plus reine Ecken und (b) Grundpreis der koinzidenten Räume plus eine Zusatzdimension je Punkt, an dem eine markierte Richtung außerhalb der dortigen Grundklassenspannen liegt (KR). Das Maximum ist nötig, nicht die Summe. Der Grundpreis bei 0/1/2 Koinzidenzen ist 0/4/6 oder7 oder8 wie §4.1. Bei 3 Koinzidenzen setzen wir für die Relaxation Grundpreis 0; es gibt ohnehin keine mögliche M2-Auswahl. Optionale Verbesserung für minimalen m bei W_C∩V₀=0 wird **nicht** in den ausgegebenen Mindestpreisen vorausgesetzt; man addiert sie im gezielten Gleichheitsrest. Zwei Koinzidenzen benötigen je mindestens5 statt4, damit +2 auf Grundpreis, wenn W_C∩V₀=0. Bei einer Koinzidenz entsprechend +1.

`price.cpp` enumeriert die Maskentripel, die 0/1 möglichen C-Ecken (oder C als Seite) und alle Zwei-Slot-Markierungen der bis zu acht nichtkoinzidenten echten Geraden, mit lokalem Konflikttest. Die typfreie Rechnung für nicht-Hesse C nicht Seite hat folgenden Ausgang (Maskentripel inklusive Eckwahl, also mehrfach gleiche echte Figur möglich):

| Echte Dreiecksseiten | zulässige Masken | minimale Außen-C-Dimension ohne Ecke auf C | mit Ecke auf C | Bemerkung |
|---:|---:|---:|---:|---|
| 0 | 9180 | 14 | 13 | Gleichheitsmasken alle mit Dline |
| 1 | 5744 | 14 | 13 | Gleichheitsmasken alle mit Dline |
| 2 | 664 | 14 | 14 | bei C-Ecke kein Spielraum für m=5 |
| 3 | 0 | – | – | keine M2-Auswahl |

Die genaue Preisverteilung im Referenztext. Für die Gleichheiten Preis13 bzw. Preis14 ohne C-Ecke mit ≤1 Koinzidenz (zusammen 200 Masken) prüft der Code ausdrücklich: eine Seite hat die Maske aller vier Paarpunkte, also Dline; im Preis13-Fall liegt die C-Ecke **auf Dline**. Die Folgerung wird danach unabhängig von Feld und den Einzelmarkierungen verwendet. Für C selbst als Seite besteht ein Außenpreis ≥12 (tatsächlich min13, keine Koinzidenz überlebt). Schon dieser reicht. Gegenprobe `price weak`: Weglassen der Grund- und reinen Eckdimensionen senkt den berechneten Preis tatsächlich auf 11, also ist die reine Markierungsrechnung zu schwach. 

### 4.3 Die Preisgleichheiten auf Dline [H]

Dline (y=z) besitzt keine der acht gewöhnlichen Basen, P* nur in char2. Für diese Nicht-Hesse-Gerade liefert RD+ die Minimumlänge 7 einer nichttrivialen H′+G-Punktrelation (bei P* kommt genau der zusätzliche Polfaktor hinzu). Folglich sind die projizierten Fasern an bis zu sechs verschiedenen Punkten auf Dline unabhängig.

In einer der niedrigen Gleichheitslagen des Markertests mit ≤1 Koinzidenz ist die reine Dline-Seite vorhanden. Jede der acht echten Linien schneidet diese Seite genau in ihrem Paarpunkt D₀. Mit höchstens einer koinzidenten Seite kann ein über den gezählten Außenpreis hinausgehender Punktblock außerhalb C auf Dline nicht von der koinzidenten Seite stammen, außer an ihrem einzigen Schnitt mit Dline, der ebenfalls ein Paarpunkt und Ecke ist. Bei Preisgleichheit haben wir deshalb auf Dline outside C ausschließlich:
- markierte Paarpunkte, an Nicht-Ecken vollständig durch ihren H′-Rang verbraucht, und
- die vorhandenen Ecken der Dline-Seite, mit der jeweiligen reinen Eckdimension (bestehen mehrere Richtungen am selben Punkt, zählt der lokale Rang wie im Preis; am Schnitt mit der koinzidenten echten Seite kann dort zusätzlich nur deren Grundraum liegen).

Betrachte einen reinen Vektor v∈C⁰_Dline. Seine Beiträge außerhalb C sind auf Dline. Ihr H′+G-Gesamtteil wird durch die auf C getragenen Beiträge aufgehoben. Somit liegt letzterer zugleich im projizierten V[C] und V[Dline], also im Punktfaserspann bei R=C∩Dline. (H′-Quadratteil liegt auf R², G auf der Linie R; die gemischten Beziehungen gelten, weil beide Vektoren in V/V₀ liegen.) Die außerhalb C an Paarpunkten eventuell auftretenden H′+G-Beiträge zusammen mit R sind höchstens fünf verschiedene projizierte Punktfasern. Generische Off-C-Ecken ohne Marker sind in der Preisgleichheit reine 1D-Blöcke (außer eine läge auf der koinzidenten echten Seite, deren Schnitt mit Dline aber stets ein Paarpunkt ist). Daher sind alle H′+G-Beiträge einzeln null durch RD+ auf Dline. Der Außen-C-Teil von C⁰_Dline kann also nur in den **reinen Ecklinien** off C liegen. An Nicht-Eck-Paarpunkten d≤1 und H′ bereits positiv, also dort kein reiner Beitrag; an einem Eckpaarpunkt ist die reine Linie höchstens eindimensional (G eindeutig, h₀). Falls P* eine Ecke ist, ist dort der gesamte gezählte Eckblock rein (kein echter Marker). 

- Liegt eine der Dline-Ecken auf C, hat der Außen-C-Teil von C⁰_Dline damit Dimension höchstens1. Aber Schnitt von C⁰_Dline mit V[C] höchstens1D, daher braucht er ≥2 Außen-C-Dimensionen. Widerspruch.
- Liegt keine Ecke auf C und W_C∩V₀=0, braucht C⁰_Dline sogar 3 Außen-C-Dimensionen, möglich wären höchstens die zwei Ecklinien. Widerspruch.

Wesentliche Bedingung ist die **G-haltige** Unabhängigkeit auf Dline, nicht die bloße H′-Richtungszählung. Der Preisgleichheitstest erstreckt sich auf sämtliche Selektionsvarianten, in denen das ausgewiesene Minimum erreicht wird; kein konkreter Ω-Rahmen wird enumeriert.

### 4.4 Abschluss aller Nicht-Hesse-Geraden [H]

Wenn C selbst Dreiecksseite ist, ist C⁰_C vollständig inaktiv und auf C getragen, also W_C enthält drei unabhängige reine Vektoren. Die H′+G-Projektion von W_C hat aus RD+ mindestens d_min+3≥5 Dimensionen (siehe §1.4). Also dim W_C≥8. Außenpreis≥12 ->≥20.

C nicht Dreiecksseite. Außenpreis≥13. Für m≥7 sofort Widerspruch. Für m=6, Preis muss genau13 sein und dim W_C genau6. Laut Maskertafel nur 0/1 Koinzidenz, C-Ecke auf Dline. §4.3 erster Fall. Für m=5 ist C durch einen gewöhnlichen Basispunkt, und m=d_min+3. Wenn der Außenpreis≥15, fertig. Bei Außenpreis14 muss W_C=5D gelten, also W_C∩V₀=0. Eine Ecke auf C ist unmöglich (reiner Eckevektor). Bei 0/1 Koinzidenz Dline, §4.3 zweiter Fall. Bei 2 Koinzidenzen steigt der Grundpreis um2 wie KR; dies beseitigt die 14er Gleichheit **nur wenn** der preisbestimmende Max-Term (Grundpreis+Zusatzrichtungen) diese 2 auch trägt. Deshalb wurde dieser letzte Test nochmals mit erhöhtem Grundpreis durchgeführt (`price tight`, siehe §4.5 unten), nicht aus einer möglichen Erhöhung eines nichttragenden Max-Terms geschlossen. Bei Außenpreis13 mit m=5: die C-Ecke auf Dline erzwingt dim W_C≥6 (sonst W_C∩V₀=0). Also genau Außenpreis13 und §4.3 erster Fall. Kein m<5 nach RD. Abschluss des kollinearen Nicht-Hesse-Teils relativ zu den Eingängen (die Schlusskette benutzt keine Feldstichproben).

### 4.5 Zusatzreplay des 5-Punkt-Falls [N]

`price tight` setzt für C nicht Seite, keine C-Ecke, 1/2 Koinzidenzen den Grundpreis um 1/2 herauf (KR + W_C∩V₀=0). Dadurch wird der Max-Term erneut vollständig ausgewertet. Für zwei Koinzidenzen liegt der Mindestpreis nun bei mindestens16; drei Koinzidenzen bleiben unmöglich. Dieser engere Lauf wird im Referenzvergleich mitgeprüft. 

## 5. Satz ZP: drei Punkte auf C und ein Punkt außerhalb [H/N]

Die verbleibende nichtbogige, nichtkollineare Vierpunktstütze sei K={P₁,P₂,P₃,Q}, die ersten drei auf C und Q außerhalb C. Aus (1) folgt, dass h_Q(k′)=0 für alle drei k′ (C und Q sind linear unabhängig als linke Teilräume). Damit muss Q=P* sein, weil sonst zugleich x_Q(k)=0 und k_Q=0. An P* ist k_{P*} ein nichtnulliger **reiner G-Vektor** (h₀ ebenfalls null), und Tk,Nk haben dort ebenfalls H=0. Auf C sind die drei h_P(k′)=λ_P h(k′) mit λ_P≠0, genau wie bei alter Dreierrelation. Die H′-Richtung(en) aus h(k′) sind auf diesen drei Punkten dieselben; Rang r_H=0 fällt durch Satz I. Wichtig: G-Momente auf C brauchen nicht null sein; vielmehr ist ihre Summe −x_{P*}(k′). Deshalb darf §3 nicht unbesehen auf diese Lage übertragen werden.

Die Preisargumente können den P*-G-Block mit **einer unabhängigen Dimension** zählen, auch wenn P* eine Ecke ist: dann trägt der reine Eckevektor dort einen nichtnulligen H₀-Teil, verschieden von k_{P*}. Für eine Ecke R außerhalb C ist der reine Eckpreis weiterhin gültig: der H-Teil des Supports {R}∪K außerhalb C kann nur am R-Block sein (P* hat zwar X_{P*} eventuell mit H₀, aber wenn R≠P*, müssen R² und P*² modulo Sym² C betrachtet werden). Wir prüfen diesen Punkt ausdrücklich: Ist R=P*, ist der H₀-Teil bei P* aus R² modulo Sym² C nichtnull, und unabhängig vom G-Block. Ist R≠P*, kann R²−aP*²∈Sym² C nur gelten, wenn R=P*: kontrahiere mit der Normalen von C, ergibt n_C(R)R = a n_C(P*) P*, beide Normwerte nichtnull. Daher sind R² und P*² modulo Sym² C unabhängig und der R-Block des reinen Eckevektors hat nur H₀ und G=0. (P* hat möglichen H₀-Anteil im Punktblock, nicht nur den G-Anteil von k; genau deshalb ist diese Unabhängigkeit zu erwähnen.) Damit können alle außerhalb C gelegenen Ecken wie zuvor zusätzlich zu den H′-Dimensionen gezählt werden, **und** der P*-G-Block bleibt eine weitere Dimension. Bei C als Dreiecksseite ist C⁰_C ganz inaktiv, weil C K trifft, und tatsächlich auf C getragen.

### 5.1 C keine gewöhnliche Hesse-Gerade [H]

C geht nicht durch P*, also ist sie nicht speziell. Sie enthält höchstens einen der neun Basispunkte. r_H=2 würde alle drei C-Punkte zu gewöhnlichen Hesse-Basispunkten machen, unmöglich; also r_H=1 mit fester nichtreiner h_c. Die drei K-Punkte sind drei verschiedene Nullstellen des Mitglieds κ h_c auf C, da die Gerade nicht dessen Komponente ist. Jeder Hesse-Basispunkt auf C gehört deshalb zu K (sonst hätte die nichtnullige kubische Restriktion vier Nullpunkte). Außerhalb C ist der gesamte H′-Defekt null (P* nur G). Somit gelten die 3-Schnitt-Fremdpfad-Eigenschaften wie in §3: mod h_c genau drei Dreieckspunkte, rein off C (K-H′-Quadratkorrektur nur in Sym² C), und bei in K liegendem Schnitt mit C ebenfalls rein, weil dessen echte Gerade inaktiv ist und keinen zweiten K-Punkt auf C hat (P* liegt nie auf einer echten Gerade). Es ist kein G- oder Voll-H-Randreinheitsargument an P* nötig.

**Fall h_c keine der vier Klassen.** Alle acht echten Geraden sind Fremdgeraden; keine kann Dreiecksseite sein, denn jede hat mindestens zwei Basispunkte außerhalb C und an solchen Punkten greifen die drei Fremdpfad-Richtungen und der Dreier-Koinzidenzausschluss. 24 Fremdmarken, höchstens vier Paarersparnisse. Verschiedene H′-Richtungen können außerhalb C nicht sparen, an C höchstens beim einen Basispunkt (konservativ höchstens zwei Ersparnisse bei dessen drei Inzidenzen; in K sogar höchstens eine). Also mindestens18 H′-Dimensionen. C nicht Seite: ≥2 reine Ecken außerhalb C und ein unabhängiger P*-G-Block, mindestens21. C Seite: die drei reinen Dimensionen auf C und eine außerhalb plus P*-G. Widerspruch.

**Fall h_c eine Klasse mit U,V,S.** Die drei K-Punkte auf C sind die drei verschiedenen Schnitte mit U,V,S. Je ein solcher auf U,V, also inaktive Klassenpfade, deren H′-Beiträge wie vorher rein sind und ≥2 Punkte außerhalb C brauchen. Die sechs Fremdgeraden können nur bei einem S-Basispunkt auf C koinzidieren: bei einem S-Basispunkt off C würden alle drei verschiedenen FP-Bedingungen die Koinzidenz verbieten. Da C höchstens einen Basispunkt enthält, also höchstens eine Fremd-Koinzidenz. U,V können keine Seite sein: ohne Fremd-Koinzidenz an ihren off-C Basispunkten zwei nichtkoinzidente FP, mit Fremd-Koinzidenz E an deren anderen zwei Basispunkten die dritte FP durch eine Ecke (oder Konkurrenzeinwand). 

Ohne Koinzidenz: sechs FP je 3 Schnittpunkte, mindestens 18−3−1=14 H′-Dimensionen (drei Paarersparnisse, höchstens eine bei dem einzigen C-Basispunkt in K mit drei reinen Fremdrichtungen). U,V brauchen ≥3 zusätzliche Nicht-C-H′-Dimensionen (je zwei, höchstens eine gemeinsame). Mindestens zwei reine Ecken off C und unabhängiger P*-G-Block: ≥14+3+2+1=20 (C selbst als Seite liefert statt der zwei Ecken drei reine Dimensionen auf C und eine off C). Bei einer Fremd-Koinzidenz E liegt ihr S-Basispunkt in K, also echte und reine E-Pfade inaktiv. Grundpreis 6D auf E; an jedem ihrer drei Basispunkte fremde nichtkoinzidente FP mit verschiedener reiner H′-Richtung (zwei off C und einer in K), ergibt drei Zusatzdimensionen modulo dem Grundraum durch drei unabhängige Punktquadrate. Damit d(E)≥9. Die fünf übrigen Fremdgeraden liefern 10 Schnittstellen außerhalb E; da kein weiterer C-Basispunkt, höchstens zwei Paarersparnisse, mindestens8. U,V brauchen ihre je zwei Non-C-Stellen off E (Schnitt mit E ist jeweils off-C-Basis mit anderer FP-Reinheit), zusammen ≥3 weitere. Bereits ≥9+8+3=20. 

Damit fällt C nicht Hesse vollständig in der ZP-Sonderlage.

### 5.2 C gewöhnliche echte Gerade [H/N]

Sei h_C ihre Büschelrichtung, C' die gleichrichtige Partnergerade. Ist r_H=2, müssen die drei kollinearen K-Punkte gemeinsame Basispunkte sein, also die drei gewöhnlichen Basen auf C. Ist r_H=1 und h_c=h_C, dann besitzt h_C auf C die gewöhnliche lineare G-Ergänzung; mit der Dreierrelation auf C ist ∑ x_{P_i}(k)=0, also x_{P*}(k)=0, Widerspruch. Ist r_H=1 und h_c≠h_C, dann können die drei K-Punkte auf C nur ihre drei gewöhnlichen Basispunkte sein, weil κ h_c auf der echten C genau an ihren drei Basen null ist. So sind im gesamten übrigen ZP-Fall die drei K auf C die drei gewöhnlichen Hesse-Basen dieser C. 

**Markierung und Grundpreis außerhalb C.** Die sechs fremdklassigen echten Geraden ungleich C,C' treffen C an einem dieser drei Basispunkte, C' trifft C im Paarpunkt. Für jede der sieben nichtkoinzidenten Geraden außer C (gleichrichtige und andere) gilt M2 aus §4.1: der H′-Defekt liegt vollständig auf C, P* hat keinen H′-Defekt, sodass die Mod-Sym²-C-Rechnung unverändert ist. Falls eine der sechs fremdklassigen Geraden E selbst Dreiecksseite ist, gilt der 4D-Grundpreis KR für Off-C-und-Off-P*: der H-Teil der 6D-Grundräume bestimmt ihr G eindeutig und ihr Schnitt mit der H-Stütze auf C ist höchstens 2D; P* hat nur G-Defekt, kann keine H-Richtung zusätzlich tilgen. Außerhalb C∪P* sind die Beiträge auf E; bei P* ist ihr H′-Defekt null. Alle off-C H′-Richtungen des Grundraums sind h_E: seine möglichen abweichenden Fasern sind nur die beiden anderen Basispunkte auf E außerhalb C. Deren Quadratklassen mod (E∩C)² unabhängig (E∩C ist eine Basis), also jede Abweichung null. 

Ist die Partnergerade C' koinzident, so kostet ihr Grundraum ebenfalls mindestens4 off C∪P*. Hier ist der Schnitt C'∩C ein Paarpunkt, also sind alle drei Basispunkte von C' off C. Eine mögliche Abweichung der H′-Punktkoeffizienten modulo h_C auf C' liegt in der **einen** Relation dieser drei Quadratvektoren modulo (C'∩C)². Alle drei Koeffizienten dieser Relation sind ungleich null (je zwei Klassen unabhängig). Daher liefert die Gesamtheit dieser Abweichungen höchstens eine Dimension in der direkten Quotientensumme der H′-Richtungen an diesen Punkten. Bei der KR-Zusatzdimensionen-Rechnung darf also konservativ **eine** Dimension verloren gehen, wenn C' koinzidiert. Insbesondere kann ein Grundvektor, der nur auf **einem** Schnittpunkt einer solchen Seite mit einer anderen koinzidenten Seite off C getragen ist, nicht abweichend sein (die Abweichung hätte drei nichtnullige Stellen), sodass der bisherige Schnittpreis gleicher/verschiedener H′-Klassen (≤2 bzw.≤1) weiter trägt. Dies berücksichtigt ausdrücklich die fehlende volle KR-Reinheit bei möglichem G-Fehler P*.

Der Markertest aus §4.2 wird dafür angepasst: die vorgegebene echte C (3 Basispunkte und eigener Paarpunkt) wird aus den Außenmarkierungen entfernt, ihre Marker sind als off-C-Slots verboten. Falls eine bekannte Ecke auf C liegt, ist dies im Test erzwungen; andernfalls kann C durch einen generischen Eckpunkt gehen. Grundpreis wie vorher (bei koinzidenter Partnergerade die eine Zusatzdimension abziehen). Reine Ecken off C sind unabhängig vom G-Block P* und den h′-Markierungen. Im Preis sind diese reinen Ecken enthalten, der unabhängige G-Block P* selbst **nicht**. Ein reiner Eckevektor bei P* kann eine gezählte Dimension liefern, obwohl P* aus der Projektion des 6D-Grundraums entfernt wird: P* liegt auf keiner echten E, daher ist er nicht im Grundraumpreis enthalten. 

[N] `price.cpp` prüft diese ZP-Version **für jede der acht** C-Wahlen, sowohl C als Dreiecksseite als auch nicht. Über alle Fälle:

| C-Lage | notwendiger Preis außerhalb C, ohne den unabhängigen G-Block P* |
|---|---:|
| C keine Dreiecksseite, keine Ecke auf C | ≥13 |
| C keine Dreiecksseite, eine Ecke auf C | ≥12 |
| C selbst Dreiecksseite | ≥10 (tatsächlich ≥13) |

Die drei koinzidenten Außen-Seiten liefern wiederum keine zulässige Markierung. Die Rechenverteilung variiert mit C nur durch die expliziten Normalen; die Schranken werden für alle acht direkt assertiert. Diese notwendige Relaxation benötigt keine Zusatzannahme über h_c oder das Spektrum. 

**r_H=2:** Die drei Punkte auf C brauchen insgesamt mindestens6 H′-Dimensionen. Ist C nicht Dreiecksseite und keine Ecke auf C, also Preis≥13+6+1=20. Liegt eine Ecke auf C, so braucht der direkte Blockteil auf C mindestens7 Dimensionen: bei nur6 müssen die drei K-Blöcke exakt 2D mit injektiver H′-Projektion sein, keine weiteren C-Blöcke; eine reine Ecke auf C (H-Teil auf C; mögliche P*-Beiträge haben linke Punktquadratlinie P*² außerhalb Sym² C und daher dort H=0) wäre dann unmöglich. Die drei K-Quadrate sind unabhängig; aus verschwindendem Gesamt-H′ müssten alle drei C-Blöcke einzeln H′=0 sein. Also 12+7+1=20. Ist C Dreiecksseite, liefert sie den ganzen reinen 3D-Pfad auf C, zusätzlich zu den sechs H′-Dimensionen, somit ≥10+9+1=20.

**r_H=1 mit h_c≠h_C:** Ist C nicht Dreiecksseite, so ist ihre nichtkoinzidente echte Gerade selbst Fremdpfad modulo h_c. Außerhalb des Dreiecks verschwindet dieser Quotient nach T; außerhalb C ebenso (tatsächliche C-Stellen inaktiv). Daher werden drei verschiedene Dreiecksschnittpunkte auf C mit jeweils nichtnulliger H′/h_c-Projektion benötigt. Keine C-Ecke möglich (sonst nur zwei Punkte). Die drei K-Basen auf C haben jeweils wenigstens eine lokale h_c-Defektrichtung. Jeder der drei C-Dreiecksschnittpunkte verlangt eine zusätzliche H′-Dimension, entweder als neuer Punkt oder als eine zum dort vorhandenen h_c unabhängige Richtung. Zusammen mindestens6 auf C, unabhängig davon ob diese Schnittpunkte in K liegen. Markertest ohne C-Ecke: 13+6+1=20.

Ist C selbst Dreiecksseite, liegen ihr echter und reiner 3D-Pfad vollständig auf C (inaktiv) und spannen 6D. Die drei K-Basen haben ihre h_c-Richtungen, mit unabhängigen Punktquadraten; diese liefern drei Zusatzdimensionen modulo dem 6D-Grundraum, projiziert auf H′/h_C. Also mindestens9 auf C, Gesamt ≥10+9+1=20. Damit auch Rang1 vollständig.

Das schließt ZP ab. Zusammen mit Satz KL und der vorherigen V4-Lieferung ist **jede Vierpunktstütze im Hesse-Zweig** ausgeschlossen. Aus D3 (alter Bericht) und dem Ausschluss reiner Defekte folgt: falls der Hesse-Zweig überhaupt noch realisierbar ist, muss K spannend, nichtrein und |K|≥5 sein. 

## 6. Was sich für größere spannende K ergibt [H/V]

[H] Die rationale Identität (3) gilt unabhängig von kollinearer Stütze. Im Dualraum der Normalen n kann man sie als rationale Geradensektion mit vorgeschriebenen einfachen Polen n(P)=0 lesen. Die drei Sektionen für k,Tk,Nk haben dieselben Nenner und die gleichen Residuen-Punktstützen. Ihr Rang auf jeder vitalen Rohgeraden liefert nicht nur einen lokalen Pfadtest. Auf einer kollinearen Stütze wurde daraus RD und RD+, die neuen Grade und die gesamte Preisreduktion. 

[V] Für spannendere Stützen ist der nächste gezielte Schritt, die Normalen n in einem Bündel durch einen festen Punkt R laufen zu lassen. Punkte auf derselben Geraden durch R erzeugen dasselbe Nennerprodukt bis auf Skalar. Die Summen ihrer Residuen liegen in den entsprechenden Geradenfaserspannen und sind durch die gemeinsamen F,G-Relationen gekoppelt. Insbesondere sind **Stützen auf der Vereinigung zweier Geraden** ein geeigneter nächster Prüfstein: zwei polynomiale RD-artige Stücke, deren Randsummen am gemeinsamen Punkt bzw. in der transversalen G-Koordinate übereinstimmen müssen. Der hier gelieferte kollineare Ausschluss rechtfertigt nicht, diese Stücke separat als Defekte anzusehen (ihre Momente müssen nicht einzeln verschwinden). Die präzise neue Hürde ist, ihre Momentfehler zu koppeln bzw. den Polgrad über einem Bündel so zu nutzen, dass dieser Vorteil erhalten bleibt. Ein allgemeines Lemma für Spannrang3 und fünf oder mehr Stützpunkte ist hier nicht erreicht. Die Schranke EK aus dem vorigen Bericht (höchstens sechs lokale Rang-zwei-Basen, bei sechs spezielle Zweigeradengeometrie) gilt weiterhin als bedingter Eingang.

## 7. Prüfung und Dateien

Selbst hergeleitet: RD/RD+, Gradtafel einschließlich P*-Faktor und virtuelle Punktfasern, Residuen-Reinheit auf Hesse-Komponenten, spezielle C-Preisfälle, koinzidente Grundraum-Reinheit KR, C- und Dline-Gleichheitspreis, notwendige Relaxation und ZP. Selbst gerechnet: vollständige 9-/12-Markerinzidenzen über Z[w], vollständige kleine Marker-Masken und Ecklagen, unabhängige Punktfaser-Ränge auf F₄/F₇, kleine F₇-Spezialgeradenpreisprüfung. Alles getrennt von den nur übernommenen AF/U-, O/T/I- und V4-Eingängen. Nicht gerechnet: eine vollständige Brent-Rekonstruktion, sämtliche nichtkollinearen Defektträger ab fünf Punkten, K₀=0 und L=17; kein neuer exakter Tensor-Rang. **Lean nicht ausgeführt.** Nur Lesezugriff auf GitHub, keine Repo-Änderung. 

Prüfer: `sh run.sh` mit `PYTHONSAFEPATH=1`; deterministische Referenzen ohne Zeiten; SHA256SUMS. Zwei wesentliche Gegenproben: (i) Weglassen G lässt auf speziellen Geraden kleinere unzulässige Relationen zu. (ii) Weglassen der Grund- und reinen Eckdimensionen liefert in derselben Marker-Relaxation Außenpreis 11 statt ≥13. Zusätzlich enger Grundpreisreplay (Minimalträger m=5, keine reine Linie auf C) für die Max-Term-Korrektheit. Weder die Feldwerte noch die Probezahl ersetzen die allgemeinen algebraischen Herleitungen. Unabhängige Gegenlese empfohlen, insbesondere RD+ einschließlich P*, koinzidente Reinheit und der abgegrenzte 5-Punkt-Gleichheitspreis.
