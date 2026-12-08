Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-mischrelation.md` (A₉, u_Ω = 7, dim D = 1, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` (kurz MR). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-mischrelation.md`. Kürzel wie in MR: FP = `claude/chatgpt-a9-f12-pol.md`, OP = `claude/opus-gegenlesung-a9-f12-pol.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md` (Pfade relativ zu `erkundung/char2-allgemein/`).

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (MR1) | trägt | Gilt für jede Gerade, jeden Block und jede Indexwahl. Terme mit P ∉ L verschwinden, weil h_L(α) ∈ X_L. Für defekte L gilt das auch auf K, da (h_L(α))_P = s_L(K₂(α))_P/n_L(P) = 0. Ergänzen: (MR3) braucht die **Polynomform** von (MR1). Bei x = α verschwinden dort beide Seiten. |
| 2. (MR2) | trägt | Das Bild von X_P modulo Fν_E ist bei einem Zweierblock genau eindimensional. Bei einem markierten Einerblock ist es null. Der Schluss „sonst wäre α markierend“ braucht drei übernommene Lesarten: (a) V ⊆ F³⊗F³⊗F³ als innere direkte Summe, h_E(α) also gleich der Summe seiner Blockkomponenten; (b) Markierung von P auf E heißt ν_E ∈ G_P; (c) m_E ≤ 2. MR nennt (a) und (b) nicht. |
| 3. (MR3), Büscheltest, Schranken 4, 7, 9 | trägt | Keine Korrektur in der Sache. Die Unabhängigkeit von n′^[2], n″^[2] gilt auch über nicht perfekten Körpern (koordinatenweise Rechnung, §3). Der Büscheltest benutzt nur die q-Relation und nicht α. Die Schranken 4, 7, 9 werden in Stichproben über GF(4) und GF(8) erreicht. |
| 4. §2 (r = 7) | trägt | Zählung korrigieren: In der Deckung für eine Ausnahmegerade E decken die Λ-Geraden höchstens **zwei** Punkte auf E, nicht vier. S trägt bei α nichts bei, denn Φ_L(α) = 0 für L ∈ S. Der Widerspruch zu (MR2) wird damit nur stärker. |
| 5a. (MR5) | trägt | R₊ liegt in der direkten Summe der lokalen Kerne, weil jede Gerade aus Ω₊ genau einen Zielpunkt hat. Bei Gleichheit enthielte R₊ einen ganzen lokalen Kern, also eine Relation in einem Büschel. Schärfer gilt sogar R₊ ∩ ker_P = 0 für jede Gruppe. |
| 5b. (MR6) | trägt | Auch mit mehreren Ausnahmegeraden: Man nimmt eine davon. Vereinfachung: Nach FP9 sind bei jedem r ≤ 7 **alle** w_L (L ∈ Λ) unabhängig. Die Schranke „bis sechs“ aus G §2 ist dann nicht nötig. |
| 5c. (MR7) | trägt | Die Kosten 6, 7, 8 und die Abzüge stimmen mit DQ §3, §4.1, §4.2, §5.1 und §5.2 überein. Im Gleichheitsfall DDN bei ρ = 1 bleiben außerhalb E neun Einerblöcke, und 2r + a = 14 − a ≥ 12 > 9. u ≥ 8 geht nur über a ≤ 2 ein. Bei ρ = 2 gilt e ≤ 2 auch ohne u ≥ 8. |
| 6. Reichweite von §3 | §3 deckt r = 7 selbst | §3 benutzt r ≤ 6 nur in der Arithmetik von §3.4. Allgemein gilt bei u ≥ 8: dim R ≤ \|Ω₋ ∖ Λ\| ≤ e ≤ 2. Bei r = 7 liegen nicht notwendig alle sieben Λ-Geraden in Ω₋ (bei a = 1, u = 8 kann eine markieren). Die übrigen sechs oder sieben Restvektoren sind nach FP9 unabhängig. §2 ist ein zweiter, unabhängiger Weg. |

**hergeleitet (Prosa)** — Gesamturteil: Im übernommenen Rahmen trägt der Schluss von MR. Bei ρ ≤ 2 ist dim R = 3 mit den Blockdaten unverträglich, für jedes r ≤ 7, ohne Profilarbeit. Ich habe keinen Schlussfehler gefunden. Zu korrigieren ist eine zu grobe Zählung in §2. Ausdrücklich zu machen sind zwei stillschweigende Lesarten in (MR2) und die Rolle der Polynomform von (MR1) für (MR3). §3 allein reicht schon für r = 7. Der Schluss reicht nur so weit wie die übernommenen Eingänge: FL, EI und FE aus F/G, DQ §3 (Tabelle, Markierungen), DQ §4.1, §4.2 und §5.2 (Existenz einer regulären defekten Geraden, Nichtkollinearität und |K| ≥ 5 bei ρ = 2, |K| ≥ 3), FP9 und FP13–FP18 in der Fassung von OP. Diese Gegenlesung prüft sie nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Gelesen auf `main` bei `544b3acd847605425cf63697067ee1ade77dbd91`:

| Datei | Blob | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-mischrelation.md` | `4b2e9b64` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` | `cedfe91a` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` | `ab06708c` | ganz |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-f12-pol.md` | `a0c06a19` | ganz, mit Anhang |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e` | Zeilen 123–312, also §3–§6 und der Kopf von §7 |

