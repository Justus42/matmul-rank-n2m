Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-sechs-vier-null.md` (A₉, ρ = 3, Charakteristik 2, Tripel (6, 4, 0))

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (kurz SVN). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-sechs-vier-null.md`. Kürzel (alle Pfade unter `erkundung/char2-allgemein/claude/`): SD = `chatgpt-a9-sieben-zwei-defekte.md`, GS = `chatgpt-gegenlesung-a9-sd6.md`, OS = `opus-gegenlesung-a9-sieben-zwei-defekte.md`, RS = `chatgpt-a9-r-hoechstens-sechs.md`, LR = `chatgpt-a9-lambda-rho3.md`. DQ, OL, KK, ES und DB habe ich nicht gelesen. Wo SVN sich auf sie stützt, sage ich das.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur |
|---|---|---|
| 1. VN1: dim W_D = 8, pr_D surjektiv für jede Gerade D; 1 ≤ j ≤ 2 | trägt | Keine sachliche Korrektur. Ausdrücklich nennen: X_D ⊆ W_D, weil n(P) = 0 für jeden Block P auf D. Ein Fernschnitt spielt keine Rolle, denn alle Blöcke sind affin. Für die Ferngerade (n = e₀) ist X_D = 0 und W_D = V∞. Die Schranke 1 ≤ j ≤ 2 braucht dim W = 6 und W ∩ Fk = 0 aus RS2. |
| 2. VN2: höchstens ein unmarkierter Block auf allen H zusammen; jede H mit ε_H = 1 geht durch Q_* | trägt | Keine Korrektur. Der Schluss gilt allgemeiner: Außerhalb K gibt es überhaupt höchstens einen Block ohne Λ-Markierung. Eingänge nennen: Blöcke auf H sind Einerblöcke, Defektgeraden sind unmarkiert, e = 0. |
| 3a. VN3: A_{n_H}: U_H ∩ Ŵ_H → J ist ein Isomorphismus | trägt | Ergänzen: U_H ⊆ V (Charakteristik 2), also U_H ⊆ W_H. Die Surjektivität braucht X_H ⊆ Ŵ_H. Genau dafür ist die Ergänzung um Q_* nötig; ohne sie bricht die Surjektivität (Gegenprobe). |
| 3b. VN3: Quartikrang min(5, p̂_H), auch mit ergänztem Block | trägt | Keine Korrektur. Für den ergänzten Block braucht man G_{Q_*} ≠ Fν_H (H unmarkiert) und dass Q_* ein affiner Block ist. |
| 3c. VN3: Typtabelle mit vier Zeilen | vollständig | Ausgeschlossen sind nur p̂ = 3 bei ε = 0 und p̂ = 4 bei ε = 1, beide mit j = 3. Ausdrücklich nennen: ε_H = 1 erzwingt j = 2. Weil j global ist, folgt aus j = 1, dass ε_H = 0 auf allen vier H gilt. Die vierte Zeile fasst p̂ = 6 und p̂ = 7 zusammen; getrennt wäre sie leichter lesbar. |
| 4a. VN4: t ∈ U_H ∩ Ŵ_H, kein Paar aus zwei tatsächlichen Richtungen | trägt | Der Ausschluss gilt schon strukturell: Jeder Block auf H trägt genau eine Spalte. Es bleiben zwei Paartypen, (übertragen, übertragen) und (übertragen, tatsächlich). In der Ergebniszeile von SVN sollte es „zwei Spalten des erweiterten Transfers“ heißen statt „zwei übertragene Richtungen“. |
| 4b. VN4: α endlich, h_{H′}(α) ∈ U_{H′} ∩ Ŵ_{H′} für alle H′ | trägt | Eingang nennen: Für alle vier Defektgeraden gelten dasselbe D⁺ und dasselbe K₂ (A_{n_{H′}} h_{H′} = s_{H′} K₂ mit gemeinsamem k). |
| 4c. VN4: 0 ≠ K₂(α) im Spann der höchstens zwei w_L; H-Blockanteile | trägt | Ergänzung zu den Blockanteilen (§4.3): Für die Gerade H mit dem Doppelpaar sind die H-Blockanteile von h_H(α) bestimmt. Sie sind null beim Paartyp (übertragen, übertragen) und sitzen sonst auf genau einem Block. Für H′ ≠ H sagt SVN darüber nichts. Aus VN1 bis VN4 folgt nur, an welchen übertragenen Spalten h_{H′}(α) Koeffizienten hat. |
| 5a. VN5: überall ε_H = 1, p_H = 6, kein Λ durch Q_* | trägt | Keine Korrektur. |
| 5b. VN5: S = Λ | trägt | Ein Nebenergebnis nennt SVN nicht: D_H = ∅, also d_H = 1. Jede H trägt nur den Block Q_*. |
| 5c. VN5: Quadrik durch acht Normalen gegen kubische Unisolvenz | trägt | Keine Korrektur. Die Projektivität wird nur auf den sechs Λ-Punkten benutzt, nicht auf Q_*. SVN macht das richtig. |
| 6. VN6: Restbeschreibung und fehlender Satz | Restbeschreibung vollständig; fehlender Satz richtig verortet, Formulierung zu verschränkt | Vorschlag in §6: „Im Typ j = 1, ε_H = 0, p_H = 6 auf allen vier H existiert eine endliche Stelle α mit 0 ≠ K₂(α) im Spann von höchstens zwei w_L, oder der Typ hat in (6, 4, 0) keine Realisierung.“ Den Ort des erwarteten Widerspruchs nicht in den Satz schreiben. |
| Rechenblock | keine Abweichung | VN1 und der VN2-Kern auf zufälligen Blockzerlegungen von ker tr. Quartikrang und Kerndimension für alle Spaltenmuster, mit Fernpunkt. Der Isomorphismus aus VN3 und das Doppelpaar aus VN4 in einem synthetischen Blockmodell. Die duale Quadrik und die Kubikschranke aus VN5. Gerechnet über GF(2⁴), GF(2⁸) und GF(2¹⁶), mit vier Gegenproben (Anhang). |

**hergeleitet (Prosa)** — Gesamturteil: In VN1 bis VN5 habe ich keinen Schlussfehler gefunden. Die Schritte tragen im übernommenen Rahmen (RS1 bis RS6, LR10, SD2 und SD §1.2 mit der Schnittformel aus OL §3, DQ C7 bis C13, kubische Unisolvenz, Einerblöcke auf Defektgeraden bei ρ = 3). Neu und tragend sind die Surjektivität für eine beliebige Gerade, der global eindeutige fehlende Block Q_*, der erweiterte Transfer mit Ŵ_H und die Typtabelle. Dazu kommen die Auswertung bei einem Doppelpaar und der Ausschluss des doppelpunktfreien Typs mit j = 2. Keiner dieser Schritte braucht eine Ausnahmegerade oder eine Defekt-Einheitsrelation. Die Restbeschreibung in VN6 deckt genau den Fall, den die Fallzerlegung übrig lässt. Den fehlenden Satz würde ich als Disjunktion aus kleiner Auswertung und Nichtrealisierung formulieren, ohne Ortsangabe. Ein Ausschluss des Tripels (6, 4, 0) folgt aus SVN nicht, und SVN behauptet ihn auch nicht.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `fac57ae65d9ef61d35b807d9b42fa9c26f3fadfd`. Gelesen: `CLAUDE.md` (Blob `1152cc52`), der Auftrag (Blob `7f66d447`), SVN ganz (Blob `d0e67050`), SD ganz (Blob `d13a057f`), GS ganz (Blob `442adcde`), RS ganz (Blob `c569d3fe`), LR ganz (Blob `dd41799f`), aus OS die Übersichtstabelle und das Gesamturteil (Blob `5d53e03e`).

