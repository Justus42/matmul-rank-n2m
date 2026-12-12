> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 17:13
> - Batch: Auftrag claude:msgbatch_01KdooaDBCfdWD49wMBsk1hr, abgegeben 12.12.2026, 16:55, fertig 12.12.2026, 17:07
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 54.847 · Ausgabe 110.133 (davon Denken 103.065)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,42 US-$ (Eingabe 54.847 × 4 $/M, Ausgabe inkl. Denken 110.133 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Dichte Blöcke: Defektbilanz, duales Kriterium, drei Strukturlemmata, Reichweite

## 0. Ergebnis in Kürze

- **Kein Konstruktionssatz und kein Hindernis für die ganze Klasse.** Ich liefere eine Kennzahl, ein duales Kriterium, drei Lemmata und eine Schranke für ein Teilregime. Gerechnet habe ich nur Handproben am G2-Kern.
- **hergeleitet:** In der Klasse x = σ = 0 gilt 5r = 24m + δ mit dem Gesamtdefekt δ = Σ_c δ_c = ℓ − 3e. Die Steigung hängt nur an θ = δ/e. Alle bisherigen Blöcke haben θ ≥ 4; der 64er-Block hat θ = 4, und die Blöcke mit ℓ = 28, 42 ebenfalls.
- **hergeleitet:** Die Annahme D̃ ≤ 3ℓ ist trivial wahr, weil Ñ_c ⊂ K^{Ω_c} ist. Die Folgerung e ≤ ℓ/3 ist dieselbe wie 3e ≤ ẽ ≤ ℓ in Satz 7. Scharf ist sie nicht: Die übernommenen Untergrenzen geben δ ≥ 7 für m ≥ 12 und θ ≥ 3/4 für jeden Block.
- **hergeleitet:** Im Vollrang-Regime (alle lokalen Ränge gleich e) ist die Steigung 5 − 1/(2p − 4) bei p farbigen Punkten, und es gilt p ≥ 9. Dort ist 69/14 die Grenze, auch ohne Linearität. Alles unter 69/14 braucht Punkte mit lokalem Rang < e.
- **Erklärung der Treffer:** Wiederholte Tripel machen aus einer Gewichtsspalte je Gerade einen Unterraum. Dessen Zerlegungen an den drei Punkten der Geraden müssen nicht zueinander passen. Dazu kommen Punkte niedrigen Rangs aus der Mutation.
- **Geminis Codelesart:** Als Wörterbuch stimmt sie und lässt sich schärfen (§2). Die genannte Schur-Produkt-Literatur hilft nach meiner Einschätzung nicht (§6).
- **vermutet:** Wachsende Dichte verlangt viele Gewichte bei kleinen lokalen Rängen. Dafür habe ich keinen Kandidaten.

## 1. Eine Kennzahl

**hergeleitet** — Mit δ_c = |Ω_c| − 2·dim N_c und δ = Σ_c δ_c gilt bei x = σ = 0:

- δ = ℓ − 3e, m = 5e/2 + δ, r = 12e + 5δ, also **5r = 24m + δ**.
- D − δ = 9e/2. Mit p_eff = D/e ist θ = δ/e = p_eff − 9/2.
- r/m = (24 + 10θ)/(5 + 2θ) = 5 − 1/(2·p_eff − 4).

| Block | e | ℓ | m | δ | θ | r/m |
|---|---:|---:|---:|---:|---:|---|
| Fano-Paar (F₂) | 2 | 17 | 16 | 11 | 5,5 | 79/16 |
| compact | 2 | 16 | 15 | 10 | 5 | 74/15 |
| M7 | 2 | 15 | 14 | 9 | 4,5 | 69/14 |
| G2 | 4 | 29 | 27 | 17 | 4,25 | 133/27 |
| klein | 2 | 14 | 13 | 8 | 4 | 64/13 |

**übernommen, umgerechnet** — Die Untergrenzen in dieser Sprache:

- 24m + 7 ≤ 5R (m ≥ 12) heißt δ ≥ 7.
- 63/13 heißt θ ≥ 3/4, also e ≤ 4ℓ/15. Das gilt für jeden einzelnen Block, weil direkte Summen die Steigung halten.
- 354/73 heißt θ ≥ 9/11.

Folgen:

- Mit e = 2 ist nur noch δ = 7 besser als der 64er-Block. Das ist ℓ = 13, m = 12, r = 59 und liegt genau auf der Untergrenze. ℓ = 12 und ℓ = 11 hätten δ < 7.
- Jeder Block unter 64/13 hat ℓ < 7e. Die ersten Ziele mit e ≥ 4 sind (e, ℓ) = (4, 27) mit 123/25 und (6, 41) mit 187/38.
- Die Lücke liegt zwischen θ = 4 (gefunden) und θ ≈ 0,75 bis 0,9 (Untergrenzen).

## 2. Duales Kriterium und Wörterbuch

**hergeleitet** — Sei Dep_c = (N_c ∗ L_c)^⊥ ⊂ K^{Ω_c}. Aus dem Beweis von Satz 7 folgt:

- Die Schlupfformen sind der Kern der Summenabbildung ⊕_c Dep_c → K^Ω.
- Ein Block mit x = σ = 0 liegt genau dann vor, wenn gilt:
  - dim Dep_c = δ_c an jedem Punkt,
  - die Dep_c sind in K^Ω unabhängig,
  - ihre Summe ist (M ∗ G)^⊥.

**Klasse 𝔐.** N_c = M|_{Ω_c}. So baut ChatGPT alle dichten Kerne. Jeder Term trägt seine Gewichtsspalte a_t ∈ K^e. Am Punkt c ist V_c der Spann der Spalten und k_c = dim V_c. Sei b_t = a_t ⊗ η_t ∈ K^e ⊗ (K³)*. Dann lauten die Bedingungen:

- **(B1)** Die b_t mit t ∈ Ω_c spannen V_c ⊗ x_c^⊥ auf.
- **(B2)** Jede lineare Abhängigkeit der ℓ Vektoren b_t ist eindeutig Summe von Abhängigkeiten innerhalb einzelner Fächer. Der Abhängigkeitsraum hat Dimension δ.
- Dazu kommen dim M = e genau und N ∩ F_t = 0.

**Wörterbuch.**

- m ist die Zahl der redundanten lokalen Prüfgleichungen des Tanner-Codes M, nämlich Σ_c codim N_c − codim M.
- Die Dimension von U^⊥ ist dieselbe Zahl für den verdrehten Code M̃.
- Ein Block ist also ein Gewichtscode mit sehr vielen redundanten Prüfungen, dessen verdrehter Code keine hat. Geminis „Grassmann-Transversalität“ ist die zweite Hälfte davon.

## 3. Drei Strukturlemmata

**hergeleitet** —

**Paarlemma.** Sei σ = 0, und seien c, d farbige Punkte verschiedener Farbe. Γ sei die Menge der Terme durch beide. Dann ist N_c|_Γ + N_d|_Γ = K^Γ. In 𝔐 sind die Spalten auf Γ linear unabhängig, also |Γ| ≤ e.

- Grund: Alle η_t auf Γ sind proportional. Eine Abhängigkeit γ der skalierten Spalten gibt die Schlupfform λ_{t,c} = γ_t, λ_{t,d} = −γ_t, sonst null.
- Folge: ℓ ≤ e·p_i·p_j für je zwei Farben.
- Das verschärft Geminis Multiplizitäts-Kappe. Linearität braucht es nicht.

**Fette Geraden.** Die Terme eines gefärbten Tripels τ bilden zusammen H_τ ⊗ K² ⊗ A_τ.

- Basiswechsel in A_τ ändert den Block nicht. Die Invariante ist die Anordnung der Unterräume W_τ ⊂ K^e mit dim W_τ = a_τ.
- Der Dualraum von K^m besteht aus den Flüssen: Vektoren w_{τ,c} ∈ W_τ je Inzidenz, mit Summe null um jede Gerade und an jedem Punkt.
- Schlupfformen sind dieselben Familien mit der Punktbedingung Σ_τ w_{τ,c} ⊗ η_τ = 0.
- Ein Block ist genau dann eine direkte Summe, wenn die Anordnung zerfällt. Zusammenhang des Spaltenmatroids prüft das nicht.

**Punktsatz.** Die Spalten je Gerade durch c seien unabhängig.

- Bei **zwei Geraden** gilt (B1) genau dann, wenn W₁ = W₂ = V_c ist. Dann ist δ_c = 0.
- Bei **drei Geraden** gilt (B1) genau dann, wenn (V_c; W₁, W₂, W₃) direkte Summe ist aus Kanten (Gerade in genau zwei der W_i) und Triaden (Gerade in allen dreien). Dann ist δ_c = dim(W₁ ∩ W₂ ∩ W₃) die Zahl der Triaden.
  - Grund ist die Klassifikation der Dreiunterraumsysteme (**übernommen, Erinnerung**). Die Typen (1;1,0,0) und (2;1,1,1) verletzen (B1) je um eins.
- Ab **vier Geraden** gibt es weitere kostenfreie Typen, etwa vier Geraden in K² mit abweichendem Doppelverhältnis.

Folgen:

- Die gleichen Spalten am Mutationspunkt sind von (B1) erzwungen, keine Wahl der Suche.
- Ein Template, in dem jeder Punkt nur zwei Geraden hat, trägt in 𝔐 keinen Block. Für das vollständige Vierseit mit Multiplizitäten ist ẽ = 4e, also x ≥ e.
- Über F₂ hat jeder Punkt höchstens drei Geraden. Jeder Block aus 𝔐 besteht dort lokal nur aus Kanten und Triaden, mit genau δ Triaden. Ob das den Befund (x, σ) = (1, 1) erklärt, weiß ich nicht.

**gerechnet (Hand, am G2-Kern)** —

- Die vier Spalten auf (0, 30, 31) und die vier auf (45, 30, 15) sind über GF(7) unabhängig.
- Am Punkt (2, 1) ist δ = 2 nur möglich, wenn die Räume der Tripel (8, 1, 15) und (0, 1, 6) gleich sind. Für eine Spalte geprüft: (6,0,0,6) = 3·(2,1,1,0) + 2·(0,2,2,3).
- Die Defekte 1 am Punkt (1, 8) und 3 am Punkt (2, 30) sind die Dimensionen der Dreifachschnitte, die die Tabelle erwarten lässt.

## 4. Was die Blöcke möglich macht

**hergeleitet, als Erklärung** —

- In dünnen linearen Kernen trägt jede Gerade eine Spalte. Ein Punkt mit drei Geraden ist dann eine Triade und kostet 1. Kanten sind starr. Das ist die Welt der Sätze 5, 6 und 10′.
- Mit wiederholten Tripeln trägt eine Gerade einen Raum W_τ. An jedem ihrer drei Punkte zerfällt er anders in Kanten- und Triadenanteile. Diese drei Zerlegungen brauchen keine gemeinsame Basis. Ein Punkt mit Rang 4 und neun Termen kostet dann 1 statt 3.
- Punkte niedrigen Rangs senken p_eff unter 9. Der 64er-Block hat D = 17, ungerade, bei e = 2. Er enthält also eine ungerade Zahl von Punkten mit Rang 1.
- Beides liegt außerhalb von 𝔓: keine privaten Terme, nicht linear.

## 5. Wie weit die Klasse reicht

**hergeleitet** — **Vollrang-Schranke.** Sei ein Block in 𝔐 gegeben, in dem alle k_c = e sind. Dann ist p ≥ 9 und r/m ≥ 69/14.

- ℓ = (p − 3/2)·e.
- Aus δ_c ≥ 0 folgt p_i ≤ ℓ/(2e), also p_i ≤ p_j + p_k − 2.
- Das Paarlemma gibt p − 3/2 ≤ p_i·p_j.
- Mit p₁ ≤ 2 ist das unerfüllbar. Also sind alle p_i ≥ 3.

Was das bedeutet:

- Mehr Punkte verschlechtern in diesem Regime die Steigung. Multiplizitäten auf Hesse, PG(2,q) oder größeren Netzen hochzuziehen führt von 69/14 weg, solange die lokalen Ränge voll sind.
- Multiplizitäten allein skalieren nicht, wegen a_τ ≤ e.
- Unter 69/14 kommt man in 𝔐 nur mit Punkten vom Rang < e. In der größeren Klasse kommen lokale Codes N_c ⊋ M|_c und einfarbige Relationen hinzu, die keine Fächer sind.

**überschlagen, nicht belastbar** — Charakter-Ansatz auf zyklischen Netzen der Ordnung n, Multiplizität 1:

- Das Gewicht wird von Charakterpaaren S aufgespannt, mit Projektionsgrößen s₁, s₂, s₃. Die Bilanz verlangt 3|S| = 2n·(s₁ + s₂ + s₃) − 2n².
- Produktmengen aus Untergruppen vom Index d bräuchten 2d² − 6d + 3 = 0. Index 2 ist überbestimmt, Index 3 unterbestimmt.
- Intervallförmige S geben nach meiner Zählung höchstens e/ℓ ≈ 0,11, also θ ≈ 5,8.
- Lokale Auswertungscodes in der Büschelkoordinate haben außerdem ein kleines Schur-Produkt (Dimension k + 1 oder k + 2 statt 2k). (B1) ist dort verletzt, wenn die Exponenten nicht ausgedünnt sind.

**vermutet** —

- θ = 3,5 ist nur bei e = 2, ℓ = 13 möglich. Das entscheidet die laufende Rechnung.
- Mäßige Gewinne (θ zwischen 3 und 4 bei e ≥ 4) halte ich für möglich. Sie brauchen mehrere Punkte niedrigen Rangs in einer Anordnung, die nicht zerfällt.
- θ deutlich unter 3 verlangt e ≫ k_c: viele Gewichte, jedes sieht im Mittel weniger als 7,5 Punkte, bei Prüfredundanz m ≈ ℓ. Zufallsmutation findet so etwas nach meiner Einschätzung nicht.

**offen** — Eine Schranke für θ innerhalb der Klasse, die über die allgemeinen Untergrenzen hinausgeht. Ebenso ein direkter Grund für δ ≥ 7 in der Klasse.

## 6. Zu Geminis Lesart

- **Trägt:** das Tanner-Bild und die Transversalität. §2 macht daraus zwei Redundanzzahlen.
- **Trägt nicht:** der Verweis auf Schur-Produkt-Codes aus dem Secret Sharing. Dort sucht man Codes mit kleinen oder strukturierten Produkten. Hier muss N_c ∩ u·N_c = 0 sein; das ist der generische Fall und braucht keine Theorie.
- **Nützlicher:** die Darstellungstheorie von Unterraumanordnungen am Punkt (Punktsatz) und die Sicht von (H) als Zählbedingung vom Laman-Typ.
- **Ungeprüfte Annahme:** siehe §0. Sie ist wahr, aber nicht scharf.
- **Vorschlag „höherer Punktgrad“:** im Vollrang-Regime falsch herum (§5).

## 7. Tests mit endlichen Rechnungen

- **T1, Vorhersagen an allen gespeicherten Kernen (64, 69, 128, 133, 192, 197).**
  - Spalten je Punktpaar (c, d) unabhängig; bei e = 2 höchstens zwei Terme je Paar.
  - An Punkten mit drei Geraden: Zerlegung in Kanten und Triaden, δ_c gleich dem Dreifachschnitt.
  - An Punkten mit vier Geraden: lokalen Typ ausgeben.
  - m gleich der Prüfredundanz von M.
- **T2, Zerfall.** Für die Blöcke mit ℓ = 28, 42, 43 die Algebra aller X ∈ End(K^e) mit X·W_τ ⊂ W_τ berechnen. Ein Idempotent ≠ 0, 1 heißt direkte Summe. Erwartung: unklar; bei Zerfall sind es verkleidete Summen des 64er-Blocks.
- **T3, Negativkontrollen.**
  - Vierseit mit Multiplizitäten a_τ = e: Erwartung ẽ = 4e, x ≥ e.
  - Neun Ebenen in K⁶ auf L9, an jedem Punkt drei Kanten (δ = 0, wäre r = 72 bei m = 15): Erwartung unmöglich. Die erste verletzte Bedingung zeigt, woher δ ≥ 7 kommt.
- **T4, Rangmuster-Suche für (e, ℓ) = (4, 27), (4, 26), (6, 41).**
  - Vorfilter: Σ k_c = ℓ + 3e/2, a_c ≥ 2k_c, |Γ_cd| ≤ dim(V_c ∩ V_d), der Punktsatz und (H′).
  - Dann erst V_c wählen und W_τ zufällig im Schnitt der drei V_c ziehen.
- **T5, F₂.** Blöcke aus 𝔐 als reine Kanten-Triaden-Strukturen auf den 42 gefärbten Fano-Geraden aufzählen, mit e = 2 und e = 4.

## 8. Lücken

- Alle Herleitungen sind Handarbeit. Der Punktsatz stützt sich auf eine erinnerte Klassifikation.
- Die Vollrang-Schranke gilt nur in 𝔐 bei k_c = e überall.
- Die Daten des 64er-Kerns lagen mir nicht vor. Die Aussagen über ihn sind Vorhersagen.
- Außerhalb von x = σ = 0, also bei einfarbigen Relationen über mehrere Punkte und bei Δ_A > 0, sage ich nichts.
- Die Neuheit habe ich nicht recherchiert.

**Steigung:** unverändert. Für jeden Körper mit GF(7), GF(11) oder GF(13) als Primkörper liegt lim R/m zwischen 63/13 bzw. 354/73 und 64/13 (beides übernommen). In der Klasse x = σ = 0 ist die Steigung 24/5 + δ/(5m). Im Vollrang-Regime von 𝔐 ist 69/14 die Grenze (hergeleitet).
