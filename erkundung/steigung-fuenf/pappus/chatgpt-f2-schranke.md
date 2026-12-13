Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Fano-Blöcke: Farbkosten und die Schranke 79/16

## 0. Ergebnis und Lesestand

**hergeleitet (Prosa)** — Ergebnis: Für jeden Block in 𝔐 über F₂, dessen geometrische Geradenräume W_τ und gefärbte Punkträume V_c in **derselben** Basis von E Koordinatenräume sind, gilt

$$D\ge 10e,\qquad \ell\ge \frac{17}{2}e,\qquad \theta=\ell/e-3\ge \frac{11}{2},\qquad r/m\ge 79/16.$$

**hergeleitet (Prosa)** — Dies gilt auch bei abhängigen Spalten je Gerade und sogar ohne Koordinatenannahme an den lokalen Inzidenzräumen W_{τ,c}. Es erfasst insbesondere das allgemeingeometrische Koordinatenmodell mit gemeinsamen lokalen Koordinatenräumen aus Fables Umleitungsbericht. Die wörtliche Neun-Geraden-Netzklasse des ursprünglichen Berichts ist über F₂ mangels Punkten und Geraden leer. Das hier verwendete Modell ist ihre natürliche Verallgemeinerung auf die Fano-Ebene. Die stärkere Aussage für alle 𝔐-Blöcke folgt dagegen nicht aus der Argumentation.

**gerechnet (Programm)** — Der binäre 79er gehört zur erweiterten Klasse mit gemeinsamen Koordinatenräumen W_τ und V_c, und erreicht Gleichheit. In seiner natürlichen Gewichtsbasis haben beide Richtungen p_v=6 geometrische Geraden und n_v=10 gefärbte Punkte. Die Schranke ist daher in dieser erweiterten Klasse exakt. Die strengere Klasse, in der auch jedes W_{τ,c} koordinatenweise ist, enthält den 79er nicht; ob ihre nichtleeren Fälle dieselbe Grenze erreichen, wird hier nicht behauptet.

**offen** — Für ganz 𝔐 ist θ≥11/2 weiterhin offen. Ein besserer Block muss die gemeinsame Koordinatisierbarkeit von Geraden- und Punkträumen verletzen. §5 gibt eine quantitative notwendige Bedingung für die Klasse mit gemeinsamen Geradenräumen und eine konkrete Fano-Konfiguration mit drei nicht gleichzeitig koordinatisierbaren Geradenrichtungen. Letztere erfüllt die unfarbigen Rang-, Stützungs- und Erzeugungsbedingungen, ist aber kein fertiger Block.