**hergeleitet (Prosa)** — Offenlegung. LR habe ich ganz gelesen, verlangt waren nur Satz und Voraussetzungen. Benutzt habe ich aus LR nur §0, LR4 bis LR7 und LR10. OS hat keinen Abschnitt namens „Bilanz“. Als Bilanz habe ich das Gesamturteil unter der Tabelle gelesen. Durch einen Zeilenabruf habe ich von OS zusätzlich §0 und §1 gesehen; daraus benutze ich nichts, was nicht auch in der Tabelle steht. Um die Konventionen für Skripte zu sehen, habe ich die Dateinamen im Verzeichnis `claude/` aufgelistet und die Kopfkommentare (30 Zeilen) von `claudecode-a9-sd6-system.py` gelesen. Beides steht nicht auf der Leseliste, und keines von beiden geht in die Gegenlesung ein. In der Liste stand auch ein Dateiname der Form `pruefung-*`. Die Datei habe ich nicht geöffnet. Nicht geöffnet sind außerdem `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, DQ, OL, KK, ES und DB. Eingeblendet wurde mir außer dem Inhalt von `CLAUDE.md` und dem Sitzungsauftrag nichts aus dem Projekt, insbesondere kein Projektgedächtnis und kein Prüfvermerk.

**hergeleitet (Prosa)** — Kein Subagent, kein Fremdmodell. Ein Rechenblock. Der letzte vollständige Lauf dauerte 3,1 Sekunden; davor gab es kurze Läufe zur Fehlersuche im Skript. Alle Läufe zusammen blieben weit unter 30 Minuten.

## 1. Kontrollpunkt 1: VN1

**hergeleitet (Prosa)** — dim W_D = 8. Sei n ≠ 0 eine beliebige Linearform, also D = [ker n] eine beliebige projektive Gerade. Der Kern von π_n auf Γ²F³⊗F³ ist Γ²(ker n)⊗F³: Liegt der erste Faktor in ker n, so wegen der Symmetrie auch der zweite. Dieser Raum hat Dimension 3·3 = 9. Nach DQ C7 (übernommen) ist V genau der Kern der Diagonalkontraktion tr. Es gilt tr(Q²⊗g) = ⟨Q^[2], g⟩. Für 0 ≠ Q ∈ ker n ist Q^[2] ≠ 0 (**Charakteristik 2:** Frobeniusinjektivität). Also gibt es ein g mit tr(Q²⊗g) ≠ 0, und tr hat auf dem Neunerraum Rang eins. Damit dim W_D = 8. Der Spezialfall n = e₀ ist dim V∞ = 8.

**hergeleitet (Prosa)** — Surjektivität. Auf jedem Block gilt π₀A_n = π_n, denn für P²⊗g mit P₀ = 1 sind beide Seiten n(P)·P⊗g. Für v ∈ W_D folgt π₀A_n v = 0, also A_n v ∈ V∞ ∩ X_{P∉D}. Umgekehrt sei y aus diesem Schnitt. Setze v = Σ_{P∉D} n(P)^{−1} y_P. Dann liegt v in V, weil V die direkte Blocksumme ist, und π_n v = π₀ y = 0. Der Kern von A_n auf W_D ist X_D. Dabei ist X_D ⊆ W_D, weil P ∈ ker n für P ∈ D. SVN benutzt das stillschweigend. Also hat V∞ ∩ X_{P∉D}, der Kern von pr_D auf V∞, Dimension 8 − d_D, und pr_D: V∞ → X_D ist surjektiv. Benutzt werden nur V = ker tr, die direkte Blockzerlegung und P₀ = 1. Ob D eine Ω-Gerade ist, ob es Markierungen gibt und ob eine Ausnahmegerade existiert, spielt keine Rolle.

**hergeleitet (Prosa)** — Fernschnitt. Blöcke sind affine Punkte. Schnittpunkte von D mit anderen Geraden im Unendlichen tragen keinen Block und kommen im Argument nicht vor. Für die Ferngerade selbst ist X_D = 0 und die Aussage leer. Folgerung, die VN2 braucht: Für je zwei Blöcke P ≠ Q gibt es die Gerade PQ, und die Projektion V∞ → X_P ⊕ X_Q ist surjektiv.

**hergeleitet (Prosa)** — Die Schranke 1 ≤ j ≤ 2. D⁺ und W liegen in V∞ (die w_L sind Fernvektoren). dim D⁺ = 3 und dim W = 6 (RS2), also j ≥ 3 + 6 − 8 = 1. Da k ∈ D⁺ und k ∉ W (RS2: W ∩ Fk = 0), ist D⁺ ⊄ W, also j ≤ 2. Fk ⊕ W hat Dimension sieben, also Kodimension eins in V∞. **Urteil:** trägt.

**gerechnet (Programm)** — Teil (1). Zufällige direkte Zerlegungen von ker tr in Einer- und Zweierblöcke an affinen Punkten. Getestet wurden zufällige Geraden, die Ferngerade, Geraden durch einen oder zwei Blöcke und Geraden durch drei bis fünf Blöcke. In allen 400 Geraden über GF(2⁴), GF(2⁸) und GF(2¹⁶) gilt dim W_D = 8 und Rang pr_D = d_D. Gegenprobe ohne Spurbedingung: Γ²(ker n)⊗F³ hat Dimension 9, mit Spurbedingung 8.

## 2. Kontrollpunkt 2: VN2

**hergeleitet (Prosa)** — Erster Schritt. Weil K ∩ H = ∅, ist k_H = 0, also pr_H(Fk + W) = pr_H(W). Nach VN1 ist pr_H(V∞) = X_H. Weil Fk ⊕ W Kodimension eins in V∞ hat, hat pr_H(W) höchstens Kodimension eins in X_H. Jedes w_L hat höchstens eine H-Komponente, denn L trifft H einmal. Die Komponente ist nicht null genau dann, wenn L dort markiert. Auf H liegen nur Einerblöcke (DQ-Tabelle bei ρ = 3, übernommen wie in SD und OS). Defektgeraden sind unmarkiert, und es gibt keine Ausnahmegerade (e = 0). Also ist pr_H(W) die Summe der von Λ markierten Blöcke auf H, und ε_H ist die Zahl der unmarkierten Blöcke, ε_H ∈ {0, 1}.

**hergeleitet (Prosa)** — Zweiter Schritt. Seien P ≠ Q zwei Blöcke auf der Vereinigung der vier H ohne Λ-Markierung. Beide liegen außerhalb K. Also ist pr_{P,Q}(Fk + W) = 0, und pr_{P,Q}(V∞) ist höchstens eindimensional. Nach VN1, angewandt auf die Gerade PQ, ist diese Projektion surjektiv auf X_P ⊕ X_Q, Dimension zwei. Widerspruch. PQ ist im Allgemeinen keine Ω-Gerade. Genau deshalb braucht VN2 die Fassung von VN1 für beliebige Geraden. Folglich gibt es höchstens einen solchen Block Q_*, und jede H mit ε_H = 1 trägt ihn, geht also durch Q_*. **Urteil:** trägt.

**hergeleitet (Prosa)** — Bemerkung. Von P und Q benutzt der Schluss nur zweierlei: Sie liegen außerhalb K und tragen keine Λ-Markierung. Also gibt es im ganzen V außerhalb K höchstens einen Block ohne Λ-Markierung, nicht nur auf den Defektgeraden. Für SVN ist das nicht nötig.

**gerechnet (Programm)** — Teil (1), Zeile „VN2 pair“: Für zwei zufällige Einerblöcke hat pr_{P,Q} auf V∞ in allen 80 Fällen Rang zwei.

## 3. Kontrollpunkt 3: VN3

### 3.1 Der Isomorphismus

**hergeleitet (Prosa)** — Spalten. Für L ∉ D_H markiert L nicht auf H, also liegt w_L in X_{P∉H} und A_{n_H}^{−1}w_L ist definiert. Es gilt π_{n_H}(A^{−1}w_L) = π₀w_L = 0, also liegt die Spalte in W_H. Für L ∈ D_H ist die Spalte (w_L)_P mit P = L ∩ H, also ein Block auf H, und liegt ebenfalls in W_H. Unabhängigkeit: Aus einer Relation folgt nach Anwenden von A_n eine Relation der w_L mit L ∉ D_H, also sind deren Koeffizienten null. Die übrigen Spalten liegen in verschiedenen Blöcken. Die reine Tensorform Q_{H,L}²⊗ν_L folgt wie SD2 mit der Schnittformel Γ²(ker n_L) ∩ Γ²(ker n_H) = F·Q² (OL §3, übernommen über OS). Die Ergänzung bei ε_H = 1 ist der Block X_{Q_*}. Er liegt auf H, ist von allen D_H-Blöcken verschieden, und die Unabhängigkeit bleibt. Weil die Blöcke auf H genau die D_H-Blöcke und gegebenenfalls Q_* sind, gilt X_H ⊆ Ŵ_H.

**hergeleitet (Prosa)** — U_H ⊆ V. Das braucht SVN, sagt es aber nicht. Es gilt U_H = Γ²(ker n_H)⊗Fν_H. Für Q ∈ ker n_H ist tr(Q²⊗ν_H) = n_H(Q)² = 0. Für Q, R ∈ ker n_H ist tr((Q⊗R + R⊗Q)⊗ν_H) = 2·Σ Q_iR_iν_i = 0 (**Charakteristik 2**). Also ist U_H ⊆ ker tr = V, und wegen π_{n_H}U_H = 0 sogar U_H ⊆ W_H.

**hergeleitet (Prosa)** — Bild. A_n tötet X_H und schickt u_{H,L} auf w_L für L ∉ D_H. Also ist A_n(Ŵ_H) = ⟨w_L : L ∉ D_H⟩, und A_n(U_H ∩ Ŵ_H) ⊆ D⁺ ∩ W = J. Surjektivität: Sei y ∈ J, y = Σγ_L w_L. D⁺ liegt in X_K und verschwindet deshalb auf H. Die H-Komponente von y ist Σ_{L∈D_H} γ_L (w_L)_{L∩H}, und diese Summanden liegen in verschiedenen Blöcken. Also ist γ_L = 0 für L ∈ D_H. Nach C13 (übernommen) gibt es x ∈ U_H mit A_n x = y. Setze x′ = Σ_{L∉D_H} γ_L u_{H,L} ∈ Ŵ_H. Dann ist x − x′ ∈ W_H ∩ ker A_n = X_H ⊆ Ŵ_H, also x ∈ U_H ∩ Ŵ_H. Injektivität: A_n ist auf U_H injektiv (C13). Nebenbei folgt J = D⁺ ∩ ⟨w_L : L ∉ D_H⟩. **Urteil:** trägt.

**hergeleitet (Prosa)** — Wo die Ergänzung nötig ist. Der Schritt x − x′ ∈ X_H ⊆ Ŵ_H ist die einzige Stelle, an der ε_H eingeht. Ohne den Block X_{Q_*} hätte das Urbild eines J-Elements eine Q_*-Komponente außerhalb des Spanns, und die Surjektivität ginge verloren. Für SD3 mit „stets sieben Spalten und j = 2“ meint SVN genau das. Die Gegenprobe zeigt den Verlust (unten).

### 3.2 Der Quartikrang

**hergeleitet (Prosa)** — Sei φ die Projektion des letzten Faktors modulo Fν_H auf Γ²(ker n_H)⊗F³. Ihr Kern ist Γ²(ker n_H)⊗Fν_H = U_H, also ist ker(φ|Ŵ_H) = U_H ∩ Ŵ_H. Jede Spalte liegt in Q²⊗(Q^[2])^⊥ für ihren Punkt Q auf H. Dieser Raum ist zweidimensional und enthält Q²⊗ν_H, sein φ-Bild ist also eine Gerade (DQ C10, übernommen). Diese Bildgeraden für verschiedene Punkte sind die Auswertungsrichtungen binärer Quartiken, und je bis zu fünf davon sind unabhängig. Das φ-Bild einer Λ-Spalte ist nicht null, weil ν_L ∉ Fν_H (**Charakteristik 2:** Frobeniusinjektivität). Für die ergänzte Spalte gilt dasselbe, weil H unmarkiert ist, also G_{Q_*} ≠ Fν_H. Q_* ist ein affiner Block. Die Λ-Punkte dürfen im Unendlichen liegen, denn die Quartikaussage ist projektiv. Also ist der Rang min(5, p̂_H) und j = 6 + ε_H − min(5, p̂_H). **Urteil:** trägt, auch für den ergänzten Block.

### 3.3 Die Typtabelle

**hergeleitet (Prosa)** — An einem Punkt liegen höchstens zwei unabhängige Spalten, also p̂ ≥ ⌈(6 + ε)/2⌉. Bei ε = 0 und p̂ = 3, 4, 5, 6 ist j = 3, 2, 1, 1. Bei ε = 1 und p̂ = 4, 5, 6, 7 ist j = 3, 2, 2, 2. Der Wert j = 3 ist nach VN1 ausgeschlossen. Es bleiben genau die vier Zeilen von SVN. Zwischen p und p̂ gilt: p̂ = p + 1 genau dann, wenn keine der sechs Λ-Geraden durch Q_* geht. Eine Λ-Gerade durch Q_* liegt nicht in D_H, sonst wäre Q_* markiert. Die Zuordnung p ↔ p̂ in der Tabelle stimmt. **Urteil:** vollständig.

**hergeleitet (Prosa)** — Zwei Folgerungen, die SVN nur verstreut nennt: ε_H = 1 erzwingt j = 2. Und weil j global ist, gilt bei j = 1 auf allen vier H ε_H = 0 und p_H ∈ {5, 6}. Bei j = 2 ist jede H entweder vom Typ (ε = 0, p = 4) oder vom Typ ε = 1.

**gerechnet (Programm)** — Teil (2): Für alle Spaltenmuster (6 + ε Spalten, höchstens zwei je Punkt, ein Punkt im Unendlichen, ergänzte Spalte bei ε = 1) stimmen Rang und Kern mit min(5, p̂) und 6 + ε − min(5, p̂) überein, über allen drei Körpern. Die Aufzählung am Ende der Ausgabe gibt dieselben vier Zeilen und als einzige Ausschlüsse die beiden Fälle mit j = 3. Teil (3): Im synthetischen Blockmodell ist dim(U_H ∩ Ŵ_H) = dim J. A_n bildet den Schnitt injektiv in J ab, und alle Spalten sind reine Tensoren in W_H. Das gilt für neun Muster, darunter Q_* auf einem Λ-Punkt und ein Λ-Punkt im Unendlichen. Gegenproben: Ohne die ergänzte Spalte fällt (dim Schnitt, dim J) in drei der vier ε = 1-Muster auf (1, 2). Im Muster mit p = 4 bleibt es bei (2, 2), weil dort zwei Doppelpaare den Kern schon allein tragen. Mit A_n statt A_n^{−1} ist keine Spaltenfamilie mehr rein und in W_H.

## 4. Kontrollpunkt 4: VN4

### 4.1 Das Doppelpaar

**hergeleitet (Prosa)** — Zwei Spalten c₁, c₂ an einem Punkt Q haben proportionale, nichtnullige φ-Bilder. Es gibt also genau eine Relation β₁φ(c₁) + β₂φ(c₂) = 0, mit β₁β₂ ≠ 0. t = β₁c₁ + β₂c₂ ist nicht null, weil die Spalten unabhängig sind. t liegt in ker φ ∩ Ŵ_H = U_H ∩ Ŵ_H und in Q²⊗(Q^[2])^⊥, also in Q²⊗(Q^[2])^⊥ ∩ Γ²(ker n_H)⊗Fν_H = F·Q²⊗ν_H. A_n t ≠ 0, weil A_n auf U_H injektiv ist. Zwei tatsächliche Richtungen am selben Punkt gibt es ohnehin nicht, denn jeder Block auf H ist ein Einerblock und trägt genau eine Spalte (D_H-Markierung oder Q_*). Es bleiben zwei Paartypen. Beim Typ (übertragen, übertragen) mit L₁, L₂ ist Q = L₁ ∩ L₂ ∈ H und A_n t = β₁w_{L₁} + β₂w_{L₂}, beide Koeffizienten nicht null. Beim Typ (übertragen, tatsächlich) mit L ist A_n t = β₁w_L. Die tatsächliche Spalte ist dann die D_H-Markierung am Block Q oder der Block Q_*. **Urteil:** trägt.

**hergeleitet (Prosa)** — Kleine Korrektur an der Ergebniszeile von SVN. Dort heißt es „sobald … zwei übertragene Richtungen denselben Schnittpunkt besitzen (einschließlich der eventuell fehlenden tatsächlichen Blockrichtung)“. Gemeint sind zwei Spalten des erweiterten Transfers. Eine davon darf auch eine D_H-Markierung sein, nicht nur Q_*. VN4 selbst ist so formuliert.

### 4.2 Endlichkeit von α und die Fremdpfade

**hergeleitet (Prosa)** — Q liegt in ker n_H = ⟨a_H, b_H⟩. Schreibe Q = x₀a_H + y₀b_H. Homogen gilt h_H(x:y) = λ_H(xa_H + yb_H)²⊗ν_H, also t ∈ F^×·h_H(x₀:y₀). Die Identität A_{n_H}h_H = s_H K₂ gilt koeffizientenweise, also auch homogen. Damit ist A_n t ein nichtnulliges Vielfaches von K₂(x₀:y₀). Bei y₀ = 0 wäre t ∝ a_H²⊗ν_H ∝ z_H und A_n t ∝ k. A_n t liegt aber in W, und k ∉ W. Also ist y₀ ≠ 0, α = x₀/y₀ endlich, K₂(α) ≠ 0 und [αa_H + b_H] = Q.

**hergeleitet (Prosa)** — Für jede Defektgerade H′ liegt h_{H′}(α) in U_{H′}, und A_{n_{H′}}h_{H′}(α) = s_{H′}K₂(α) liegt in J. Nach dem Isomorphismus aus VN3 für H′ gibt es ein Urbild in U_{H′} ∩ Ŵ_{H′}. Weil A_{n_{H′}} auf U_{H′} injektiv ist, ist es h_{H′}(α). Eingang, den SVN nur als „gemeinsame Bedingung“ nennt: Alle vier Defektgeraden haben denselben Raum D⁺ und dasselbe K₂ = M(x)k (C13, übernommen). **Urteil:** trägt.

### 4.3 K₂(α) und die H-Blockanteile

**hergeleitet (Prosa)** — K₂(α) ist ein nichtnulliges Vielfaches von A_n t, liegt also im Spann der höchstens zwei w_L aus dem Doppelpaar mit L ∉ D_H, und in J. Diese L markieren nicht auf H. Ihre Markierungen liegen also außerhalb H, und zwei solche Geraden schneiden sich in Q ∈ H, nicht in einer Markierung. K₂(α) ist daher genau an drei oder sechs Markierungspunkten nicht null, und diese liegen in K. **Urteil:** trägt.

**hergeleitet (Prosa)** — Was SVN über die tatsächlichen H-Blockanteile der Pfade sagt: Außerhalb H′ ist h_{H′}(α) blockweise s_{H′}K₂(α)_P/n_{H′}(P), also auf denselben höchstens sechs Markierungspunkten getragen. Auf H′ können tatsächliche Blockanteile bleiben. Die stärkere Aussage, alle Fremdpfade lägen auf demselben kleinen Träger, wird ausdrücklich nicht behauptet. Für eine spätere Kopplung mit ES2 müssen diese Anteile eigens kontrolliert werden (SVN §2). Das ist alles richtig.

**hergeleitet (Prosa)** — Was SVN nicht sagt, was aber direkt folgt: Für die Gerade H mit dem Doppelpaar ist h_H(α) ein Vielfaches von t. Seine H-Blockanteile sind beim Paartyp (übertragen, übertragen) null. Beim Typ (übertragen, tatsächlich) sitzen sie auf genau dem einen Block Q und sind dort nicht null. Für H′ ≠ H folgt aus dem Isomorphismus nur eines: In der Entwicklung von h_{H′}(α) nach den Spalten von Ŵ_{H′} sind die Koeffizienten an den übertragenen Spalten die J-Koordinaten von s_{H′}K₂(α). Sie sind also höchstens an den zwei Geraden des Doppelpaars nicht null. Über die Koeffizienten an den tatsächlichen Spalten von H′ (D_{H′}-Markierungen und Q_*) sagen VN1 bis VN4 nichts.

**offen** — Ob die Quartikprojektion auf H′ diese tatsächlichen Anteile weiter einschränkt, etwa wenn höchstens fünf Punkte beteiligt sind, untersucht SVN nicht, und ich habe es nicht ausgeführt.

**gerechnet (Programm)** — Teil (3): In allen Mustern mit Doppelpaar ist t ein reiner Tensor Q²⊗ν_H in U_H ∩ Ŵ_H, und A_n t liegt im Spann der beteiligten w_L. Die H-Blockanteile von t sind beim Typ (übertragen, übertragen) null. Bei (Markierung, übertragen) und (Q_*, übertragen) sind sie nicht null. Keine Abweichung in 160 Doppelpaaren über drei Körpern. Das Modell hat nur eine Defektgerade und kein gemeinsames D⁺. Die Aussage über h_{H′}(α) für H′ ≠ H ist darin nicht getestet.

## 5. Kontrollpunkt 5: VN5

### 5.1 ε_H = 1, p_H = 6, kein Λ durch Q_*

**hergeleitet (Prosa)** — Ohne Doppelpaar fallen alle Tabellenzeilen mit Doppelpaaren weg. Bei j = 2 bleibt nur ε_H = 1, p̂_H = 7, also p_H = 6, und Q_* ist kein Λ-Schnittpunkt auf H. Das gilt für alle vier H. Nach VN2 gehen alle vier H durch Q_*. Ginge eine Λ-Gerade durch Q_*, so gingen fünf Ω-Geraden durch einen Punkt. Kubische Unisolvenz erlaubt höchstens vier (SD §0, übernommen). **Urteil:** trägt.

### 5.2 S = Λ

**hergeleitet (Prosa)** — Für sieben Spalten mit nichtnulligen φ-Bildern an sieben verschiedenen Punkten gilt die Lagrange-Formel aus SD §1.2. OS hat sie einschließlich des Faktors a_L nachgerechnet. Sie unterscheidet nicht, ob eine Spalte übertragen oder tatsächlich ist. Also sind alle sieben Koordinatenfunktionale des Kerns nicht null und projektiv paarweise verschieden. Für L ∉ D_H ist die Kernkoordinate an u_{H,L} gleich der w_L-Koordinate des Bildes in J (VN3). Für L ∈ D_H ist die w_L-Koordinate auf J null (§3.1). Also D_H = Λ ∖ S für jede H. Ein L ∉ S läge in allen D_H und markierte auf allen vier H. Die vier H schneiden sich paarweise nur in Q_*, und L geht nicht durch Q_*. Also wären die vier Markierungen verschieden, L hat aber genau drei. Folglich S = Λ. **Urteil:** trägt.

**hergeleitet (Prosa)** — Nebenergebnis, das SVN nicht ausspricht: D_H = ∅, also d_H = |D_H| + ε_H = 1. Jede H trägt nur den Block Q_*. Für den Widerspruch braucht man das nicht.

### 5.3 Die Quadrik

**hergeleitet (Prosa)** — Projektivität. Nach Körpererweiterung und Wahl eines affinen Parameters ohne Fernpunkt unter den sieben Punkten ist die Zeile der Spalte c im Kern proportional zu (1, t_c). Die Abbildung π_H: H → P(J*), Punkt ↦ Richtung des Koordinatenfunktionals, ist also eine projektive Bijektion. Für L ∈ Λ ist π_H(L ∩ H) die Richtung des w_L-Funktionals auf J, und dieselbe Richtung liefert π_{H′}(L ∩ H′). Also bildet σ = π_{H′}^{−1}∘π_H die sechs Punkte L ∩ H auf L ∩ H′ ab. Die Spalte zu Q_* wird nicht benutzt. Ihre Koordinate ist ein tatsächlicher Blockkoeffizient. Die Kernelemente zu H und H′ mit gleichem A-Bild müssen dort nicht denselben Koeffizienten haben. SVN benutzt sie zu Recht nicht.

**hergeleitet (Prosa)** — Quadrik. f_H(n) = n_H × n ist die lineare Abbildung, die einer Normalen n den Schnittpunkt ihrer Geraden mit H zuordnet (**Charakteristik 2:** ohne Vorzeichen). Sie hat Rang zwei und Kern Fn_H. S stelle σ linear dar. q(n) = det(S f_H(n), f_{H′}(n)) ist eine homogene Quadrik. Sie verschwindet an den sechs n_L und an n_H, n_{H′}, weil dort ein Argument null ist. Wäre q das Nullpolynom, so wären S f_H und f_{H′} über dem algebraischen Abschluss überall proportional. Dann wären sie proportional, und ihre Kerne wären gleich (SD §1.3), also H = H′. Die acht Normalen sind verschiedene Ω-Normalen. Bei kubischer Unisolvenz ist die Auswertung an den zehn Normalen ein Isomorphismus auf dem zehndimensionalen Raum der ternären Kubiken. Kubiken, die an acht davon verschwinden, bilden also einen zweidimensionalen Raum. q·ℓ für die drei Linearformen ℓ gibt aber drei unabhängige solche Kubiken. Widerspruch. Die Unisolvenz bleibt bei Körpererweiterung erhalten, denn sie ist eine Rangaussage. **Urteil:** trägt.

**gerechnet (Programm)** — Teil (4): Für zufällige H, H′, eine zufällige Projektivität σ und sechs Geraden L mit σ(L ∩ H) = L ∩ H′ ist die interpolierte Quadrik nicht null. Sie verschwindet an allen acht Normalen, und deren Kubikauswertungsmatrix hat Rang höchstens sieben. Keine Abweichung in 80 Fällen. Gegenprobe: Acht zufällige Punkte haben über GF(2⁸) und GF(2¹⁶) stets Rang acht, über GF(2⁴) in 13 von 15 Fällen. Die beiden Ausnahmen sind zufällige Lagen über einem kleinen Körper.

## 6. Kontrollpunkt 6: VN6

**hergeleitet (Prosa)** — Vollständigkeit der Fallzerlegung. j ∈ {1, 2} nach VN1. Mit Doppelpaar auf wenigstens einer H greift VN4. Ohne Doppelpaar und mit j = 2 greift VN5. Übrig bleibt j = 1 ohne Doppelpaar. Nach §3.3 heißt das ε_H = 0 und p_H = 6 auf allen vier H. Der eindimensionale Kern an sechs verschiedenen Punkten hat alle sechs Koordinaten nicht null, denn je fünf Auswertungsrichtungen sind unabhängig. D_H = Λ ∖ S folgt wie in §5.2 und ist für alle H dieselbe Menge D, mit d_H = |D|. S ≠ ∅ folgt aus j = 1, also |D| ≤ 5. Für L ∈ D liegen die vier Punkte L ∩ H_i auf höchstens drei Markierungen. Die Restbeschreibung von SVN enthält genau diese Bedingungen und lässt keinen Fall aus. Die leere Unterklasse D = ∅ ist richtig als einfachster, nicht einziger Rest gekennzeichnet. **Urteil:** vollständig.

**hergeleitet (Prosa)** — Nicht kontrolliert habe ich, wie verlangt, den Absatz über die Liftkoordinaten (RS1, KK §1.1, der Liftfaktor l_H(P) ≠ 0 nach FE). Die Restbeschreibung hängt nicht von ihm ab. SVN zieht daraus keine Einschränkung, nur die Feststellung, dass er D = ∅ nicht erzwingt.

**hergeleitet (Prosa)** — Der fehlende Satz. SVN formuliert ihn als dreigliedrige Alternative. (a) Bei j = 1 tritt auf einer H ein Doppelpaar auf. (b) Die vier Quartikkerne können nicht dieselbe Gerade J darstellen und zugleich die vier Defektpfade mit demselben k erfüllen. (c) Anderweitig folgt eine kleine gemeinsame K₂-Auswertung. Glied (a) widerspricht der Fallannahme und heißt nur: Der Rest kommt nicht vor. Glied (b) heißt dasselbe, nennt aber zusätzlich einen vermuteten Ort des Widerspruchs. Glied (c) ist das eigentliche Ziel. Richtig verortet ist das alles, denn es geht genau um den Rest aus VN6. Sauberer wäre die Fassung:

> **Fehlender Satz.** Unter den übernommenen Eingängen für (6, 4, 0) bei ρ = 3 gilt: Im Typ j = 1, ε_H = 0, p_H = 6 auf allen vier Defektgeraden existiert eine endliche Stelle α mit 0 ≠ K₂(α) im Spann von höchstens zwei w_L, oder dieser Typ hat keine Realisierung.

**hergeleitet (Prosa)** — Den Ort des erwarteten Widerspruchs (gemeinsames J, Defektpfade) würde ich wie in OS Kontrollpunkt 5 als Hinweis führen, nicht im Satz. Als kleinster Prüffall ist D = ∅ richtig benannt. Die beiden Begründungen in SVN, warum der Schluss aus VN5 hier nicht greift, stimmen. Ein eindimensionaler Kern hat nur eine projektive Koordinatenrichtung, also gibt es keine Projektivität. Und J ist ein einzelner Punkt in P(D⁺), der nicht auf der Parameterkonik liegen muss. Bei D = ∅ wäre selbst ein Konikpunkt auf allen sechs w_L getragen, denn S = Λ. **Urteil:** fehlender Satz richtig verortet, Formulierung zu verschränkt.

**offen** — Der Rest VN6 ist nicht ausgeschlossen. SVN behauptet das richtig nicht, und die Abbruchregel ist eingehalten.

## 7. Rechenblock

**gerechnet (Programm)** — Ein Skript in reinem Python 3 mit eigener Arithmetik über GF(2^k), k = 4, 8, 16 (primitive Polynome x⁴+x+1, x⁸+x⁴+x³+x²+1, x¹⁶+x¹²+x³+x+1). Tensoren liegen in F³⊗F³⊗F³ (27 Koordinaten), P²⊗g = P⊗P⊗g, tr(T) = Σ_i T_{iii}. Teil (1): VN1 und der VN2-Kern auf zufälligen direkten Zerlegungen von ker tr. Teil (2): Quartikrang und Kern für alle Spaltenmuster. Teil (3): synthetisches Blockmodell. Es hat eine Gerade H und sechs Geraden durch zwei Tripelpunkte (Zweierblöcke mit drei Markierungen). Markierungen auf H sind Einerblöcke, dazu bei ε = 1 der Block Q_*, und das Modell wird zu Dimension 17 aufgefüllt. Die w_L werden als f_L²⊗ν_L gebildet (f_L Fernpunkt von L), D⁺ := A_{n_H}U_H und J := D⁺ ∩ W. Teil (4): duale Quadrik und Kubikrang. Die Gegenproben sind die ohne Spurbedingung, ohne ergänzte Spalte, mit A statt A^{−1} und mit acht zufälligen Punkten.

**hergeleitet (Prosa)** — Reichweite. Das Blockmodell erfüllt weder SC/FE noch ein gemeinsames D⁺ für vier Defektgeraden. Es kontrolliert nur die linearen Schritte von VN3 und VN4 für eine Gerade. VN2 als Ganzes, VN5 bis auf die Quadrik und VN6 sind nicht gerechnet. Laufzeit des letzten Laufs 3,1 Sekunden, Startwert 640. Keine Abweichung.

## Anhang A: Lauf und benötigte Dateien

**gerechnet (Programm)** — Das Skript braucht keine weitere Datei, weder aus dem Repo noch von außen. Nur die Standardbibliothek von Python 3 wird benutzt (`random`, `sys`, `time`, `itertools`); getestet mit Python 3.13. Zum Nachrechnen den Code aus Anhang B als `check_640.py` speichern und mit `python3 check_640.py 640` starten. Das Argument ist der Startwert des Zufallsgenerators; mit 640 entsteht genau die Ausgabe in Anhang C.

## Anhang B: Code

```python
#!/usr/bin/env python3
# Checks for the counter-reading of chatgpt-a9-sechs-vier-null.md (characteristic 2, rho = 3).
# Linear algebra only. Operators T, N and the SC/FE structure are NOT modelled; no
# configuration of the triple (6,4,0) is realised.
#   (1) VN1: dim W_D = 8 and pr_D : V_inf -> X_D onto, for arbitrary lines D (through 0, 1, 2,
#       3 blocks, line at infinity); VN2 core: pr_{P,Q} : V_inf -> X_P + X_Q onto.
#   (2) VN3: quartic rank min(5, p^) and kernel 6+eps-min(5,p^) for all column patterns on H,
#       with one intersection point at infinity and with the added block; table enumeration.
#   (3) VN3/VN4 in a synthetic block model (one line H, six lines with two triple points,
#       D+ := A_{n_H} U_H, J := D+ cap W; no common D+ for four lines, no SC/FE):
#       A_{n_H}: U_H cap W^_H -> J iso, pure tensor t of a double pair, A t in span of <= 2 w_L,
#       H-block part of t nonzero iff the pair contains an actual direction.
#   (4) VN5: dual quadric through 6 Lambda normals and n_H, n_H' is nonzero; 8 points on a
#       conic give rank <= 7 on ternary cubics.
# Counter-checks: no trace condition, no added block, A instead of A^{-1}, random 8 points.
import random, sys, time, itertools

