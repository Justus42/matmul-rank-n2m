Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung der Reduktion von SD6

| Kontrollpunkt (Teilfrage 1) | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. Gestalt von K₂, Leitkoeffizient, θ₁θ₂ ≠ 0 | trägt | Keine sachliche Korrektur. Unabhängigkeit von k,w₁,w₂ aus LR10 in SZD §0; SD7 liefert zwei verschiedene endliche Auswertungsstellen. |
| 2. (E4) an Markierungen in K | trägt | Ergänzung: Die lokale Koeffizientenquadrik ist durch ihren nichtnulligen Leitkoeffizienten zu normieren. Diesen sichert FE. Die Blockzerlegung und EI gelten auch auf K. |
| 3. Existenz und Struktur der Sonderblöcke | trägt | Keine zusätzliche Diagonalisierbarkeitsannahme nötig. Bei mehreren Λ-Markierungen wählt man die zweite Richtung von L₂, falls vorhanden; beide Auswertungen von K₂ müssen dann in derselben Koordinate verglichen werden. |
| 4. (E5) am Sonderblock | trägt | SD1, erste Zeile, gilt für die einzelne Defekt-Einheitsrelation; alle anderen äußeren Koeffizienten sind null. Keine unmarkierten Λ-Komponenten. |
| 5. SD1 und RE8: P = P′ | trägt | Vergleich der ganzen linearen Polynome, mit demselben Liftindex auf H₁ und s₁ ≠ 0. Kein fehlender Satz. |

**hergeleitet (Prosa)** — Gesamturteil: Die Reduktion in CC §2.2 trägt vollständig unter den übernommenen Eingängen. Sie schließt den ganzen Typ SD6 aus, unabhängig vom Kostentyp und ohne die Gröbner-Rechnungen. Zusammen mit der in OS gegengelesenen Reduktion von SZD §1.4 entfällt (7,3,0) bei ρ=3 konditional. Auf (7,2,1) ist der vollständige Schluss nicht übertragbar; der lokale Sonderblock-Satz gilt dort allerdings ebenfalls, sobald seine Voraussetzungen SD6/SD7 in der algebraischen Form vorliegen.

