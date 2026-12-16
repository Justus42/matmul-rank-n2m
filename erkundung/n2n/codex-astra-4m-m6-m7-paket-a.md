Außerhalb der Stufen, ungeprüft, kein Status.

# Astra · ⟨4,2,6⟩ und ⟨4,2,7⟩ · Paket A

- **Hergeleitet, relativ zu den Eingängen.** Bei Länge 38 fallen 16 von 27 Zuständen, bei Länge 44 fallen 8 von 11. Die Tabelle am Ende zählt Zustände, keine Unterzweige.
- **Hergeleitet.** Bei zwei Kerndimensionen führt eine große Familie unabhängiger Klassen ohne kollineare Produktrelation auf einen ebenen Kegelschnitt. Die festen Pencilebenen schränken diesen Fall weiter ein (§3).
- **Hergeleitet.** Die Projektion entlang eines ganzen linearen Faserbildes funktioniert auch ohne Rückkehrkern (§4).
- **Hergeleitet.** Für den Ausnahmeblock mit zweidimensionalem konstantem linken Träger benutze ich e ≤ l − q − 2 (§5). Die in der Vorsortierung verwendete Eins ist als allgemeine Schranke **offen**.
- **Offen.** Insbesondere fehlt eine Kontrolle dreier Kerndimensionen bei großem t. Keine Aussage über die genaue Tensorlänge, keine vollständige B4-Zerlegung.

## 1. Lesestand und Eingänge