T0 = time.time()
POLY = {4: 0b10011, 8: 0x11D, 16: 0x1100B}

class GF:
    def __init__(s, k):
        s.k = k; s.q = 1 << k; s.exp = [0] * (2 * s.q); s.log = [0] * s.q
        x = 1
        for i in range(s.q - 1):
            s.exp[i] = x; s.log[x] = i
            x <<= 1
            if x & s.q: x ^= POLY[k]
        for i in range(s.q - 1, 2 * s.q): s.exp[i] = s.exp[i - (s.q - 1)]
        assert len(set(s.exp[:s.q - 1])) == s.q - 1   # primitive
    def mul(s, a, b):
        return 0 if a == 0 or b == 0 else s.exp[s.log[a] + s.log[b]]
    def inv(s, a):
        assert a; return s.exp[(s.q - 1) - s.log[a]]
    def rnd(s): return random.randrange(s.q)
    def rndnz(s): return random.randrange(1, s.q)

def rref(F, M):
    M = [r[:] for r in M]; piv = []; r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c]); M[r] = [F.mul(iv, v) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [a ^ F.mul(f, b) for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M[:r], piv

def rank(F, M): return len(rref(F, M)[0]) if M else 0

def nullspace(F, M, n):
    # right kernel of M (rows of length n)
    if not M: return [[int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(F, M); free = [c for c in range(n) if c not in piv]; out = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = R[i][f]
        out.append(v)
    return out

def dot(F, a, b):
    s = 0
    for x, y in zip(a, b): s ^= F.mul(x, y)
    return s

def sq(F, v): return [F.mul(x, x) for x in v]

def cross(F, a, b):  # char 2: no signs
    return [F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]), F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0])]

