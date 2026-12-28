Außerhalb der Stufen, ungeprüft, kein Status.

# Einheitlicher x.3-Teilsatz: drei Kollisionen, sichtbare Kreuzklassen und der verdrehte Zehnraum

**Lesestand (übernommen):** [964197ac4b80cc9009144135edc98750ead51e19](https://github.com/Justus42/matmul-rank-n2m/commit/964197ac4b80cc9009144135edc98750ead51e19), Merge #2182. Erster Commit auf der ersten Elternlinie von main, der `erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-satz.md` enthält (Blob a2597bcd54cec98293eacbcd11570104ede1c663; am ersten Elterncommit 015331d07b38117f7e3e2fcc14aaa9c93f042d13 fehlt der Pfad). Nur lesend, keine Repoänderung, kein Lean.

## Tafel

| Satz | Voraussetzungen | Geltungsbereich / Ergebnis | Belegart und offene Teile |
|---|---|---|---|
| **Satz X3-T (Dreikollisionszweig)** | x.3, (IH_m), θ=1, u=d_Ω=0, q_Ω=1; drei verschiedene Paket-/Y-Punkte mit je einer Kollision in jeder Farbe | Für **alle 13 ≤ m ≤ 15** ist diese Struktur unmöglich, einschließlich nichtbinärer ℰ bei m=15. Insbesondere ganz π′=5, ganz π′=4 des Nebentupels (0,0,1), π′=3 mit Q≠R, π′=2 mit drei verschiedenen Y-Punkten. | hergeleitet §§1–7, kleiner lokaler Test §7; Rahmen- und Paketidentitäten übernommen |
| **Satz SKl (sichtbare Klassen)** | g=0, Paarbasis, beliebige θ und m | 3 hat w_c−β_c ≥ 3m−β−a_c+π′−r_c^{vis}; hier hat w_c ist die Dimension des ganzen Farbrechtsraums. Eine Kollision spart mindestens eine neue Rechtsrichtung. | hergeleitet §2; keine Profilregister, kein K5 |
| **Satz Kt (Kernträgerpreis)** | θ=1, (IH_m), ausgerichtete ℰ mit binärem Kern K, dim K≤3 | Drei Null-Kollisionen benötigen drei unabhängige Kernlinien; bei m=15 wird die ganze Normalenhülle direkt, der gemeinsame Punktpreis schließt ab. | hergeleitet §4 |
| **Satz O (Außenrelationen)** | Ebenenlage (5), alle Aktiven in L, außen ausgerichtet, reine Rechte je Farbe direkt nach Punkten | i≥2h und κ_out≤i+2 Σ_c dim T_c, mit T_c den Zweifarbenrelationen der Außenrechten | hergeleitet §§5–6; gültig ohne Beschränkung auf m=15; keine Rangannahme |
| **Satz L (Neun-Slot-Preis)** | verdrehter Dreikollisionszweig, m=15, höchstens zwei innere Rechtsrelationen | jede der sechs möglichen Strukturkombinationen hat insgesamt höchstens 16 Ω, benötigt werden 17; 360.358 DP-Zustandsübergänge für alle sechs | hergeleitet/nachgerechnet §7; auch inaktive innere Ω mitgezählt |
| Gesamter x.3-Satz | θ≥1 | offen: insbesondere θ≥2, u>0 oder d_Ω>0 sowie bei (0,0,1) die Lagen mit höchstens zwei punktverschiedenen Kollisionen | struktureller Rest §8; nicht durch eine Registerliste ersetzt |

**Kern des Ergebnisses (hergeleitet):** Der Klassenraum muss **alle in der betrachteten Farbe sichtbaren einzelnen Produkte gemeinsam** tragen, nicht nur den Quotienten nach dem ganzen Y-Produktspann. Das gewinnt genau die fehlende Einheit bei den drei Kollisionen. Bei m=15 erzwingt die neue Ungleichung die Rechtsdirektheit der reinen Punktgruppen. Im nichtbinären Fall reduziert diese Gleichheit die ganze gemeinsame Auswahl auf neun Slots in einer binären Ebene. Die Zahl der Ω fällt unter 17, ohne eine Liste von Rechtsräumen in Breite 15 zu erzeugen. Das ist ein Teil von θ-8 aus Opus' Lean-Kostentafel, nicht der gesamte dort erhoffte Baustein.

## 1. Rahmen und strukturelle Klasse

**Übernommen.** Schreibe A=F₂³, X=F₂^m, E=A⊗X, r=5m−1 und V=Π(R) für den Pfadraum eines hypothetischen Verfahrens mit unabhängigen Produkten, R dessen Produktspann. Mit den drei binären Farben hat ein Rang-eins-Produkt mit linker Matrix (p,q) und rechter Matrix (x,y) den Pfad

    Π = (p⊗x, q⊗y, (p+q)⊗(x+y)).
    τ(E)=ker Π ⊂ R,   dim V=2m−1.

D_c ist die Farbprojektion von V, B_c=Σ_P P⊗W_{c,P} der Spann der reinen Pfade in der Farbe c, B=⊕_c B_c, β_c=dim B_c, β=Σβ_c, π′=2m−1−β. W_c=Σ_P W_{c,P}, w_c=dim W_c, ganze Rechtenhülle \widehat W_c ist der rechte Trägerspann von D_c; schreibe \hat w_c=dim \widehat W_c. δ_c=dim D_c/B_c, D=V/B. θ=Σδ_c−π′. Bei x.3 sind g=0, n=4, d=1, e=0, h*=m−11. Die Summe B^E=Σ_c B_c in E ist direkt: eine nichttriviale Relation lieferte einen generischen Auswertungskern g>0 (Fable, `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–6, K1/K2). Wähle eine Paarbasis der Produkte, also 2β Paarglieder, ergänzt um Ω und aktive Y. Die Paare bilden einen Spann P_a, mit Π(P_a)=B und P_a∩τ(E)=τ(B^E). Hier und unten bedeutet ein aktives Y ein nicht im Paarspann liegendes Y-Produkt der Basis. Im Nebentupel (0,0,1) liefert die Rahmenidentität |Ω|=m+2 und a_Y=2π′−1.

**Übernommen:** (IH_m) in der Fassung der Theta-Karte, R₂(j)≥5j für 3≤j<m, die Werte 6,11 für j=1,2. Lemma S aus `a10-a12/fable-beweisarchitektur.md` §3 lautet

    f(T):=dim(V ∩ (A⊗T)^3) ≤ 2 dim T−1              (S)

für 1≤dim T≤m−3. Insbesondere benutzen wir es nur für dim T≤3, also nie einen Rangwert ≥m. Es gilt für den ganzen Pfadraum, nicht bloß für B. In einem Einerschnitt können also keine zwei verschiedenen reinen Pfade über derselben rechten Linie vorkommen.

**Übernommen:** Satz I, K1–K4, Rahmenidentitäten und der Paarzahlanschluss (gegenlesung-paarzahl.md §§2–5; `opus-sechzehner-theta-karte.md` §§0–2) ergeben π′≤5 und im Nebentupel (0,0,1) den lokalen Relationsrang t=π′−2, dim D_Y=π′. Für diesen letzten Rang ist u=0 wesentlich. Die Punktzerlegung des Y-Spanns aus der Paarzahl-Gegenlesung §3 nutzt nur die Differenz ≤1, nicht m=13 als Zahlenwert. Somit greifen Dreierpakete und die Injektivität ganzer Nullfarben aus `chatgpt-13-3-pi-drei.md` §2 unverändert: Bei einer lokalen Y-Relation müssen nach Paarabzug alle drei Nullfarben vertreten sein. Sie liefert am selben Außenpunkt drei Y mit rohen Pfaden, deren Summe durch Paaränderungen auf null gebracht werden kann. T ist der Raum dieser Paketrelationen. Die Paketabbildungen F_c:T→D_c/B_c haben Kerne L_c mit paarweise trivialem Schnitt; L=Σ L_c enthält keinen Paketbasisvektor. Der Paketdefektrang ist 2t−Σ dim L_c+dim L. Diese Eingänge sind in der 13er-Kette und dem Paketgerüst gegengelesen; ihr Anschluss an die 14er-Kette steht in `opus-14-3-theta.md` §§1–2. Kein K5, keine Schranken für κ₀, kein Ausschluss eines straffen Verfahrens werden hier benutzt.

**Hergeleitet (Struktur statt Profilregister).** Eine Kollision in Farbe c bedeutet, dass zwei Nichtnullcosets in D_c/B_c, dargestellt durch einfache Tensoren an zwei verschiedenen Punkten P,Q, **gleich** sind. Die beiden repräsentierenden rechten Werte liegen in W_c: modulo W_c sind P⊗x und Q⊗y gleich, also wegen unabhängiger P,Q beide null. Es bleibt in dieser Farbe höchstens δ_c−1 zusätzliche Rechtsrichtungen zu W_c. Die vier Dreikollisionslagen werden durch dieselbe Struktur beschrieben: drei verschiedene Außenpunkte P_0,P_1,P_2, jede Farbe hat eine Kollisionsklasse an einem Paar davon, die drei Paare sind verschieden. Soweit δ_c=2, hat diese Farbe außerdem eine native Klasse am dritten Punkt der drei. Die Zahl a_c der aktiven Y mit Nullfarbe c bestimmt den sichtbaren Klassenpreis. Der Zusammenhang:

| π′ | δ, bis auf Farbreihenfolge | a | Struktur |
|---:|---|---|---|
| 2 | (1,1,1) | (1,1,1) | drei Einzel-Y an drei verschiedenen Punkten |
| 3 | (2,1,1) | (1,2,2) | ein Paket bei P und zwei Einzel-Y bei Q,R, Q≠R |
| 4 | (1,2,2) | (3,2,2) | zwei Pakete und die siebte aktive Y |
| 5 | (2,2,2) | (3,3,3) | drei Pakete, drei paarweise Kollisionen |

**Hergeleitet aus dem übernommenen Paketgerüst.**
- π′=2: Drei aktive Y in D von Rang zwei können nicht zwei in einer Nullfarbe haben; diese beiden würden dann schon D erzeugen, die dritte wäre ebenfalls in dieser Nullfarbe, gegen deren Injektivität. Also drei verschiedene Nullfarben; ihre drei Klassen summieren sich zu null. Bei drei verschiedenen Außenpunkten gibt es drei Kollisionen.
- π′=3: Ein Paket gibt Rang zwei; beide zusätzlichen Y sind außerhalb dieser Ebene und in verschiedenen Nullfarben, sonst entsteht eine Abhängigkeit innerhalb einer Nullfarbe. Ihre Summe ist die Paketklasse in der dritten Nullfarbe: die zwei anderen Farbkomponenten sind nichtnullig. Daher kollidieren die Einzel-Y in Farbe 0 untereinander und die übrigen Farben je mit dem Paket. Gleichheit eines der Einzelpunkte mit dem Paketpunkt würde einen einfarbigen einfachen Nichtnulldefekt ergeben. Q≠R ist genau die Dreieckslage.
- π′=4: Zwei Pakete erzeugen D vom Rang vier. θ=1 erzwingt genau eine Kerngerade L_c=⟨e_1+e_2⟩ in einer Farbe. Die siebte Y hat Nullfarbe c, sonst wäre sie eine Summe der beiden Y derselben Nullfarbe. In den übrigen beiden Farben hat sie je einen der zwei ungeraden Paketwerte, und zwar verschiedene Paketindizes; die gleichen Indizes würden wieder eine Nullfarbenrelation geben. Sie liegt an einem dritten Punkt; am Punkt P oder Q ergäbe ihre Differenz mit einer Paket-Y nur einen einfachen nichtreinen Farbwert. Somit drei Kollisionen.
- π′=5: Drei Pakete erzeugen D vom Rang fünf. Σdim L_c−dim L=1; paarweise triviale Schnitte und das Verbot der Paketbasisvektoren geben dim L=2, alle drei Kerne sind die verschiedenen Geraden in der geraden Paritätsebene. Je zwei Paketpunkte kollidieren genau in einer Farbe und müssen verschieden sein. Hier folgt θ=1 bereits aus der Paketstruktur.

Diese kleine Tafel ist eine Einteilung nach vier Strukturen, nicht ein Modellregister. Insbesondere reicht sie für die Anwendung des nachstehenden Satzes X3-T, auch wenn sonstige Profilregister anders abgetragen werden.

## 2. Satz SKl: sichtbare Kreuzklassen

**Hergeleitet.** Für jede Farbe c und eine andere Farbe c′ sei N_c das lineare Kreuzabbild auf dem Produktraum, auf einem Produkt N_c(b)=ℓ_{c′}⊗ρ_c. Auf τ(E) ist N_c die Identität; auf P_a liegt sein Bild in B^E. In der Schreibweise Π oben kann man für c=0 den Kreuzblock q⊗x wählen. Die anderen Fälle folgen aus Farbvertauschung. Damit ist N_c modulo B^E auf R/P_a wohldefiniert.

Es gibt die exakte Folge binärer Räume

    0 → E/B^E → R/P_a → D → 0.                    (1)

Sei C_vis⊆R/P_a der Spann aller Ω und aller aktiven Y, die in Farbe c sichtbar sind. Es fehlen genau die a_c Basisglieder der Nullfarbe c. Die Bilder der nichtpaarigen Basisglieder modulo P_a sind unabhängig. Also dim C_vis=r−2β−a_c. Bezeichne r_c^{vis}=dim Bild(C_vis→D). Der Kern in (1) hat auf C_vis die Dimension

    r−2β−a_c−r_c^{vis} = 3m−β−a_c+π′−r_c^{vis}.

Auf diesem Kern wirkt N_c injektiv in E/B^E; sein Bild liegt in (A⊗widehat W_c+B^E)/B^E, denn bei einem sichtbaren Produkt gehört die betreffende Rechte zu widehat W_c. Deshalb

    3m−β−a_c+π′−r_c^{vis}
       ≤ 3 hat w_c − dim(B^E∩(A⊗widehat W_c))
       ≤ 3 hat w_c − β_c.                         (SKl)

Insbesondere, ohne Berechnung von r_c^{vis}, und bei einer Kollision in c:

    3m−β−a_c ≤ 3(w_c+δ_c−1)−β_c ≤ 2β_c+3(δ_c−1).  (2)

Der Satz braucht weder θ=1 noch Binarität einer generischen Auswertung. Wichtig ist, dass nur die **sichtbaren** Basisprodukte in den Unterraum C_vis eingehen und ihre Schnittdimension mit dem Ausgaberaum aus (1) berechnet wird. Wenn man zuerst alle Y quotentiert, verliert man genau die zusätzliche Kontrolle auf die im sichtbaren Klassenraum enthaltenen Y-Relationen. Das ist die verallgemeinerbare Differenz zum bisherigen Klassenbudget.

**Hergeleitet/nachgerechnet.** An den vier Strukturen aus §1 gibt (2) für die drei β_c die folgende Tafel:

| m | π′=2 | π′=3 | π′=4 | π′=5 | Summe der Minima relativ zu β |
|---:|---|---|---|---|---|
| 13 | (8,8,8) | (7,8,8) | (8,7,7) | (7,7,7) | überall β+1 |
| 14 | (8,8,8) | (7,8,8) | (8,7,7) | (7,7,7) | überall β−1 |
| 15 | (9,9,9) | (8,9,9) | (9,8,8) | (8,8,8) | überall β |

Sofort fällt m=13 in allen vier Strukturen, ohne ℰ. Bei m=15 ist jedes Minimum Gleichheit. In (2) ist je Farbe der ganzzahlige Schlupf höchstens eins; fällt w_c oder der zusätzliche Rechtsrang auch nur um eine Dimension, verliert die rechte Seite drei. Daher zwingend

    w_c=β_c,   hat w_c=w_c+δ_c−1                     (3)

für alle drei Farben. Das bedeutet wirklich Rechtsdirektheit je Farbe: Wähle eine reine Basis von B_c; ihre rechten Werte bilden wegen w_c=β_c eine Basis von W_c. Jeder weitere einfache Tensor in B_c muss im Koeffizientenvergleich nach dieser Rechtsbasis nur Paarglieder mit demselben Punkt benutzen. Also steht die Summe Σ_P W_{c,P} direkt. Die beiden Gleichheiten (3) sind die entscheidende Brücke in §5–7.

## 3. Generische Auswertung: mögliche binäre Bilder, auch m=15

**Übernommen.** Vier H-Funktionale (n=4) liefern die generische Abbildung ℰ:X→A_F⊗M, F=F₂(z), dim_F M=4. Für den Pfadraum gilt die gewichtete Keilnullbedingung, λ_0=1+z, λ_1=z(1+z), λ_2=z in einer inneren Normierung. Das ist die in `opus-gegenlesung-produktspann.md`, `chatgpt-13-3-pi-drei.md` §3.2 und `opus-satz-k-d-allgemein.md` §1 genannte Auswertung. Die linearen H-Relationen werden per Frobenius-Dreh injektiv auf den U-Raum abgebildet (Fable, `a10-a12/fable-beweisarchitektur.md` §8, Lemma D). Also k_H≥3n−u=12, und ℰ hat generischen Rang zwölf. Nur in diesem Anschluss wird u=0 gebraucht. Diese Quellen sind Rahmeneingänge, keine zusätzlichen Rangannahmen.

**Hergeleitet.** Da θ=1, ist V in ∏D_c durch genau eine binäre Parität Στ_c=0 beschrieben (τ_c Funktionale auf D_c; nicht zu verwechseln mit der Ausgabeinjektion τ). Ist eine einfache Farbkomponente mit τ_c=0 versehen, so liegt sie allein in V und ist folglich rein. Da in jeder der drei Farben eine Kollision im Nichtnulllabel vorliegt, sind die drei τ_c nichtnullig. Auf ker τ_c verschwindet auch der gewichtete Keil (Einzelfarbvektor in V). Deshalb haben die drei Keilabbildungen Form

    ℓ_c ∧ ℰ(ρ_c) = ε_c σ τ_c(ℓ_c⊗ρ_c),
    ε_c=1/λ_c,   ε_0+ε_1+ε_2=0.                    (4)

Denn man kann die Paritäten eins in zwei Farben gleichzeitig in V realisieren, also müssen die dort induzierten Keile gleich sein. Jede aktive einfache Komponente hat Parität eins. Falls σ≠0, erfüllt ihr linker Punkt R die Bedingung R∧σ=0. Die drei Kollisionspaare haben zusammen drei verschiedene Punkte. Entweder sind sie nicht kollinear (dann σ=0), oder sie liegen auf genau einer binären Ebene L=ker f. Im letzteren Fall ist σ=(P∧Q)⊗γ, γ≠0, und alle nichtausgerichteten Produkte liegen mit ihren linken Werten in L. Sogar alle **aktiven** Produkte liegen in L: ein aktiver Pfad muss eine ungerade Komponente haben, damit mindestens zwei; bei Ω ist der dritte Punkt die Summe, bei Y sind beide sichtbaren Punkte gleich. Die Rechte der sichtbaren ungeraden Komponenten haben ℰ-Bild in L_F⊗M; bei ausgerichteten Komponenten mit Punkt in L ebenfalls. Auch die unsichtbare Rechte ist jeweils ihre Summe.

**Hergeleitet (Ebenenargument, Anschluss an Satz K(A,C)).** Setze M_f=(f⊗id)ℰ(X), h=dim₂ M_f, ein binärer Teilraum des F-Raumes M. Der binäre Kreuzwert eines Produkts (p,q;x,y) sei q⊗fℰ(x). Für ein ausgerichtetes Ω gilt ℰ(x)=p⊗α, ℰ(y)=q⊗α mit gemeinsamem α, daher der Kreuzwert = f(p)ℰ(y) ∈ ℰ(X). Für ein ausgerichtetes Y gilt dasselbe mit einer der beiden sichtbaren Rechten (oder null; bei p=0 gilt ℰ(x)=ℰ(y)+ℰ(x+y), parallel zu q). Für ein nichtausgerichtetes Produkt liegen die Punkte und ℰ-Rechten in L, daher ist der Kreuzwert null. Weil der Ausgaberaum in R liegt und der Kreuzwert darauf A⊗M_f ergibt, haben wir A⊗M_f ⊆ ℰ(X).
Umgekehrt spannen die rechten Werte der ausgerichteten sichtbaren Komponenten außerhalb L den ganzen X: Kontrahiere die linke Matrix mit f. Jedes nichtausgerichtete Produkt verschwindet; jedes übriggebliebene Ω hat genau zwei äußere Punkte und seine beiden Rechten sind Linearkombinationen der zwei zugehörigen Rechten; bei einem übriggebliebenen Y spannen die sichtbaren Rechten auch die unsichtbare. Der kontrahierte Ausgaberaum erzwingt Vollspann X. Bei σ≠0 sind diese äußeren Komponenten sogar rein (s.o.). Für jeden der spannenden ausgerichteten rechten Werte r gilt ℰ(r)=P⊗fℰ(r) mit f(P)=1. Daher

    ℰ(X)=A⊗M_f,   3h=m−dim₂ kerℰ,   dim_F F M_f=4. (5)

Für σ=0 funktioniert das Argument mit einer beliebigen Ebene, nicht mit einer ausgezeichneten. In beiden Fällen ist 4≤h≤⌊m/3⌋. Gibt es σ≠0 und h=4, so wäre eine binäre Basis von M_f eine F-Basis von M; die drei Nichtnullwerte γ_c=ε_c γ liegen in M_f (ablesbar an einer Keilkomponente) und sind F-proportional, aber paarweise verschieden. Das ist in dieser binären Form unmöglich. Daher bleiben:
- σ=0, h=4, m=13,14,15, binärer Kern K der Dimension m−12;
- σ=0, h=5, m=15: **ausgerichtet, jedoch mit fünf binären Koeffizienten und generisch nur vier**, K=0;
- σ≠0, h=5, m=15, K=0, alle Aktiven in L.

Der zweite Fall darf bei m=15 nicht mit h=4 gleichgesetzt werden. Ab jetzt verwenden wir in (5) A⊗M_f als binären Bildraum, auch wenn M_f keine F-Basis ist. Damit ist die Normale über F₂ definiert, sofern σ=0. Diese Argumentation schließt die Lücke „3·5=15 passt“ aus der 14er-Übertragung nicht durch Annahme aus, sondern erhält beide Fälle.

## 4. Ausgerichtetes Bild: Normalenpreis und Kernträgerpreis

**Hergeleitet (Normalenargument).** Sei σ=0, N=M_f mit dim₂ N=h. Dann liegt U_c=(id⊗ℰ)(D_c) im 6h-dimensionalen Raum S⊗N, S der Spann der sieben R²=R⊗R (symmetrische **Tensoren**, kein symmetrischer Quotient). Ihre einzige Relation ist die Summe aller sieben. Schreibe M_{c,R}={α:R²⊗α∈U_c}, s_c=dim ⋂_R M_{c,R}. Dann u_c=dim U_c=Σ_R dim M_{c,R}−s_c. Die Normalen n(p,q)⊗α aller Ω spannen Λ²A⊗N: der äußere Keil des Kreuzblocks auf τ(E) ist surjektiv wegen (5), Y haben dort null Keil. In jeder Farbe liegen sie in Σ_R R^⊥⊗M_{c,R}. Der gemeinsame Schnitt der M_{c,R} trägt höchstens 3s_c, alle Reststücke zusammen höchstens 2(u_c−6s_c). Somit

    3h ≤ 2u_c−9s_c.                                (6)

Bei einer Kollision (P,Q) kann man nach Änderung der zwei Vertreter um reine Punktrechte die rohe Relation Σ_R R⊗w_R=0 bilden; w_P,w_Q sind nichtrein, die übrigen fünf rein. Nach ℰ erzwingt die einzige Relation der sieben Quadrate einen gemeinsamen α: ℰ(w_R)=R⊗α für alle sieben. Bei α≠0 enthält U_c den ganzen S⊗⟨α⟩. Modulo α muss die Normale noch Rang 3(h−1) haben. Daher gilt der volle Normalenpreis

    dim D_c≥u_c≥6+ceil(3(h−1)/2).                  (7)

Für h=4 ist das 11, für h=5 ist das 12; in jeder Farbe gilt u_c≥ceil(3h/2).

**Hergeleitet.** Bei h=5 ist K=0, also jede Kollision voll. Drei Kollisionen brauchen mindestens 36 Farbhüllendimensionen, im Verfahren sind es 30. Sogar **zwei** volle Kollisionen in unterschiedlichen Farben reichen hier für 12+12+8=32>30. Bei h=4 zeigt §2 für m=14,15, dass auch nur eine volle Farbe nicht möglich ist: β_c≥11−δ_c überschreitet das jeweilige Minimum aus §2 um mindestens zwei (m=14, Gesamtschlupf eins) bzw. mindestens eins (m=15, kein Gesamtschlupf). Alle drei Kollisionen müssten also α=0 haben.

**Hergeleitet. Satz Kt (Kernträgerpreis).** Für T⊆ker ℰ beliebig gilt

    Σ_c dim(D_c∩(A⊗T)) ≤ f(T)+θ.                   (8)

Denn V ist ein Raum der Kodimension θ in seiner Farbhülle, der Schnitt kostet höchstens θ. Bei einer Null-Kollision liegt w_P,w_Q in K, die zwei Nichtnulltensoren sind unabhängig. Drei Null-Kollisionen erfordern also mindestens sechs Dimensionen in ∏(D_c∩A⊗K). Unter (S) und θ=1 kann das bei m=13,14 nicht passieren. Bei m=15 ist K dreidimensional, sechs ist genau das obere Budget aus (8), f(K)=5. Jede Farbe hat im K-Kern genau Dimension zwei.

Dann muss in jeder Farbe die Null-Kollision kollinear sein: Neben P⊗w_P und Q⊗w_Q gibt es mindestens einen weiteren Nichtnulltensor R⊗w_R in der Relation, weil die ersten beiden unabhängig sind. In einer zweidimensionalen binären Fläche ist dieser dritte Tensor ihre Summe. Da P,Q unabhängig sind, ist diese Summe genau dann einfach, wenn w_P=w_Q=k_c≠0. R=P+Q. Der gesamte K-Kern der Farbe ist somit span(P,Q)⊗k_c. Setze T=span(k_0,k_1,k_2). Wieder liefert (8) 6≤2 dim T; die drei k_c sind also unabhängig. Dieser Schluss ist stärker als die bloße paarweise Verschiedenheit der Kernlinien.

**Hergeleitet (Anschluss an A/B, hier vollständig).** Normalen in U_0+U_1+U_2 liefern den ganzen alternierenden Unterraum W⊗N, dim W=3, über die Tensoridentität p∧q↦p²+q²+(p+q)². W ist der diagonalfreie Teil von S. Die Diagonale von U_0+U_1+U_2 ist ebenfalls voll: Ein sie annullierendes T:N→A* hätte für jede wirkliche Ω Tα proportional zur Normale n(p,q) (identifiziert mit A*). Der lineare Operator n⊗α↦n∧Tα wäre auf dem vollen Normalenspann null, also T=0. Somit ΣU_c=S⊗N, Dimension 24 bei h=4. Hier ist Σdim D_c=30 und die drei K-Kerndimensionen summieren sich zu sechs; daher sind die U_c direkt in S⊗N.

Bei festem Punkt p in Farbe 0 und jeder linken Matrix (p,q) sei Z_{p,q} der Spann der α-Werte der dortigen Ω. Die Abbildung ⊕_{q≠0,p} Z_{p,q}→p^⊥⊗M_{0,p}, α_q↦Σ n(p,q)⊗α_q ist injektiv. Ein Kernelement ergibt die Summe

    p²⊗Σα_q + Σ q²⊗α_q + Σ(p+q)²⊗α_q = 0

in den drei U_c. Der mittlere Summand muss separat verschwinden; dort fehlt p, die einzige Relation der sieben Quadrate braucht alle sieben Punkte, also α_q=0. Symmetrisch in den Farben. Es folgt

    O:=Σ dim Z_{p,q} ≤ 2 min_c(u_c+s_c).             (9)

Wegen Σu=24 und (6) ist die rechte Seite ≤16: Falls kein s_c positiv ist, min u≤8; andernfalls benötigt die betreffende Farbe mindestens elf Dimensionen, es kann nur eine solche Farbe geben, und bei den beiden anderen ist min u≤6.

α ist an jeder festen linken Matrix injektiv auf zulässigen Ω-Rechten: Ist α=0, so x∈⟨k_0⟩, y∈⟨k_1⟩, x+y∈⟨k_2⟩, also x=y=0 wegen der soeben hergeleiteten Unabhängigkeit. Die unabhängigen Basisprodukte an einer festen Matrix liefern deswegen unabhängige α. Folglich benötigt man O≥|Ω|=17, gegen (9). Damit ist der **ganze ausgerichtete Dreikollisionszweig** einheitlich leer. Der Anschluss an die Normalendirektheit ist jetzt ein Schluss aus IH (über den wirklichen Kernträger), keine separate Sättigungsannahme.

## 5. Verdrehter Zweig: aus fünf binären Koeffizienten werden neun Slots

**Hergeleitet.** Es bleibt nur m=15, h=5, σ≠0, ℰ binär injektiv als Abbildung nach A⊗M_f. Identifiziere X mit diesem Raum (nun 15-dimensionale **binäre** Koordinaten). L ist die Ebene der drei verschiedenen Kollisionspunkte. Bezeichne den dritten Punkt der Kollision in Farbe c mit R_c=P+Q. Die drei R_c sind verschieden und bilden L∖0. Für die rohe Kollisionsrelation gilt w_R=J R+k_* affin-linear in R: Die Abbildung (w_R)_R↦Σ R⊗w_R hat Kern der Dimension 4 dim X; die affinen Karten liegen darin und haben genau diese Dimension (Auswertung auf sieben Nichtnullpunkten injektiv). Das ist Lemma H unabhängig von m.

An den vier Punkten s außerhalb L ist w_s=s⊗α_s ausgerichtet. Wegen Affinität ist Σ_{s∉L}w_s=0. Die einzige Relation der vier äußeren Punkte ist ihre Summe. Also α_s=α, dieselbe binäre Koeffizientenrichtung. Die Differenzen der vier Punkte erzeugen L; der lineare Teil J ist dort R↦R⊗α. Auf L ist deshalb

    w_s=s⊗α+b  (s∈L∖0),    b=R_c⊗γ_c,
    γ_c=ε_c γ.                                    (10)

Die letzte Gleichung folgt, weil w_{R_c} rein ausgerichtet ist, also b parallel R_c; am Endpunkt P bestimmt die Gleichung P∧w_P=(P∧Q)⊗ε_cγ den Koeffizienten. Für einen skalaren Koeffizienten sind es genau zwei Möglichkeiten pro γ-Bit (nachgerechnet an allen 4096 affinen Karten A→A; der Kern der Herleitung ist unabhängig von der Testzahl).

Ist α≠0, stehen vier äußere reine Tensoren übereinander. Sie sind unabhängig (vier verschiedene R², da die einzige Quadratrelation sieben braucht), ihre rechten Werte erfüllen aber die nichttriviale Vierersumme. Das kostet mindestens eine Rechtsdimension w_c≤β_c−1. Genau das verbietet (3). Also α=0 bei **jeder** Kollision. Die fünf reinen Vertreter reduzieren sich auf einen nichtnulligen am Punkt R_c (vier null); die zwei Endpunktrepräsentanten werden derselbe Wert

    k_c=R_c⊗γ_c ∈ W_{c,R_c}.

Hier ist k_c nicht im generischen Kern, anders als in §4! Die γ_c sind paarweise verschieden, nichtnullig und γ_0+γ_1+γ_2=0, weil die ε die entsprechende Relation erfüllen. Da die drei R_c verschieden sind, sind die k_c binär unabhängig: jeder Paarvergleich und die Summe aller drei werden durch Zerlegung nach der Basis γ_0,γ_1 des binären Zweiraums geprüft. Die Dreiersumme wäre nur null, wenn R_0=R_1=R_2. Diese Unabhängigkeit wird im kleinen Test tatsächlich gebraucht.

**Hergeleitet (zulässige lokale Labels).** Die Kollisionsklasse c hat genau die beiden einfachen Punktorte L∖{0,R_c}. In der direkten Rechtszerlegung (3) ist ein nichtnulliger Wert im Slot (c,R_c) ein reiner Vertreter dort, und für P≠R_c ist der einfache Vertreter P⊗k_c nach Wechsel P→Q=P+R_c durch einen reinen Tensor änderbar. Präzise folgt aus dem Koeffizientenvergleich im Rechtsblock W_{c,R_c}: Ein einfacher Vertreter bei S müsste P⊗k_c+S⊗v im Teil R_c⊗W_{c,R_c} haben. Für die nichtnullige k_c-Koordinate verlangt dies P∈span(S,R_c), also S=P oder Q; S=R_c ist unmöglich. Somit kann kein anderer Punkt dieselbe Nichtnullklasse tragen.

Wo δ_c=2, ist der native zweite Vertreter am dritten Punkt R_c eine Rechtenrichtung z_c∈widehat W_c∖W_c und liegt in L⊗M_f, weil es ein aktives Y im Dreieck ist. Seine Klasse kann nur am Punkt R_c einfach sein, denn modulo W_c hat sie genau den festen linken Punkt R_c. Die Mischklasse aus Kollisions- und nativer Klasse kann dort nicht einfach sein: sonst wäre deren Differenz, die Kollisionsklasse, an R_c einfach. Somit hat jeder Punkt je Farbe höchstens ein Nichtnulllabel, und alle solchen Labels haben Parität eins. An einem inneren Ω sind genau zwei davon aktiv oder alle drei null.

Wir verwenden nachstehend die **neun Slots** W_{c,R} für c=0,1,2 und R∈L∖0, daneben die höchstens zwei nativen Rechten z_c. Jeder Slot ist binär; er enthält k_c, wenn R=R_c. Reine Punktgruppen innerhalb einer Farbe stehen nach (3) rechts direkt. Keine Direktheit zwischen verschiedenen Farben wird vorausgesetzt.

## 6. Satz O: Außenrelationen (gemeinsame Zählung)

**Hergeleitet.** Setze i=Σ_{c,R∈L}dim W_{c,R}, o=β−i, X_c^out=⊕_{P∉L} W_{c,P}. Wegen (3) zählt das wirklich die unabhängigen reinen Tensoren bzw. die Rechtsdimensionen der äußeren Stücke. Alle äußeren Ω sind inaktiv. Bilde auf dem ℰ-Kreuzblock den Keil und kontrahiere mit f, also projiziere Λ²A auf Λ²A/Λ²L≅L. Innere Produkte liefern null, weil ihre Rechten in L⊗M_f liegen; Y außerhalb liefern null Keil, weil sie ausgerichtet sind. Ein äußeres Ω mit den zwei äußeren Punkten liefert R⊗α, R sein eindeutiger innerer Punkt. Das ist gerade der ℰ-Wert seiner inneren reinen Rechte. Auf τ(E) ist die Abbildung surjektiv auf L⊗M_f. Somit erzeugen die inneren reinen Rechten den ganzen Raum L⊗M_f, Dimension 2h. Die äußeren reinen Rechten spannen X (§3). Also

    i≥2h=10,  o≥m=15.                             (11)

Insbesondere fällt π′=5, da β=24<25. Für die übrigen Typen sind i∈[10,β−15]. Der innere Rechts-Summationskern in der äußeren direkten Summe der neun Slots hat Dimension t=i−10. In der äußeren Rechtszerlegung Σ X_c^out=X hat der Summationskern Dimension e=o−15. Dies sind **gemeinsame** Relationen, nicht getrennte Ränge.

**Hergeleitet (allgemeine Außenpreisformel).** Definiere T_c als Unterraum des Summationskerns der äußeren Rechten, dessen Komponenten in Farbe c null sind, also als die Zweifarbenrelationen über die anderen Farben d,e. Für die gewählten äußeren Ω mit festem (c,R) (innere Farbe und Punkt) betrachte den Kern der linearen Summation ihrer inneren Rechten. Jede Relation liefert eine gemeinsame Rechte v als Summe der äußeren Werte in d und in e. Abbildung in T_c ist injektiv: bei v=0 verschwinden die gruppierten Außenwertsummen an jedem äußeren Punkt separat, weil W_{d,P} bzw. W_{e,P} in der jeweiligen Farbe rechts direkt sind. Der äußere Punkt in d und der in e bestimmen einander (Translation um R). Damit verschwinden die rechten Summen je linker Matrix, also die entsprechende Produktrelation, gegen die Unabhängigkeit der Basis. Sei T_{c,R} das Bild dieses injektiven Kerns. Folglich Anzahl äußerer Ω in der Gruppe ≤dim W_{c,R}+dim T_{c,R}.

Für festes c gilt ⋂_{R∈L∖0} T_{c,R}=0. Denn bei gemeinsamem v≠0 in zwei Gruppen R,R′ sind die gruppierten äußeren Rechte x_s in Farbe d und y_s in Farbe e wegen der eindeutigen Rechtszerlegung dieselben. Für jeden äußeren Punkt s gilt

    z_R(s)=x_s+y_{s+R} ∈ W_{c,R}.
    Σ_{s∉L} y_s=v.

Translation um a=R+R′ zerlegt die vier äußeren Punkte in zwei Paare. Wähle je einen Vertreter s; dann ergibt Σ_s(z_R(s)+z_{R′}(s))=v. Also v∈W_{c,R}+W_{c,R′}. Wenn v in allen drei T_{c,R} läge, wäre er in den drei paarweisen Summen der inneren Rechte einer **einzigen** Farbe. Diese sind direkt nach (3); der Schnitt ist null. Widerspruch. Bei drei Unterräumen eines Raumes T_c mit trivialem Gesamtschnitt gilt Σdim T_{c,R}≤2 dim T_c (Korangsummen). Summiert über c:

    κ_out ≤ i + 2 Σ_c dim T_c.                     (O)

Dieser Beweis hängt nicht an m=15 oder an der Zahl innerer Relationen. Er ist eine allgemeine Form des früheren H4-Außenpreises. Insbesondere muss der innere Rechtsraum **nicht** zwischen den Farben direkt sein. Die drei T_c haben paarweise trivialen Schnitt im gemeinsamen äußeren Relationsraum. Für e=0,1,2 folgt Σ dim T_c ≤0,1,3 (im Zweiraum entweder eine ganze Ebene und sonst null, oder höchstens drei verschiedene Geraden). Damit κ_out ≤ i+0, i+2 bzw. i+6.

## 7. Satz L: exakte obere Kapazität im inneren Neun-Slot-Raum

**Hergeleitet.** Es genügt ein endlicher Test in einer Dimension, die nicht m enthält. Sei F_I=⊕_{c,R∈L∖0} W_{c,R} der **formale** innere Rechtsraum (Dimension i), summiert auf L⊗M_f. Sein Summationskern H hat Dimension t=i−10≤2. Wähle eine Basis l_1,…,l_t in F_I. Wähle beliebige formale Lifts der nativen z_c (nur in Farben δ_c=2). Die drei k_c werden als feste Vektoren im jeweils eigenen Slot gehoben. Jedes l≠0 in H muss folgende Bedingungen erfüllen:
1. mindestens drei nichtnullige Slotkomponenten (zwei identische Nichtnullrechte in unterschiedlichen reinen Slots würden f₁≤1 verletzen);
2. Komponenten in mindestens zwei Farben (innerhalb einer Farbe rechte Direktheit);
3. kein l ist im Spann der drei formalen k_c (deren tatsächliche Rechte sind unabhängig, §5).

Nun gibt es sechs linke Ω-Matrizen in L (alle Permutationen der drei Punkte). Fixiere eine solche Matrix f=(p_0,p_1,p_2). Je Farbe ist genau der reine Slot (c,p_c) zur Korrektur frei. Eine zulässige aktive Labelwahl hat genau zwei Paritätseinsen; je Punkt höchstens das eine in §5 bestimmte Label (1=Kollision; 2=native Richtung, falls vorhanden). Ihr formaler Basiswert ist die Summe a der zugehörigen k_c und z_c. Die rohen Rechten können sich zu null summieren genau dann, wenn

    a + Σ b_j l_j ∈ ⊕_c W_{c,p_c}   für ein b∈F₂^t. (L)

Für das Null-Label gilt dieselbe Gleichung mit a=0. Die Dimension seines Lösungsraums in den tatsächlich ausgewählten Rechten ist der Rang des Unterraums der b mit Σ b_j l_j nur in den drei freien Slots. **Innere inaktive Ω werden also nicht weggelassen.** Die Dimension des möglichen gesamten Rechtsraums bei f ist höchstens dieser Rang plus min(2, Zahl der ermöglichten Nichtnulllabels). Denn die aktiven Labelwerte liegen in der geraden Paritätsebene der drei lokal jeweils eindimensionalen Labelräume. Summiert über f ist dies eine obere Schranke für sämtliche inneren Ω einer unabhängigen Produktbasis. Wir brauchen weder den vollständigen Brent-Test noch eine Auswahl individueller Ω.

**Hergeleitet (Vollständigkeit der kleinen Aufzählung).** Normalisiere die drei verschiedenen R_c auf 1,2,3 in L. Ihre Zuordnung ist bis auf gleichzeitige Punkt- und Farbreihenfolge frei; jede Permutation der drei L-Punkte ist binär-linear. Die Fälle:
- π′=2: keine native Richtung, t=0,1,2;
- π′=3: eine native Richtung in Farbe 0, t=0,1;
- π′=4: zwei native Richtungen in Farben 1,2, t=0.

In **jedem** Slot spannen die beobachteten Vektoren (gegebenenfalls k_c, die t Komponenten der Relationsbasis, die höchstens zwei Komponenten der nativen Lifts) höchstens drei Dimensionen, da t+Anzahl native Richtungen≤2. Der Slot darf daher durch F₂³ ersetzt werden, k_c falls vorhanden normiert auf 1. Alle lokalen Vektorwahlen werden gezählt. Man muss keine unbekannte Rechtsbasis in X wählen. Die Außenmaße oder übrigen reinen Rechte werden dadurch nicht unterstellt. Die Relaxation lässt lokale Dimensionen großzügig zu, also ist sie eine obere Schranke.

Für jede Wahl eines Slots berechnet das Programm die Bitmaske der noch möglichen (f,a,b), indem es (L) an diesem Slot prüft; wenn der Slot einer der drei freien ist, entsteht dort keine Bedingung. Die Masken werden über alle neun Slots geschnitten. Mitgeführt werden für jedes der 2^t−1 nichtnulligen b die Zahl der nichtnulligen Komponenten (bei drei gekappt), die beteiligten Farben und das Kennzeichen „eine Komponente außerhalb des lokalen k_c-Spanns“. Das sind genau die notwendigen Bedingungen 1–3. Identische Zustände können zusammengeführt werden, weil alle weiteren Prüfungen ausschließlich aus diesen gespeicherten Werten folgen. Am Ende werden für jedes f der Null-Label-Rang und die maximal mögliche Nichtnull-Labeldimension berechnet. Es wird nicht angenommen, dass t=0 ist, es werden keine Modellregister eingelesen und keine Kappe benutzt.

**Nachgerechnet** (`check.py`, Ausgabe in `ref/check.txt`):

| π′ | t | i | e | Obergrenze äußere Ω (O) | Obergrenze **aller** inneren Ω (L) | Gesamt |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 10 | 2 | 16 | 0 | 16 |
| 2 | 1 | 11 | 1 | 13 | 2 | 15 |
| 2 | 2 | 12 | 0 | 12 | 4 | 16 |
| 3 | 0 | 10 | 1 | 12 | 1 | 13 |
| 3 | 1 | 11 | 0 | 11 | 3 | 14 |
| 4 | 0 | 10 | 0 | 10 | 3 | 13 |

In der größten Rechnung (t=2, π′=2) gibt es nach dem letzten Slot 24.701 verschiedene DP-Zustände, insgesamt 352.228 Zustandsübergänge; für alle sechs Hauptfälle zusammen 360.358. Der wirkliche Bedarf ist |Ω|=m+2=17. Somit fällt auch der **gesamte verdrehte Dreikollisionszweig**. Zusammen mit §§2–4 trägt der einheitliche Teilsatz X3-T, relativ zu den benannten Rahmen- und Paketlemmata. Er braucht weder Hopcroft–Kerr für ⟨2,2,9⟩ noch 60/65/70 als zusätzliche Rangannahmen außerhalb IH. Kein Vollregister der früheren Dreizehner- oder Vierzehnerberichte geht ein.

**Nachgerechnet (Gegenproben):**
- Absichtlich verfälschte Bedingung: die Unabhängigkeit der drei speziellen k_c im inneren Test weggelassen. Bei π′=2,t=1 steigt die innere Kapazität von zwei auf **vier**; zusammen mit 13 äußeren Ω reicht diese zu 17. Konkreter Zeuge in neun eindimensionalen Slots: die Relation ist die Summe aller drei speziellen Einheitsvektoren (Bitmaske 273 in der kanonischen Slotreihenfolge). Damit zeigt der Verfälschungstest exakt, warum §5 die drei k_c gemeinsam behandeln muss.
- Eigene zweite Rechnung ohne DP: für die neun eindimensionalen Slots und eine Relation werden alle 462 gültigen Relationsmuster (nach den drei Relationsvoraussetzungen) mittels direkter Quotientenrechnung durchlaufen. Für jede linke Matrix werden alle rechten Korrekturen und die möglichen Labelpaare direkt getestet und der Rang gebildet. Maximum zwei; ohne dritte Bedingung Maximum vier. Das reproduziert den kritischen kleinen Wert unabhängig.
- Positive Kontrolle der Produktspann-/Kreuzlogik: in Breite drei gibt es ein ausgerichtetes Modell mit den drei Ω-Rahmen (1,2,3), (1,4,5), (7,2,5), jeweils denselben Rechten wie linken Punkten. Aus sechs reinen Endpunkttensoren werden zwölf Paarglieder gebildet. Die 15 Produkte sind unabhängig, ihr Spann enthält alle neun Ausgabetensoren (Brent-Test). Das ist ein echtes Kontrollverfahren in kleiner Breite, kein Verbotsmodell für alle ausgerichteten Räume.

## 8. Was nicht entschieden ist und nächster Ansatz

**Hergeleitet.** Dieses Resultat ersetzt den Dreikollisionsast von 13.3 und 14.3 durch denselben kurzen Klassen- und Normalsatz und liefert seinen bei m=15 nötigen nichtbinären Anschluss. Es ist **kein Ausschluss des ganzen Profils**. Der kleinste sinnvoll formulierte Rest besteht aus Strukturen, nicht aus Zeilennummern:

1. θ=1 und (u,d_Ω,q)=(0,0,1), aber keine Dreikollision: π′=3 mit Q=R, π′=2 mit zwei gleichen bzw. gleichen drei Außenpunkten. In diesen Lagen fehlt mindestens eine punktverschiedene Kollision. Beispiel für die genaue Hürde: Bei m=15, π′=3, Q=R, δ=(2,1,1), a=(1,2,2), liefern SKl und zwei volle Kollisionsfarben bei h=4 weiterhin β=(6,10,10) als zulässige Bilanz. Dann (dim D_c)=(8,11,11); die 24er-Direktheit ist nicht erzwungen. Das ist eine **arithmetische** Restlage, keine Behauptung, sie sei hebbar.
2. θ=1 mit d_Ω>0 oder u>0, bzw. q=0: SKl gilt ungeändert, doch reichen die daraus folgenden rechten Dimensionen ohne drei Kollisionen nicht im Allgemeinen. Insbesondere t_c=0/1/2 der neuen Rechtsrichtungen muss über die tatsächliche Defektklasse gemeinsam kontrolliert werden. β bzw. r_c^{vis} allein ersetzt den aktiven Lift nicht.
3. θ≥2: SKl und der Außenpreis O gelten bei ihren Voraussetzungen auch hier. Die Darstellung (4) als **ein** gemeinsamer Keil mit drei Skalaren gilt aber nicht automatisch; der Kern des verdrehten Neun-Slot-Arguments ist genau die Reduktion auf eine Ebene. Bei mehreren Keilrichtungen fehlt entweder die gemeinsame Ebene, oder es fehlen drei kollidierende Klassen, die (3) erzwingen. Es wäre nicht zulässig, hier den neuen Ein-Keilsatz blind anzuwenden.

**Hergeleitet (drei Ansätze in diesem Auftrag).** Der erste Ansatz, die Normalendirektheit allein mit Σκ=2m−25+θ zu erzwingen, reicht nicht ohne genügend Kernträger; das zeigt die Restbilanz in Punkt 1. Er trägt jedoch im Dreikollisionsfall nach dem neuen Preis (8). Der zweite Ansatz, die Kreuzklassen vor dem Quotientieren nach allen Y zu verbinden, liefert SKl und die scharfe Rechtsdirektheit für den verdrehten m=15-Fall. Der dritte Ansatz, nur den echten inneren Relationsraum statt der Produktlisten zu enumerieren, schließt diesen Fall über neun Slots. Die drei Ansätze geben also einen gemeinsamen Teilerfolg; nach der geforderten Ersatzform liefere ich diesen Teilsatz und den strukturellen Rest, statt neue große Profilregister aufzubauen.

**Vermutet (nächster Weg):** SKl mit der **exakten** Größe r_c^{vis}, nicht ihrer oberen Schranke π′, und mit dem echten Schnitt B^E∩(A⊗widehat W_c) in der ersten Ungleichung, könnte die fehlende Dimension bei zwei Kollisionen liefern. Besonders im Beispiel (6,10,10) muss man die sichtbaren Klassen gemeinsam modulo denselben Ausgaberaum halten. Für θ≥2 wäre danach der Preis eines zweiten unabhängigen Keils analog zum Außenpreis zu suchen. Das ist die Hängestelle, nicht der Bedarf an einer weiteren Liste von 10⁵ Pfadspannen.

## 9. Belegarten, Lieferung und Reproduktion

**Übernommen:** Rahmenbrücke, (IH_m), K1/K2 und die dimensionsparametrischen Paketidentitäten, H-Auswertung/Lemma D. Benutzte Pfade mit Git-Blobs in der beigelegten Referenz; kein nicht gegengelesenes numerisches Profilregister ist Eingang. Die alte 14er-Übertragung, die Rohrelations-, Mehrkanal- und Polberichte sowie der H6-Gleichheitsbericht wurden gesichtet, ihre späteren Endtests werden nicht als Ausschluss angenommen. Die genaue Paketklassifikation aus D3 wird hier über die kleine Tafel in §1 angeschlossen. Gegenlesung dieses neuen Satzes steht aus.

**Hergeleitet:** SKl, die Preisarithmetik, die allgemeinen Anschlussargumente, der verdrehte Affinträger (10), O, das Neun-Slot-Modell und seine Vollständigkeit; der Normalen- und Punktpreis wird mit dem neuen Kernträgerpreis nochmals hergeleitet. **Nachgerechnet:** nur die hier ausgewiesenen kleinen Tests und Gegenproben. Kein Lean-Lauf.

ZIP `chatgpt-f2-x-drei-satz.zip`: eigene Programme, eigene Referenzausgabe, Quellenblobs, POSIX-`run.sh`. Keine Kopien fremder Berichte, kein Profilregister, keine externen Bibliotheken. Ausführung im entpackten Ordner:

    PYTHONSAFEPATH=1 sh run.sh

Voller Lauf ausgeführt, Referenzvergleich identisch, Code 0, ca. **0,8 Sekunden** auf einem Kern. Hauptrechnung 360.358 Zustandsübergänge; selbst der programmatische Kleinrest ist weit unter der im Auftrag genannten Größenordnung. Die Übergangszahl bezeichnet Zustände-mal-Slotoptionen, nicht Maschineninstruktionen. Für Lean empfehle ich, sechs universelle Kapazitätsaussagen in §7 als kleinen gemeinsamen Prüfer für neun Slots zu verpacken (oder die beiden eindimensionalen Fälle noch von Hand abzutragen); SKl und O sind reine Rang- bzw. Relationslemmata.
