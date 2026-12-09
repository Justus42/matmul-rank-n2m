Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ bei ρ = 3: Ausschluss der minimalen Λ-Relationen

**hergeleitet (Prosa)** — Urteil: Teilfrage 1 trägt, denn die Fernvektor-Unabhängigkeit bis sechs in G §2 benutzt keinen Defektrang. Auch Teilfrage 2 schließt im übernommenen Rahmen: Der Achtkantengraph überschreitet das Blockdimensionsbudget, während beim K₄ die sechs Fernvektoren nach inverser Defektmultiplikation auf einer beliebigen defekten Geraden liegen und dort eine mit der Quartik-Unabhängigkeit unverträgliche Dimensionsschranke erzeugen. Damit gilt der verlangte Λ-Satz konditional auch bei ρ = 3 und es folgen r ≤ 7 sowie der Wegfall der drei genannten Zahlensituationen; die neuen Herleitungen benötigen unabhängige Gegenlesung.

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`e71a30f95a9e5b1415e2c03150272a05c3b4ddbb`](https://github.com/Justus42/matmul-rank-n2m/commit/e71a30f95a9e5b1415e2c03150272a05c3b4ddbb). Lesebasis (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-lambda-rho3.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, Repo-Wurzel |
| OR | `claude/opus-gegenlesung-a9-rho3.md` | Übersicht, §5; Blob `412e16f55f8debc6183edd1acecf17003b2d25d7` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | ganz; Blob `9ce2f048eaebbc63d69265be3c0533af530b54b9` |
| FP | `claude/chatgpt-a9-f12-pol.md` | §§0–3; Blob `ab06708c668239a7832f483021d49fb4e795d01f` |
| G | `claude/chatgpt-gegenlesung-fable-a9-hebel.md` | §2; Blob `b952bf60c2d638e91bcd730fbcf83cfe26999e45` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–3 |
| AS | `openrouter/astra-a9-rho3.md` | optional, Eingänge, (I), Operatorabschnitt (Zeilen 1–66) |

**hergeleitet (Prosa)** — OR liegt auf dem angegebenen main-Commit; kein Rückgriff auf den Ersatzcommit nötig. Bei OR, G und FP wurden die Abschnittsgrenzen anhand der Überschriften ermittelt, der Text wurde auf die verlangten Abschnitte begrenzt. AS wurde als optionaler Eingang zur Defektkopplung gelesen; weder sein Rechenteil noch der Quartikrangtest (I) sind für den neuen Ausschluss erforderlich. Keine andere oder gesperrte Datei geöffnet, keine Repository-Änderung. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Automatisch eingeblendete frühere Gesprächsinhalte sind vorhanden, aber kein zusätzlicher mathematischer Eingang. Kein Fremdmodell, kein Subagent, kein Lean, keine Feldsuche, kein Rechenblock. Alle neuen Schritte sind symbolische Herleitungen in Prosa; die gemeinsamen SC/FE-Grundlagen werden übernommen.

**übernommen (Quelle)** — OR Übersicht und §5: RE §§1–4 tragen mit den dort genannten Ergänzungen. (RE11) ist gleichwertig mit dim R ≤ 2 und damit keine Reduktion; für r = 9 gilt dim(R ∩ F^Λ) ≥ 2. Der Indexwechsel in RE6 ändert nur ein Diagonalpolynom, RE4 folgt aus RE5, und die Deckungsbedingung RE9 lässt sich über paarweise verschiedene a_P verschärfen. Wir greifen hier nicht die Kompensation aus RE10 an. Aus FP §§1.2–1.4 sind die Schritte bis auf den Widerspruch über dim 𝒞 ≤ 2 defektrangfrei; die Nebenzielknoten liegen auf keiner Trägergeraden als Zielpunkte (FP6 mit der in RE/OR übernommenen Ergänzung). FP9 selbst wird für ρ = 3 **nicht** vorausgesetzt.

**übernommen (Quelle)** — Bezeichnungen nach FP §0 und RE §0: F ist ein Körper der Charakteristik 2,

\[
 V=\bigoplus_P X_P\subseteq\Gamma^2 F^3\otimes F^3,
 \quad X_P=P^2\otimes G_P,
 \quad G_P\subseteq(P^{[2]})^\perp,
 \quad P_0=1,\quad 1\le d_P\le2,\quad\dim V=17.
\]

Die Summe ist eine innere direkte Summe von tatsächlichen Tensorunterräumen, V ist der Kern der Diagonalkontraktion tr (DQ C7). P² bezeichnet P⊗P, P^[2] das koordinatenweise Quadrat. T,N sind blocktreu. B=(π₀,π₀T,π₀N), D=ker B=Fk≠0, V_∞=ker π₀, dim V_∞=8, K=supp k. Setze M(x)=x²I+xT+N, K₂(x)=M(x)k. Die zehn verschiedenen Normalen n_L der Ω-Geraden sind kubisch unisolvent, ν_L=n_L^[2]. Mit den üblichen Rohrahmen gilt h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, λ_L≠0, a_{L,0}=1, [a_L] kein Y-Punkt (FE). Die Paarzeilen sind (q_L,p_L)=(λ_L a_L⊗ν_L,λ_L b_L⊗ν_L); ihr Spann U′ hat Dimension sieben, ihr Relationsraum R Dimension drei.

**übernommen (Quelle)** — Für jede Linearform n sei A_n=Σ_P n(P)pr_P. Dann gilt π₀ A_n=π_n (Kontraktion im ersten Tensorfaktor mit n), und A_n kommutiert mit T,N. Nach DQ (C12)–(C15) gibt es mindestens eine defekte Gerade, d.h. A_{n_L}z_L=s_Lk mit s_L≠0. K meidet jede solche Gerade. Bei ρ=3 sind sämtliche defekten Geraden regulär und unmarkiert. Eine tatsächliche Markierung auf L ist ν_L∈G_P am Punkt P∈L (DQ §2 vor C9). Λ bezeichnet die nichtdefekten regulären Geraden. Jede L∈Λ besitzt genau drei Markierungen, und U_L=Γ²(ker n_L)⊗Fν_L ist die direkte Summe der drei markierten Linien. r=|Λ|, t=Zahl der defekten Geraden, e=Zahl der Ausnahmegeraden (bei ρ=3 alle nichtdefekt), r+t+e=10.

## 1. Teilfrage 1: G §2 ist defektrangfrei

**hergeleitet (Prosa)** — Nach FP §1.2, (FL)/(EI), ist der normierte Fernvektor w_L ein nichtnulliges skalares Vielfaches von ω_L=h_L(b_{L,0}) und hat genau die drei markierten Blockkomponenten, jede nichtnullig in der Richtung P²⊗ν_L. Er liegt in V_∞. Angenommen, eine Fernvektorrelation habe Träger S⊆Λ und s=|S|. An jedem beteiligten Markierungspunkt müssen mindestens drei aktive Beiträge liegen: Ein einzelner Beitrag ist nicht null, zwei Beiträge verschiedener Geraden sind wegen der verschiedenen Normalenrichtungen nicht proportional. **Charakteristik 2:** Die Injektivität der Frobeniusabbildung auch über einem nichtperfekten Körper liefert die Richtungsverschiedenheit von ν_L. Die kubische Unisolvenz lässt höchstens vier Geraden durch einen Punkt zu.

**hergeleitet (Prosa)** — Mit j_P als aktivem Markierungsgrad gilt daher 3s=Σ_P j_P≤Σ_P binom(j_P,2)≤binom(s,2), da jedes Geradenpaar höchstens einen gemeinsamen Punkt hat. Folglich s≥7. Das ist genau G §2, erste zwei Absätze (Zeilen 103–110). Es benutzt nur die tatsächlichen Markierungen, die direkte Summe, Frobeniusinjektivität und die Kubikbedingung, nicht ρ, K₂ oder die gemeinsame Defektwurzel. Auch FL auf Λ braucht keine Wurzel von K₂ (FP §§1.2, 2.1, 2.3). Somit sind bei ρ=3 je höchstens sechs Fernvektoren unabhängig. Der Fano-Vorbehalt für sieben bleibt erhalten; G §2 behauptet keinen Ausschluss der Fano-Konfiguration durch Unisolvenz allein.

**hergeleitet (Prosa)** — Teilfrage 1 trägt. Für Teilfrage 2 übernehmen wir daher die vollständige Reduktion aus FP §§1.2–1.4 und OR §5: Für eine minimale Paarrelation mit s≤8 und Träger in Λ sind abhängige Fernvektoren ausgeschlossen, bei s≤6 durch G §2, bei s=7,8 durch FP8 (identische Markierungskubiken und 3∣s im Abhängigkeitsfall). Die verbleibenden unabhängigen Fernvektoren liefern nach FP1–FP4 genau die Graphen K₄ und K₅ ohne zwei disjunkte Kanten. Die nachfolgenden Ausschlüsse verwenden nicht den alten 𝒞-Schritt.

## 2. Teilfrage 2: gemeinsame Struktur der beiden Graphen

**übernommen (Quelle)** — FP1–FP6, in der Fassung OR §5: Sei S der Träger einer solchen Paarrelation. Die w_L, L∈S, sind unabhängig. Es gibt nichtnullige Skalare u_L und einen gemeinsamen Markierungsparameter β₀, sodass mit den beiden Nebenzielparametern τ_L,σ_L gilt

\[
 k=\sum_{L\in S}u_L w_L,\qquad
 K_2(x)=\sum_{L\in S}u_L(x+\tau_L)(x+\sigma_L)w_L.\tag{LR1}
\]

Die Koeffizienten u_L sind die a′_L aus FP2. Jede Kante PQ hat die beiden Nebenziele P,Q als Endpunkte und einen dritten Markierungspunkt Z_{PQ} (Ziel bei β₀). Die Graphknoten haben Grad drei oder vier. Keine drei sind kollinear: Unter je drei Knoten existieren mindestens zwei Kanten, die sonst dieselbe Gerade ergäben. Also ist kein Knoten ein Ziel einer Kante. An jedem Knoten liegen mindestens drei verschiedene Markierungsrichtungen in G_P, mithin ist er ein Zweierblock. EI erzwingt dort die Skalarität beider Operatoren; drei verschiedene Eigenlinien in Dimension zwei genügen. Es gilt

\[
 M_P(x)=(x+\beta_0)(x+\gamma_P)I,
 \quad \gamma_P\ne\beta_0,\qquad
 \tau_{PQ,P}=\gamma_Q,\quad\tau_{PQ,Q}=\gamma_P.
 \tag{LR2}
\]

Insbesondere γ_P≠γ_Q auf jeder Kante. FP6 liefert k_P≠0 an jedem Grad-drei-Knoten. Diese Eingangsaussagen sind unabhängig von ρ. **Charakteristik 2:** Die Vorzeichen in LR1/LR2 und die Eigenfaktoren entsprechen den FP-Formeln.

**hergeleitet (Prosa)** — Zielpunkte außerhalb der Knoten können auf höchstens zwei Kanten liegen: Zwei Kanten durch einen solchen Punkt dürfen keinen Endpunkt gemeinsam haben, sonst wäre ihr Schnittpunkt der gemeinsame Endpunkt. Die Kanten mit einem festen Ziel bilden also ein Matching auf höchstens fünf Knoten. Am Ziel Z tragen in der ersten Gleichung von LR1 nur die eine oder die beiden zugehörigen Zielinzidenzen bei. Deren Koeffizienten sind nichtnullig und bei zwei Inzidenzen sind die Richtungen verschieden (Frobeniusinjektivität, Charakteristik 2). Deshalb gilt

\[
 Z_{PQ}\in K\quad\text{für jede Kante }PQ.
 \tag{LR3}
\]

Zugleich kostet die Zielmenge mindestens s Blockdimensionen: Je Zielpunkt braucht man mindestens so viele Dimensionen wie dortige Zielinzidenzen (eins oder zwei). Diese Kosten sind disjunkt von den Knotenkosten. Der Schluss zählt weder ein Ziel doppelt als Knoten noch zwei verschiedene Zielinzidenzen im selben Block als zwei verschiedene Punkte.

### 2.1 Der Achtkantengraph

**hergeleitet (Prosa)** — K₅ ohne zwei disjunkte Kanten hat fünf Knoten, alle Zweierblöcke, also zehn Knotendimensionen. Seine acht Ziele, mit Multiplizität der Zielinzidenzen gezählt, verlangen nach LR3 mindestens acht weitere Blockdimensionen. Somit dim V≥10+8=18, im Widerspruch zu dim V=17. Das Argument benötigt weder den Trägerstatus des Grad-vier-Knotens noch eine Unterscheidung seiner γ-Werte von denen nichtbenachbarter Knoten. Es schließt den gesamten Achtkantentyp aus.

### 2.2 Der K₄: alle Markierungen im Defektträger

**hergeleitet (Prosa)** — Im K₄ haben alle vier Knoten Grad drei, also liegen sie nach FP6 in K. Zur Erinnerung: Dort ist k_P die Summe dreier nichtnulliger, paarweise richtungsverschiedener Beiträge; FP3 liefert eine zweite gewichtete Summe null mit Gewichten γ_Q+β₀. Die Gewichte sind wegen der vollständigen Nachbarklique verschieden. Bei k_P=0 entstünden zwei unabhängige Relationen unter drei Vektoren in Dimension zwei, unmöglich. Zusammen mit LR3 folgt: **Alle drei Markierungen jeder der sechs Kanten liegen in K.** Umgekehrt folgt aus LR1, dass K keine weiteren Punkte enthält. Für den nachfolgenden Beweis genügt die erste Inklusion. Die sechs w_L liegen daher sämtlich in X_K=⊕_{P∈K}X_P.

**hergeleitet (Prosa)** — Wähle eine beliebige defekte Ω-Gerade H mit Normaler n_H und Defektskalar s_H≠0. Eine solche existiert nach DQ §3. Sie ist verschieden von sämtlichen Kanten und meidet ganz K. Auf X_K ist A_{n_H} invertierbar, da n_H(P)≠0 für P∈K. Definiere die sechs übertragenen Vektoren

\[
 v_L^H=(A_{n_H}|_{X_K})^{-1}w_L,\qquad L\in S.\tag{LR4}
\]

Sie liegen in X_K, sind nichtnullig und als Bild unabhängiger w_L unter demselben invertierbaren Operator unabhängig. Keine Inversion auf einem Block von H wird verlangt. Insbesondere wird kein singulärer Spektraloperator gekürzt.

**hergeleitet (Prosa)** — Entscheidend ist die **gleichzeitige geometrische Inzidenz** dieser übertragenen Vektoren. Weil w_L nur in markierten Blöcken auf L mit letzter Richtung ν_L liegt und A_{n_H}^{−1} dort nur skalare Multiplikation ausführt, bleibt v_L^H als Tensor in U_L=Γ²(ker n_L)⊗Fν_L. Ferner

\[
 \pi_{n_H}v_L^H=\pi_0 A_{n_H}v_L^H=\pi_0 w_L=0.
 \tag{LR5}
\]

Der letzte Schritt ist die Fernvektoreigenschaft (FL), nicht eine gemeinsame Defektwurzel. Wegen der Symmetrie der ersten zwei Faktoren verschwinden auch alle Kontraktionen mit n_H im zweiten Faktor. Somit liegt v_L^H in Γ²(ker n_H)⊗Fν_L. Die beiden verschiedenen Geraden L,H schneiden sich in einem eindeutigen projektiven Punkt Q_L. Für beliebige nichtnullige Vertreter dieses Punktes folgt

\[
 \boxed{v_L^H=\eta_L Q_L^2\otimes\nu_L,\quad
 \eta_L\ne0,\quad [Q_L]=L\cap H.}\tag{LR6}
\]

In der Tat ist der Schnitt der beiden symmetrischen Quadraträume der Raum des Quadrats ihrer gemeinsamen eindimensionalen Vektorrichtung (z.B. in einer Basis mit dem gemeinsamen Vektor und je einem weiteren Vektor aus den beiden Ebenen). LR6 bezeichnet einen reinen Tensor, **nicht** einen Y-Block am Schnittpunkt. Gerade diese Unterscheidung ist wegen möglicher Nichtinzidenz wesentlich; Q_L darf im Unendlichen liegen oder mit einem Y-Punkt auf H zusammenfallen.

### 2.3 Erste Hälfte des Widerspruchs: höchstens zwei Blockdimensionen auf H

**hergeleitet (Prosa)** — Der Tensorraum

\[
 W_H=(\Gamma^2(\ker n_H)\otimes F^3)\cap V
\]

hat Dimension acht. Der symmetrische Tensorraum vor dem Schnitt hat Dimension 3·3=9. Die Diagonalkontraktion aus DQ C7 hat dort Rang eins, denn für ein nichtnulliges Q∈ker n_H kann man g mit ⟨Q^[2],g⟩≠0 wählen; dann ist tr(Q²⊗g)≠0. Also hat ihr Kern Dimension acht. Sowohl die sechs unabhängigen v_L^H als auch X_H=⊕_{P∈H}X_P liegen in W_H. Ihr Spann und X_H sind disjunkt, da der erste in X_K liegt und K∩H=∅ gilt. Die innere direkte Blocksumme liefert daher

\[
 \boxed{6+d_H\le8,\qquad d_H=\dim X_H\le2.}\tag{LR7}
\]

Dies ist eine neue Schranke für jede defekte Gerade H in Gegenwart einer K₄-Relation. Sie ist stärker als die bloße lokale Schranke d_H≤5 aus DQ §3 bei ρ=3. Insbesondere können auf H höchstens zwei Y-Blockpunkte liegen. Bis hier wurde weder ρ≤2 noch eine Defektwurzel benutzt.

### 2.4 Zweite Hälfte: mindestens drei Blockpunkte auf H

**hergeleitet (Prosa)** — Fixiere einen Knoten A des K₄. Wegen LR2 sind die vier γ_P paarweise verschieden. Spezialisiere jetzt bei x=γ_A, **nicht** bei einer gemeinsamen Nullstelle von K₂. In LR1 verschwinden genau die drei Kantenterme mit Endpunkt A. Die drei übrigen Kanten bilden das Dreieck auf den anderen drei Knoten; alle ihre skalaren Faktoren (γ_A+γ_P)(γ_A+γ_Q) sind nichtnullig. Schreibe Δ_A für diese drei Kanten. Dann gilt

\[
 K_2(\gamma_A)=\sum_{L=PQ\in\Delta_A}
       u_L(\gamma_A+\gamma_P)(\gamma_A+\gamma_Q) w_L.
 \tag{LR8}
\]

Diese Summe ist nichtnullig (Unabhängigkeit der Fernvektoren), was bei ρ=3 gerade zulässig ist. Der alte FP7-Widerspruch wird nicht verwendet.

**hergeleitet (Prosa)** — Die Blockgleichung A_{n_H}h_H(x)=s_H K₂(x) folgt aus A_{n_H}z_H=s_H k und Blocktreue. Für P∉H∪K ist die Komponente h_{H,P}(x) null, und auf K ist die Komponente s_H K_{2,P}(x)/n_H(P), wie in FP12/RE3. Folglich erhält man bei γ_A im tatsächlichen Tensorraum

\[
 h_H(\gamma_A)=h^{\rm in}_H+\sum_{L\in\Delta_A}b_L Q_L^2\otimes\nu_L,
 \quad h^{\rm in}_H\in X_H,
 \quad b_L=s_Hu_L(\gamma_A+\gamma_P)(\gamma_A+\gamma_Q)\eta_L\ne0.
 \tag{LR9}
\]

Hier ist h_H(γ_A)=λ_H(γ_A a_H+b_H)²⊗ν_H der reine Rohpfadtensor der defekten Gerade H. Das Symbol b_H im Rohrahmen ist ein Vektor, die b_L in der Summe sind Skalare. Die drei Schnittpunkte Q_L des Dreiecks mit H sind paarweise verschieden: Je zwei Dreieckskanten haben einen gemeinsamen Endknoten, der in K liegt und daher nicht auf H. Ihr Schnitt kann somit nicht auf H liegen. Insbesondere hat die Summe rechts drei verschiedene projektive Trägerpunkte auf H, obwohl sie ursprünglich aus X_K stammt.

**hergeleitet (Prosa)** — Projiziere den letzten Faktor modulo Fν_H, genau wie in DQ (C9)/(C10). Die linke Seite von LR9 verschwindet. An jedem der drei Q_L ist die projizierte Komponente rechts nichtnullig: ν_L ist nicht proportional zu ν_H (verschiedene Geraden, Frobeniusinjektivität), und ν_L annihiliert Q_L^[2], weil Q_L∈L. **Charakteristik 2:** Aus n_L(Q_L)=0 folgt ⟨ν_L,Q_L^[2]⟩=n_L(Q_L)²=0. Daher sind alle drei Beiträge von der quartischen Auswertungsrichtung auf H am jeweiligen Punkt. Dasselbe gilt für jede nichtnullige projizierte Komponente von h^{in}_H, denn X_P⊂P²⊗(P^[2])^⊥. Diese Behauptung gilt auch für Nicht-Y-Punkte Q_L: Der Quartikschritt aus DQ ist eine Aussage über projektive Punkte auf einer Geraden, nicht über die Existenz eines Blocks.

**hergeleitet (Prosa)** — Explizit: In Koordinaten H: P=(s,t,0) und der entsprechend dual Frobenius-transformierten letzten Basis ist die Projektion von P²⊗(P^[2])^⊥ eine Linie, deren Richtung durch die fünf quartischen Monome s⁴,s³t,s²t²,st³,t⁴ gegeben ist (DQ §2, C10). Je bis zu fünf verschiedene projektive Punkte liefern unabhängige Richtungen, durch binäre Quartikinterpolation. Das gilt auch im Unendlichen und über nichtperfekten Körpern. Man kann die projektiven Vertreter beliebig skalieren; dadurch ändert sich nur ein nichtnulliger Faktor der Auswertungsrichtung.

**hergeleitet (Prosa)** — Nach LR7 enthält H höchstens zwei Y-Blockpunkte. Die projizierte Gleichung LR9 hat folglich Beiträge an insgesamt höchstens fünf **verschiedenen** Punkten: den drei Q_L und den höchstens zwei Y-Blockpunkten auf H. Mindestens eines der drei Q_L ist kein solcher Y-Blockpunkt. An diesem Punkt steht der nichtnullige projizierte Einzelbeitrag b_L Q_L²⊗(ν_L mod Fν_H), ohne irgendeinen anderen Beitrag am selben Punkt. Nach Zusammenfassen der Beiträge an eventuell gemeinsamen Punkten kann die Gleichung wegen der Quartik-Unabhängigkeit nicht null sein. Widerspruch.

**hergeleitet (Prosa)** — Äquivalent: Unter der Voraussetzung d_H≤2 würde LR9 erzwingen, dass alle drei verschiedenen Q_L tatsächliche Blockpunkte auf H sind, also d_H≥3. Dies widerspricht LR7. Die Möglichkeit eines Zusammenfalls eines oder zweier Q_L mit Blockpunkten auf H wurde ausdrücklich zugelassen und schadet dem Argument nicht. Es wird auch nicht behauptet, die v_L^H lägen in X_H. Ihre **tensorielle** Inzidenz in W_H bei gleichzeitiger **blockweiser** Zugehörigkeit zu X_K ist gerade der neue Hebel.

## 3. Ergebnis, Reichweite und Abbruch

**hergeleitet (Prosa)** — Der verlangte Λ-Satz trägt im übernommenen Rahmen: K₅ ohne Matching scheitert an der disjunkten Kostenrechnung (LR3), K₄ an LR7–LR9 mit DQ (C10). Der Ersatz für den 𝒞-Schritt ist die Übertragung der Fernvektoren durch A_{n_H}^{−1} auf den Tensorraum einer defekten Gerade, gefolgt von der Dreiecksspezialisierung γ_A. Die lokale Nullstelle M_P(γ_A) am Knoten A wird genutzt, ohne K₂(γ_A)=0 zu verlangen. Die neue Herleitung benötigt weder RE10/RE11 noch Astras globalen Quartikrang (I); sie benutzt die elementare lokale Quartik-Unabhängigkeit aus DQ.

**hergeleitet (Prosa)** — Falls r≥8, sind acht ausgewählte Λ-Paare in U′ von Dimension sieben abhängig. Wähle darin eine minimale Teilrelation; sie hat s≤8. Nach §1 und FP8 sind ihre Fernvektoren unabhängig, und nach FP3/FP4 muss ihr Nebenzielgraph einer der beiden soeben ausgeschlossenen Typen sein. Daher

\[
 \boxed{r\le7,\qquad R\cap F^\Lambda=0.}\tag{LR10}
\]

Die zweite Aussage folgt auf dieselbe Weise, da eine minimale reine Λ-Relation bei r≤7 Trägergröße höchstens sieben hätte. Es folgt auch, dass alle Λ-Paare unabhängig sind, ebenso alle ihre w_L (Bilder modulo Fk unabhängig), und die Projektion R→F^{Ω∖Λ} injektiv ist. Bei r=7 ist sie wegen dim R=3 ein Isomorphismus. Damit ist der zuvor nur für ρ≤2 verfügbare Teil von FP9 auch in diesem Zweig konditional hergeleitet.

**hergeleitet (Prosa)** — Weil t≥1 und r+t+e=10 gelten, entfallen bei ρ=3 insbesondere (r,t,e)=(9,1,0),(8,1,1),(8,2,0), unabhängig davon, ob eine Defektgerade leer ist. Die Kompensation auf K für r≤7 wird durch LR10 nicht automatisch ausgeschlossen. Es wird insbesondere kein Gesamtausschluss von ρ=3 oder A₉ behauptet.

**offen** — Gegenlesung der neuen Schritte: (i) alle Zielpunkte in K samt Kosten s und Ausschluss einer Zielinzidenz an einem Graphknoten; (ii) Zugehörigkeit sämtlicher K₄-Fernvektoren zu X_K; (iii) Anwendung von π_n auf die invers übertragenen Vektoren und die reine Tensorform LR6; (iv) die innere Direktheit im acht-dimensionalen Raum W_H in LR7; (v) die drei verschiedenen Dreiecksschnittpunkte und die Quartikprojektion LR9 auch dann, wenn Q_L im Unendlichen liegt oder ein Y-Punkt auf H ist. Keine neue Prüfung der übernommenen Hauptgrundlagen. Falls einer dieser Schritte scheitert, ist der kleinste einschlägige Graph der K₄; die genaue neue Aussage, die dann zu prüfen wäre, ist die Unverträglichkeit der sechs übertragenen Fernvektoren in W_H mit dem Dreiecksrest bei γ_A (LR4–LR9), nicht ein Rückgriff auf die unmögliche gemeinsame Defektwurzel.

**hergeleitet (Prosa)** — Abbruch nach den zwei verlangten Teilfragen. Kein verbleibender Graph innerhalb des konditionalen Λ-Satzes, kein endliches Suchsystem erforderlich. Keine Profil-für-Profil-Arbeit, keine Rechnung oder Suche, keine Untersuchung der Mischrelationen bei r≤7, kein Statuswechsel und keine Repository-Änderung.