def tens(F, P, Q, g):  # P (x) Q (x) g as 27-vector, index 9i+3j+l
    return [F.mul(F.mul(P[i], Q[j]), g[l]) for i in range(3) for j in range(3) for l in range(3)]

def sym2(F, P, Q, g):  # (P(x)Q + Q(x)P) (x) g
    return [a ^ b for a, b in zip(tens(F, P, Q, g), tens(F, Q, P, g))]

def lin(F, coeffs, vecs):
    out = [0] * len(vecs[0])
    for c, v in zip(coeffs, vecs):
        if c:
            for i, x in enumerate(v): out[i] ^= F.mul(c, x)
    return out

def trace_row(): return [1 if (i == j == l) else 0 for i in range(3) for j in range(3) for l in range(3)]

def pi_rows(F, n):  # contraction of first factor with n: 9 linear functionals on 27-space
    rows = []
    for j in range(3):
        for l in range(3):
            r = [0] * 27
            for i in range(3): r[9 * i + 3 * j + l] = n[i]
            rows.append(r)
    return rows

def sym_rows():  # T_ijl = T_jil
    rows = []
    for i in range(3):
        for j in range(i + 1, 3):
            for l in range(3):
                r = [0] * 27; r[9 * i + 3 * j + l] = 1; r[9 * j + 3 * i + l] = 1; rows.append(r)
    return rows