**übernommen (Quelle)** — Lesestand: `main` auf Commit [`bd36f6cd1e32db5e5eb13f350cac3b31122e6764`](https://github.com/Justus42/matmul-rank-n2m/commit/bd36f6cd1e32db5e5eb13f350cac3b31122e6764), anschließend fest an diesem Commit gelesen. Pfadpräfix: `erkundung/steigung-fuenf/pappus/`. Quellen: [U: fable-umleitung.md](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/claude/fable-umleitung.md), [J: fable-jenseits-k.md](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/claude/fable-jenseits-k.md), [W: Gegenlesung Satz W](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-satz-w.md), [L: Lesenotiz, §§1,5,6,14–16,22–24](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md), [SAT: Antigravity](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/antigravity-fano-sat-f2-l14.md), [79: Tensorzertifikat](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json), ergänzend [T1/T2: lokale Codes](https://github.com/Justus42/matmul-rank-n2m/blob/bd36f6cd1e32db5e5eb13f350cac3b31122e6764/erkundung/steigung-fuenf/pappus/chatgpt-t1-t2-dichte-bloecke.md), insbesondere der binäre 79er. Blob des Zertifikats: `3dbe585a80a448dc1689a49288b8f0ce3579bd9a`.

**hergeleitet (Prosa)** — Umfang: ein theoretischer Durchgang, kleine Kontrolle von Farbmasken und des vorhandenen 79ers, keine neue SAT- oder Tensorbauplansuche, keine erneute Brent-Prüfung, kein Lean und keine Repoänderung. Teilfrage 1 erreicht die verlangte Schranke; deshalb wird Teilfrage 2 auf der Ebene des Transfers und seiner notwendigen Kandidatenbedingungen begonnen.

## 1. Voraussetzungen und drei verschiedene Kosten

**übernommen (Quelle)** — Im Blockrahmen von J §1 und W §1 seien a_t∈E=F₂^e die Gewichtsspalten, τ(t) die geometrische Gerade eines Terms und η_τ ihre Normale. Für den gefärbten Punkt c=(y,X), X∈{A,B,C}, seien V_c=span{a_t:t∋c}, W_{τ,c}=span{a_t:t∋c, τ(t)=τ} und W_τ=span{a_t:τ(t)=τ}. Es gilt B1: span{a_t⊗η_t:t∋c}=V_c⊗y^⊥. B2: rank G=3e und ker G=Σ_c Dep_c, mit G(e_t)=a_t⊗η_t und Dep_c=ker G∩F₂^{star(c)}. Aus σ_f=0 folgt D=Σ_c dim V_c=ℓ+3e/2. Für den Block gilt m=ℓ−e/2 und r/m=5−1/(5+2θ). Jede Termgerade hat drei verschiedene Orte, je einen pro Farbe. Über F₂ sind das zwangsläufig sämtliche drei Orte der Geraden.

**hergeleitet (Prosa)** — Wir unterscheiden die rein geometrische Atomkostenrechnung p_v=#{τ:e_v∈W_τ}, die Farbkosten n_v=#{c:φ_v(V_c)≠0} mit φ_v der dualen Koordinate, und die effektive Termkostenrechnung ℓ/e. Satz W liefert ℓ≥Σ_v p_v≥6e, nicht generell Gleichheit. Die Blockbilanz lautet hingegen ℓ=D−3e/2. Deshalb kann eine Verbesserung über Farbkosten erfolgen, ohne lokale Termspalten in Atome aufzuteilen. Die allgemeine Spannregel, die pauschale Gleichheit der Zahl projizierter Sternrelationen und deren Rang sowie eine Atom-für-Atom-Termintegration aus U/J werden nicht benötigt.

**hergeleitet (Prosa)** — Bezeichne mit 𝔎* die Klasse der Blöcke mit gemeinsamer Koordinatenbasis für alle W_τ und V_c. Wenn alle W_{τ,c} gemeinsame Koordinatenräume sind, gilt dies automatisch, da W_τ und V_c Summen solcher Räume sind. Die Umkehrung ist falsch (siehe 79er). Das ist die explizite Modellentscheidung dieses Berichts, um die unterschiedliche Verwendung von 𝔎 in U und J nicht zu vermischen.

## 2. Teilfrage 1a: Kosten-6-Träger existieren geometrisch in PG(2,2)

**hergeleitet (Prosa)** — Fixiere zunächst eine Richtung v in der gemeinsamen Basis der W_τ. Nach Satz W in der gegengelesenen Form gelten (N), (S), (E): die Normalen ihres Trägers P_v spannen F₂³ auf; jede gewählte Gerade benötigt drei verschiedene Schnittorte mit anderen gewählten Geraden; und die p_v−3 Normalenrelationen werden durch projizierte lokale Sternrelationen erzeugt. Somit p_v≥6. Da PG(2,2) genau sieben Geraden besitzt, ist p_v∈{6,7}.

**hergeleitet (Prosa)** — Bei p_v=6 wird genau eine Fano-Gerade L ausgelassen. Ihre drei Punkte liegen auf je zwei ausgewählten Geraden; die vier übrigen Punkte auf je drei. Die sechs ausgewählten Geraden sind die Kanten eines vollständigen Graphen K₄ auf den vier Punkten außerhalb L. Jedes Paar dieser vier Punkte bestimmt genau eine Gerade, deren dritter Punkt auf L liegt. Gegenüberliegende Kanten haben denselben dritten Punkt auf L. Wählt man drei der vier Eckpunkte, entsteht das Dreieck aus Satz W, dessen drei Ecktransversalen im vierten Punkt zusammenlaufen. Beispiel: L: x+y+z=0, Dreiecksecken (1,0,0),(0,1,0),(0,0,1), vierter Punkt (1,1,1). Die Ecktransversalen sind y=z, x=z, x=y. Die vier Dreifachrelationen haben Rang drei: jede ist die Summe der drei zugehörigen Normalen, und die Summe aller vier Relationen ist null; jede echte nichtleere Teilmenge hat eine K₄-Schnittkante. (N),(S),(E) sind somit auf reiner Inzidenzebene möglich. Eine Erhöhung der minimalen geometrischen Kosten von sechs auf sieben wäre falsch.

**hergeleitet (Prosa)** — Bei p_v=7 enthält P_v die ganze Fano-Ebene. Auch hier liegen alle sieben geometrischen Punkte auf Trägergeraden. Das Neun-Geraden-Umleitungsnetz aus U §§2,4,5 kann dagegen nicht als solches über F₂ realisiert werden. Entscheidend ist nicht die Abwesenheit des geometrischen Dreiecks, sondern die zusätzliche Dreifarbigkeit der Terme und die Blockbilanz.

## 3. Teilfrage 1b: Mindestens zehn gefärbte Punkte je Richtung

### 3.1 Zwei Projektionsregeln ohne lokale Koordinatenannahme

**hergeleitet (Prosa)** — Für jede Trägergerade τ∈P_v betrachte genau die Terme mit φ_v(a_t)≠0. Jeder solche Term legt eine Permutation der drei Farben auf den drei Fano-Punkten der Geraden fest. Schreibe C_y für die Menge der an y in mindestens einem solchen Term auftretenden Farben. Dann n_v=Σ_y |C_y|. Jeder Punkt y hat C_y≠∅, weil p_v≥6 alle sieben Punkte überdeckt und jeder Term alle Punkte seiner Geraden verwendet.

**hergeleitet (Prosa)** — Farbregel S+: Jede sichtbare Farbe X∈C_y muss auf mindestens zwei verschiedenen Trägergeraden durch y auftreten. Denn φ_v⊗id auf B1 ergibt für den sichtbaren gefärbten Stern y^X den zweidimensionalen Raum y^⊥. Eine einzelne Normale kann ihn nicht aufspannen. Insbesondere zählt mehrfaches Auftreten auf einer einzelnen Geraden nicht als zweite Stütze.

**hergeleitet (Prosa)** — Relationsregel E+: Die Projektion einer lokalen Sternrelation ρ auf Geradenkoeffizienten b_τ=Σ_{t∈τ}ρ_t φ_v(a_t) ist eine skalare Normalenrelation an einem gefärbten Punkt. Bei höchstens zwei beteiligten geometrischen Geraden ist sie null, weil die Normalen verschieden und unabhängig sind. Daher können nur Orte beitragen, an denen eine und dieselbe Farbe auf allen drei Trägergeraden sichtbar ist. Pro geometrischem Dreifachort ist der Raum solcher projizierten Relationen eindimensional, auch wenn dort mehrere Farben dieselbe geometrische Relation beitragen. Nach (E) aus W müssen diese geometrischen Relationsvektoren den Raum der Dimension p_v−3 aufspannen. Diese Schlussfolgerung benutzt ausdrücklich die Hebbarkeit aller Normalenrelationen mittels e_v∈W_τ. Sie benötigt nicht die Direktheit der projizierten Sternräume, und sie bleibt bei abhängigen Spalten je Gerade gültig.

### 3.2 Sechs Geraden: n_v≥10

**hergeleitet (Prosa)** — Angenommen n_v≤9. Bei sieben nichtleeren C_y sind dann mindestens fünf Punkte einfarbig. Zwei einfarbige Punkte gleicher Farbe können nicht auf einer ausgewählten Gerade liegen: jeder sichtbare Term auf ihrer Verbindungsgeraden müsste beide Punkte in derselben Farbe benutzen, im Widerspruch zur Permutationseigenschaft. Da nur L fehlt, müssen alle Wiederholungen einer Farbe unter einfarbigen Punkten auf L liegen.

**hergeleitet (Prosa)** — Fünf einfarbige Punkte können daher nur wie folgt liegen: drei auf L in einer gemeinsamen Farbe C und zwei außerhalb L in den beiden anderen Farben A und B. Zur Begründung: sobald ein einfarbiger Punkt außerhalb L die Farbe X hat, ist X unter allen anderen einfarbigen Punkten ausgeschlossen. Falls höchstens zwei Punkte auf L einfarbig sind, braucht man bei fünf einfarbigen Punkten schon mindestens vier Farben (selbst wenn beide auf L dieselbe Farbe haben). Sind drei auf L einfarbig, dürfen höchstens zwei weitere einfarbige Punkte existieren, und die drei auf L müssen dieselbe Farbe haben. Sechs einfarbige Punkte sind also unmöglich. Die beiden verbleibenden Punkte außerhalb L sind genau zweifarbig. Da jede ausgewählte Gerade durch einen Punkt von L mit Farbe C geht, haben alle vier Außenpunkte ausschließlich Farben A und B. Damit besteht das Profil zwangsläufig aus drei C-Einzelpunkten auf L, einem A- und einem B-Einzelpunkt außerhalb L und zwei AB-Doppelpunkten außerhalb L.

**hergeleitet (Prosa)** — An jedem der beiden AB-Doppelpunkte liegt die Gerade zum A-Einzelpunkt (auf ihr ist dort B erzwungen) und die Gerade zum B-Einzelpunkt (auf ihr ist dort A erzwungen). Keine Farbe kann also an diesem Doppelpunkt auf allen drei Trägergeraden auftreten. Auf L gibt es ohnehin nur zwei Trägergeraden pro Ort. Es bleiben für E+ nur die beiden einfarbigen Außenpunkte, also höchstens zwei unabhängige projizierte Normalenrelationen. E+ verlangt aber p_v−3=3. Widerspruch. Daher n_v≥10.

**hergeleitet (Prosa)** — Dies ist der neue Hebel: nicht die klassische Anzahl von Dreifachorten (vier), sondern die Zahl der **farbig gemeinsam sichtbaren** Dreifachorte. Der einzige Farbmaskentyp mit n_v=9 und S+ verliert zwei der vier Relationsorte und kann daher den Normalenrelationsraum nicht erzeugen. Das Argument ist unabhängig von der Anzahl und den Abhängigkeiten der Gewichtsspalten auf einer Gerade.

### 3.3 Sieben Geraden: sogar n_v≥12

**hergeleitet (Prosa)** — Alle Paare von Punkten liegen nun auf Trägergeraden. Deshalb müssen einfarbige Punkte paarweise verschiedene Farben haben. Es gibt höchstens drei einfarbige Punkte, also n_v≥11. Angenommen n_v=11. Dann gibt es genau drei einfarbige Punkte mit den Farben A,B,C und vier zweifarbige Punkte. Wir schließen beide Fano-Lagen der drei Einzelpunkte aus, diesmal bereits mit S+.

**hergeleitet (Prosa)** — Fall kollinear. Auf der Geraden der Einzelpunkte ist die Färbung A,B,C fest. Die übrigen sechs Geraden sind wieder die K₄-Kanten auf vier Außenpunkten, in drei perfekten Matchings beschriftet mit der Farbe X ihres Einzelpunkts. Auf einer Kante X müssen die Außenpunkte die beiden anderen Farben verwenden. Betrachte einen Außenpunkt, dem die Farbe X fehlt. Beide sichtbaren Farben müssen nach S+ jeweils auf beiden Geraden auftreten, deren Einzelpunkt nicht diese jeweilige Farbe hat. Insbesondere müssen auf seiner X-Kante beide sichtbaren Farben vorkommen. Ihr anderer Außenpunkt muss dieselben beiden Farben besitzen, also ebenfalls X vermissen. Damit ist die Menge der Außenpunkte mit fehlender Farbe X unter dem X-Matching gepaart und hat gerade Größe. Alle vier können nicht dieselbe Farbe vermissen, denn dann ist eine Kante einer anderen Farbe nicht rainbow-färbbar. Folglich müssen zwei Außenpunkte jeweils eine Farbe X und die übrigen zwei eine andere Farbe Y vermissen. Das erste Paar bildet eine Kante des X-Matchings; sein Komplementpaar gehört ebenfalls zum X-Matching und kann nicht zugleich eine Kante des Y-Matchings sein. Widerspruch.

**hergeleitet (Prosa)** — Fall nichtkollinear. Schreibe die Einzelpunkte als a,b,c mit Farben A,B,C, die übrigen Punkte als d=a+b, f=b+c, h=a+c, g=a+b+c. Auf ab hat d notwendig Farbe C; auf bc hat f notwendig A; auf ac hat h notwendig B. Jede der drei Geraden durch g enthält genau einen der Einzelpunkte und einen der Punkte d,f,h: nämlich c,d,g; a,f,g; b,h,g. Der jeweils betreffende Doppelpunkt d,f,h muss dort seine zweite Farbe verwenden (die erste ist die Farbe des Einzelpunkts auf dieser Geraden). Damit ist auf jeder der drei Geraden die Farbe von g eindeutig festgelegt. Zwei sichtbare Farben an g benötigen nach S+ mindestens vier Gerade-Farbe-Inzidenzen, es gibt aber nur drei. Widerspruch. Also n_v≥12.

**gerechnet (Programm)** — Eine kleine unabhängige Aufzählung aller nichtleeren Farbmasken auf sieben Punkten bestätigt die beiden Minima: Für sechs Geraden ist das Minimum unter Permutationsbedingung, S+ und E+ genau 10 (unter S+ allein 9); für sieben Geraden genau 12. Hierzu werden alle erlaubten Permutationen einer Gerade gleichzeitig als potenziell sichtbar gewertet. Das ist eine Relaxation der Gewichtsspaltenbedingungen; es werden keine Tensoren oder neuen Blöcke gesucht. Skript in Anhang A.

### 3.4 Summe: die gewünschte Schranke

**hergeleitet (Prosa)** — Sei b die Zahl der Richtungen mit p_v=7. In 𝔎* ist jeder V_c ein Koordinatenraum in der gewählten Basis, also dim V_c=Σ_v 1_{φ_v(V_c)≠0}. Summation der Farbkosten liefert

$$D=\sum_v n_v\ge 10(e-b)+12b=10e+2b.$$

**hergeleitet (Prosa)** — Mit der Blockbilanz folgt sogar die verfeinerte Schranke

$$\boxed{\ell\ge \tfrac{17}{2}e+2b},\qquad \boxed{\theta\ge \tfrac{11}{2}+\tfrac{2b}{e}}.$$

**hergeleitet (Prosa)** — Ein Block in 𝔎* mit ℓ/e=17/2 muss ausschließlich p_v=6 und n_v=10 haben. Die effektiven minimalen Kosten sind im Mittel 17/2, nicht eine ganzzahlige Zahl unabhängiger Termspalten pro Atom. Die Umrechnung gibt r/m≥5−1/16=79/16. Ein reines Ein-Gewichts-Atom kann für sich allein nie ein ausgeglichener Block sein, weil σ_f=2ℓ−2D+3e bei e=1 ungerade ist. Mischungen und Abhängigkeiten dürfen die Halbzahl zwischen Richtungen ausgleichen. Eine unberechtigte Gleichsetzung von p_v mit der Zahl realer Termspalten würde die Schranke verfehlen.

**hergeleitet (Prosa)** — Teilfrage 1 erreicht damit die geforderte Schranke im lokalen Koordinatenmodell und in der erweiterten Klasse 𝔎*. Für die genaue Schärfe unterscheiden wir die beiden Klassen im folgenden Datenabgleich. Da die untere Schranke steht, greift die Abbruchregel vor Teilfrage 2 nicht.

## 4. Schärfe und Positivkontrolle: der 79er

**übernommen (Quelle)** — T1/T2 und L §§5–6 berichten für den binären 79er ℓ=17, e=2, D=20, x=σ_f=0, 𝔐-Zugehörigkeit und lokale Defekte 2,1,2 an den drei Punkten auf nur zwei geometrischen Geraden. Das Zertifikat enthält 79 Produkte, davon 17 mit Eingaberängen (2,2). Die bekannte Gewichtsbasis hat erste Zeile 1 auf den Termen 1–9, zweite Zeile 1 auf Term 2 und den Termen 10–17 (1-basierte Indizes).

**gerechnet (Programm)** — Aus dem am Commit gelesenen Tensor-JSON wurden sämtliche 17 Terme vom Eingaberang (2,2) extrahiert. Mit den Eckpunkten (g,h,g+h) und Eckzeilen (s,ρ,ρ+s) für u=[g h], v=[ρ;s] wurde die globale Matrix der lokalen Nullraumbedingungen aufgebaut. Rang 15 und die beiden angegebenen unabhängigen Gewichtsräume im Kern bestimmen die Gewichtsbasis exakt. Alle lokalen N_c=M|_c und B1 wurden kontrolliert; G hat Rang 6, D=20, die Summe der Dimensionen der Dep_c ist 11 und ihr gemeinsamer Rang ebenfalls 11. Damit stimmt B2 inklusive Direktheit; σ_f=0. Die nichtleeren geometrischen Geradenräume haben in der Nummerierung durch binäre Normalenmasken 1,2,3,5,6,7 alle Rang 2 und ℓ_τ=3,3,2,3,2,4, zusammen 17. Normale 4 fehlt. Diese Normalenmasken lesen die drei Bitkoordinaten als 1,2,4. Reproduzierbares Skript in Anhang B.

**gerechnet (Programm)** — In derselben Basis sind die einzigen nichtvollen nichtnull gefärbten Punkträume (Farbe 2, Punktmaske 4) =⟨e₂⟩ und (Farbe 2, Punktmaske 7) =⟨e₁⟩. Die übrigen neun vorhandenen Punkträume sind ganz E. Also n₁=n₂=10 und p₁=p₂=6. Die drei Punkte der fehlenden Gerade haben jeweils nur Farbe 1 und Rang 2; die lokalen Defekte dort sind, nach Punktmasken 1,2,3, genau 1,2,2. Der 79er liegt folglich in 𝔎* und sättigt die neue Schranke trotz 17−12=5 zusätzlichen Termspalten gegenüber der geometrischen Rangsumme.

**übernommen (Quelle)** — T1/T2, Einzelbefund des binären 79ers, zeigt zugleich lokale eindimensionale W_{τ,c} aller drei Richtungen ⟨e₁⟩, ⟨e₂⟩, ⟨e₁+e₂⟩ (zum Beispiel W für η=011 am Punkt 2:011). In Dimension zwei lassen sich drei verschiedene eindimensionale Räume nicht gleichzeitig als Koordinatenräume darstellen. Der 79er ist somit kein Gleichheitszeugnis für die engere Klasse mit gemeinsamen lokalen Inzidenzräumen. Gerade deshalb wurde die Schranke nur über die gemeinsamen W_τ und V_c formuliert. Die geometrische Atomkostenuntergrenze p_v≥6 ist hier ebenfalls scharf, aber nicht mit ℓ/e gleichzusetzen.

## 5. Teilfrage 2: Wie weit trägt der Transfer nach 𝔐?

### 5.1 Abhängige Spalten sind nicht das Hindernis

**hergeleitet (Prosa)** — Die gesamte Herleitung von §3 erlaubt abhängige Gewichtsspalten, ebenso B1, B2 und die Projektion E+ (vgl. W §1). Daher überträgt sich die Grenze ausdrücklich auf den Typ des 79ers, sofern W_τ und V_c gemeinsam koordinatisierbar bleiben. Das lokale Phänomen δ_c>0 bei nur zwei geometrischen Geraden ist kein Einwand: solche Relationen können im komprimierten geometrischen Normalenraum Nullbild haben. Im Termraum tragen sie trotzdem zu Dep_c bei. Die Rechnung hat beide Räume getrennt.

### 5.2 Geraden koordinatenweise, Punkträume nicht: quantitativer Defekt

**hergeleitet (Prosa)** — Wähle eine gemeinsame Koordinatenbasis nur für die W_τ; die V_c dürfen beliebig sein. §3 gilt weiterhin für jede duale Richtung, aber nun ist Σ_v n_v die Summe der Koordinatenträgergrößen der V_c, nicht notwendig D. Definiere den Punkt-Koordinatenüberschuss

$$\varepsilon=\sum_c\bigl(\#\{v:\phi_v(V_c)\ne0\}-\dim V_c\bigr)\ge0.$$

**hergeleitet (Prosa)** — Es gilt exakt Σ_v n_v=D+ε und deshalb

$$\ell\ge \tfrac{17}{2}e+2b-\varepsilon,\qquad \theta\ge\tfrac{11}{2}+\tfrac{2b-\varepsilon}{e}.$$

**hergeleitet (Prosa)** — Ein Block mit θ<11/2 in dieser Geradenklasse benötigt in **jeder** gemeinsamen Geradenbasis ε>2b. Die erste fehlende Aussage für eine Fortsetzung wäre also eine Schranke für diesen Punkt-Koordinatenüberschuss oder ein Ersatz der Summation durch eine basisfreie Rangungleichung. Die allgemeine lokale Kanten-/Triadenzerlegung ersetzt die gemeinsame Basis nicht: lokale Summanden können an anderen Punkten ihre Richtungen ändern. Insbesondere ist der Rang eines von e₁+e₂ aufgespannten Raums 1, seine Sichtbarkeit in der Basis e₁,e₂ dagegen 2.

**hergeleitet (Prosa)** — Konkretes Kandidatenprofil für e=2: Man lasse wie beim 79er genau eine Fano-Gerade aus und setze auf den übrigen sechs W_τ=E. Dann ist jede Basis eine gemeinsame Geradenbasis und b=0. Jeder Rang-1-Punktraum ist eine der drei binären Richtungen. In einer Basis ist genau die dritte Richtung die Diagonalrichtung und trägt 1 zu ε bei; volle und koordinatenweise eindimensionale Räume tragen 0 bei. Schreibe k₁,k₂,k₃ für die Anzahlen der gefärbten Rang-1-Punkträume in den drei Richtungen. Ein hypothetischer ℓ=16-Block (m=15, r=74) benötigt min k_i≥1. Ein ℓ=15-Block (m=14, r=69) benötigt sogar min k_i≥2. Denn ε≥17−ℓ in jeder Basis; jede der drei Richtungen kann als Diagonalrichtung gewählt werden. Zusätzlich muss D=ℓ+3 gelten. Dies ist ein konkreter Kandidatentyp mit gemischten Punkt-, aber trivialen Geradenräumen, im Gegensatz zum 79er, dessen Rang-1-Punkträume nur zwei Richtungen verwenden.

**offen** — Ob diese sechslinigen Profile mit B1, B2, σ_f=0 und den übrigen Blockbedingungen tatsächlich kompatibel sind, ist offen. Die notwendige Anzahl von Richtungswechseln stellt keinen Existenznachweis dar. Die Fano-Positivkontrolle liefert nur Schärfe in 𝔎*, nicht in ganz 𝔐.

### 5.3 Nicht koordinatenweise Geraden: ein binäres Q11-artiges System

**hergeleitet (Prosa)** — Ohne gemeinsame Geradenbasis fehlt bereits der Hebeschritt E+. Die skalare Relation der projizierten Normalen kann nur dann beliebig als G-Relation angehoben werden, wenn passende Gewichtsspalten in den W_τ gewählt werden können; die Wahl b_τ e_v ist ohne e_v∈W_τ nicht verfügbar. B1 allein liefert zwar für jede nichtnull duale Richtung S+, aber nicht die für §3 benötigte volle lokale Erzeugung des skalaren Normalenrelationsraums. Zudem gibt es die Lücke in der Summation aus §5.2 unabhängig davon.

**hergeleitet (Prosa)** — Hier ist eine konkrete Fano-Analogie zu Q11, ohne Farbanspruch. Verwende E=F₂² mit Richtungen u,v,u+v und Normalenmaske 1,2,4 als Basis von (F₂³)*. Setze W_1=⟨u⟩, W_2=⟨v⟩, W_4=⟨u+v⟩, W_3=W_5=W_6=W_7=E. Die drei eindimensionalen Geradenräume sind nicht gleichzeitig koordinatenweise. Ihre Normalen sind linear unabhängig. Die geometrische Rangsumme ist 11. Drei unabhängige Normalen der vollen Geraden sind 3,5,7, somit ist rank G_geom=6 für die komprimierte Abbildung G_geom:⊕_τ W_τ→E⊗(F₂³)*.

**hergeleitet (Prosa)** — Die sieben geometrischen Sterntripel in Normalenmasken sind {1,2,3}, {1,4,5}, {2,4,6}; {1,6,7}, {2,5,7}, {4,3,7}; {3,5,6}. In den ersten drei besteht der Stern aus zwei verschiedenen Rang-1-Räumen und einem vollen Raum, in den nächsten drei aus einem Rang-1-Raum und zwei vollen Räumen, im letzten aus drei vollen Räumen. An allen sieben gilt die unfarbige B1-Bedingung: der Tensor-Spannrang ist jeweils 4=2 dim E. Denn bei drei binären Normalen n,n',n+n' ist die lokale Relationsdimension genau die Dimension des Dreifachschnitts (0,1 bzw. 2). Die lokalen Relationsräume haben zusammen Dimension 0+0+0+1+1+1+2=5. Die drei eindimensionalen Relationsräume sind modulo dem letzten unabhängig, da jeder eine eigene der Koordinaten W_1,W_2,W_4 benutzt. Die zwei Relationen des letzten Sterns sind unabhängig. Damit erzeugen die geometrisch lokalen Relationen den gesamten Kern von G_geom, dessen Dimension 11−6=5 beträgt. Das ist ein F₂-System mit Rang, geometrischer Stützung und lokaler geometrischer Erzeugung unterhalb 6e, analog zum Schlupfloch Q11 in J §5.

**hergeleitet (Prosa)** — Ein Kandidat mit ℓ=15 oder 16 auf diesen sieben Geraden müsste 4 bzw. 5 zusätzliche Termspalten über die geometrischen Ränge hinaus verwenden. Die Zielwerte wären D=18 bzw. 19 und dim ker G=9 bzw. 10. Die drei verschieden gerichteten dünnen Geraden sowie ihre paarweise verbindenden vollen Geraden sind ein konkretes Suchgerüst für nichtkoordinatenweise 𝔐-Blöcke. Es sind noch die Permutationsbelegung jeder Fano-Gerade, die gefärbte B1-Bedingung, die vollständige B2-Bedingung im Termraum und die Rahmennebenbedingungen zu erfüllen. Ein Beispiel für die unfarbigen Eingänge ist ausdrücklich kein Gegenbeispiel zur gewünschten Schranke für Blöcke.

**übernommen (Quelle)** — SAT berichtet in Modell 1 einen vollständigen Ausschluss für e=2, ℓ=14, bestätigt durch zwei Solver; drei Orbits erreichen den Abstand (x,σ_actual)=(1,1), nicht null. Das ist stärker als die bloße Formulierung „in eingeschränkten Klassen nichts gefunden“ für ℓ=14 innerhalb der dortigen gewichtserzeugten Klasse. Außerhalb dieser Klasse sind die Zusatzrelationsmodelle nur teilweise abgedeckt. L §5 nennt Vorbehalte zu einzelnen Reduktionen und zur Skriptkodierung. Die Läufe selbst wurden hier nicht wiederholt. L §§14–16 berichten ferner den bedingten Ausschluss ℓ≤13 bei e=2. Weder der SAT-Bericht noch diese Zählung entscheiden ℓ=15,16 bei e=2 oder alle größeren geraden e.

**offen** — Schluss für Teilfrage 2: Die Grenze θ≥11/2 ist für den 79er-Typ mit gemeinsamer Geraden- und Punktbasis scharf, unabhängig von Spaltenabhängigkeiten. Für ganz 𝔐 gibt es hier weder eine Herleitung derselben Grenze noch einen besseren tatsächlichen Block. Die konkreten Kandidaten sind (i) sechslinig mit drei nicht gleichzeitig koordinatisierbaren Punktrichtungen und dem quantifizierten Überschuss aus §5.2 oder (ii) siebenlinig mit dem Dreirichtungsgerüst aus §5.3. Ein allgemeines Argument müsste die Farben mit den nichtkoordinatenweisen Rangräumen verknüpfen, nicht die unfarbige Kosten-6-Geometrie ausschließen. Hier Abbruch, keine neue Großrechnung.

## Anhang A. Kleine Farbmasken-Kontrolle

**gerechnet (Programm)** — Das folgende eigenständige Python-Skript kontrolliert die Minima der Relaxation in §§3.2–3.3. Punktmasken sind 1,…,7; eine Gerade ist ein Tripel mit XOR null. Die Normalenrelation eines Dreifachorts ist der Bitvektor seiner drei Geraden. Für sechs Geraden reicht aufgrund der Transitivität von GL(3,2) auf den Geraden eine beliebige ausgelassene Gerade. Es gibt maximal 7^7 Farbmasken je Lauf, keine Gewichts-, SAT- oder Tensoraufzählung. Ausgeführt wurden die beiden Varianten mit und ohne E+; Ausgabe unten.

```python
import itertools as I
L = [t for t in I.combinations(range(1,8),3)
     if t[0]^t[1]^t[2] == 0]
P = list(I.permutations(range(3)))
def rank(xs):
    b = {}
    for x in xs:
        while x:
            j = x.bit_length()-1
            if j in b: x ^= b[j]
            else: b[j] = x; break
    return len(b)
for lines in (L[:-1], L):
    for require_E in (False, True):
        best = 99
        for C in I.product(range(1,8),repeat=7):
            n = sum(x.bit_count() for x in C)
            if n >= best: continue
            cnt = [[0]*3 for _ in range(7)]
            for l in lines:
                ps = [p for p in P if all(C[y-1]>>c&1
                                        for y,c in zip(l,p))]
                if not ps: break
                for j,y in enumerate(l):
                    for c in set(p[j] for p in ps): cnt[y-1][c] += 1
            else:
                if not all(cnt[y][c]>=2 for y in range(7)
                           for c in range(3) if C[y]>>c&1): continue
                if require_E:
                    rr = rank([sum(1<<j for j,l in enumerate(lines)
                                   if y+1 in l) for y in range(7)
                               if max(cnt[y])==3])
                    if rr != len(lines)-3: continue
                best = n
        print(len(lines), require_E, best)
```

**gerechnet (Programm)** — Ausgabe (Geradenzahl, E+ verwendet, minimales n_v):

```text
6 False 9
6 True  10
7 False 12
7 True  12
```

## Anhang B. Kleine Rangkontrolle des binären 79ers

**gerechnet (Programm)** — Die Eingangsliste T im folgenden Skript ist die aus dem gelesenen Zertifikat extrahierte Reihenfolge der 17 (2,2)-Terme. Vier Bitmasken pro Term kodieren g,h,ρ,s. Alle übrigen Terme wurden beim Extrahieren nach den beiden Eingaberängen ausgefiltert. Zur Reproduktion direkt am Original ersetzt man T durch den anschließenden Extraktor (Python, Standardbibliothek); der Kernprüfer ist unabhängig von den übrigen 62 Produkten. Alle Ränge werden exakt über F₂ ermittelt. Es wird keine neue Brent-Prüfung durchgeführt.

```python
from collections import defaultdict
from itertools import combinations
T=[(1,5,49927,52206),(1,6,2176,52096),(1,7,58,110),(2,5,49923,3),(2,6,2184,1),(2,7,26,2),(3,5,4,80),(3,6,8,16),(3,7,32,64),(1,5,4352,6016),(1,4,29696,56320),(2,6,128,1536),(2,5,256,512),(2,4,13312,1024),(3,6,2048,40960),(3,5,4096,8192),(3,4,16384,32768)]
def basis(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return list(b.values())
def rk(xs): return len(basis(xs))
def dot(x,y): return (x&y).bit_count()%2
def normal(g,h): return next(n for n in range(1,8) if not dot(n,g) and not dot(n,h))
S=defaultdict(list);N=[]
for j,(g,h,r,s) in enumerate(T):
 N.append(normal(g,h))
 for i,(p,z) in enumerate([(g,s),(h,r),(g^h,r^s)]):S[i,p].append((j,z))
def constraints(items):return [sum(1<<j for j,z in items if z>>k&1) for k in range(16)]
C=[x for items in S.values() for x in constraints(items)]
a=sum(1<<j for j in range(9));b=(1<<1)+sum(1<<j for j in range(9,17))
assert rk(C)==15 and all(not dot(w,x) for w in [a,b] for x in C)
A=[dot(a,1<<j)+2*dot(b,1<<j) for j in range(17)]
G=[(n if w&1 else 0) | (n<<3 if w&2 else 0) for w,n in zip(A,N)]
D=0;deps=[]
for c,items in sorted(S.items()):
 J=[j for j,z in items]; V=basis(A[j] for j in J);d=len(J)-rk(constraints(items));D+=d
 assert d==len(V) and rk(G[j] for j in J)==2*d
 ds=[]
 for v in range(1,1<<len(J)):
  x=0
  for k,j in enumerate(J):
   if v>>k&1:x^=G[j]
  if not x:ds.append(sum(1<<j for k,j in enumerate(J) if v>>k&1))
 deps+=basis(ds)
 print('point',c,'rank',d,'basis',V,'defect',len(J)-2*d)
print('G',rk(G),'D',D,'dep sum',len(deps),'dep rank',rk(deps),'sigma',34-2*D+6)
for n in sorted(set(N)):
 J=[j for j,k in enumerate(N) if k==n];print('line',n,'count',len(J),'basis',basis(A[j] for j in J))
for v in [1,2]:
 print('v',v,'p',len({n for w,n in zip(A,N) if w&v}),'n',sum(any(A[j]&v for j,z in items) for items in S.values()))
```

**hergeleitet (Prosa)** — Optionaler Extraktor, ersetzt nur die Definition von T im obigen Skript; aus dem aktuellen Repository am Lesestand heraus ausführen:

```python
import json, subprocess
ref = 'bd36f6cd1e32db5e5eb13f350cac3b31122e6764'
p = 'erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json'
a = json.loads(subprocess.check_output(['git','show',ref+':'+p]))
def bits(xs): return sum(int(x)<<i for i,x in enumerate(xs))
T = []
for z in a['products']:
    g = bits(x[0] for x in z['u'])
    h = bits(x[1] for x in z['u'])
    r,s = map(bits,z['v'])
    if g and h and g!=h and r and s and r!=s: T.append((g,h,r,s))
assert len(T)==17
```

**gerechnet (Programm)** — Kernausgabe (Farbnummern im Skript 0-basiert):

```text
G 6 D 20 dep sum 11 dep rank 11 sigma 0
line 1 count 3 basis [1, 2]
line 2 count 3 basis [1, 2]
line 3 count 2 basis [1, 2]
line 5 count 3 basis [1, 2]
line 6 count 2 basis [3, 1]
line 7 count 4 basis [1, 2]
v 1 p 6 n 10
v 2 p 6 n 10
```

**offen** — Unabhängige Gegenlesung der neuen Fano-Farbkostenargumente sowie die basisfreie Fortsetzung aus §5. Keine Aussage zu allgemeinen bilinearen Verfahren außerhalb 𝔐, keine Statusänderung.