## 0. Lesestand und Abgrenzung

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`47025ebe6830237080b7223bb9883bf309ea25fd`](https://github.com/Justus42/matmul-rank-n2m/commit/47025ebe6830237080b7223bb9883bf309ea25fd). Lesebasis (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang und Blob |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-gegenlesung-a9-sd6.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, `1152cc52` |
| CC | `claude/claudecode-a9-sd6-system.md` | §§0–3, §5, `b466f2b6` |
| SZD | `claude/chatgpt-a9-sieben-zwei-defekte.md` | ganz, `d13a057f` |
| OS | `claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` | Übersicht, §5, `5d53e03e` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | §§1–3, `9ce2f048` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, `d4f2451e` |

**hergeleitet (Prosa)** — Die Abschnitte von CC und OS wurden anhand ihrer Überschriften ausgewählt. Ein gemeinsamer Abruf von RE und DQ war teilweise abgeschnitten; die betroffene DQ §3 wurde nochmals separat gelesen. Beim letzten DQ-Abruf war auch die Überschrift von §6 sichtbar, ohne deren Inhalt zu verwenden. Keine weitere oder gesperrte Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Keine Rechnung, kein Skriptabruf, keine Kontrolle der Gröbner-Ausgaben, keine Feldsuche, kein Lean, keine externe Recherche, kein Fremdmodell, kein Subagent, keine Repository-Änderung. Geprüft wird die Prosa von CC §2.2, nicht das vollständige System aus CC §1 oder dessen Implementierung in §3. Insbesondere werden die SC/FE-Grundlagen, LR10 und die frühere Reduktion SD1–SD7 in der in SZD und OS angegebenen Reichweite übernommen und nicht erneut unabhängig gegengelesen.

**übernommen (Quelle)** — Notation aus SZD §0, CC §2.1, DQ (C7)–(C15): F hat Charakteristik 2, V=⊕_P X_P mit X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥ und 1≤dim X_P≤2. T,N sind blocktreu, M(x)=x²I+xT+N, D=Fk, D⁺=⟨k,Tk,Nk⟩ von Dimension drei, K=supp k. Die sieben Λ-Geraden sind die nichtdefekten regulären Geraden. Jede hat drei tatsächliche Markierungen mit verschiedenen endlichen Parametern τ_{L,P}; e_{L,P}=P²⊗ν_L, ν_L=n_L^[2]. Der Fernvektor w_L hat genau diese drei nichtnulligen Komponenten. Nach SZD §0 (LR10) gilt V∞=Fk⊕W, W=⟨w_L:L∈Λ⟩, und die sieben w_L sind unabhängig. Bei r=7 ist R→F^{Ω∖Λ} ein Isomorphismus. K meidet jede defekte Gerade. Der FE-Eingang [a_L] ist kein Y-Punkt wird übernommen; seine unabhängige Prüfung ist nicht Gegenstand dieses Auftrags.

## 1. Teilfrage 1: die fünf Kontrollpunkte in Reihenfolge

### 1.1 Gestalt von K₂ (R1; CC §5 Punkt 3)

**hergeleitet (Prosa)** — Aus SD6 folgt J=D⁺∩W=⟨w₁,w₂⟩ mit w_i=w_{L_i} für zwei verschiedene Λ-Geraden. Weil k∉W (SZD §0), ist (k,w₁,w₂) eine Basis von D⁺. Alle Koeffizienten von K₂ liegen in D⁺. Schreibe K₂(x)=p₀(x)k+p₁(x)w₁+p₂(x)w₂. Sein Leitvektor ist gerade k. Der Vergleich der x²-Koeffizienten in dieser festen Basis liefert den Leitkoeffizienten eins für p₀ und Grad höchstens eins für p₁,p₂. Es wird nicht etwa k als beliebiger Vektor des Fernvektorraums behandelt.

**hergeleitet (Prosa)** — SD7 (SZD §2, OS §5) liefert α₁≠α₂ in F und K₂(α_i)∈F^×w_i. Also hat p₀ beide Nullstellen, p₁ die Nullstelle α₂ und p₂ die Nullstelle α₁. Die beiden nichtnulligen Auswertungen schließen p₁=0 bzw. p₂=0 aus. Damit gilt genau

\[
 K_2(x)=(x+\alpha_1)(x+\alpha_2)k
 +\theta_1(x+\alpha_2)w_1+\theta_2(x+\alpha_1)w_2,
 \qquad \theta_1\theta_2\ne0.\tag{GS1}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Die Linearfaktoren werden mit Plus geschrieben; α₁+α₂≠0. Die Formulierung „monisches Quadrat“ in OS §5 ist hier als monische *Quadrik* zu lesen, nicht als Quadrat eines linearen Polynoms. Die dort angegebene Faktorisierung ist richtig. Die Nichtnulligkeit von θ₂ folgt genau symmetrisch zu der in CC ausgeschriebenen von θ₁: K₂(α₂)=θ₂(α₂+α₁)w₂≠0. Durch Blockprojektion erhält man R1 ohne weitere Annahme. Insbesondere sind an jeder Markierung P von L₁ die P-Komponente von K₂(α₁) und damit k_P nicht null: M_P(α₁)k_P≠0. Symmetrisch für L₂ bei α₂. Dies kontrolliert auch die Zugehörigkeit aller sechs Markierungsinzidenzen zu K, ohne dass die Lage auf K zusätzlich verlangt werden muss.

**hergeleitet (Prosa)** — Urteil: trägt. Die Leitkoeffizientenfrage und θ₁θ₂≠0 sind durch LR10, SD6 und SD7 abgedeckt.

### 1.2 (E4) an Markierungen in K (CC §5 Punkt 1)

**hergeleitet (Prosa)** — Für L∈Λ gilt U_L⊆X_L und nach DQ C9/C10 besitzt L genau drei Markierungen. Deren drei Linien Fe_{L,Q} liegen in U_L (Q∈ker n_L, letzter Faktor ν_L) und sind wegen der inneren direkten Blocksumme unabhängig. Da dim U_L=3, bilden sie U_L als direkte Summe. Insbesondere können unmarkierte Blockkomponenten von z_L nicht auftreten. Der Rohpfad h_L(x)=λ_L(xa_L+b_L)²⊗ν_L liegt für alle x in U_L; der P-Anteil ist f_P(x)e_{L,P}. An den beiden anderen Markierungsparametern verschwindet er, denn dort ist der gesamte Rohpfad in genau deren jeweiliger markierter Linie getragen. Bei τ_{L,P} ist der P-Anteil hingegen nicht null. FE garantiert, dass die beiden anderen Parameter endlich sind; zugleich ist f_P quadratisch mit nichtnulligem Leitkoeffizienten. Denn ein Polynom vom Grad höchstens eins mit zwei verschiedenen Nullstellen wäre identisch null.

**hergeleitet (Prosa)** — Setze ζ_P als diesen Leitkoeffizienten, dann z_{L,P}=ζ_P e_{L,P}, ζ_P≠0. Die Blocktreue gibt

\[
 \zeta_P M_P(x)e_{L,P}=M_P(x)z_{L,P}=f_P(x)e_{L,P}.
\]

Daraus folgt die genaue monische Normierung

\[
 M_P(x)e_{L,P}=r_{L,P}(x)e_{L,P},\qquad
 r_{L,P}(x)=\prod_{Q\ne P}(x+\tau_{L,Q}).\tag{GS2}
\]

Hier läuft Q nur über die zwei anderen Markierungen. **Charakteristik 2:** Die Faktoren haben Pluszeichen. Durch Koeffizientenvergleich sind e_{L,P} gemeinsame Eigenrichtungen von T_P,N_P. Dies ist der Inhalt des Interpolationsabsatzes von DQ §5.1 (beginnend „Jetzt kommt die Operatorinformation zu k hinzu“). Seine Herleitung benutzt nicht ρ=1 aus der Umgebung des Absatzes. Entscheidend ist, dass L regulär und nichtdefekt ist; P∈K ändert weder die direkte Blockzerlegung noch die Markierungsdefinition oder die Rohpfadidentität. Insbesondere steht in GS2 kein Zusatzterm in Richtung k_P. Ein solcher Zusatz darf nicht aus einer Liftgleichung auf den ursprünglichen Rohpfad übertragen werden.

**hergeleitet (Prosa)** — Urteil: trägt. CCs knappe Begründung der Monizität ist mit der Normierung durch ζ_P vollständig. Keine Annahme gemeinsamer Diagonalisierbarkeit auf beliebigen Zweierblöcken nötig.

### 1.3 Existenz und Struktur der Sonderblöcke (R2/R3)

**hergeleitet (Prosa)** — Für L₁ nenne P einen Sonderblock, wenn r_{L₁,P}(α₂)≠0. Ist α₂ kein Markierungsparameter auf L₁, sind alle drei Markierungen Sonderblöcke. Ist α₂ einer der drei Parameter, so ist gerade die zugehörige Markierung ein Sonderblock, weil nur dort die beiden anderen Parameter die Nullstellen sind. Damit existiert immer mindestens ein solcher P. Dasselbe mit vertauschten Indizes liefert P′ auf L₂ mit r_{L₂,P′}(α₁)≠0. Es wird keine globale Nullstelle von K₂ benutzt.

**hergeleitet (Prosa)** — Prüfe zunächst P auf L₁. Schreibe e=e_{L₁,P}, r=r_{L₁,P} und (w₁)_P=ω_Pe mit ω_P≠0. Die zwei Auswertungen von GS1 ergeben

\[
 M_P(\alpha_1)k_P=\eta_1\omega_P e\ne0,\qquad
 M_P(\alpha_2)k_P=\eta_2(w_2)_P,\qquad
 \eta_i=\theta_i(\alpha_1+\alpha_2)\ne0.\tag{GS3}
\]

Insbesondere P∈K. Bei einem Einerblock ist k_P=κe. L₂ kann ihn nicht ebenfalls markieren, da ν_{L₁},ν_{L₂} projektiv verschieden sind (**Charakteristik 2:** Frobeniusinjektivität für die Normalen). Also ist (w₂)_P=0. GS2/GS3 fordern κr(α₂)=0 und κr(α₁)≠0, mithin κ≠0 und r(α₂)=0. Widerspruch. Der Sonderblock ist daher ein Zweierblock.

**hergeleitet (Prosa)** — Trägt P mindestens eine weitere Λ-Markierung, wähle deren Richtung e′, und zwar die Richtung von L₂, falls L₂ dort markiert. Verschiedene Markierungen haben nichtproportionale Richtungen; (e,e′) ist also eine Basis von X_P. Beide Richtungen erfüllen GS2, sodass M_P(x) in dieser Basis diagonal ist. Dies folgt aus den zwei konkreten Eigenrichtungen, nicht aus der Diagonalisierbarkeit einer Begleitmatrix. Der erste Koordinatenanteil von (w₂)_P ist null: Entweder ist der Vektor null, oder er liegt in Fe′ durch die eben getroffene Wahl. Schreibe k_P=κe+κ′e′. Die e-Koordinate von GS3 liefert erneut κr(α₂)=0, κr(α₁)=η₁ω_P≠0. Widerspruch. Das behandelt auch drei oder vier Markierungen, ohne auf den zusätzlichen Skalaritätsschluss angewiesen zu sein. CCs diesbezüglicher Satz ist korrekt, die diagonale Zweierbasis reicht bereits.

**hergeleitet (Prosa)** — Es bleibt ein Zweierblock mit genau einer Λ-Markierung, derjenigen von L₁. Bei k_P∈Fe wäre (w₂)_P=0 und wieder entstünde die Einerblockgleichung. Folglich

\[
 \dim X_P=2,\qquad P\in K,\qquad
 \{L\in\Lambda:P\text{ markiert auf }L\}=\{L_1\},\qquad
 k_P\notin Fe_{L_1,P}.\tag{GS4}
\]

Symmetrisch erfüllt P′ die entsprechende Aussage für L₂. Weil L₁≠L₂ und jeder dieser Blöcke nur von der jeweils eigenen Λ-Gerade markiert wird, gilt P≠P′. Im Tripel (7,3,0) sind die einzigen übrigen Geraden defekt und unmarkiert (DQ §3); somit ist die einzige Λ-Markierung tatsächlich die einzige Ω-Markierung. Die Existenzaussage verlangt weder verschiedene Kostentypen noch SD8 noch Partnerdaten. Sie ist gerade an den beiden ausgewählten Blöcken eine Aussage über echte, nicht quotientierte Richtungen.

**hergeleitet (Prosa)** — Urteil: trägt. Alle drei Ausschlüsse in CC R2 sind gültig; der lokale Sonderblock ist nicht für sich ausgeschlossen. Erst die Relation an beiden Blöcken erzeugt den Widerspruch.

### 1.4 (E5) am Sonderblock (CC §5 Punkt 2)

**hergeleitet (Prosa)** — Für H₁ nehme die Einheitsrelation c¹ mit c¹_{H₁}=1 und c¹_{H₂}=c¹_{H₃}=0. Sie existiert nach LR10 in SZD §0. RE1 ist eine Blockgleichung für die feste explizite Liftwahl, und auf K gilt z_{H₁,P}=s₁k_P/n₁(P) (RE3 am Leitkoeffizienten bzw. DQ C13). Die Nenner sind nichtnullig, denn K∩H₁=∅. Die beiden anderen Defektterme verschwinden durch ihre Relationskoeffizienten, nicht etwa durch Annahmen an ihre Rohpfadkomponenten. Auf Λ können nach GS2 und der direkten Markierungszerlegung nur die drei tatsächlichen Markierungen jeder Geraden nichtnullige Komponenten von z_L tragen. Daher reduziert sich SD1 auf dem Sonderblock P genau zu

\[
 c^1_{L_1}F_{L_1,P}(x)z_{L_1,P}
 =\left(d_1(x)+s_1\frac{F_{H_1,P}(x)}{n_1(P)}\right)k_P.\tag{GS5}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Beim Umstellen des Defektterms aus RE1 erscheint Plus. Geometrisches Liegen eines Blocks auf weiteren Λ-Geraden ist kein zusätzlicher Beitrag, sofern er dort nicht markiert ist. Die linke Seite liegt in Fe_{L₁,P}[x], die rechte in Fk_P[x]. Nach GS4 sind die Linien disjunkt bis auf null, also verschwinden beide Seiten als Polynome. Dies bedeutet d₁(x)=s₁F_{H₁,P}(x)/n₁(P) und c¹_{L₁}=0 (weil F_{L₁,P} und z_{L₁,P} nicht null sind). Man braucht nicht einmal die expliziten Eigenpolynome des Sonderblocks ein zweites Mal. Dieselbe Rechnung an P′ fordert c¹_{L₂}=0 und d₁(x)=s₁F_{H₁,P′}(x)/n₁(P′). Es ist dasselbe d₁, nicht ein je Block frei wählbares Polynom. Ein Wechsel zu anderen Liftwahlen mitten im Argument wäre unzulässig; er findet in CC nicht statt.

**hergeleitet (Prosa)** — Urteil: trägt. E5 ist genau die benötigte volle Gleichung, nicht bloß die Quotientengleichung RE5. Die beiden nichtaktiven äußeren Geraden liefern keine Beiträge.

### 1.5 Widerspruch aus SD1 und RE8 (R4)

**hergeleitet (Prosa)** — Aus GS5 und der entsprechenden Gleichung für P′ folgt nach Division durch s₁≠0

\[
 \frac{F_{H_1,P}(x)}{n_1(P)}=
 \frac{F_{H_1,P'}(x)}{n_1(P')}\quad\text{in }F[x].\tag{GS6}
\]

Für H=H₁ sei a₀=1 und i ein einziger fest gewählter zulässiger Index, c_i=b_i+a_i b₀≠0. Die Formel RE1 lautet F_{H,P}(x)=1+(x+b₀)(P_i+a_i)/c_i. Aus GS6 bei x=b₀ folgt n_H(P)=n_H(P′)≠0; Vergleich der x-Koeffizienten ergibt P_i=P′_i. Auf der affinen Karte P₀=1 sind n_H und P_i unabhängige affine Koordinatenfunktionen: Die Richtung δ=b+b₀a liegt in ker n_H, hat δ₀=0 und δ_i=c_i≠0 (**Charakteristik 2:** b₀+b₀=0). Der affine lineare Anteil von n_H ist nicht null, da H den affinen Punkt a enthält und n_H≠0. Er kann kein Vielfaches der i-ten Koordinate sein, denn er annihiliert δ, die i-te Koordinate jedoch nicht. Also bestimmt das Wertepaar (n_H(P),P_i) den affinen Punkt eindeutig. Das ist RE8 in RE §3. Folglich P=P′, entgegen GS4.

**hergeleitet (Prosa)** — Der Injektivitätssatz RE8 selbst ist nicht auf t=1 beschränkt; diese Voraussetzung diente dort dazu, dass die Relation genau einen nichtnulligen Defektterm besitzt. Hier sorgt die Einheitsrelation für denselben Sachverhalt. Der Vergleich ist polynomiell und gilt auch über kleinen oder nichtperfekten Körpern; es wird nicht von Gleichheit bloßer Funktionswerte auf Polynomgleichheit geschlossen. Weder ein zusätzlicher Wurzeltest noch eine Kürzung eines möglicherweise singulären M_P ist nötig.

**hergeleitet (Prosa)** — Urteil: trägt. Dies ist der vollständige Widerspruch aus CC §2.2. Alle fünf Kontrollpunkte tragen ohne die in CC §3 berichteten Rechnungen. Die Abbruchregel erlaubt daher Teilfrage 2.

## 2. Teilfrage 2: Reichweite

**hergeleitet (Prosa)** — (7,3,0): Ja, im übernommenen Rahmen. SZD §1.4 reduziert dieses Tripel auf SD6; OS Übersicht, Kontrollpunkte 1–5, übernimmt diese Reduktion und OS §5 kontrolliert SD7. Die jetzt gegengelesene Herleitung GS1–GS6 verwirft sämtliche Daten mit SD6/SD7. Sie setzt keine bestimmte Zahl von Partnergeraden oder Werte d_H voraus, braucht SD8 nicht und gilt auch für den größeren Kostentyp. Damit ist der zuvor offene Rest von (7,3,0) geschlossen, konditional auf die übernommenen Eingänge. Keine erneute Prüfung von SZD §1.1–1.4 oder der SC/FE-Grundlagen, kein Statuswechsel.

**hergeleitet (Prosa)** — (7,2,1): Die lokale Herleitung ist allgemeiner als der geometrische Typ SD6. Sie benötigt allein zwei verschiedene Λ-Geraden mit k,w₁,w₂ unabhängig und D⁺=⟨k,w₁,w₂⟩, die zwei endlichen Auswertungen SD7, FL/EI und eine Relation mit genau einem nichtnulligen äußeren Koeffizienten auf einer defekten Gerade. Auch mit zwei defekten und einer nichtdefekten Ausnahmegerade existiert bei r=7 eine solche Defekt-Einheitsrelation (LR10 wie in SZD §0). An den Sonderblöcken wäre dann die einzige *Λ*-Markierung gesichert; eine Ausnahmegerade darf dort liegen und braucht nicht ausgeschlossen zu werden, weil ihr Relationskoeffizient null ist. Wenn die algebraischen Voraussetzungen von SD6 und SD7 in diesem Tripel vorlägen, würde derselbe Widerspruch folgen. Eine dritte defekte Gerade wird für GS1–GS6 nicht benötigt.

**offen** — Diese algebraischen Voraussetzungen sind für (7,2,1) jedoch nicht aus SZD hergeleitet. Bereits SZD §1.1 verwendet, dass es keine Ausnahmegerade gibt (OS Übersicht, Kontrollpunkt 1): Ein Block auf H muss von einer Λ-Gerade markiert sein. Aus der bloßen Basisprojektion folgt bei Anwesenheit von E nicht mehr automatisch dieselbe Geometrie, weil die bisherigen Argumente zur Paar-/Markierungsstruktur und zur Kopplung aller drei äußeren Geraden nicht unverändert verfügbar sind. Insbesondere fehlt die Reduktion auf genau zwei feste Fernvektoren mit den beiden gemeinsamen Parameterbildern; §1.3/1.4 von SZD benutzt drei Defektgeraden. Das ist die fehlende Voraussetzung für einen vollständigen Transfer, nicht eine Lücke in CC §2.2.

**hergeleitet (Prosa)** — Die vorgeschlagene Ersetzung durch eine Ausnahme-Einheitsrelation ist auch auf der Ebene des letzten Schritts nicht wörtlich möglich. Für die Relation c^E mit äußeren Werten null auf beiden H und eins auf E liefert RE1 an P∈K statt GS5

\[
 \sum_{L\in\Lambda}c_L^E F_{L,P}(x)z_{L,P}
 + F_{E,P}(x)z_{E,P}=d_E(x)k_P.\tag{GS7}
\]

Der E-Beitrag ist null außerhalb E; auf E kann er aber auch ohne tatsächliche E-Markierung nichtnullig sein (DQ C9/C10, Ausnahme). Liegt ein Sonderblock außerhalb E, erzwingt die Richtungstrennung nur d_E=0 und den entsprechenden Λ-Koeffizienten null. Es entsteht kein nichtnulliger rationaler Defektterm und damit kein RE8-Vergleich zwischen zwei Punkten. Liegt er auf E, ist zudem der E-Beitrag nicht durch die Λ-Eigenrichtung bestimmt. Eine Ersetzung von H durch E in GS6 wäre deshalb unzulässig. Der richtige bedingte lokale Transfer benutzt weiterhin eine der beiden Defekt-Einheitsrelationen, nicht die Ausnahme-Einheitsrelation.

**offen** — Für (7,2,1) bleibt die Herleitung einer geeigneten strukturellen Voraussetzung (etwa SD6/SD7 in algebraischer Form) offen; kein Nichtexistenzurteil für dieses Tripel. Keine neue Fall- oder Profilarbeit. Die Gegenlesung endet nach den beiden verlangten Teilfragen.