def kernel_basis_3(F, n):  # basis of ker n in F^3
    return nullspace(F, [n], 3)

def perp(F, v): return nullspace(F, [v], 3)  # (v)^perp in F^3

def affine_point_on(F, n):  # random affine point P (P0 = 1) with n(P) = 0, or None
    e, f = kernel_basis_3(F, n)
    for _ in range(100):
        x, y = F.rnd(), F.rnd()
        P = [F.mul(x, a) ^ F.mul(y, b) for a, b in zip(e, f)]
        if P[0]: iv = F.inv(P[0]); return [F.mul(iv, c) for c in P]
    return None

def normalize(F, P):
    if P[0]: iv = F.inv(P[0]); return [F.mul(iv, c) for c in P]
    for c in P:
        if c: iv = F.inv(c); return [F.mul(iv, x) for x in P]

# ------------------------------------------------------------------ block spaces
class Blocks:
    """V = direct sum of blocks X_P = P^2 (x) G_P, given by a list of (P, [g...])."""
    def __init__(s, F, blocks):
        s.F = F; s.blocks = blocks; s.vecs = []; s.owner = []
        for bi, (P, G) in enumerate(blocks):
            for g in G:
                s.vecs.append(tens(F, P, P, g)); s.owner.append(bi)
        s.dim = len(s.vecs)
    def is_direct_kertr(s):
        F = s.F
        ok_tr = all(dot(F, trace_row(), v) == 0 for v in s.vecs)
        return ok_tr, rank(F, s.vecs)
    def coords(s, t):  # block coordinates of a tensor t in V (solve)
        F = s.F; n = s.dim
        M = [[s.vecs[c][r] for c in range(n)] + [t[r]] for r in range(27)]
        R, piv = rref(F, M)
        assert n not in piv, "tensor not in V"
        x = [0] * n
        for i, c in enumerate(piv): x[c] = R[i][n]
        return x
    def tensor(s, x): return lin(s.F, x, s.vecs)
    def A(s, n, x):  # A_n blockwise
        F = s.F
        return [F.mul(dot(F, n, s.blocks[s.owner[c]][0]), x[c]) for c in range(s.dim)]
    def Vinf(s):  # basis of ker pi_0 in block coordinates
        F = s.F; e0 = [1, 0, 0]
        rows = [[dot(F, r, s.vecs[c]) for c in range(s.dim)] for r in pi_rows(F, e0)]
        return nullspace(F, rows, s.dim)
    def W_D(s, n):
        F = s.F
        rows = [[dot(F, r, s.vecs[c]) for c in range(s.dim)] for r in pi_rows(F, n)]
        return nullspace(F, rows, s.dim)
    def cols_on(s, n):
        return [c for c in range(s.dim) if dot(s.F, n, s.blocks[s.owner[c]][0]) == 0]

def random_blocks(F, npts=None):
    """random direct decomposition of ker tr: Einer- and Zweierblocks at random affine points"""
    while True:
        blocks = []; d = 0
        while d < 17:
            P = [1, F.rnd(), F.rnd()]
            G = perp(F, sq(F, P))
            if d <= 15 and random.random() < 0.3:
                blocks.append((P, G)); d += 2
            else:
                g = lin(F, [F.rndnz(), F.rnd()], G); blocks.append((P, [g])); d += 1
        B = Blocks(F, blocks)
        ok, r = B.is_direct_kertr()
        if ok and r == 17: return B

def test_VN1(F, trials):
    bad = 0; cnt = 0; kinds = {}
    for _ in range(trials):
        B = random_blocks(F)
        Vi = B.Vinf()
        assert len(Vi) == 8
        pts = [b[0] for b in B.blocks]
        lines = []
        lines.append(("random", [F.rnd(), F.rnd(), F.rnd()]))
        lines.append(("infinity", [1, 0, 0]))
        P1, P2 = random.sample(pts, 2)
        lines.append(("two blocks", cross(F, P1, P2)))
        lines.append(("one block", cross(F, random.choice(pts), [F.rnd(), F.rnd(), F.rnd()])))
        for kind, n in lines:
            if not any(n): continue
            W = B.W_D(n); cols = B.cols_on(n)
            # rank of pr_D on V_inf
            pr = [[v[c] for c in cols] for v in Vi]
            r = rank(F, pr) if cols else 0
            ok = (len(W) == 8) and (r == len(cols))
            kinds.setdefault(kind, [0, 0]); kinds[kind][0] += 1; kinds[kind][1] += (not ok)
            bad += (not ok); cnt += 1
        # VN2 core: two Einerblocks P != Q, pr_{P,Q} on V_inf has rank 2
        ein = [i for i, b in enumerate(B.blocks) if len(b[1]) == 1]
        i, j = random.sample(ein, 2)
        cols = [c for c in range(B.dim) if B.owner[c] in (i, j)]
        r = rank(F, [[v[c] for c in cols] for v in Vi])
        kinds.setdefault("VN2 pair", [0, 0]); kinds["VN2 pair"][0] += 1; kinds["VN2 pair"][1] += (r != 2)
        bad += (r != 2)
    return bad, cnt, kinds