**hergeleitet (Prosa)** — Offenlegung: Bei DQ zeigte eine Überschriftensuche die Titel aller Abschnitte. §1, §2 und der Rest von §7 sind nicht gelesen, insbesondere nicht (C9), (C10) und die Definition der Markierung. Die optionalen Dateien habe ich nicht geöffnet. Keine Datei `pruefung-*.md`, nicht `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und keine Übergabe. Sichtbar war die Betreffzeile des Commits `544b3ac`; ich habe sie nicht als Eingang benutzt. Keine Projektgedächtnis-Inhalte eingeblendet. Kein Fremdmodell, kein Subagent. Ein Rechenblock, reines Python 3.13 ohne Zusatzpakete, Laufzeit etwa 13 Sekunden, Code und Rohausgabe im Anhang.

**übernommen (Quelle)** — Bezeichnungen wie MR §0 und FP §0. Zusätzlich: π̄_E = id⊗id⊗(F³ → F³/Fν_E). Q_α = [αa_E + b_E] ist der Punkt zum Parameter α auf E. Λ-Gerade L heißt *markierend bei α*, wenn ψ̃_L(α) = 0.

## 1. Kontrollpunkt 1: (MR1)

**hergeleitet (Prosa)** — Ausgangspunkt ist (FP18) in der Fassung von OP §5: Für c ∈ R gilt Σ_L c_L(z_L + (x+b_{L,0})v⁰_L) = (d₁x+d₀)k in V[x], mit den expliziten Lifts v⁰_L = c_{i_L}⁻¹(A_{i_L} + a_{L,i_L}I)z_L. Die Indizes i_L dürfen je Gerade beliebig zulässig gewählt sein. Weil A_i auf X_P als Skalar P_i wirkt, gilt für **jeden** Block P, auf L oder nicht: (z_L + (x+b_{L,0})v⁰_L)_P = F_{L,P}(x)z_{L,P}. Die Blockgleichung lautet Σ_L c_LF_{L,P}(x)z_{L,P} = d(x)k_P. M_P(α) ist eine feste Matrix auf X_P und vertauscht mit den skalaren Polynomfaktoren. Wegen Blocktreue ist M_P(α)z_{L,P} = (h_L(α))_P und M_P(α)k_P = (K₂(α))_P = 0. Also gilt Σ_L c_LF_{L,P}(x)(h_L(α))_P = 0 in X_P[x] für jeden Block P. Es wird nichts durch M_P(α) gekürzt; M_P(α) darf singulär sein.

**hergeleitet (Prosa)** — Welche Terme bleiben stehen? Für nichtdefekte L ist U_L ⊆ X_L (DQ (C13), Dimension drei), also h_L(α) ∈ X_L. Für defekte L sind die K-Komponenten nach (FP12) gleich s_L(K₂(α))_P/n_L(P) = 0, außerhalb K ∪ L sind sie null. Also gilt h_L(α) ∈ X_L für **jede** Gerade, und nur L ∋ P tragen bei. Die drei Fragen des Auftrags:
- Defekte Gerade, P ∈ K: Der Term ist null. Das folgt aus K₂(α) = 0 und nicht aus einer Kürzung.
- Nichtdefekte Gerade, P ∈ K ∩ L: Der Term ist die echte Komponente. Die rechte Seite d(x)M_P(α)k_P ist null.
- Indexwahl: Für P ∈ L ist F_{L,P}(x) = (x+τ_{L,P})/(τ_{L,P}+b_{L,0}) nach (FP11) von i_L unabhängig. Für P ∉ L multipliziert F_{L,P} eine Nullkomponente. (MR1) hängt daher von keiner Indexwahl ab.

**hergeleitet (Prosa)** — Ergänzung, die MR nicht ausspricht: Auswertung bei x = α gibt Σ c_LΦ_L(α) = 0, also (FP15) bei α. Für (MR3) reicht das nicht. Bei markierenden Geraden ist F_{L,P}(α) = 0, beide Seiten sind dort null. (MR3) ist der **x-Koeffizient** von (MR1). Damit leistet (MR1) wirklich mehr als (FP15) an der Stelle α. **Charakteristik 2:** Das Plus in F_{L,P} und in den Lifts, wie MR markiert.

**Urteil: trägt.** Den Satz „(MR3) ist der x-Koeffizient von (MR1)“ ergänzen.

## 2. Kontrollpunkt 2: (MR2)

**übernommen (Quelle)** — Drei Lesarten, die (MR2) braucht und die ich DQ §3–§4 entnehme. (a) V = ⊕X_P ist eine innere direkte Summe in F³⊗F³⊗F³, und h_L(x) = λ_L(xa_L+b_L)²⊗ν_L ist als Tensor die Summe seiner Blockkomponenten. So benutzt DQ das in §3.1 („pure Tensor in U_L∩X_L“) und in (C17), (C18), wo O_L ⊆ Q²⊗(Q^[2])^⊥ mit einem Nicht-Y-Punkt Q steht. (b) P ∈ E ist auf E markiert genau dann, wenn P²⊗ν_E ∈ X_P, also ν_E ∈ G_P. Darauf beruhen die Kapazität d + 2b′ und „höchstens eine Markierung je Einerblock“ (DQ §4, MR §3.3). (c) m_E ≤ 2 für jede Ausnahmegerade bei ρ ≤ 2 (DQ §3, Tabelle).

**hergeleitet (Prosa)** — Projektion: Für P ∈ E gilt ⟨ν_E, P^[2]⟩ = n_E(P)² = 0. **Charakteristik 2:** Das koordinatenweise Quadrieren ist additiv. Also ν_E ∈ (P^[2])^⊥, und (P^[2])^⊥ hat in F³/Fν_E ein eindimensionales Bild. Folglich hat π̄_E(X_P) Dimension höchstens eins. Sie ist genau eins bei einem Zweierblock und bei einem Einerblock mit G_P ≠ Fν_E. Null ist sie genau beim markierten Einerblock. Koordinaten: Man wählt g ∈ GL₃ mit gE = {x₂ = 0}. Man wendet g auf die ersten beiden Faktoren an und (g^[2])^{−T} auf den letzten. **Charakteristik 2:** (gP)^[2] = g^[2]P^[2], daher bleibt die Orthogonalität zu P^[2] erhalten. Mit P = (s,t,0) ist (P^[2])^⊥ = ⟨(t²,s²,0), (0,0,1)⟩. Das Bild ist P⊗P⊗(t²,s²), mit den acht Einträgen s²t², s⁴, st³, s³t, st³, s³t, t⁴, s²t². Jedes quartische Monom kommt vor. Also ist π̄_E(X_P) = F·ι(v₄(s,t)) mit einer linearen Injektion ι: F⁵ → F⁸ und der quartischen Veronese-Auswertung v₄. Höchstens fünf projektiv verschiedene Punkte geben unabhängige Vektoren: Zu jedem Punkt gibt es eine Quartik aus Linearformen, die die anderen trifft und ihn nicht. Über GF(4) und GF(8) ist das im Anhang für alle Teilmengen kontrolliert: Rang eins je Block, jede Auswahl von höchstens fünf Punkten unabhängig, jede Sechserauswahl vom Rang fünf, alle Richtungen zusammen vom Rang fünf.

**hergeleitet (Prosa)** — Schluss: Sei α nicht markierend auf E. Nach §1 ist h_E(α) ∈ X_E. Es ist ≠ 0, weil αa_E + b_E ≠ 0. Schreibe h_E(α) = Σ_{P∈E} c_P und π̄_E(c_P) = μ_P ι v₄(P). Nach (a) hat h_E(α) letzten Faktor ν_E, also Σ μ_P ι v₄(P) = 0. Für T = {P : μ_P ≠ 0} gilt daher |T| = 0 oder |T| ≥ 6. Bei |T| = 0 liegt jede Komponente c_P in P²⊗(G_P ∩ Fν_E), ist also nur an markierten Punkten nichtnullig (Lesart (b)). Daraus folgt λ(αa+b)⊗(αa+b) = Σ κ_P P⊗P über höchstens zwei markierte Punkte (Lesart (c)). P₁⊗P₁ und P₂⊗P₂ sind unabhängig. Ein reines Quadrat (xP₁+yP₂)^{⊗2} hat den gemischten Anteil xy(P₁⊗P₂+P₂⊗P₁), der nur bei xy = 0 verschwindet. Also ist Q_α ein markierter Punkt, und h_E(α) liegt in seinem Block. Dann ist α markierend, entgegen der Annahme. Folglich ist |T| ≥ 6. Im Anhang ist der Zwei-Quadrate-Schritt über GF(4) und GF(8) für alle Punktpaare auf den getesteten Geraden kontrolliert.

**hergeleitet (Prosa)** — Für P ∈ E gilt F_{E,P}(α) = 0 genau bei τ_{E,P} = α, also höchstens an Q_α. Die τ_{E,P} sind für verschiedene Punkte verschieden. Für defekte E sind die K-Komponenten von Φ_E(α) null. Also gilt |supp Φ_E(α)| ≥ |T| − 1 ≥ 5, und der Träger liegt auf E. Bei b_{E,0} = α ist Q_α ein Fernpunkt. Dann verschwindet kein Faktor, und der Träger hat sogar mindestens sechs Punkte. Das stimmt mit MR überein. Die Ausnahmeeigenschaft geht nur über (c) ein. Für eine Λ-Gerade ist |T| = 0 der Normalfall, weil drei markierte Quadrate ganz Γ² aufspannen. Das ist kein Widerspruch zu FL.

**hergeleitet (Prosa)** — Verhältnis zu DQ §3.1: DQ warnt, dass auf einer Ausnahmegeraden ein reiner Tensor in U_E ∩ X_E nicht in einem Block liegen muss. (MR2) widerspricht dem nicht. Die Verteilung über mehrere Blöcke erzwingt eben mindestens sechs transversale Komponenten.

**Urteil: trägt.** Die Lesarten (a) und (b) ausdrücklich nennen. „Bild höchstens eins“ präzisieren: genau eins außer beim markierten Einerblock.

## 3. Kontrollpunkt 3: (MR3), Büscheltest, Büschelschranken

**hergeleitet (Prosa)** — (MR3): Alle Trägergeraden seien bei α markierend, mit Zielpunkt P_L. Nach Lesart (a) ist h_L(α) = λ_L(α+b_{L,0})²P_L²⊗ν_L, ganz im Block P_L. In Block P tragen also nur Geraden mit Ziel P bei. Für sie ist F_{L,P}(x) = (x+α)/(α+b_{L,0}). (MR1) lautet dort (x+α)·P²⊗Σ c_Lλ_L(α+b_{L,0})ν_L = 0. Der x-Koeffizient gibt (MR3). Die Faktoren α+b_{L,0} sind ≠ 0, weil das Ziel affin ist.

**hergeleitet (Prosa)** — ν-Richtungen: **Charakteristik 2:** Aus n″^[2] = c·n′^[2] folgt c = (n″_i/n′_i)² für ein i mit n′_i ≠ 0. Dann gilt (n″_j + (n″_i/n′_i)n′_j)² = 0, also n″ ∝ n′. Das gilt auch über nicht perfekten Körpern. Also sind die ν_L verschiedener Geraden paarweise unabhängig und liegen in (P^[2])^⊥ (Dimension zwei). Eine Gruppe aus m Geraden hat einen Koeffizientenkern der Dimension max(0, m−2). Eine nichttriviale Gruppenrelation hat mindestens drei Glieder. Höchstens vier Ω-Geraden gehen durch einen Punkt (Schranke j = 1 unten). MRs Folgerungen für Einheitsrelationen stimmen: In der Zielgruppe der äußeren Geraden stehen mindestens zwei Λ-Geraden, in jeder anderen aktiven Gruppe mindestens drei.

**hergeleitet (Prosa)** — Büscheltest: P sei ein Y-Punkt, n′, n″ eine Basis von P^⊥ ≅ (F³/FP)*, und e′, e″ die duale Basis von F³/FP. Für n_L = sn′ + tn″ ist der Kern von n_L in F³/FP gleich F(te′ + se″). **Charakteristik 2:** (t, s) statt (t, −s). Das Bild ā_L ist ≠ 0, weil a_L ∉ FP: [a_L] ist kein Y-Punkt (FE), P schon. Also ā_L = μ_L(t,s) mit μ_L ≠ 0. **Charakteristik 2:** ν_L = s²N′ + t²N″ mit N′ = n′^[2], N″ = n″^[2]; N′, N″ sind unabhängig (voriger Absatz). Das Bild von q_L in (F³/FP)⊗⟨N′, N″⟩ ist λ_Lμ_L·(ts², t³, s³, st²). Das sind die vier kubischen Monome. Für höchstens vier verschiedene (s:t) sind sie unabhängig. Durch P gehen höchstens vier Ω-Geraden. Also verschwindet jede q-Relation mit Träger in einem Büschel. Der Test braucht weder α noch die p-Komponente. Er gilt für jede Paarrelation, deren Träger in einem Büschel durch einen Y-Punkt liegt. Im Anhang über GF(4) und GF(8) kontrolliert, mit zufälligen Rahmen a_L: jede Auswahl von höchstens vier Büschelgeraden unabhängig, jede Fünferauswahl vom Rang vier.

**hergeleitet (Prosa)** — Schranken 4, 7, 9: Die Normalen der Geraden durch P_i liegen auf der dualen Geraden ℓ_i = 0, mit ℓ_i(n) = n(P_i). Die Formen ℓ₁⋯ℓ_j·g mit deg g = 3−j bilden einen Raum der Dimension binom(5−j, 2) = 6, 3, 1. Alle verschwinden auf den Normalen der Vereinigung. Die Multiplikation mit ℓ₁⋯ℓ_j ist im Polynomring injektiv. Kubische Unisolvenz heißt: Die Formen, die auf einer Teilmenge S der zehn Normalen verschwinden, bilden einen Raum der Dimension 10 − |S|. Also gilt |S| ≤ 10 − binom(5−j, 2) = 4, 7, 9. Geraden in mehreren Büscheln zählen einmal. Das ist richtig über jedem Körper. Im Anhang wurden zufällige und gezielt büschelreiche unisolvente Zehnermengen über GF(4) und GF(8) durchsucht. Die Maxima sind genau 4, 7, 9; die Schranken sind dort also scharf.

**Urteil: trägt.** Keine Korrektur in der Sache.

## 4. Kontrollpunkt 4: §2 (r = 7)

**hergeleitet (Prosa)** — (MR4): L* ist eine reguläre defekte Gerade, außerhalb Λ. Sie existiert bei ρ ≤ 2 nach DQ §4.1 und §5.2. Bei r = 7 ist R → F^{Ω∖Λ} ein Isomorphismus (FP9, OP §5), also gibt es die Einheitsrelation c*. Φ_{L*}(α) = 0 (FP13), K₂(α) = 0, und die sieben w_L sind unabhängig. Nach (FP16) markieren daher alle aktiven Λ-Geraden α. Damit sind alle Trägergeraden markierend, und (MR3) gilt je Zielgruppe. Bei einer Gruppe liegt der Träger in einem Büschel, das verbietet der Büscheltest. Drei Gruppen bräuchten 2 + 3 + 3 = 8 > 7 Λ-Geraden. Also gibt es genau zwei Ziele A, B mit mindestens zwei bzw. drei Λ-Geraden aus S. Richtig.

**hergeleitet (Prosa)** — Deckung, getrennt nach Typ, jeweils mit der eigenen Einheitsrelation c^O (c^O_O = 1, die anderen äußeren Koeffizienten null):
- Regulär defekt: O markiert α nach DQ §3.1 und (FP13). Richtig.
- Ausnahmegerade E, defekt oder nichtdefekt, α nicht markierend: (MR1) bei x = α gibt Φ_E(α) = Σ_{L∈Λ} c^E_LΦ_L(α). **Charakteristik 2:** Plus statt Minus. Die Geraden L ∈ S markieren α als Geraden, also Φ_L(α) = ψ̃_L(α)w_L = 0, in **jeder** Relation. Übrig sind höchstens 7 − 5 = 2 Λ-Geraden. Jede trägt nur an ihren drei markierten Punkten bei, und davon liegt höchstens einer auf E. Die rechte Seite hat also höchstens **zwei** Trägerpunkte auf E, (MR2) verlangt fünf. MR schreibt „höchstens vier“ und zählt A, B mit, obwohl S dort nichts beiträgt. Die Zählung ist zu grob, der Schluss bleibt. Für nichtdefekte E mit K ∩ E ≠ ∅ gilt das ebenso, weil (MR1) auf K nur d(x)M_P(α)k_P = 0 rechts hat.

**hergeleitet (Prosa)** — Danach markieren alle drei äußeren Geraden α, also Φ_O(α) = 0 (FP13, FP14). (FP16) mit den sieben unabhängigen w_L gibt: Alle aktiven Λ-Geraden von c^O markieren α. Nach (MR3) hat die Zielgruppe von O mindestens zwei Λ-Geraden. Die Λ-Gruppen sind disjunkt, denn jede markierende Gerade hat genau ein Ziel. Gruppen mit mindestens zwei Λ-Geraden gibt es höchstens drei, und A, B gehören dazu (mindestens fünf Geraden). Bei zwei Gruppen liegen mindestens 5 + 3 = 8 verschiedene Ω-Geraden in zwei Büscheln, mehr als 7. Bei drei Gruppen liegen 7 + 3 = 10 in drei Büscheln, mehr als 9. Richtig.

**hergeleitet (Prosa)** — Logik des Schlusses: §2 setzt nur voraus, dass alle drei Einheitsrelationen in R liegen. Das folgt bei r = 7 aus dem Isomorphismus. Der Widerspruch ist also einer zu dim R = 3. MRs Vorbehalt „kein Ausschluss jeder einzelnen Einheitsrelation“ ist korrekt und schadet nicht.

**Urteil: trägt.** „höchstens vier solche Punkte“ durch „höchstens zwei“ ersetzen, mit Begründung Φ_L(α) = 0 für L ∈ S.

## 5. Kontrollpunkt 5: §3 (r ≤ 6)

**hergeleitet (Prosa)** — (MR5): Für c ∈ R₊ sind alle Trägergeraden markierend, also gilt (MR3) in jeder Zielgruppe. Jede Gerade aus Ω₊ hat genau ein Ziel. Die Gruppen zerlegen Ω₊, und R₊ ⊆ ⊕_P ker_P mit dim ker_P = max(0, m_P−2). Gruppen mit m_P ≥ 3 gibt es höchstens drei (vier bräuchten zwölf Geraden). Nach den Büschelschranken ist Σ(m_P−2) ≤ 4−2, 7−4, 9−6, also höchstens drei. Ist dim R₊ = 3, so ist R₊ = ⊕ ker_P, und R₊ enthält ein ker_P ≠ 0. Das ist eine Relation in einem Büschel, Widerspruch zum Büscheltest. Schärfer gilt R₊ ∩ ker_P = 0 für jedes P. Bei |Ω₊| ≤ 5 gibt es höchstens eine Gruppe mit m_P ≥ 3, also R₊ = 0. Eine Gerade, die zusätzlich durch ein fremdes Ziel geht, trägt dort nichts bei (§3, erster Absatz). Richtig.

**hergeleitet (Prosa)** — (MR6): Sei Σ e_LΦ_L(α) = 0 nichttrivial, mit Träger T ⊆ Ω₋ und |T| ≤ 5. Reguläre defekte Geraden liegen nicht in Ω₋. Enthält T eine Ausnahmegerade, so nimmt man **eine** davon, E. Φ_E(α) hat mindestens fünf Trägerpunkte auf E (MR2). Jede andere Gerade aus T, auch eine weitere Ausnahmegerade, hat Φ_L(α) ∈ X_L (§1) und trifft E in einem Punkt. Vier Geraden decken also höchstens vier Punkte, Widerspruch. Sonst ist T ⊆ Λ, und Φ_L(α) = ψ̃_L(α)w_L mit ψ̃_L(α) ≠ 0. Die w_L sind dann unabhängig. Vereinfachung: Nach FP9 sind alle Paare aus Λ unabhängig. B ist injektiv auf V/D, und Bw_L = Bv_L. Also sind bei jedem r ≤ 7 **alle** w_L (L ∈ Λ) unabhängig (Argument von OP §5). Die Schranke „bis sechs“ aus G §2 wird nicht gebraucht. Aus „je fünf unabhängig“ folgt Rang ≥ min(u, 5) und dim C₋ ≤ max(0, u−5). Projektion: Für c ∈ R ist Σ c_LΦ_L(α) = 0 (FP15 bei α). Für L ∈ Ω₊ ist Φ_L(α) = 0 (FL, FP13, FP14). Also liegt (c_L)_{L∈Ω₋} in C₋, und der Kern ist R₊. Die Fallunterscheidung u ≤ 5, u = 6, 7, u ≥ 8 stimmt. Bei u = 6, 7 ist |Ω₊| = 4, 3 ≤ 5. u ≤ 9 gilt, weil mindestens eine reguläre defekte Gerade markiert.

**hergeleitet (Prosa)** — (MR7), Kosten gegen DQ: Laut Tabelle in DQ §3 hat eine nichtdefekte Ausnahmegerade d = 8 und m ≤ 2. Eine defekte Ausnahmegerade hat bei ρ = 1 d = 7, m ≤ 1 und höchstens einen Zweierblock, bei ρ = 2 d = 6 und nur Einerblöcke. Das stimmt mit MR überein. Inklusion–Exklusion für drei verschiedene Geraden: Ohne gemeinsamen Punkt gibt es drei verschiedene Schnittpunkte und keinen dreifachen Block. Die Vereinigung kostet dann Σd − Σ dim(Schnittblock). Bei Konkurrenz kostet sie Σd − 2·dim(gemeinsamer Block). Die Einzelfälle:
- ρ = 2, DDD: 18 − 3 = 15, dazu K außerhalb mit mindestens fünf Punkten (DQ §4.2): mindestens 20. DDN: Abzüge höchstens 1 + 1 + 1, weil D nur Einerblöcke hat, also mindestens 17; bei Konkurrenz mindestens 18. Gleichheit verlangt, dass alle Blöcke auf der Vereinigung liegen. K meidet D₁, D₂, also K ⊆ E, kollinear, Widerspruch zu DQ §4.2. DNN: 22 − (1+1+2) = 18. NNN: 24 − 6 = 18. Alles wie DQ §4.1. Richtig. Bei ρ = 2 gilt e ≤ 2 also ohne u ≥ 8.
- ρ = 1, DDD: Nur ein Schnitt kann ein Zweierblock sein, denn jede D hat höchstens einen. Also 21 − 4 = 17, dazu |K| ≥ 3, mindestens 20 (wie DQ §5.2). DNN: 23 − (2+1+2) = 18. NNN: 18. Richtig.
- ρ = 1, DDN, Gleichheitsfall: Ist D₁ ∩ D₂ ein Zweierblock, sind beide Zweierblöcke verbraucht. Dann sind die Abzüge höchstens 2 + 1 + 1 = 4, Kosten mindestens 18. Sonst sind sie höchstens 1 + 2 + 2 = 5, Kosten mindestens 17. Bei Konkurrenz höchstens 4. Gleichheit 17 erzwingt: kein gemeinsamer Punkt, D₁ ∩ D₂ ein Einerblock, D_i ∩ E Zweierblöcke, alle 17 Dimensionen auf den drei Geraden. Außerhalb E: D_i trägt 7 − 2 = 5 Dimensionen aus Einerblöcken, die beiden teilen einen. Das sind 9 Einerblöcke. Dieselbe Konstellation steht in DQ §5.2 (j = 1). Richtig.
- Kapazität: Ein Einerblock G_P = Fg trägt höchstens eine Markierung, weil die Normalen verschieden sind. Jede Λ-Gerade hat drei Markierungen, höchstens eine auf E, also mindestens zwei außerhalb. Jede reguläre defekte Gerade hat bei ρ = 1 zwei Markierungen, also mindestens eine außerhalb. Bei e = 3 gilt r + a = 7. Mit a ≤ 2 (aus u ≥ 8) folgt 2r + a = 14 − a ≥ 12 > 9. Die Markierungen von D₁, D₂ selbst sind nicht mitgezählt; das würde nur verschärfen. Bei e ≥ 4 wäre ein Tripel nicht vom Typ DDN. Richtig. u ≥ 8 geht nur über a ≤ 2 ein.

**hergeleitet (Prosa)** — §3.4 stimmt: r ≤ 6 und e ≤ 2 geben r + a ≥ 8, also r = 6, a = 2, e = 2, Ω₊ = die beiden regulären defekten Geraden, u = 8. Die sechs Λ-Restvektoren sind unabhängig, dim C₋ ≤ 2, R₊ = 0, also dim R ≤ 2.

**Urteil: trägt.** In (MR6) den Verweis „bis sechs“ durch FP9 ersetzen (alle w_L unabhängig). In (MR7) festhalten, dass u ≥ 8 nur über a ≤ 2 eingeht.

## 6. Kontrollpunkt 6: Reichweite von §3

**hergeleitet (Prosa)** — §3.1–§3.3 benutzen r nicht. (MR5), (MR6) und (MR7) gelten bei jedem r ≤ 7. Für u ≤ 7 gibt (MR6) also dim R ≤ 2 bei jedem r. Für u ≥ 8 gilt allgemein: Ω₋ enthält keine reguläre defekte Gerade. Die Restvektoren ψ̃_L(α)w_L der Λ-Geraden in Ω₋ sind nach FP9 unabhängig (§5). Also gilt dim C₋ ≤ u − |Λ ∩ Ω₋| = |Ω₋ ∖ Λ| ≤ e. Wegen R₊ = 0 (|Ω₊| ≤ 2) folgt mit (MR7)

\[
 u\ge8,\ \rho\le2\ \Longrightarrow\ \dim R\le|\Omega_-\setminus\Lambda|\le e\le2 .
\]

**hergeleitet (Prosa)** — Bei r = 7 geben (MR7) und r + a + e = 10 die Paare (a, e) ∈ {(1, 2), (2, 1)}. Einzeln:
- u = 9: Ω₊ = {L*}, Ω₋ = 7 Λ + 2 Ausnahmegeraden, dim R ≤ 2.
- u = 8, a = 2: Ω₋ = 7 Λ + 1 Ausnahmegerade, dim R ≤ 1.
- u = 8, a = 1, die zweite markierende Gerade ist eine Λ-Gerade: Ω₋ = 6 Λ + 2 Ausnahmegeraden, dim R ≤ 2.
- u = 8, a = 1, die zweite markierende Gerade ist eine Ausnahmegerade: Ω₋ = 7 Λ + 1 Ausnahmegerade, dim R ≤ 1.

Korrektur zur Formulierung des Auftrags: Bei a = 1, u = 8 liegen nicht notwendig alle sieben Λ-Geraden in Ω₋. Die verbleibenden sechs sind aber ebenfalls unabhängig.

**hergeleitet (Prosa)** — Ergebnis: §3 deckt r = 7 selbst. r ≤ 6 wird in §3 nur in der Arithmetik von §3.4 benutzt, die r = 6 festlegt, und dort ist es durch die obige Kurzform ersetzbar. §2 ist damit ein zweiter Weg für r = 7. Er braucht die Einheitsrelationen, also r = 7 und den Isomorphismus aus FP9, aber weder (MR5) noch (MR7). Gemeinsam sind beiden Wegen (MR1)–(MR3) und der Büscheltest. §3 braucht zusätzlich die Kostenrechnung (MR7) mit DQ §4.2 (Nichtkollinearität bei ρ = 2).

**offen** — Nicht kontrolliert: die Lesarten (a) und (b) aus §2 gegen DQ §1–§2, also (C9), (C10) und die Definition der Markierung. Diese Abschnitte lagen außerhalb der Leseliste. Fiele (b) anders aus, etwa wenn Markierung nur über U_E definiert wäre, so fehlte für (MR2) genau dieser Satz: Auf einer Ausnahmegeraden gibt es höchstens zwei Punkte P ∈ E mit ν_E ∈ G_P. DQ §4 (Kapazität d + 2b′, eine Markierung je Einerblock) spricht klar für die Lesart (b). Ebenfalls nicht erneut kontrolliert: FL, EI, FE, die DQ-Tabelle und FP9. Diese Gegenlesung setzt keinen Status.

## Anhang: Rechenblock

**hergeleitet (Prosa)** — Python 3.13.18, `python3 -I -B`, ohne Zusatzpakete, Laufzeit 13,2 s. Kontrolliert über GF(4) und GF(8): (1) zu (MR2) auf je sechs zufälligen Geraden E: Rang des Bildes von P²⊗(P^[2])^⊥ modulo ν_E, Unabhängigkeit jeder Auswahl von höchstens fünf Punkten, Rang fünf jeder Sechserauswahl und aller Punkte, Zwei-Quadrate-Schritt; (2) zum Büscheltest an je acht zufälligen affinen Punkten P mit je vier Zufallswahlen der Rahmen a_L: Rang der ν-Richtungen, Unabhängigkeit der projizierten q für höchstens vier Büschelgeraden, Rang vier bei fünf; (3) die Büschelschranken 4, 7, 9 an zufälligen und gezielt büschelreichen kubisch unisolventen Zehnermengen von Normalen. Der erste Lauf brach beim gezielten Ziehen über GF(4) ab (Stichprobe größer als die Restmenge). Geändert wurde nur diese Zeile auf `min(10, len(rest))`, sonst nichts. Die Rohausgabe unten ist die des zweiten Laufs, die ersten vier Zeilen waren im ersten Lauf identisch. Die Rechnung ersetzt nicht die Prosa; sie kontrolliert Rangaussagen an Beispielen.

```python
# Checks for the counter-reading of chatgpt-a9-mischrelation.md (characteristic 2).
# GF(2^k) arithmetic, Gaussian elimination, rank statements for (MR2) and the pencil test.
import random
from itertools import combinations, product