**Übernommen (Git).** Erster Commit der ersten Elternlinie von main mit dem Auftrag und Basis dieses Zweigs ist `ebfd77d1dc667b065d3607f30b0732baaf0480ea` (#1342). Gelesen wurden die verlangten Regeln in `CLAUDE.md` und unter `versuche/` die sechs V-R4M-Dateien zu Rückkehr, Scheibe, Eigenwert, konstantem R, ρ=6 und Schlupf eins.

**Übernommen.** Profile (ρ,l,h,δ,s), Δ,γ und Zweige aus `opus-vorsortierung-4m-m6-m7.md` §5 und der zugehörigen `ausgabe.txt`. Die Aussage betrifft genau diese Liste. Grundnotation, SN, B4 und Sterne aus `chatgpt-familie-4m-einheitlich.md` §3. Wir arbeiten nach Erweiterung der Konstanten zum algebraischen Abschluss über dem rationalen Funktionenkörper in z, bei Bedarf über dessen algebraischem Abschluss. Alle generischen Wahlen dürfen weitere unabhängige Parameter verwenden. R_z ist der Zeilenspann der Produkte (A_i+zC_i)⊗(B_i+zJ_i), Dimension m+l. R⁺ ist die kleinste konstante Hülle, Dimension m+l+e. Bei Δ=0 ist e=0. Die Auswertung an v hat Rang m für jedes v≠0 nach SN, an einem generischen Paar v,x zusammen Rang m+ρ auf R_z. Der gemeinsame Kern auf R⁺ hat also Dimension höchstens l−ρ+e.

**Übernommen** aus `chatgpt-4m-paket-a8-2.md` §5.1 (HROOT), `chatgpt-4210-schlupf-eins.md` §2.1 (ROOT, SV) und `codex-astra-rest-4m.md` §4.2. Wir benutzen konstante Räume P, zunächst R⁺, auch nach Restriktion beider Argumente auf konstante Unterräume der Dimensionen n und M. P enthält die drei Koeffizienten jeder restringierten Produktzeile. SN bleibt erhalten und W(CB)=I liefert auf dem Unterraum eine Inklusion. Daher spannen die Klassen C_i⊗B_i modulo P den Quotienten. Wähle eine Basis aus ihnen. Beide Pencils jeder gewählten Zeile sind projektiv bewegt, sonst ergibt Kürzen des skalaren Faktors Klasse null. Für generisches v und z_i=−A_i(v)/C_i(v) setze p_i=A_i+z_i C_i und d_i=B_i+z_i J_i. Dann gilt

    p_i ⊗ d_i ∈ P_v,    C_i ⊗ B_i ≡ C_i ⊗ d_i mod P.

Hier bezeichnet ein Index v den Auswertungskern. L_i=⟨A_i,C_i⟩ ist fest, p_i sein Schnittpunkt mit der projektiven Hyperebene v=0. Als Klassenvertreter links ist bis auf Skalierung jeder Vektor in L_i außerhalb des Schnittpunkts möglich.

## 2. Zählen mit einem zusätzlichen Rang

**Hergeleitet.** Schreibe ℓ=dim P−M, g=(n−1)M−ℓ, d=dim⟨d_i⟩, W₀=⟨p_i⊗d_i⟩ und k=dim W₀−d. Auswertung an generischem x gibt genau d, also

    d+k ≤ ℓ,    k ≤ dim P_{v,x},    g ≤ (n−1)d−k.

**Hergeleitet.** Die letzte Schranke zieht W₀ von nd ab. Vor jeder Restriktion gilt d≤min(m,ρ+e) durch die Paarauswertung, bei Δ=0 sogar d≤ρ−δ nach SV. Bei n=4 und M=2 gilt g≤2. Andernfalls wähle im Annullator von P den zur ersten Basisklasse dualen Tensor, der alle übrigen Klassen der Basis annulliert. Er verschwindet auf dem ganzen Rechteck L₂⊗Y* der zweiten Zeile, weil die drei Koeffizienten und die gemischte Klasse dieses Rechteck spannen. Das gilt für jeden zur ersten Klasse dualen Basistensor und entsprechend für jede andere Klasse. Da SN Rang eins verbietet, muss ein solcher Tensor als Abbildung von Y* nach X Rang zwei haben. Alle anderen linken Ebenen sind daher derselbe Annullator seines Bildes. Bei mindestens drei Klassen folgt Gleichheit aller Ebenen, unmöglich.


**Übernommen und verschärft.** Für n=4 gilt mit u=max(1,⌊(ℓ−1)/2⌋−1)

    k=0 ⇒ g≤d,             k=1 ⇒ g≤d+u.                         (1)

Der Nullfall gilt auch für n=3. Grundlage sind Astra §4.1 mit `opus-gegenlesung-astra-rest-4m.md` §4.3 und `antigravity-neon-gegenlesung-astra-rest-4m.md` Prüfpunkt 4. Normiere p_i(x)=1. Bei k=0 benutzt jede weitere rechte Spalte nur Basisvektoren am selben Punkt. Bei k=1 schreiben wir den Kernerzeuger in einer aus der Liste gewählten rechten Basis als Σ q_j⊗d_j. Jede weitere Spalte Σ h_j d_j erfüllt h_j(p_i−p_j)=λq_j. Bei λ≠0 liegt p_i auf allen Geraden p_j+⟨q_j⟩ mit q_j≠0. Sind sie verschieden, gibt es höchstens einen solchen Punkt und dort nur eine Zusatzdimension. Sind sie gleich, verwenden die Punkte darauf nur die dortigen b Basisvektoren, außerhalb bleiben höchstens d−b Klassen. Bei höchstens zwei Punkten auf der Geraden gibt es dort höchstens b+1 unabhängige Produkte und ebenso viele Klassen (verschiedene linke Punkte sind unabhängig, bei gleichem Punkt ist L_i gleich).

**Hergeleitet.** Für mindestens drei kollineare Punkte liegen die L_i in einem festen Dreiraum U nach Astra §4.1, Geometrieteil. Allgemein habe eine solche Teilfamilie rechten Rang b und Produktrang b+j. Sie trägt höchstens 2b−j Klassen bei, durch Abzug ihrer Produkte in U⊗⟨d_i⟩. Außerdem

    2b+j ≤ ℓ.                                                   (2)

Denn P im linken Raum U hat Dimension ℓ durch SN am Annullator von U. Darin liegen die b+j Produkte mit Wert null an v. Die Auswertung an v hat zusätzlich Rang mindestens b, da die Koeffizienten jeder beteiligten Zeile an v die beiden rechten Faktoren aufspannen (Multiplikation mit dem nichtverschwindenden linearen Polynom a_i(v) ist injektiv). Im Geradenfall von (1) gilt j=1, weil die äußeren Produkte nur ihre eigenen Basisvektoren verwenden. Dies gibt (1). Für Teilfamilien bezeichnet g jeweils die Anzahl unabhängiger Klassen. Die Argumente brauchen nach Wahl von v nur die festen linken Ebenen, die Koeffizienteninklusion und SN, gelten also auch nach einer weiteren, von v abhängigen rechten Projektion bei unveränderten linken Ebenen.

## 3. Zwei Kerndimensionen

**Hergeleitet (Lemma).** Für n=4, k=2 gilt

    g ≤ max(2d, d+4, d+2u+1, d+⌊(ℓ−1)/2⌋+1).                 (3)

**Hergeleitet, kollineare Relation.** Betrachte zunächst eine Gerade mit einer nichttrivialen Relation der Produkte, und nimm alle Punkte darauf als Gruppe A, den Rest als B. Es braucht mindestens drei verschiedene Punkte, da Klassen am selben Punkt unabhängige rechte Faktoren haben. Bezeichne rechte Ränge mit b,c, deren Überschneidungsdimension mit f und die jeweiligen Kernzahlen mit j,h. Dann d=b+c−f. Es gilt j≥1 und j+f≤2, denn Projektion links modulo der Geraden liefert auf B Rang c und tötet A. Für j=2 ist f=0 und h=0, also reichen (2) und (1). Für j=1 und h≤1 gibt (1) zusammen g≤d+1+2u.

**Hergeleitet.** Bleibt j=1, h=2. Die Produktspannen schneiden sich in Dimension j+h+f−2=1+f, höchstens 2f, also f=1. Daher enthält W₀ den ganzen linken Zweiraum der Geraden mal die gemeinsame rechte Gerade β. Modulo β sinkt d um eins und der Produktrang um genau zwei. Die unabhängigen Klassen verlieren höchstens zwei Dimensionen, da P schon zwei der vier Dimensionen über β enthält. Das neue ℓ ist höchstens ℓ−1. Auf einer unabhängigen Auswahl der projizierten Klassen ist die Kernzahl höchstens eins. (1) liefert g≤2+d−1+u, was (3) genügt.

**Hergeleitet, ohne kollineare Relation.** Angenommen g>d+4 und g>2d. Sei A der Raum der Relationen unter den Produkten, a=g−d−2≥3. Entferne alle Indizes, die in keiner Relation auftreten. Jeder entfernte Index senkt auch d um eins. Zum Nachweis schreibe pA für den Spann aller koordinatenweisen Produkte einer Relation mit den Auswertungen einer Linearform an den p_i. Dann liegt pA im Relationsraum der rechten Faktoren, also dim pA≤a+2. Für jeden nichtleeren Unterraum B≠0 von A gilt dim pB≥dim B+2. Wähle zwei verschiedene Punkte seines Trägers. Multiplikation mit der Gleichung ihrer Geraden ist injektiv auf B, da es keine kollineare Relation gibt. Daneben liefern Linearformen auf den zwei Punkten zwei unabhängige Werte. Damit ist pA schon der ganze rechte Relationsraum, was die Behauptung über die entfernten Indizes zeigt. Schreibe N,b für verbleibende Anzahl und rechten Rang. Es gilt N=b+a+2, N>2b und N≤3b−2 nach §2, also b≥4 und N≥9.

**Hergeleitet.** Auf jeder Geraden hat die Restriktion von pA Rang höchstens zwei, wieder durch Multiplikation mit ihrer Gleichung. Die Koordinatenfunktionale auf A an zwei verschiedenen Punkten sind unabhängig. Sonst hätte ihr gemeinsamer Kern Dimension a−1 und sein Produktspann hätte Dimension mindestens a+1, obwohl nach Weglassen der beiden Werte höchstens a Dimensionen bleiben. Zwei Koordinaten am selben Punkt sind proportional auf A, da zwei Koordinaten dort zusammen mit einem anderen Punkt Rang höchstens zwei in pA haben, wobei die Auswertung am anderen Punkt eine eigene Dimension beansprucht. Für die Zählung fasse solche Wiederholungen wie im nächsten Absatz zusammen.

**Hergeleitet.** Wähle innerhalb jedes gleichen Punktes eine neue Basis der Spalten, in der nur die erste in Relationen auftritt. Das ist möglich, weil die Projektion von A dort Rang eins hat. Die Klassen bleiben unabhängig, wenn man links denselben Vertreter aus L_i benutzt und rechts dieselbe Basisänderung vornimmt. Entferne erneut die unbenutzten Spalten. Obige Rechnung gilt weiter, einschließlich N≥9 für die neuen N,b, da nur der Unterschied N−b festbleibt und N>2b erhalten bleibt. Es gibt keine drei kollinearen Punkte. Sonst hätten die drei Tensoren aus Punkt und zugehörigem Koordinatenfunktional auf A Rang drei (zwei Punkte als Basis nehmen und die paarweise Unabhängigkeit der Funktionale benutzen), gegen die Rangschranke zwei.

**Hergeleitet.** Setzt man eine Koordinate von A auf null, sinkt die Dimension um eins und die des Produktspanns um mindestens eins, also genau eins durch die Untergrenze oben. Solange die neue Dimension mindestens zwei ist, bleibt der Träger auf allen übrigen Punkten voll, wegen paarweiser Unabhängigkeit vor dem Schritt. Dasselbe Argument für die Unabhängigkeit gilt induktiv. Nach Streichen beliebiger a−2 Stellen bleibt eine zweidimensionale Relationenschar mit Produktspann von Dimension vier. Daher verschwinden zwei unabhängige Bilinearformen auf den Paaren aus Punkt und projektivem Koordinatenfunktional dieser Schar (sechs Koeffizienten). Ihre Determinante als zwei Gleichungen in der zweiten Variablen ist eine nichttriviale Quadrik in der ersten. Andernfalls wäre der lineare Raum der 2×2-Matrizen singulär, hätte also gemeinsamen Kern oder gemeinsames Bild. Das folgt direkt durch Addition zweier Rang-eins-Matrizen mit unabhängigen linken und rechten Faktoren, deren Summe invertierbar wäre. Gemeinsames Bild widerspricht der Unabhängigkeit der Gleichungen. Bei gemeinsamem Kern müssten alle Punkte bis auf höchstens einen in der Nullmenge der Matrix liegen, da die Koordinatenfunktionale paarweise verschieden sind. Diese Nullmenge liegt in einer Geraden. Das ist unmöglich.

**Hergeleitet.** Damit liegen je b+4 Punkte auf einem Kegelschnitt, folglich alle auf demselben. Fünf Punkte ohne kollineares Tripel bestimmen ihn eindeutig, da für jeden der fünf das Produkt zweier Geradengleichungen durch die vier anderen nur ihn erkennt. Der Kegelschnitt ist glatt, da er über dem algebraisch abgeschlossenen Körper nicht in Geraden zerfallen kann.

### 3.1 Von ebenen Schnitten zu festen Geraden

**Hergeleitet.** Die N≥9 festen projektiven Geraden P(L_i) im projektiven Dreiraum werden von einer generischen Ebene in Punkten auf einem glatten Kegelschnitt ohne kollineares Tripel getroffen. Alle Aussagen über generische Schnitte gelten als Identitäten, da die Auswahl aus endlich vielen Indexmengen bei generischen Parametern getroffen wurde. Keine drei Geraden liegen in einer Ebene. Wir zeigen, dass entweder alle durch einen Punkt gehen oder alle auf einer glatten Quadrik liegen.

**Hergeleitet.** Gehen mindestens fünf durch O, projiziere von O in eine feste Ebene. Die fünf Richtungen bestimmen einen festen Kegelschnitt. Jede weitere Gerade müsste ganz auf dem zugehörigen Kegel liegen, da ihr Schnittpunkt generisch auf ihr ist. Eine Gerade außerhalb des Scheitels würde auf eine ganze Gerade im Kegelschnitt projizieren. Gehen genau drei oder vier durch O, spezialisiere die Schnittebene auf eine generische Ebene durch O. Die übrigen liefern mindestens drei verschiedene Punkte außerhalb von O. Der Grenzkegelschnitt existiert durch Normieren der rationalen Koeffizienten entlang einer linearen Einparameterfamilie (kleinste Ordnung auf null bringen). Er ist singulär in O. Denn in affinen Koordinaten mit O als Ursprung, Ebenen f=τ, sind die drei zusammenlaufenden Punkte τw_i mit f(w_i)=1. Die w_i sind linear unabhängig, da die drei Geraden nicht koplanar sind. Subtraktion der Gleichungen an diesen Punkten und Vergleich des linearen Terms in τ zeigt, dass beide unabhängigen Differenzen vom Differential des Grenzpolynoms getötet werden. Man kann dazu die parallelen Ebenen durch Translation identifizieren. Also ist der Grenzkegelschnitt ein Paar Geraden durch O, eventuell doppelt. Drei oder mehr übrige Punkte müssten zwei auf derselben Geraden durch O liefern. Für ein festes solches Paar wäre die Projektion von O auf die Richtungen der beiden übrigen Geraden beim generischen Schnitt gleich. Die beiden Geraden liegen dann mit O in einer Ebene (die beiden projizierten Geraden haben generisch denselben Schnitt mit einer variablen Geraden). Diesen Sonderfall berücksichtigt der folgende Schluss.

**Hergeleitet.** Gruppiere die übrigen Geraden nach der Ebene, die sie mit O aufspannen. Jede Gruppe hat höchstens zwei Mitglieder, da es kein koplanares Tripel gibt. Verschiedene Gruppen geben generisch verschiedene Richtungen. Mindestens fünf übrige Geraden brauchen also mindestens drei Richtungen, Widerspruch.

**Hergeleitet.** Ohne dreifachen Schnitt ist der Schnittgraph dreiecksfrei (ein Dreieck wäre koplanar). Es gibt eine Gerade L mit höchstens N/2 Nachbarn, da an jeder Kante die beiden Nachbarschaften disjunkt sind. Mindestens vier andere Geraden sind windschief zu L. Schneide nun mit einer generischen Ebene durch L. Die übrigen N−1 Punkte sind verschieden, nur Nachbarn liegen auf L. Vier kollineare darunter würden mindestens drei Punkte von zu L windschiefen Geraden enthalten. Diese drei Geraden müssen paarweise windschief sein. Schneiden sich zwei, liegt ihre Verbindung der Schnittpunkte in ihrer festen Ebene, und die dritte Gerade müsste auch darin liegen, da ihr Schnittpunkt beim Variieren der Ebene durch L auf ihr wandert.

**Hergeleitet.** Drei paarweise windschiefe Geraden lassen sich als die beiden Summanden eines 2+2-Raums und den Graphen der Identität schreiben (beide Projektionen der dritten sind invertierbar). Ihre gemeinsamen Transversalen verbinden dann jeweils dieselbe Richtung in den beiden Summanden. Sie überstreichen die glatte Determinantenquadrik der 2×2-Matrizen vom Rang eins. Sind vier Schnittpunkte kollinear, so trifft diese variable Transversale auch L und die vierte Gerade. Die Transversale variiert, da die ersten drei Schnittpunkte wandern. Sie trifft L in variablen Punkten, da die Transversalen paarweise disjunkt sind. Dasselbe gilt für die vierte Gerade. Damit liegen fünf Geraden auf dieser Quadrik. Ihre generischen Schnitte bestimmen den Kegelschnitt eindeutig, also liegen alle Geraden darauf.

**Hergeleitet.** Bleibt der Fall ohne vier kollineare unter den N−1 Punkten. Es gibt dann einen eindeutigen Kegelschnitt durch sie, sofern einer existiert. Ohne kollineares Tripel reichen fünf Punkte. Bei einem Tripel ist seine Gerade erzwungen und mindestens zwei weitere Punkte bestimmen die Restgerade. Durch Annäherung an die Ebene durch L kann der Grenzpunkt auf L beliebig vorgegeben werden (zur Ebenengleichung τ mal eine Linearform mit gewünschter Nullstelle auf L addieren). Der Grenzkegelschnitt muss daher L enthalten. Mindestens vier Punkte außerhalb müssten auf der Restgeraden liegen, Widerspruch. Alle Spezialisierungen verwenden nur Koeffizientenvergleich, auch in Charakteristik zwei.

### 3.2 Zählung auf der Quadrik

**Hergeleitet.** Im gemeinsamen Punktfall wähle ihn als linken Klassenvertreter, was höchstens b Dimensionen gibt. Im Quadrikfall identifiziere die beiden zweidimensionalen Faktoren so, dass die generische Schnittebene durch eine nichtausgeartete alternierende Paarung gegeben wird (Basiswechsel im zweiten Faktor). Die Punkte sind dann w_i⊗w_i. Jede Gerade der Quadrik hält einen der Faktoren fest, da die Summe zweier Produkte mit beidseits unabhängigen Faktoren Rang zwei hat.

**Hergeleitet.** Setze D=⟨w_i⊗d_i⟩. Dann dim D≤b+1. In der Tat normiere w_i=(1,t_i) mit verschiedenen t_i. Im Koordinatenraum der N Stellen sei B der Zeilenraum der rechten Spalten und T die Diagonale der t_i. Dann dim D=dim(B+TB) und dim(B+TB+T²B)=b+2 durch den Produktrang. Bei Gleichheit dieser beiden Dimensionen wäre B+TB invariant unter T, also durch Interpolation der ganze Koordinatenraum, da keine Spalte null ist. Dies widerspricht N>b+2. Beide Räume, die durch freies Ersetzen des ersten bzw. zweiten w_i entstehen, haben Dimension 2 dim D und enthalten jeweils die b+2 Produktdimensionen in P. Die Klassen aus den beiden Geradenscharen liefern somit zusammen höchstens 2(2(b+1)−(b+2))=2b. Das widerspricht N>2b und beendet (3).

## 4. Zwei Anwendungen auf konstante Räume und Hüllen

### 4.1 Beweglicher Sternkern bei m=6, δ=1, s=0 und Δ=0

**Übernommen** aus `chatgpt-4m-paket-a9-1.md` §3.1 und SV. Für T=⟨d_i⟩^⊥ ist die Produktauswertung p auf X⊗T injektiv. Der Stern F_x modulo p(v,Y) hat seinen generischen Kern in T. Hier genügt die gewählte Klassenbasis, da sie bereits den Quotienten spannt und jede ihrer Wurzeln den Sternkern annulliert. Es gilt d≤ρ−δ=4.

**Hergeleitet.** Bei l=7,8 ist g=11,10 und damit d≥4. Also dim T=2. Auf T haben die F_x generisch Rang eins, überall höchstens eins und keinen gemeinsamen Kern wegen s=0. Sie haben somit eine gemeinsame Bildgerade (derselbe Rang-eins-Summenschluss wie in §3). Folglich hat X⊗T modulo p(v,Y) Bilddimension eins. Mindestens 8−1=7 Dimensionen werden injektiv nach p(v,Y) der Dimension sechs geschickt. Widerspruch. Bei m=7, d=5 wäre sieben gerade zulässig.

### 4.2 Faser und rechte Projektion

**Übernommen** aus `antigravity-rest-4m-m8.md` Lemma 1 und `opus-rest-4m-runde2.md` §2. Für generisches U=⟨v,x⟩^⊥ liegt der gemeinsame Kern von R_z in U⊗K_U mit dim K_U=t. Setze K=l−ρ. Bei (K,t)=(2,1) ist das der ganze Zweiraum, bei (3,2) eine Hyperebene.

**Übernommen und angewandt** aus Astra §5, generische Faser, vor Benutzung von Q10. Im Hyperebenenfall gibt es über dem algebraischen Abschluss entweder X*⊗β oder den Spann P_T aller p⊗Tp in R_z, mit linearem T vom Rang r≥2. Die eindeutige generische projektive Faser hat auf generischen Geraden Grad höchstens eins, daher auch global, da die gemeinsame Nullmenge gekürzter Koordinaten von einer generischen Geraden vermieden wird. Bei (2,1) ist die Faser auf der ganzen generischen Geraden konstant und eindeutig (zwei generische Punkte mit je zwei Dimensionen wären zu viel), daher global konstant. Das ergibt X*⊗β, im Folgenden r=1. Dieser Teil benötigt weder s=1 noch konstantes R_z.

**Hergeleitet.** In R⁺ können die Blöcke konstant gewählt werden. Die Inklusionsbedingungen sind polynomiale Gleichungen über den algebraisch abgeschlossenen Konstanten, der genaue Rang wird mit Minoren und Invertieren eines nichtverschwindenden Minors ausgedrückt. Eine Lösung über einer Erweiterung gibt nach dem Nullstellensatz eine konstante Lösung. Für die Restriktion auf den Annullator des rechten Bildes gelten

    M=m−r,   ℓ≤l+e−3r+binom(r,2),
    dim P_{v,x} ≤ e + [r=4] + [K=3 und r=1].

**Hergeleitet, Beweis.** Der Block hat Dimension 4r−binom(r,2) nach Astra §5, durch Kernbasis, Diagonalterme und Kreuzterme aus Summen, auch in Charakteristik zwei. Für r≥2 hat sein gemeinsamer Kern an v,x genau Dimension drei. In der Tat liegen seine Tensoren in X*⊗im T und werden unter T im ersten Faktor symmetrisch. Auf U ist T generisch injektiv, sodass die symmetrischen Tensoren mit erstem Faktor in TU genau die drei symmetrischen Dimensionen auf TU sind. Alle drei werden durch Produkte aus U erreicht. Bei r=1 verliert der Block im Kern zwei Dimensionen. Die Blockauswertung am Paar füllt also die 2r Dimensionen über dem rechten Bild bis auf einen Defekt von eins allein bei r=4 (Ränge 2,4,6,7). Ein Lift einer nach Projektion verschwindenden Paarauswertung kann bis auf diesen Defekt um ein Blockelement korrigiert werden. Vom alten Kern der Dimension höchstens K+e gehen die genannten zwei bzw. drei Dimensionen ab. Das liefert beide Formeln.

**Hergeleitet, Zahlen.** Bei Δ=0 und K=2 bleibt k=0, M=m−1, ℓ≤l−3. Damit ist g≥3m−l≥10 bei m=6 bzw. ≥12 bei m=7 gegen d≤5 bzw. 6. Für K=3 und l=m+2 ergeben sich folgende Werte. Die letzte Spalte verwendet (1), für r=4 auch d≤M.

| r | ℓ höchstens bei m=6 / 7 | g mindestens | k höchstens | g höchstens bei m=6 / 7 |
|---|---|---|---|---|
| 1 | 5 / 6 | 10 / 12 | 1 | 6 / 7 |
| 2 | 3 / 4 | 9 / 11 | 0 | 4 / 5 |
| 3 | 2 / 3 | 7 / 9 | 0 | 3 / 4 |
| 4 | 2 / 3 | 4 / 6 | 1 | 3 / 4 |

**Hergeleitet.** Für K=2, l=m+1 ohne Faser erzwingt g=11 bzw. 13 bei k=2 den Widerspruch zu (3) mit d≤5 bzw. 6, u=2 und rechter Seite höchstens 10 bzw. 12. Bei k≤1 genügt (1). Für (6,7,13,0,0) bei m=6 reicht g=11>6+2. So werden auch die größeren t bei l=m+1 erfasst.

## 5. Bewegte Räume

**Übernommen.** `chatgpt-4210-schlupf-eins.md` §§3.1 und 3.3, `chatgpt-4m-paket-a8-2.md` §§3 und 5.1 sowie `chatgpt-4m-paket-a9-2.md` §4.2 liefern CS, die Formel (F) und RP. Bei γ=0 ergänzt eine Produktzeile den konstanten Anteil, also 1≤e≤2. Bei γ=1 und dim S=1 hat die konstante Restriktion auf V=S^⊥ linke Dimension drei und ℓ≤l−2. Ihr Paarrang abzüglich m ist höchstens ρ. Bei K=2,t=1 enthält sie den auf V restringierten vollen Block aus §4.2 und damit durch konstante Wahl auch einen konstanten solchen Block. Nach seiner rechten Projektion gilt M=m−1 und ℓ≤l−4 (drei Blockdimensionen gehen verloren). Der Dreierscheibentest benutzt nur §2 bis einschließlich des Nullfalls.

**Offen (Quellenabgrenzung).** Die allgemeine Übertragung e≤1 für γ=1, dim S=2 aus der Vorsortierung §2.2 ist mir nicht begründet. `antigravity-neon-gegenlesung-opus-rest-4m.md` Prüfpunkt 6, Punkt 4 verwendet im konkreten Fall m=9 den Container der Dimension sechs bei fünf belegten Dimensionen. Ich benutze die Vorgabe der Zustände und (q,t) des Auftrags, nicht diese Schranke für die neue Rechnung.

### 5.1 Abschätzung am Ausnahmeblock

**Hergeleitet.** Bei γ=1, dim S=2 gilt e≤l−q−2. Enthält R_z einen konstanten vollen Block X*⊗β, gilt sogar e≤l−q−4.

**Beweis (hergeleitet mit den obigen Eingängen).** Im zweiten Fall projiziere vorweg rechts modulo β. Dabei bleibt e gleich, da der ganze Projektionskern konstant in R_z liegt. Die Dimension des Teils G von R_z mit linkem Träger S sinkt von l−q um zwei, denn ein Lift mit linkem Träger S modulo β lässt sich mit dem vollen Block dorthin korrigieren. Im ersten Fall arbeite ohne Projektion. Nenne die jeweilige Dimension von G nun G₀.

**Übernommen und restringiert.** R_z wird im jeweiligen Raum vom konstanten Anteil und den Ausnahmefunktionalen erzeugt. Die ursprünglichen Ausnahmezeilen liegen in G. Schreibe J für den rechten Spann ihrer Pencils, b=dim J, c für die Dimension seines konstanten Anteils J_c. Die Ausnahmefunktionale liegen in S⊗J_c nach RP. Bei Projektion genügt, dass das Bild des alten konstanten Anteils im neuen konstanten Anteil liegt. Für jedes solche Funktional gibt es Gewichte h_i auf dem Block mit

    Σ h_i (a_i/u_i) ⊗ b_i = 0,     φ = Σ h_i (C_i/u_i) ⊗ b_i,

wobei u_i=a_i(v) am generischen Anker, nach (F) und Orthogonalität zum Produktbild. Beide Identitäten bleiben nach rechter Projektion gültig.

**Hergeleitet.** Der Rang w der Ausnahmeprodukte ist mindestens b durch Auswertung am Anker. Bei Gleichheit identifiziert diese Auswertung den Produktraum mit J. Jede andere Auswertung gibt dann einen Endomorphismus von J, mit Eigenvektoren b_i und Eigenwerten a_i(x)/u_i (Nullspalten ignorieren). Generisches x trennt die verschiedenen normierten linken Klassen. Also ist die Summe der rechten Klassenspannen direkt und Σ h_i b_i verschwindet klassenweise. In einer projektiv bewegten Klasse sind die linearen linken Pencils konstante Vielfache voneinander, weil ihre Koordinaten teilerfremd sind. Ihr Beitrag zu φ ist null. Für eine statische Klasse mit linker Richtung p verwende die zweite Formel (F), wie im Folgenden ausgeführt.

**Hergeleitet.** Auf jeder Klasse ist q_i=a_i/u_i klassenkonstant. Aus Σ h_i b_i(z)=0 auf dieser Klasse folgt Σ h_i b_i(w)=(w−z)Σ h_i J_i für eine unabhängige Variable w, mit h_i weiter bei z. Also gehört Σ h_i J_i zum konstanten Anteil des Klassenspanns, durch Koeffizientenvergleich mit einem in w polynomial geschriebenen Annullator (Zweitschnittargument aus 4210 Schlupf eins §3.1). Somit liegt auch der rechte Faktor des Klassenbeitrags der zweiten Formel (F), −Σ h_i q_i⊗J_i, im jeweiligen rechten Klassenspann. Wegen der direkten Summe stimmen beide Formeln klassenweise überein. Für bewegte Klassen verschwindet die erste. Für statische Klassen ist q_i konstant und die zweite liegt im konstanten Anteil des Produktraums, denn q_i mal dem konstanten Anteil des Klassenspanns liegt bei jedem Parameter darin. Also wäre der ganze Raum konstant, gegen e≥1.

**Hergeleitet.** Folglich w≥b+1. Im Raum S⊗J_c liegen vom Ausnahmeproduktraum mindestens w−2(b−c) Dimensionen. Ergänzt man R_z um S⊗J_c, erhält man einen konstanten Raum, da alle Ausnahmefunktionale darin liegen und der Rest konstant erzeugt ist. Daher

    e ≤ 2c−(w−2(b−c)) = 2b−w ≤ w−2 ≤ G₀−2.

Alle Rechnungen gelten für die projizierten Zeilen ebenso, einschließlich etwaiger Nullspalten. Dies ergibt beide Schranken.

**Hergeleitet.** Bei K=2,t=1 ist der volle Block eindeutig, da zwei verschiedene Blöcke schon vier gemeinsame Kerndimensionen liefern. Seine rechte Richtung ist über dem Funktionenkörper definiert durch lineares Lösen. Ist sie bewegt, enthält R⁺ zwei konstante volle Blöcke (zwei unabhängige Spezialisierungen). Dann e≥2, da der gemeinsame Kern mindestens vier Dimensionen hat. In §2 kann man M=m−2, ℓ=l+e−6 und k≤e−2 nehmen, da die beiden vollen Blöcke im Paarkern genau vier Dimensionen entfernen, ohne Defekt beim Lifting.

### 5.2 Zahlen für die Scheiben

**Hergeleitet.** Bei m=6, l=5, γ=0 ist ℓ≤7, k≤2, g≥11. Bei k=2 bleibt d≤5, also g≤10 nach (3), bei kleinerem k höchstens 8 nach (1). Für γ=1, dim S=2 bleibt bei l=5,6 höchstens e=0,1, da q≥3. Bei dim S=1 hat die Dreierscheibe ℓ≤4, g≥8. Bei k=0 wäre g≤4, sonst d≤3 und g≤5.

**Hergeleitet.** Bei K=2,t=1, ρ=m−1, l=m+1 und e≤2 gibt §4.2 nach Abzug einer Geraden M=m−1, ℓ≤m, g≥2m−3. Bei k=2 folgt d≤m−2, also g≤8 bzw. 10 aus (3) gegen 9 bzw. 11. Bei k≤1 erhält man höchstens 6 bzw. 8. Für γ=1, dim S=2 ist q≥4 in diesen Zweigen, damit e≤1 bzw. 2. Beim weiteren Profil (6,8,13,0,0) mit γ=1 und q≥4 liefert §5.1 für einen konstanten Block e≤0, für einen bewegten e=2 und nach Doppelabzug M=4, ℓ=4, k=0 gegen g=8. Bei γ=1, dim S=1 haben alle drei Profile nach Blockabzug auf V höchstens ℓ=3,4,4 bei M=5,6,5. Bei k=0 ist g≤ℓ, sonst g≤2(ℓ−1)−1, jeweils weniger als 2M−ℓ.

## 6. Reproduktion und Grenzen

**Hergeleitet.** Im Ordner `codex-astra-4m-m6-m7-paket-a/` mit Python ab 3.10 ohne Pakete ausführen

```sh
python3 -I count.py > ausgabe.txt
python3 -I verify.py
```

**Hergeleitet.** Das Programm liest die Gruppen K0, K1 und S1 samt Zweigen der Vorsortierung. Es enumeriert ℓ,d,k in den angegebenen Schranken, auch kleinere ℓ bei einer Projektion. q0 steht bei Δ=0 für keine Scheibenwahl. T verwendet §4.1, Z die Zählung, F bezeichnet Zweige mit verfügbarer Faser (die Zählung vor Projektion kann schon reichen). V? lässt die Dreierscheibe offen, ? mindestens eine Hüllen- oder Konstantenrechnung. `out` verlangt den Ausschluss aller Zweige. Das zweite Programm vergleicht den erneuten Lauf byteweise mit der Ausgabe und alle offenen Zweige mit der Schlusstabelle. Seine Ausgabe lautet `distinct states: 38 open branches: 41`. Die Rechnung dauert weniger als eine Sekunde. Sie testet die Zahlen, nicht die geometrischen Beweisschritte. Die beiden Wege sind die Wurzelzählung einschließlich ihrer Projektionen und für δ=1 die Sternkernrechnung. Der gescheiterte direkte Schluss steht in `versuche/V-R4M-astra-paket-a.md`.

**Offen.** Bei K=3 und t≥3 fehlt ein Ersatz für die Hyperebene, der auch k=3 erfasst. Beim konstanten (6,8,14,0,0) lässt (3) d=6,k=2,g=10 zu. Bei den Scheiben fehlt eine stärkere Bindung der Zusatzdimensionen an den Paarrang bzw. an die rechte Projektion. Schon bei (5,6,11,0,1), γ=0, e=2 kann die Hüllenrechnung k=3 zulassen. Bei (6,8,13,0,0), γ=0, e=2 bleiben nach einem Block M=5, ℓ=7, d=5, k=2, g=8 numerisch möglich. Unabhängige Gegenlesung insbesondere von §§3 und 5.1 steht aus.

## 7. Offene Zustände aus Paket A

**Offen.** Die Tabelle nennt nur noch nicht ausgeschlossene t. Bei Δ=1 gilt in jeder Zeile die angegebene q-Menge für jeden aufgeführten γ-Wert und jedes aufgeführte t. Die γ-Werte zählen einzeln.

| m | (ρ,l,h,δ,s) | Δ | γ | q | t |
|---|---|---|---|---|---|
| 6 | (5,8,13,0,1) | 0 | 0 | – | 3 |
| 6 | (5,8,14,0,1) | 0 | 0 | – | 3,4 |
| 6 | (6,8,14,0,0) | 0 | 0 | – | 2 |
| 6 | (5,6,11,0,1) | 1 | 0 | 3,4,5 | 1 |
| 6 | (5,7,12,0,1) | 1 | 0,1 | 3,4,5 | 2 |
| 6 | (5,8,12,0,1) | 1 | 0,1 | 3,4,5 | 2 |
| 6 | (5,8,13,0,1) | 1 | 0,1 | 3,4,5 | 2,3 |
| 6 | (6,8,13,0,0) | 1 | 0 | 4,5,6 | 1 |
| 7 | (6,9,15,0,1) | 0 | 0 | – | 3 |
| 7 | (6,9,14,0,1) | 1 | 0,1 | 4,5,6 | 2 |