def test_VN1_three_on_line(F, trials):
    # blocks with three or four points on one line D (as for a defect line with several blocks)
    bad = 0
    for _ in range(trials):
        while True:
            n = [F.rnd(), F.rndnz(), F.rnd()]
            blocks = []; d = 0
            for _ in range(random.choice([3, 4, 5])):
                P = affine_point_on(F, n); G = perp(F, sq(F, P))
                blocks.append((P, [lin(F, [F.rndnz(), F.rnd()], G)])); d += 1
            while d < 17:
                P = [1, F.rnd(), F.rnd()]; G = perp(F, sq(F, P))
                if d <= 15 and random.random() < 0.3: blocks.append((P, G)); d += 2
                else: blocks.append((P, [lin(F, [F.rndnz(), F.rnd()], G)])); d += 1
            B = Blocks(F, blocks); ok, r = B.is_direct_kertr()
            if ok and r == 17: break
        Vi = B.Vinf(); cols = B.cols_on(n)
        r = rank(F, [[v[c] for c in cols] for v in Vi])
        bad += (len(B.W_D(n)) != 8) or (r != len(cols))
    return bad

def control_VN1_no_trace(F):
    # dimension of Gamma^2(ker n) (x) F^3 without the trace condition: 9, with it: 8
    n = [F.rnd(), F.rndnz(), F.rnd()]
    rows = pi_rows(F, n) + sym_rows()
    d9 = len(nullspace(F, rows, 27)); d8 = len(nullspace(F, rows + [trace_row()], 27))
    return d9, d8

# ------------------------------------------------------------------ quartic rank (VN3)
def H_setup(F):
    while True:
        nH = [F.rnd(), F.rndnz(), F.rndnz()]
        e, f = kernel_basis_3(F, nH)
        if any(nH[1:]): return nH, e, f

def phi_matrix(F, nuH):
    # 2x3 matrix M with kernel F nu_H
    rows = nullspace(F, [nuH], 3)  # vectors orthogonal to nu_H? we need M with M nu_H = 0
    return rows                    # each row r satisfies r . nu_H = 0, two independent rows

def phi(F, M, t):
    out = []
    for i in range(3):
        for j in range(3):
            blk = t[9 * i + 3 * j: 9 * i + 3 * j + 3]
            out += [dot(F, r, blk) for r in M]
    return out

def point_on_H(F, e, f, inf_dir=None):
    x, y = F.rnd(), F.rnd()
    return [F.mul(x, a) ^ F.mul(y, b) for a, b in zip(e, f)]

