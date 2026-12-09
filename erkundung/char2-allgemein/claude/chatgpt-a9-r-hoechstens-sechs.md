Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Relationsraum bei höchstens sechs Λ-Geraden

**hergeleitet (Prosa)** — Urteil: LR10 liefert für jedes r≤7 die Unabhängigkeit der Λ-Paarzeilen und der Fernvektoren modulo Fk; bei r≤6 existiert stets ein mindestens (3−e)-dimensionaler Raum von Relationen mit ausschließlich defekten äußeren Koeffizienten, mit einem präzisen Trägerfilter für jede Auswahl äußerer Geraden. Eine Defekt-Einheitsrelation ist dagegen bei r≤3 ausgeschlossen und bei r=4,5,6 aus den verfügbaren Rang- und Dimensionssätzen nicht erzwungen; dafür fehlt bereits im kleinsten Quotienten ein geometrischer Satz, der einen bestimmten Defektlift in den Λ-Spann zwingt oder den entsprechenden Fall anderweitig ausschließt. **offen** — Da damit keine der verbleibenden Zahlensituationen als sicherer Anwendungsfall einer Defekt-Einheitsrelation gewonnen wird, endet der Auftrag gemäß Abbruchregel nach Teilfrage 1; der Transfer von MR3/MR5/MR6 an eine Paarauswertung wird nicht begonnen.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`0aaf3ff4d281025e8742edec0c2293b725331540`](https://github.com/Justus42/matmul-rank-n2m/commit/0aaf3ff4d281025e8742edec0c2293b725331540). Lesebasis (Pfade unter `erkundung/char2-allgemein/`, sofern nicht anders angegeben):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-r-hoechstens-sechs.md` | zuerst, ganz |
| — | `CLAUDE.md` (Repo-Wurzel) | ganz, `1152cc52` |
| ZA | `claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` | ganz, `bffbc6aa` |
| OZ | `claude/opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md` | Übersicht, §2, `923fa0aa` |
| LR | `claude/chatgpt-a9-lambda-rho3.md` | §3, `dd41799f` |
| MR | `claude/chatgpt-a9-mischrelation.md` | §1.3, §3, `cedfe91a` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | §§1–3, `9ce2f048` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, `d4f2451e` |
| BW | `erkundung/bestandsaufnahme-werkzeuge-claudecode.md` | Tabelle, insbesondere Rang 8 und 9, `2964cf12` |

**hergeleitet (Prosa)** — Abschnittsgrenzen anhand der Überschriften ausgewählt. Keine weitere oder gesperrte Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Keine Rechnung, Feldsuche, externe Recherche, Fremdmodell-Anfrage, Subagent, Lean oder Repository-Änderung. Die folgenden Ableitungen sind symbolische lineare Algebra und Prosa, keine Fallaufzählung von Spektralprofilen. Insbesondere wird Astras Trägerschranke nur als in BW Rang 9 berichteter Eingang benutzt, nicht als unabhängig kontrollierte Aussage. Die SC/FE-Grundlagen werden übernommen.

**übernommen (Quelle)** — Notation aus ZA §0, DQ C7–C15, LR10: F hat Charakteristik 2, V=⊕_P X_P ist eine innere direkte Blocksumme im symmetrischen Tensorraum, dim V=17, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, 1≤dim X_P≤2. T,N sind blocktreu, M(x)=x²I+xT+N. V∞=ker π₀ hat Dimension acht, B=(π₀,π₀T,π₀N), ker B=Fk, D⁺=⟨k,Tk,Nk⟩⊆V∞ mit dim D⁺=3, K=supp k. Die zehn verschiedenen Ω-Normalen n_L sind kubisch unisolvent; ν_L=n_L^[2]. Der Rohrahmen a_L,b_L hat a_{L,0}=1, [a_L] ist nach FE kein Y-Punkt. h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, λ_L≠0. Die Paarzeile sei u_L=(q_L,p_L)=λ_L(a_L,b_L)⊗ν_L (ZA §1.4); die zehn Paarzeilen spannen U′ von Dimension sieben, R=ker(F^Ω→U′) von Dimension drei. Λ sind die r nichtdefekten regulären Geraden, Δ die t defekten, 𝓔 die e nichtdefekten Ausnahmegeraden. Jeder Λ-Fernvektor hat genau die drei markierten Blockkomponenten, alle nichtnullig. Defektgeraden meiden K und sind bei ρ=3 unmarkiert, Ausnahmegeraden kosten je acht Blockdimensionen. Nach dem Auftrag (einschließlich der dort genannten Gegenlesungen) gilt r≤6, r+t+e=10, e≤2 und e=2⇒r≤5. Die bisherigen Ausschlüsse werden nicht erneut geprüft.

## 1. Teilfrage 1: Grundlagen und Einheitsrelationen

### 1.1 Unabhängigkeit für beliebiges r≤7

**hergeleitet (Prosa)** — LR §3 enthält tatsächlich die für jedes r≤7 geltende Aussage R∩F^Λ=0, nicht nur den Fall r=7. Ist Σ_{L∈Λ}c_L u_L=0, so ist der mit Nullen auf Ω∖Λ ergänzte Koeffizientenvektor in diesem Schnitt. Also sind die u_L unabhängig. Dies korrigiert die in OZ Übersicht, Kontrollpunkt 6, bezeichnete offene Begründung ohne neue Graphreduktion.

**hergeleitet (Prosa)** — Zur zweiten Unabhängigkeit genügt die Liftidentität. Für jede Ω-Gerade wähle einen festen Index i mit c_i=b_i+a_i b₀≠0, unter Weglassung des Indexes L. Setze v_L=c_i⁻¹(A_i+a_i I)z_L, wobei A_i auf X_P mit P_i multipliziert. Auf V gilt π₀ A_i=π_{e_i}, wie ZA1/ZA2 für jede Linearform. Der Rohpfad liefert die drei Koeffizienten z_L=λ a²⊗ν, Tz_L=λ(a⊗b+b⊗a)⊗ν und Nz_L=λ b²⊗ν. **Charakteristik 2:** Die Kontraktion von (A_i+a_i I)z_L mit π₀ verschwindet, da a₀=1; T,N kommutieren mit A_i. Kontraktion der beiden weiteren Koeffizienten ergibt nach Division durch c_i gerade λ a⊗ν und λ b⊗ν. Damit

\[
 v_L\in V_\infty,\qquad Bv_L=(0,q_L,p_L).\tag{RS1}
\]

**hergeleitet (Prosa)** — Für L∈Λ liegt v_L in U_L, denn es bleibt in den drei markierten Linien. Der Schnitt U_L∩V∞ ist die eindimensionale Fernrichtung: In Γ²(ker n_L) liefert π₀=0 die symmetrischen Tensoren auf der eindimensionalen Richtung ker n_L∩ker e₀ (Symmetrie der ersten beiden Faktoren). Hier ist die Ferngerade nicht L, da a₀=1. v_L ist nicht null nach RS1, also ein nichtnulliges Vielfaches von w_L. Somit sind die B-Bilder der w_L bis auf feste nichtnullige Skalare die u_L. Eine Relation Σγ_L w_L∈Fk liefert durch B eine Paarrelation auf Λ; folglich alle γ_L=0. Insbesondere gilt

\[
 W=\langle w_L:L\in\Lambda\rangle,\quad
 \dim W=r,\quad W\cap Fk=0,\quad
 \dim(Fk\oplus W)=r+1.\tag{RS2}
\]

**hergeleitet (Prosa)** — Der Beweis benutzt weder die Vollständigkeit des Fernvektorraums bei r=7 noch eine Defekt-Einheitsrelation. Die Restriktion von B auf V∞, unter Weglassen der ersten Nullkomponente, identifiziert V∞/Fk mit U′: Ihr Rang ist acht minus eins gleich sieben und nach RS1 enthält das Bild alle zehn u_L. Dies ist die gesuchte allgemeine Fassung der Paarbasis-Aussage. Für r≤6 gilt weiterhin max(0,r−5)≤dim(D⁺∩W)≤2, aber W+Fk ist nicht ganz V∞.

### 1.2 Der äußere Quotient und die exakten Trägerkriterien

**hergeleitet (Prosa)** — Setze O=Δ⊔𝓔 und U_Λ=⟨u_L:L∈Λ⟩. Die Quotientendimension ist h:=dim(U′/U_Λ)=7−r. Dies entspricht nach RS1/RS2 dem Quotienten V∞/(Fk+W). Schreibe g_L=u_L mod U_Λ für L∈O (äquivalent: v_L mod (Fk+W)). Die g_L spannen den h-dimensionalen Quotienten. Die lineare Abbildung

\[
 G:F^O\to U′/U_\Lambda,\quad (c_L)\mapsto\sum_{L\in O}c_Lg_L
\]

ist surjektiv. Die Projektion p_O:R→F^O ist nach LR10 injektiv; ihr Bild ist exakt C:=ker G. Denn für ein Element dieses Kerns lässt sich die Summe der äußeren Paarzeilen durch Λ kompensieren; die Λ-Koeffizienten sind wegen ihrer Unabhängigkeit eindeutig. **Charakteristik 2:** Kompensation wird mit demselben Pluszeichen geschrieben. Insbesondere

\[
 R\cong C,\quad \dim C=(t+e)-h=3,\quad h=t+e-3.\tag{RS3}
\]

**hergeleitet (Prosa)** — Für jede Teilmenge I⊆O gilt die genaue Formel

\[
 \boxed{\dim(C\cap F^I)=|I|-\dim\langle g_L:L\in I\rangle.}\tag{RS4}
\]

Dabei bedeutet F^I Koeffizienten null außerhalb I, nicht notwendig alle Koeffizienten in I aktiv. Eine Relation mit Träger genau I verlangt zusätzlich einen Kernvektor mit sämtlichen I-Koordinaten nichtnullig. Dieser Zusatz ist über kleinen Körpern nicht aus der bloßen positiven Kerndimension ableitbar. Insbesondere gilt:

- **hergeleitet (Prosa)** — Eine Defekt-Einheitsrelation für H∈Δ existiert genau dann, wenn g_H=0. Äquivalent: u_H∈U_Λ bzw. v_H∈Fk+W. Sie hat c_H=1 nach Normierung und alle anderen äußeren Koeffizienten null. Ihre Λ-Koeffizienten sind eindeutig bestimmt. Dies ist die präzise Liftzugehörigkeit, die im Fall r=7 automatisch war.
- **hergeleitet (Prosa)** — Setze d=dim⟨g_H:H∈Δ⟩. Der Raum C_Δ=C∩F^Δ hat Dimension t−d. Weil e weitere Spalten den ganzen Quotienten ergänzen, gilt max(0,h−e)≤d≤min(h,t). Also

\[
 \boxed{3-e\le \dim C_\Delta\le3.}\tag{RS5}
\]

- **hergeleitet (Prosa)** — Jede Auswahl von h+1 äußeren Geraden trägt eine nichttriviale Relation, denn ihre Quotientenspalten können nicht unabhängig sein. Insbesondere kann man diese Auswahl ausschließlich defekt treffen: t=h+3−e≥h+1. Genauer trägt jede Auswahl von d+1 Defektgeraden eine Relation. Aus RS4 ergibt sich sogar für jeden Teilträger I die Untergrenze max(0,|I|−h) für die Zahl unabhängiger Relationen darin.
- **hergeleitet (Prosa)** — Eine vorgegebene äußere Gerade H kann in irgendeiner Relation aktiv sein genau dann, wenn g_H im Spann der übrigen äußeren Quotientenspalten liegt. Dasselbe im rein defekten Teilraum gilt mit Δ statt O. Dies ist schwächer als g_H=0. Eine minimale nichtleere äußere Trägermenge ist ein minimal abhängiger Spaltensatz von G; ihr Kern hat Dimension eins mit allen Koordinaten nichtnullig, und ihre Größe ist höchstens h+1. Der entsprechende Satz für den reinen Defektteil benutzt d+1.

**hergeleitet (Prosa)** — Insbesondere ist für jedes der zwanzig Tripel mindestens eine Relation mit nur defekten äußeren Koeffizienten verfügbar. Dies umfasst ausdrücklich mehrere aktive Defektgeraden. Es darf nicht als Existenz einer Defekt-Einheitsrelation gelesen werden. Die Deckungsregel RE9 setzt genau einen nichtnulligen Defektterm voraus und kann nicht einfach auf den ganzen Raum C_Δ angewandt werden.

### 1.3 Ein zusätzlicher kleiner Trägerfilter aus den zugelassenen Eingängen

**hergeleitet (Prosa)** — ZA §1.4 enthält den Hilfssatz, dass höchstens drei verschiedene Paarzeilen unabhängig sind. Der q-Büscheltest in MR §1.3 erlaubt hier eine kleine Erweiterung: **Je höchstens vier verschiedene Ω-Paarzeilen sind unabhängig.** Dafür genügt die Form u_L=λ_L(a_L,b_L)⊗ν_L und die FE-Eigenschaft aus ZA, sowie der Büscheltest aus MR. Es wird keine neue Spektralannahme benötigt.

**hergeleitet (Prosa)** — Betrachte einen minimal abhängigen Satz von s≤4 Paarzeilen, mit sämtlichen s Koeffizienten nichtnullig. Der Rang der ν_L ist mindestens zwei, falls s≥2; verschiedene Normalen haben verschiedene quadrierte Richtungen (**Charakteristik 2:** Frobeniusinjektivität). Für s≤3 gilt bereits ZA. Für s=4 und Rang drei haben die vier ν_L einen eindimensionalen skalaren Relationsraum. Anwenden beliebiger Funktionale auf den ersten Faktor F⁶ der Paarrelation zeigt, dass die vier ersten Faktoren λ_L(a_L,b_L), nach Aufnahme der festen Relationskoeffizienten, proportional sein müssten. Denn alle vier Funktionalwerte liegen in derselben eindimensionalen Relation, deren Koordinaten wegen der Minimalität und der nichtnulligen ersten Faktoren sämtlich nichtnullig sein müssen. Damit wären die Rohrahmen proportional und die Geraden gleich, unmöglich. Rang vier ist ohnehin nicht möglich im dreidimensionalen letzten Faktor.

**hergeleitet (Prosa)** — Für Rang zwei liegen die vier ursprünglichen Normalen in einem zweidimensionalen Raum: Die entsprechenden 3×3-Minoren quadrieren sich beim Frobeniusübergang und haben denselben Nullstatus, auch über nichtperfekten Körpern. Also sind die vier Rohgeraden konkurrent. Nennt man ihren projektiven Schnittpunkt Q, so hat jedes a_L ein nichtnulliges Bild in F³/FQ: Ist Q ein Y-Punkt, folgt das aus FE wie in MR §1.3; ist Q kein Y-Punkt, muss dieser letzte Schritt eigens kontrolliert werden. Tatsächlich genügt hier die *Paar*zeile, nicht die q-Zeile allein. Mindestens eines der Bilder von a_L,b_L in F³/FQ ist nichtnullig, da sie L aufspannen. In einer Basis n′,n″ von Q⊥ und für n_L=s_L n′+t_L n″ liegen beide projizierten ersten Vektoren in der Richtung (t_L,s_L). Projiziere beide Faktoren a_L,b_L, also die Paarzeile auf (F³/FQ)²⊗F³. Die zwei Komponenten sind skalare Vielfache des binären kubischen Auswertungsvektors (t_L s_L²,t_L³,s_L³,s_L t_L²), und mindestens einer der beiden Skalare ist nichtnullig. **Charakteristik 2:** Die quadrierte Normale ist s_L²n′^[2]+t_L²n″^[2]; das Minuszeichen in der Quotientenrichtung entfällt. Vier verschiedene projektive Auswertungsrichtungen für binäre Kubiken sind unabhängig (MR §1.3, dort am Y-Punkt; die reine Interpolation gilt an jedem Q). Aus der projizierten Paarrelation folgen deshalb in beiden Komponenten einzeln alle Koeffizienten mal jeweiligem Skalar null. Wegen des jeweils mindestens einen nichtnulligen Skalars waren alle Relationskoeffizienten null. Widerspruch. Das Paarargument vermeidet ausdrücklich die unbegründete Annahme [a_L]≠Q für einen beliebigen Nicht-Y-Punkt oder Fernpunkt.

**hergeleitet (Prosa)** — Insgesamt muss jede nichttriviale Paarrelation mindestens fünf aktive Ω-Geraden besitzen. Hat eine Relation j aktive äußere Geraden, können höchstens r weitere Λ-Geraden beitragen. Daher

\[
 \boxed{j\ge \max(1,5-r).}\tag{RS6}
\]

Insbesondere ist eine äußere Einheitsrelation bei r≤3 unmöglich, unabhängig davon, ob die einzige aktive äußere Gerade defekt oder außergewöhnlich ist. Ist r≥4 und eine Defekt-Einheitsrelation vorhanden, müssen mindestens vier Λ-Geraden aktiv sein. Die neue Aussage RS6 ist ein notwendiger Trägerfilter, keine Aussage über die Existenz einer Relation zu jedem zulässigen j. Die Begründung mit projizierten Paarzeilen, nicht bloßen q-Zeilen, sollte gegengelesen werden.

### 1.4 Kurze Fallliste nach (t,e)

**hergeleitet (Prosa)** — Die Tabelle gruppiert die zwanzig Zahlentripel nach e und r-Bereich. Die untere Schranke für den reinen Defektrelationsraum gilt jeweils unabhängig von der Spaltenlage. Die obere Schranke für die kleinste nichtleere rein defekte äußere Trägermenge ist h+1=8−r; bei bekanntem d verbessert sie sich auf d+1. Innerhalb des jeweiligen Bereichs gilt r=10−t−e. Die letzte Spalte unterscheidet *ausgeschlossen* von *nicht erzwungen*, nicht *existiert* von *existiert nicht*.

| e | t | r | dim C_Δ mindestens | garantierter reiner Defektträger von Größe höchstens | Defekt-Einheitsrelation |
|---:|---|---|---:|---|---|
| 0 | 4–6 | 6–4 | 3 (exakt) | t−2 | bedingt: g_H=0 für ein H; nicht erzwungen |
| 0 | 7–10 | 3–0 | 3 (exakt) | t−2 | ausgeschlossen (RS6) |
| 1 | 3–5 | 6–4 | 2 | t−1 | bedingt: g_H=0 für ein H; nicht erzwungen |
| 1 | 6–9 | 3–0 | 2 | t−1 | ausgeschlossen (RS6) |
| 2 | 3–4 | 5–4 | 1 | t | bedingt: g_H=0 für ein H; nicht erzwungen |
| 2 | 5–8 | 3–0 | 1 | t | ausgeschlossen (RS6) |

**hergeleitet (Prosa)** — Die letzte Spalte ist auf der Ebene der Paar- und Dimensionssätze exakt: In den drei oberen r-Bereichen bedeutet „bedingt“ weder, dass ein solcher SC/FE-Fall realisierbar ist, noch, dass jedes solche Tripel eine Einheit besitzt. Für alle Fälle gilt RS4 zusätzlich für jeden gewünschten äußeren Teilträger, RS6 als notwendige Untergrenze und RS5 als Existenzsatz für rein defekte Relationen. Bei e=0 sind sämtliche Relationen rein defekt auf O. Bei e=1 kann die Dimension des reinen Defektraums zwei oder drei sein, bei e=2 eins, zwei oder drei; sie ist genau 3 minus dem Rang der Projektion C→F^𝓔. Aus einer größeren Kerndimension allein ergibt sich keine Koordinatenachse.

**hergeleitet (Prosa)** — Warum die Dimensionsaussagen nicht zu einer Einheit verschärft werden können: Für jedes h≥1 kann ein surjektiver abstrakter G mit t+e=h+3 Spalten so gewählt werden, dass jede einzelne Spalte nichtnullig ist, indem man h Basisvektoren nimmt und die drei weiteren Spalten einem dieser Basisvektoren gleichsetzt. Dann hat ker G Dimension drei und keine Koordinatenachse. Der reine Defektraum erfüllt weiterhin RS5. Dies ist eine abstrakte Gegenkontrolle der Rangschlussform, ausdrücklich kein Gegenmodell des SC/FE-Rahmens und keine Realisierungsbehauptung für die geometrischen Spalten. Insbesondere muss das Beispiel nicht die aus der Geometrie folgende RS6-Schranke für die vollständigen Paarrelationen erfüllen. Für h=1 und r=6 ist der Verlust an Information besonders deutlich: Die Hyperbene Σ_{L∈O}c_L=0 über einem beliebigen Körper der Charakteristik 2 hat Dimension drei, aber keine Einheitsvektoren; eine Hyperbene mit einem verschwindenden Defektkoeffizienten in ihrer definierenden Linearform hätte dagegen eine Defekt-Einheit. Beide haben dieselbe äußere Gesamtdimension. Die Lage der Spalten ist die neue Information.

### 1.5 Was die Defektgeometrie zusätzlich liefert und wo die Folgerung endet

**hergeleitet (Prosa)** — Unter einer tatsächlichen Defekt-Einheit für H gilt RE1 mit nur c_H≠0 auf O. Auf K sind die Λ-Beiträge gleich (d_c(x)+s_H F_{H,P}(x)/n_H(P))k_P. Der Beweis von RE8 zeigt, dass diese skalaren Polynome für verschiedene P∈K paarweise verschieden sind. Damit dürfen höchstens an einem P∈K alle aktiven Λ-Markierungen fehlen. Diese Folgerung braucht nur die Einheitsrelation, nicht t=1 als Eigenschaft der gesamten Geometrie. Nach BW Rang 9 (AS-Trägerschranke als Eingang) sind mindestens fünf Punkte auf K zu decken, bei leerer H mindestens sieben. Ohne den AS-Eingang bleibt die allgemeine Schranke |K|−1 bestehen. RS6 verlangt außerdem mindestens vier aktive Λ-Geraden; diese Bedingung ist unabhängig von der Deckungszahl.

**hergeleitet (Prosa)** — Bei einer rein defekten Relation mit mehreren aktiven Defektkoeffizienten gilt dagegen an P∈K nach RE6/RE7

\[
 C_P(c;x)=\left(d_c(x)+\sum_{H\in\Delta}c_Hs_H\frac{F_{H,P}(x)}{n_H(P)}\right)k_P.\tag{RS7}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Plus beim Umstellen der Defektanteile. Selbst wenn die einzelnen rationalen Polynomtupel P↦F_{H,P}/n_H(P) injektiv sind, ist eine Linearkombination davon nicht notwendig injektiv. RE8 schließt die Gleichheit zweier Werte für einen einzelnen H-Term aus; für mehrere Terme darf man nicht jeden Summanden einzeln gleichsetzen. Somit liefert der sicher vorhandene Raum C_Δ noch keine RE9-Deckung für seine einzelnen Elemente. Der Quotiententest RE5 beseitigt zwar diese Terme, verliert aber an K die entscheidende Richtungstrennung; RE6 muss mitgeführt werden. Das ist der konkrete geometrische Unterschied zwischen den zwei Relationstypen, nicht eine bloße Zählfrage.

**offen** — Der kleinste noch offene Quotiententyp hat h=1 und t+e=4, also r=6. Es gibt dort genau (6,3,1) und (6,4,0). Der erstgenannte hat die geringste Zahl defekter Geraden. Im eindimensionalen Quotienten entsprechen die g_L Skalaren nach Wahl einer Basis. Für (6,3,1) lautet der genau fehlende Satz für den verlangten Einstieg: **Unter den SC/FE-, DQ-, LR10- und RE-Bedingungen des Tripels (6,3,1), ρ=3, liegt wenigstens einer der drei Defektlifts v_H in Fk+W; andernfalls ist der Teilfall, in dem alle drei Defektquotientenspalten g_H nichtnullig sind, gesondert auszuschließen.** Im zweiten h=1-Tripel lautet er entsprechend für vier Defektlifts. In den höheren Quotientendimensionen ist das gleiche Nullspaltenkriterium RS3/RS4 maßgeblich; eine weitere Dimensionsabschätzung allein genügt nicht. Das ist keine neue Behauptung, dass stets eine Einheit existiert; die Geometrie könnte auch einen Widerspruch ohne Einheit liefern. Die bisherige Positivliste liefert mir keinen solchen Satz. Insbesondere ist die Hyperbene mit allen Defektkoeffizienten ungleich null nicht durch RS3–RS5 ausgeschlossen.

**hergeleitet (Prosa)** — Die bekannte bijektive Projektion V∞→X_E bei e≥1 (ZA1, d_E=8) hilft, den fehlenden Satz lokal zu formulieren: Jeder Λ-Fernvektor markiert auf E und seine Projektion ist eine einzelne markierte Richtung. Da die Projektion ein Isomorphismus ist, gilt g_H=0 genau dann, wenn die Projektion von v_H auf X_E im Spann der Projektionen von k und der w_L liegt. Für r=6 ist dieser Spann siebendimensional in X_E von Dimension acht, für kleinere r entsprechend kleiner. Es wäre also im kleinsten Fall eine Aussage über das Verschwinden der gemeinsamen eindimensionalen Restkoordinate mindestens eines Defektlifts nötig. Weder ZA1 noch die acht Blockdimensionen von E noch die eindeutige Kompensation auf Λ bei vorhandener Einheit erzwingen dieses Verschwinden. Der Grund, warum ZA8 für r=7 wirksam war, darf hier nicht durch die unzutreffende Behauptung V∞=Fk+W ersetzt werden.

## 2. Abbruch nach Teilfrage 1

**offen** — Die verlangte lineare Grundlage ist damit vollständig hergeleitet, einschließlich der Fallliste und des stets verfügbaren reinen Defektrelationsraums. Die für den zweiten Schritt verlangte gesicherte Defekt-Einheitsrelation in einem verbleibenden Tripel konnte ich hingegen nicht gewinnen. Es gibt keine Zahlensituation in der Tabelle, die nach diesen Sätzen eine solche Einheit sicher hat. Aus diesem Grund bewerte ich Teilfrage 1 im Sinne der Abbruchregel als nicht vollständig geschlossen und beginne Teilfrage 2 nicht. Insbesondere wird kein MR6-Transfer auf eine Relation mit mehreren Defekttermen, keine Aussage über die Existenz einer Paarauswertung in jedem Tripel und kein Ausschluss eines weiteren Tripels beansprucht. Die exakten Bedingungen RS3–RS5 und die minimale Trägergröße RS6 sind die Zwischenbilanz; RS7 markiert die Alternative, falls ein künftiger Ansatz ohne Defekt-Einheit auskommen soll.

**hergeleitet (Prosa)** — Kein Rechenblock, keine Profilarbeit, keine neue Fallliste zu Spektralprofilen. Kein Statuswechsel. Die neuen Schritte RS1 und insbesondere RS6 sowie die Unterscheidung zwischen Quotientenrang und Nullspaltenbedingung benötigen unabhängige Gegenlesung. Kein weiterer Beweisversuch nach dem festgelegten Abbruch.