class GF:
    def __init__(self, k, poly):
        self.k, self.q, self.poly = k, 1 << k, poly
    def mul(self, a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a & self.q: a ^= self.poly
        return r
    def inv(self, a):
        for b in range(1, self.q):
            if self.mul(a, b) == 1: return b
        raise ZeroDivisionError

def rank(F, rows):
    M = [list(r) for r in rows]; rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = F.inv(M[rk][c]); M[rk] = [F.mul(iv, x) for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def kernel_basis(F, vecs, n):
    # basis of {y in F^n : y.v = 0 for all v in vecs}
    M = [list(v) for v in vecs]; piv = []; rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        iv = F.inv(M[rk][c]); M[rk] = [F.mul(iv, x) for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fc in free:
        y = [0] * n; y[fc] = 1
        for i, pc in enumerate(piv): y[pc] = M[i][fc]   # char 2: minus = plus
        basis.append(y)
    return basis

def normalize(F, v):
    i = next(j for j in range(len(v)) if v[j]); iv = F.inv(v[i])
    return tuple(F.mul(iv, x) for x in v)

def proj_points(F):
    pts = set()
    for v in product(range(F.q), repeat=3):
        if any(v): pts.add(normalize(F, v))
    return sorted(pts)

def dot(F, a, b):
    r = 0
    for x, y in zip(a, b): r ^= F.mul(x, y)
    return r
def frob(F, v): return tuple(F.mul(x, x) for x in v)
def tensor(F, *vs):
    out = [1]
    for v in vs: out = [F.mul(a, b) for a in out for b in v]
    return out

def check_field(F, label, rnd):
    P2 = proj_points(F)
    # ---------- (MR2): blocks on a line E, projected mod nu_E ----------
    ok_rank1 = ok_sub5 = ok_dep6 = ok_span5 = ok_pure = True
    lines_tested = 0
    for nE in rnd.sample(P2, min(6, len(P2))):
        lines_tested += 1
        nuE = frob(F, nE)
        # projection F^3 -> F^3/F nu_E realised by two functionals killing nu_E
        fs = kernel_basis(F, [nuE], 3)
        proj = lambda g: [dot(F, f, g) for f in fs]
        ptsE = [P for P in P2 if dot(F, nE, P) == 0]
        dirs = {}
        for P in ptsE:
            G = kernel_basis(F, [frob(F, P)], 3)       # (P^[2])^perp, 2-dim
            imgs = [tensor(F, P, P, proj(g)) for g in G]
            r = rank(F, imgs)
            if r != 1: ok_rank1 = False
            dirs[P] = next(v for v in imgs if any(v))
        for m in range(1, 6):
            for S in combinations(ptsE, m):
                if rank(F, [dirs[P] for P in S]) != m: ok_sub5 = False
        if len(ptsE) >= 6:
            for S in combinations(ptsE, 6):
                if rank(F, [dirs[P] for P in S]) != 5: ok_dep6 = False
        if rank(F, list(dirs.values())) != 5: ok_span5 = False
        # pure square Q(x)Q in span(P1(x)P1, P2(x)P2) on E  =>  Q in {P1, P2}
        for P1, Pb in combinations(ptsE, 2):
            for Q in ptsE:
                inspan = rank(F, [tensor(F, P1, P1), tensor(F, Pb, Pb), tensor(F, Q, Q)]) == 2
                if inspan and Q not in (P1, Pb): ok_pure = False
    print(label, "MR2: lines tested", lines_tested,
          "| image of X_P mod nu_E has rank 1:", ok_rank1,
          "| any <=5 points independent:", ok_sub5,
          "| any 6 points rank 5:", ok_dep6,
          "| all directions span 5 (quartics):", ok_span5,
          "| pure square in span of two squares is one of them:", ok_pure)
    # ---------- pencil test (MR3 and q-projection) ----------
    ok_nu2 = ok_q4 = ok_q5dep = True; pencils = 0
    affine = [P for P in P2 if P[0] == 1]
    for P in rnd.sample(affine, min(8, len(affine))):
        pencils += 1
        Pperp = kernel_basis(F, [P], 3)
        normals = sorted({normalize(F, tuple(x ^ y for x, y in zip(tensor(F, (s,), Pperp[0]), tensor(F, (t,), Pperp[1]))))
                          for s in range(F.q) for t in range(F.q) if s or t})
        nus = [frob(F, n) for n in normals]
        if rank(F, nus) != 2: ok_nu2 = False
        # quotient F^3/FP via two functionals killing P
        gs = kernel_basis(F, [P], 3)   # functionals g with g.P = 0 : they ARE a basis of P^perp
        for trial in range(4):
            qs = {}
            for n in normals:
                # random a_L on L (n.a = 0), affine (a_0 = 1), not proportional to P
                cands = [a for a in affine if dot(F, n, a) == 0 and normalize(F, a) != normalize(F, P)]
                a = rnd.choice(cands); lam = rnd.randrange(1, F.q)
                abar = [dot(F, g, a) for g in gs]
                qs[n] = tensor(F, (lam,), abar, frob(F, n))
            for m in range(1, 5):
                for S in combinations(normals, m):
                    if rank(F, [qs[n] for n in S]) != m: ok_q4 = False
            if len(normals) >= 5:
                for S in combinations(normals, 5):
                    if rank(F, [qs[n] for n in S]) != 4: ok_q5dep = False
    print(label, "pencil: points tested", pencils,
          "| nu-directions through P span 2:", ok_nu2,
          "| projected q of any <=4 lines independent:", ok_q4,
          "| any 5 lines rank 4:", ok_q5dep)

def cubic_monos(F, n):
    x, y, z = n; out = []
    for i in range(4):
        for j in range(4 - i):
            kk = 3 - i - j
            v = 1
            for _ in range(i): v = F.mul(v, x)
            for _ in range(j): v = F.mul(v, y)
            for _ in range(kk): v = F.mul(v, z)
            out.append(v)
    return out

def pencil_union_check(F, label, rnd, samples, biased):
    P2 = proj_points(F)
    worst = {1: 0, 2: 0, 3: 0}; found = 0; tries = 0
    while found < samples and tries < 200000:
        tries += 1
        if biased:
            # try to load pencils: take lines through few random points first
            ctrs = rnd.sample(P2, 3); pool = []
            for c in ctrs:
                pool += rnd.sample([n for n in P2 if dot(F, n, c) == 0], 4)
            pool = list(dict.fromkeys(pool)); rnd.shuffle(pool)
            rest = [n for n in P2 if n not in pool]
            normals = (pool + rnd.sample(rest, min(10, len(rest))))[:10]
        else:
            normals = rnd.sample(P2, 10)
        if rank(F, [cubic_monos(F, n) for n in normals]) != 10: continue
        found += 1
        inc = {c: frozenset(i for i, n in enumerate(normals) if dot(F, n, c) == 0) for c in P2}
        cs = [c for c in P2 if len(inc[c]) >= 2]
        worst[1] = max(worst[1], max(len(inc[c]) for c in P2))
        for c1, c2 in combinations(cs, 2):
            worst[2] = max(worst[2], len(inc[c1] | inc[c2]))
        for c1, c2, c3 in combinations(cs, 3):
            worst[3] = max(worst[3], len(inc[c1] | inc[c2] | inc[c3]))
    print(label, "pencil unions (biased=%s): unisolvent sets" % biased, found,
          "| max lines in union of j pencils j=1,2,3:", worst[1], worst[2], worst[3],
          "| bounds 4,7,9 respected:", worst[1] <= 4 and worst[2] <= 7 and worst[3] <= 9)

rnd = random.Random(20261208)
F4 = GF(2, 0b111); F8 = GF(3, 0b1011)
check_field(F4, "GF(4)", rnd)
check_field(F8, "GF(8)", rnd)
pencil_union_check(F4, "GF(4)", rnd, 200, False)
pencil_union_check(F4, "GF(4)", rnd, 200, True)
pencil_union_check(F8, "GF(8)", rnd, 100, False)
pencil_union_check(F8, "GF(8)", rnd, 100, True)
```

Rohausgabe:

```
GF(4) MR2: lines tested 6 | image of X_P mod nu_E has rank 1: True | any <=5 points independent: True | any 6 points rank 5: True | all directions span 5 (quartics): True | pure square in span of two squares is one of them: True
GF(4) pencil: points tested 8 | nu-directions through P span 2: True | projected q of any <=4 lines independent: True | any 5 lines rank 4: True
GF(8) MR2: lines tested 6 | image of X_P mod nu_E has rank 1: True | any <=5 points independent: True | any 6 points rank 5: True | all directions span 5 (quartics): True | pure square in span of two squares is one of them: True
GF(8) pencil: points tested 8 | nu-directions through P span 2: True | projected q of any <=4 lines independent: True | any 5 lines rank 4: True
GF(4) pencil unions (biased=False): unisolvent sets 200 | max lines in union of j pencils j=1,2,3: 4 7 9 | bounds 4,7,9 respected: True
GF(4) pencil unions (biased=True): unisolvent sets 200 | max lines in union of j pencils j=1,2,3: 4 7 9 | bounds 4,7,9 respected: True
GF(8) pencil unions (biased=False): unisolvent sets 100 | max lines in union of j pencils j=1,2,3: 4 7 9 | bounds 4,7,9 respected: True
GF(8) pencil unions (biased=True): unisolvent sets 100 | max lines in union of j pencils j=1,2,3: 4 7 9 | bounds 4,7,9 respected: True
```

**hergeleitet (Prosa)** — Anmerkungen: In (1) werden alle projektiven Punkte von E benutzt, auch Fernpunkte. Für die Unabhängigkeit zählt nur projektive Verschiedenheit. Bei Einerblöcken ist X_P ein Unterraum des hier getesteten P²⊗(P^[2])^⊥, also gilt die Rangschranke eins erst recht. In (2) ist über GF(4) jede Fünferauswahl das ganze Büschel (q + 1 = 5 Geraden). In (3) gilt Unisolvenz als Rang zehn der kubischen Auswertungsmatrix. Die Maxima 4, 7, 9 werden erreicht, die Schranken sind in diesen Stichproben also scharf.