def test_quartic(F, trials):
    """all patterns: 6+eps columns, multiplicities <= 2 per point, one point may lie at infinity.
       compare rank of phi with min(5, p^) and kernel with 6+eps-min(5,p^)."""
    rows = []; bad = 0
    for eps in (0, 1):
        ncol = 6 + eps
        for p in range((ncol + 1) // 2, ncol + 1):
            ndouble = ncol - p
            if ndouble > p: continue
            for _ in range(trials):
                nH, e, f = H_setup(F); nuH = sq(F, nH); M = phi_matrix(F, nuH)
                pts = []
                while len(pts) < p:
                    Q = point_on_H(F, e, f)
                    if not any(Q): continue
                    Q = normalize(F, Q)
                    if Q not in pts: pts.append(Q)
                # make one point the point at infinity of H (P0 = 0)
                inf = normalize(F, cross(F, nH, [1, 0, 0]))
                if inf not in pts: pts[0] = inf
                cols = []
                for i, Q in enumerate(pts):
                    G = perp(F, sq(F, Q))
                    mult = 2 if i < ndouble else 1
                    gs = []
                    while len(gs) < mult:
                        g = lin(F, [F.rnd(), F.rnd()], G)
                        if rank(F, [g, nuH]) == 2 and rank(F, gs + [g]) == len(gs) + 1: gs.append(g)
                    for g in gs: cols.append(tens(F, Q, Q, g))
                assert rank(F, cols) == ncol
                pc = [phi(F, M, c) for c in cols]
                r = rank(F, pc); ker = ncol - r
                exp_r = min(5, p)
                ok = (r == exp_r) and (ker == ncol - exp_r)
                bad += (not ok)
            jval = ncol - min(5, p)
            rows.append((eps, p, ndouble, jval))
    return bad, rows

# ------------------------------------------------------------------ synthetic block model (VN3/VN4)
def synthetic(F, eps, pattern, qstar_on_lambda=False, fern=False):
    """
    H: defect line. Six lines L_0..L_5. pattern: list of groups of L-indices sharing a point on H.
    D_H: first index of each group may be 'marked' (marks q on H) according to DH set.
    Returns dict with blocks and data, or None if a random choice failed.
    """
    nH, e, f = H_setup(F); nuH = sq(F, nH)
    inf = normalize(F, cross(F, nH, [1, 0, 0]))
    # points q on H for the groups
    qs = []
    for gi in range(len(pattern["groups"])):
        while True:
            Q = normalize(F, point_on_H(F, e, f)) if any(point_on_H(F, e, f)) else None
            if Q is None: continue
            if gi == 0 and fern: Q = inf
            if Q[0] == 0 and not (gi == 0 and fern): continue
            if Q not in qs: qs.append(Q); break
    qL = [None] * 6
    for gi, grp in enumerate(pattern["groups"]):
        for L in grp: qL[L] = qs[gi]
    DH = pattern["DH"]
    # two triple points T1, T2 off H; the lines of each triple pass through it (Zweierblock with
    # three markings in two dimensions); the lines are fixed by q_L and their triple point
    marks = {L: [] for L in range(6)}
    blocks = []
    nL = [None] * 6
    for trip in pattern["triples"]:
        T = [1, F.rnd(), F.rnd()]
        if dot(F, nH, T) == 0: return None
        for L in trip:
            n = cross(F, qL[L], T)
            if not any(n): return None
            nL[L] = n
            marks[L].append(T)
        blocks.append((T, perp(F, sq(F, T))))
    for L in range(6):
        if rank(F, [nL[L], nH]) < 2 or any(rank(F, [nL[L], nL[M]]) < 2 for M in range(L)): return None
    for L in DH:
        if qL[L][0] == 0: return None
        marks[L].append(qL[L]); blocks.append((qL[L], [sq(F, nL[L])]))
    for L in range(6):
        while len(marks[L]) < 3:
            P = affine_point_on(F, nL[L])
            if P is None or dot(F, nH, P) == 0 or P in marks[L]: continue
            marks[L].append(P); blocks.append((P, [sq(F, nL[L])]))
    qstar = None
    if eps:
        if qstar_on_lambda:
            cand = [L for L in range(6) if L not in DH and qL[L][0] != 0]
            if not cand: return None
            qstar = qL[cand[0]]
        else:
            while True:
                qstar = affine_point_on(F, nH)
                if qstar not in qs: break
        G = perp(F, sq(F, qstar)); g = lin(F, [F.rndnz(), F.rndnz()], G)
        if rank(F, [g, nuH]) < 2: return None
        blocks.append((qstar, [g]))
    d = sum(len(b[1]) for b in blocks)
    while d < 17:
        P = [1, F.rnd(), F.rnd()]
        if dot(F, nH, P) == 0: continue
        G = perp(F, sq(F, P)); blocks.append((P, [lin(F, [F.rndnz(), F.rnd()], G)])); d += 1
    if d != 17: return None
    B = Blocks(F, blocks)
    ok, r = B.is_direct_kertr()
    if not ok or r != 17: return None
    # far vectors w_L = f_L^2 (x) nu_L, f_L the point at infinity of L, in block coordinates
    w = []
    for L in range(6):
        fL = cross(F, nL[L], [1, 0, 0])
        w.append(B.coords(tens(F, fL, fL, sq(F, nL[L]))))
    return dict(B=B, nH=nH, nuH=nuH, e=e, f=f, nL=nL, qL=qL, DH=DH, w=w, qstar=qstar, eps=eps)

def analyse(F, S, use_inverse=True, add_block=True):
    B = S["B"]; nH = S["nH"]; nuH = S["nuH"]; w = S["w"]; DH = S["DH"]
    # support checks for w_L: exactly at its markings, nonzero, w_L in V_inf
    Vi = B.Vinf()
    inv = {}
    cols = []; colinfo = []
    for L in range(6):
        if L in DH:
            x = [w[L][c] if B.owner[c] in [i for i, b in enumerate(B.blocks) if b[0] == S["qL"][L]] else 0 for c in range(B.dim)]
            cols.append(x); colinfo.append(("mark", L))
        else:
            if use_inverse:
                x = [F.mul(F.inv(dot(F, nH, B.blocks[B.owner[c]][0])), w[L][c]) if w[L][c] else 0 for c in range(B.dim)]
            else:
                x = B.A(nH, w[L])
            cols.append(x); colinfo.append(("trans", L))
    if S["eps"] and add_block:
        bi = [i for i, b in enumerate(B.blocks) if b[0] == S["qstar"]][-1]
        x = [1 if B.owner[c] == bi else 0 for c in range(B.dim)]
        cols.append(x); colinfo.append(("added", None))
    res = {}
    # columns are pure tensors Q^2 (x) nu_L ?
    pure = True
    for x, (kind, L) in zip(cols, colinfo):
        t = B.tensor(x)
        if kind == "added": continue
        Q = S["qL"][L]
        ref = tens(F, Q, Q, sq(F, S["nL"][L]))
        pure &= rank(F, [t, ref]) == 1
    res["pure"] = pure
    # W_H membership
    WH = B.W_D(nH)
    res["inWH"] = all(rank(F, WH + [x]) == len(WH) for x in cols)
    # U_H basis in block coordinates
    e, f = S["e"], S["f"]
    Ut = [tens(F, e, e, nuH), sym2(F, e, f, nuH), tens(F, f, f, nuH)]
    U = [B.coords(t) for t in Ut]
    # U_H cap W^_H (in block coordinates)
    n = B.dim
    M = [[x[r] for x in cols] + [u[r] for u in U] for r in range(n)]
    ns = nullspace(F, M, len(cols) + 3)
    inter = [lin(F, v[:len(cols)], cols) for v in ns]
    di = rank(F, inter) if inter else 0
    # J = A U_H cap W
    AU = [B.A(nH, u) for u in U]
    Wsp = w
    M2 = [[x[r] for x in AU] + [y[r] for y in Wsp] for r in range(n)]
    ns2 = nullspace(F, M2, 3 + 6)
    J = [lin(F, v[:3], AU) for v in ns2]
    dj = rank(F, J) if J else 0
    # A maps intersection into J, injective
    Ainter = [B.A(nH, x) for x in inter]
    inJ = all(rank(F, J + [y]) == dj for y in Ainter) if J else all(not any(y) for y in Ainter)
    res["dim_inter"] = di; res["dim_J"] = dj; res["A_into_J"] = inJ
    res["A_inj"] = (rank(F, Ainter) if Ainter else 0) == di
    # quartic rank
    Mphi = phi_matrix(F, nuH)
    pc = [phi(F, Mphi, B.tensor(x)) for x in cols]
    res["phi_rank"] = rank(F, pc); res["ncols"] = len(cols)
    pts = set()
    for (kind, L) in colinfo:
        pts.add(tuple(S["qstar"]) if kind == "added" else tuple(S["qL"][L]))
    res["p_hat"] = len(pts)
    # VN4: for each double pair, t pure tensor Q^2 (x) nu_H, A t in span of <= 2 w_L, t in inter
    vn4 = []
    groups = {}
    for idx, (kind, L) in enumerate(colinfo):
        Q = tuple(S["qstar"]) if kind == "added" else tuple(S["qL"][L])
        groups.setdefault(Q, []).append(idx)
    for Q, idxs in groups.items():
        if len(idxs) != 2: continue
        a, b = idxs
        rel = nullspace(F, [[pc[a][r], pc[b][r]] for r in range(len(pc[a]))], 2)
        if len(rel) != 1: vn4.append(False); continue
        t = lin(F, rel[0], [cols[a], cols[b]])
        tt = B.tensor(t)
        ok = any(t) and rank(F, [tt, tens(F, list(Q), list(Q), nuH)]) == 1
        ok &= rank(F, inter + [t]) == di
        At = B.A(nH, t)
        Ls = [colinfo[i][1] for i in (a, b) if colinfo[i][0] == "trans"]
        ok &= any(At) and rank(F, [w[L] for L in Ls] + [At]) == len(Ls)
        Hcols = B.cols_on(nH)
        hpart = any(t[c] for c in Hcols)
        kinds = tuple(sorted(colinfo[i][0] for i in (a, b)))
        # expected: H-block part nonzero iff one column is an actual direction (mark / added)
        ok &= hpart == (kinds != ("trans", "trans"))
        res.setdefault("pairkinds", set()).add((kinds, hpart))
        vn4.append(ok)
    res["vn4"] = vn4
    return res

PATTERNS = {
    # groups: Lambda lines sharing a point on H; DH: Lambda lines marking on H; triples: concurrent lines
    "eps0 p6": dict(groups=[[0], [1], [2], [3], [4], [5]], DH=[0, 2], triples=[(0, 1, 2), (3, 4, 5)]),
    "eps0 p5": dict(groups=[[0, 1], [2], [3], [4], [5]], DH=[2], triples=[(0, 2, 3), (1, 4, 5)]),
    "eps0 p4": dict(groups=[[0, 1], [2, 3], [4], [5]], DH=[4], triples=[(0, 2, 4), (1, 3, 5)]),
    "eps0 p5 mark in pair": dict(groups=[[0, 1], [2], [3], [4], [5]], DH=[0], triples=[(0, 2, 3), (1, 4, 5)]),
    "eps1 p6 new (p^7)": dict(groups=[[0], [1], [2], [3], [4], [5]], DH=[0], triples=[(0, 1, 2), (3, 4, 5)]),
    "eps1 p6 Q* on Lambda (p^6)": dict(groups=[[0], [1], [2], [3], [4], [5]], DH=[0], triples=[(0, 1, 2), (3, 4, 5)]),
    "eps1 p5 new (p^6)": dict(groups=[[0, 1], [2], [3], [4], [5]], DH=[2], triples=[(0, 2, 3), (1, 4, 5)]),
    "eps1 p4 new (p^5)": dict(groups=[[0, 1], [2, 3], [4], [5]], DH=[4], triples=[(0, 2, 4), (1, 3, 5)]),
    "eps0 p6 Fern": dict(groups=[[0], [1], [2], [3], [4], [5]], DH=[2], triples=[(0, 1, 2), (3, 4, 5)]),
}

def test_synthetic(F, trials):
    out = {}
    for name, pat in PATTERNS.items():
        eps = 1 if name.startswith("eps1") else 0
        qon = "Q* on Lambda" in name
        fern = "Fern" in name
        stats = dict(n=0, bad=0, inter=set(), phi=set(), phat=set(), vn4=0, vn4bad=0,
                     ctrl_noadd=set(), ctrl_A=0)
        tries = 0
        while stats["n"] < trials and tries < 50 * trials:
            tries += 1
            S = synthetic(F, eps, pat, qstar_on_lambda=qon, fern=fern)
            if S is None: continue
            r = analyse(F, S)
            stats["n"] += 1
            exp_j = r["ncols"] - min(5, r["p_hat"])
            ok = r["pure"] and r["inWH"] and r["A_into_J"] and r["A_inj"] and \
                 r["dim_inter"] == r["dim_J"] and r["phi_rank"] == min(5, r["p_hat"]) and \
                 r["dim_inter"] == exp_j
            stats["bad"] += (not ok)
            stats["inter"].add((r["dim_inter"], r["dim_J"])); stats["phi"].add(r["phi_rank"])
            stats["phat"].add(r["p_hat"])
            stats["vn4"] += len(r["vn4"]); stats["vn4bad"] += sum(1 for v in r["vn4"] if not v)
            stats.setdefault("kinds", set()).update(r.get("pairkinds", set()))
            if eps:
                r2 = analyse(F, S, add_block=False)
                stats["ctrl_noadd"].add((r2["dim_inter"], r2["dim_J"]))
            r3 = analyse(F, S, use_inverse=False)
            stats["ctrl_A"] += (r3["pure"] and r3["inWH"])
        out[name] = stats
    return out

# ------------------------------------------------------------------ VN5 quadric
def cubic_monos(F, n):
    x, y, z = n; out = []
    for a in range(4):
        for b in range(4 - a):
            c = 3 - a - b
            v = 1
            for _ in range(a): v = F.mul(v, x)
            for _ in range(b): v = F.mul(v, y)
            for _ in range(c): v = F.mul(v, z)
            out.append(v)
    return out

def quad_monos(F, n):
    x, y, z = n
    return [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]

def test_quadric(F, trials):
    bad = 0; ctrl = 0
    for _ in range(trials):
        nH = [F.rnd(), F.rnd(), F.rnd()]; nH2 = [F.rnd(), F.rnd(), F.rnd()]
        if rank(F, [nH, nH2]) < 2: continue
        bH = kernel_basis_3(F, nH); bH2 = kernel_basis_3(F, nH2)
        # projectivity sigma: ker nH -> ker nH2 given by a random invertible 2x2 matrix S
        while True:
            S = [[F.rnd(), F.rnd()], [F.rnd(), F.rnd()]]
            if F.mul(S[0][0], S[1][1]) ^ F.mul(S[0][1], S[1][0]): break
        normals = []
        while len(normals) < 6:
            x, y = F.rnd(), F.rnd()
            if not (x or y): continue
            q = lin(F, [x, y], bH)
            u = [F.mul(S[0][0], x) ^ F.mul(S[0][1], y), F.mul(S[1][0], x) ^ F.mul(S[1][1], y)]
            q2 = lin(F, u, bH2)
            if rank(F, [q, q2]) < 2: continue
            nL = cross(F, q, q2)
            if any(rank(F, [nL, m]) < 2 for m in normals + [nH, nH2]): continue
            normals.append(nL)
        # the quadric det[S f_H(n), f_H2(n)] as a polynomial: evaluate on 6 monomials by interpolation
        # coordinates of f_H(n) = nH x n in basis bH: solve
        def coords2(b, v):
            M = [[b[0][r], b[1][r], v[r]] for r in range(3)]
            R, piv = rref(F, M); assert 2 not in piv
            x = [0, 0]
            for i, c in enumerate(piv): x[c] = R[i][2]
            return x
        def qval(n):
            a = coords2(bH, cross(F, nH, n)); bb = coords2(bH2, cross(F, nH2, n))
            sa = [F.mul(S[0][0], a[0]) ^ F.mul(S[0][1], a[1]), F.mul(S[1][0], a[0]) ^ F.mul(S[1][1], a[1])]
            return F.mul(sa[0], bb[1]) ^ F.mul(sa[1], bb[0])
        # interpolate the quadric's 6 coefficients from 12 random evaluations
        pts = [[F.rnd(), F.rnd(), F.rnd()] for _ in range(12)]
        M = [quad_monos(F, p) + [qval(p)] for p in pts]
        R, piv = rref(F, M)
        if 6 in piv or len(piv) < 6: bad += 1; continue
        coef = [0] * 6
        for i, c in enumerate(piv): coef[c] = R[i][6]
        nonzero = any(coef)
        vanish = all(dot(F, coef, quad_monos(F, n)) == 0 for n in normals + [nH, nH2])
        r8 = rank(F, [cubic_monos(F, n) for n in normals + [nH, nH2]])
        bad += not (nonzero and vanish and r8 <= 7)
        # control: 8 random points impose 8 conditions
        rnd8 = [[F.rnd(), F.rnd(), F.rnd()] for _ in range(8)]
        ctrl += rank(F, [cubic_monos(F, n) for n in rnd8]) == 8
    return bad, ctrl

# ------------------------------------------------------------------ table enumeration
def enumerate_table():
    rows = []
    for eps in (0, 1):
        ncol = 6 + eps
        for phat in range(1, ncol + 1):
            nd = ncol - phat
            if nd < 0 or nd > phat: continue
            j = ncol - min(5, phat)
            for p in sorted({phat, phat - 1} if eps else {phat}):
                if eps and p == phat - 1:  # Q* new point
                    if p < 1: continue
                    kind = "Q* new"
                elif eps:
                    kind = "Q* on a Lambda point"
                else:
                    kind = "-"
                if p > 6: continue
                rows.append((eps, phat, nd, j, p, kind))
    return rows

if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 640)
    for k, tr in ((8, 40), (16, 25), (4, 15)):
        F = GF(k)
        print(f"===== GF(2^{k}) =====")
        bad, cnt, kinds = test_VN1(F, tr)
        print(f"(1) VN1/VN2 random lines: {cnt} lines, failures {bad}; by kind {kinds}")
        print(f"(1) VN1 lines through 3-5 blocks: failures {test_VN1_three_on_line(F, tr)} of {tr}")
        print(f"(1) control without trace condition: dim Gamma^2(ker n)(x)F^3 = {control_VN1_no_trace(F)[0]}, with tr = {control_VN1_no_trace(F)[1]}")
        bad, rows = test_quartic(F, tr)
        print(f"(2) quartic rank/kernel over all patterns: failures {bad}")
        if k == 8:
            for r in rows: print(f"    eps={r[0]} p^={r[1]} double pairs={r[2]} -> j={r[3]}")
        out = test_synthetic(F, max(4, tr // 4))
        for name, s in out.items():
            print(f"(3) {name:28s} n={s['n']:3d} fail={s['bad']} (dim inter, dim J)={sorted(s['inter'])} "
                  f"phi-rank={sorted(s['phi'])} p^={sorted(s['phat'])} VN4 pairs={s['vn4']} fail={s['vn4bad']} "
                  f"| ctrl no added block {sorted(s['ctrl_noadd']) if s['ctrl_noadd'] else '-'} "
                  f"| ctrl A instead of A^-1 still pure&in W_H: {s['ctrl_A']}")
            if s.get("kinds"): print(f"      VN4 pair types (kinds, H-block part of t nonzero): {sorted(s['kinds'])}")
        bad, ctrl = test_quadric(F, tr)
        print(f"(4) quadric: failures {bad} of {tr}; control 8 random points of full rank 8: {ctrl} of {tr}")
    print("table enumeration (eps, p^, double pairs, j, p, Q*):")
    for r in enumerate_table():
        if r[3] in (1, 2): print("   ", r)
    print("excluded (j not in {1,2}):", [r[:4] for r in enumerate_table() if r[3] not in (1, 2)])
    print(f"runtime {time.time() - T0:.1f}s")
```

## Anhang C: Rohausgabe

```text
===== GF(2^8) =====
(1) VN1/VN2 random lines: 160 lines, failures 0; by kind {'random': [40, 0], 'infinity': [40, 0], 'two blocks': [40, 0], 'one block': [40, 0], 'VN2 pair': [40, 0]}
(1) VN1 lines through 3-5 blocks: failures 0 of 40
(1) control without trace condition: dim Gamma^2(ker n)(x)F^3 = 9, with tr = 8
(2) quartic rank/kernel over all patterns: failures 0
    eps=0 p^=3 double pairs=3 -> j=3
    eps=0 p^=4 double pairs=2 -> j=2
    eps=0 p^=5 double pairs=1 -> j=1
    eps=0 p^=6 double pairs=0 -> j=1
    eps=1 p^=4 double pairs=3 -> j=3
    eps=1 p^=5 double pairs=2 -> j=2
    eps=1 p^=6 double pairs=1 -> j=2
    eps=1 p^=7 double pairs=0 -> j=2
(3) eps0 p6                      n= 10 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[6] VN4 pairs=0 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
(3) eps0 p5                      n= 10 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[5] VN4 pairs=10 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p4                      n= 10 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[4] p^=[4] VN4 pairs=20 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p5 mark in pair         n= 10 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[5] VN4 pairs=10 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('mark', 'trans'), True)]
(3) eps1 p6 new (p^7)            n= 10 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[7] VN4 pairs=0 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
(3) eps1 p6 Q* on Lambda (p^6)   n= 10 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[6] VN4 pairs=10 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('added', 'trans'), True)]
(3) eps1 p5 new (p^6)            n= 10 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[6] VN4 pairs=10 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps1 p4 new (p^5)            n= 10 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[5] VN4 pairs=20 fail=0 | ctrl no added block [(2, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p6 Fern                 n= 10 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[6] VN4 pairs=0 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
(4) quadric: failures 0 of 40; control 8 random points of full rank 8: 40 of 40
===== GF(2^16) =====
(1) VN1/VN2 random lines: 100 lines, failures 0; by kind {'random': [25, 0], 'infinity': [25, 0], 'two blocks': [25, 0], 'one block': [25, 0], 'VN2 pair': [25, 0]}
(1) VN1 lines through 3-5 blocks: failures 0 of 25
(1) control without trace condition: dim Gamma^2(ker n)(x)F^3 = 9, with tr = 8
(2) quartic rank/kernel over all patterns: failures 0
(3) eps0 p6                      n=  6 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[6] VN4 pairs=0 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
(3) eps0 p5                      n=  6 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[5] VN4 pairs=6 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p4                      n=  6 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[4] p^=[4] VN4 pairs=12 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p5 mark in pair         n=  6 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[5] VN4 pairs=6 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('mark', 'trans'), True)]
(3) eps1 p6 new (p^7)            n=  6 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[7] VN4 pairs=0 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
(3) eps1 p6 Q* on Lambda (p^6)   n=  6 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[6] VN4 pairs=6 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('added', 'trans'), True)]
(3) eps1 p5 new (p^6)            n=  6 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[6] VN4 pairs=6 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps1 p4 new (p^5)            n=  6 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[5] VN4 pairs=12 fail=0 | ctrl no added block [(2, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p6 Fern                 n=  6 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[6] VN4 pairs=0 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
(4) quadric: failures 0 of 25; control 8 random points of full rank 8: 25 of 25
===== GF(2^4) =====
(1) VN1/VN2 random lines: 60 lines, failures 0; by kind {'random': [15, 0], 'infinity': [15, 0], 'two blocks': [15, 0], 'one block': [15, 0], 'VN2 pair': [15, 0]}
(1) VN1 lines through 3-5 blocks: failures 0 of 15
(1) control without trace condition: dim Gamma^2(ker n)(x)F^3 = 9, with tr = 8
(2) quartic rank/kernel over all patterns: failures 0
(3) eps0 p6                      n=  4 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[6] VN4 pairs=0 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
(3) eps0 p5                      n=  4 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[5] VN4 pairs=4 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p4                      n=  4 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[4] p^=[4] VN4 pairs=8 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p5 mark in pair         n=  4 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[5] VN4 pairs=4 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('mark', 'trans'), True)]
(3) eps1 p6 new (p^7)            n=  4 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[7] VN4 pairs=0 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
(3) eps1 p6 Q* on Lambda (p^6)   n=  4 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[6] VN4 pairs=4 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('added', 'trans'), True)]
(3) eps1 p5 new (p^6)            n=  4 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[6] VN4 pairs=4 fail=0 | ctrl no added block [(1, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps1 p4 new (p^5)            n=  4 fail=0 (dim inter, dim J)=[(2, 2)] phi-rank=[5] p^=[5] VN4 pairs=8 fail=0 | ctrl no added block [(2, 2)] | ctrl A instead of A^-1 still pure&in W_H: 0
      VN4 pair types (kinds, H-block part of t nonzero): [(('trans', 'trans'), False)]
(3) eps0 p6 Fern                 n=  4 fail=0 (dim inter, dim J)=[(1, 1)] phi-rank=[5] p^=[6] VN4 pairs=0 fail=0 | ctrl no added block - | ctrl A instead of A^-1 still pure&in W_H: 0
(4) quadric: failures 0 of 15; control 8 random points of full rank 8: 13 of 15
table enumeration (eps, p^, double pairs, j, p, Q*):
    (0, 4, 2, 2, 4, '-')
    (0, 5, 1, 1, 5, '-')
    (0, 6, 0, 1, 6, '-')
    (1, 5, 2, 2, 4, 'Q* new')
    (1, 5, 2, 2, 5, 'Q* on a Lambda point')
    (1, 6, 1, 2, 5, 'Q* new')
    (1, 6, 1, 2, 6, 'Q* on a Lambda point')
    (1, 7, 0, 2, 6, 'Q* new')
excluded (j not in {1,2}): [(0, 3, 3, 3), (1, 4, 3, 3), (1, 4, 3, 3)]
runtime 3.1s
```
