Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenbeispielsuche zu dim C₄ ≥ 7 für zulässige Blocksysteme (A₉, u_Ω = 7)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claudecode-c4-blocksysteme.md`. Skript: `claudecode-c4-blocksysteme.py` im selben Ordner.

**hergeleitet (Prosa)** — Ergebnis in einem Satz: Über GF(4), also auch über GF(16), gibt es eine direkte Blockzerlegung mit sieben Zweierblöcken und drei Einerblöcken, die alle Bedingungen aus Schritt 1 erfüllt, die sich eindeutig ablesen lassen und ohne die zehn Ω-Geraden auskommen. Dazu gehören (S1), (T10) und (T13) in der Fassung von Opus, mit einer defekten Geraden. Sie hat dim C₄ = 6 (§3). Die geometrische Fassung aus `opus-gegenlesung-a9-typ3.md` §5 („jede Blockzerlegung, die die Rahmenbedingungen aus (T10) und (S1) erfüllt, hat dim C₄ ≥ 7“) trifft auf dieses System nicht zu. Das System lässt sich aber nicht zu zehn Ω-Geraden ergänzen (§3.4). Außerdem folgt dim C₄ ≤ 6 aus den vollen Geradendaten schon von selbst (§1.3). Eine brauchbare geometrische Fassung müsste also zwischen diesen beiden Stufen liegen.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Gelesen auf `main` bei `8aa7eb33e8ea8d2b47c0394f51dec39ab35f999e`:

| Datei | Blob-SHA | Umfang |
|---|---|---|
| `CLAUDE.md` | `a50ce44b9114b81d01f26ba003c4298376d18aed` | ganz (eingeblendet) |
| `versuche/README.md` und Kopf aller `versuche/V-*.md` | – | Ziel, Idee, Scheitern |
| `erkundung/char2-allgemein/claude/auftrag-claudecode-c4-blocksysteme.md` | `e015bc24868af41e5dc242fc5cc0ff7b21fcc73e` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` (T3) | `6da6e91661a0e70affff86a9304754e5cbb36ccf` | ganz |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-typ3.md` (OT) | `2fdacb0c5a4cf097973d3aa2fceaf76bc6416ce5` | ganz, mit Skript |
| `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` (SÄ) | `026c8970021446e595dd2b32d5dc31be536c565b` | ganz |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md` | `e3460f4f98a422318acfa60b88810666c9f07876` | Übersicht, §0–§2, Urteilszeilen |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (D) | `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` | ganz |

**hergeleitet (Prosa)** — Offenlegung: Verzeichnislisten zeigten die Namen von `pruefung-*.md`-Dateien, `LOG.md` und `STATUS.md`. Keine davon habe ich geöffnet, ebenso wenig `erkundung/lage-n2m.md` und die Übergaben. Kein Subagent, kein Fremdmodell. SymPy ist in der Umgebung nicht installiert; das Skript nutzt nur die Standardbibliothek. Eingeblendeter Kontext außer `CLAUDE.md`: keiner.

**hergeleitet (Prosa)** — Verbrauch: zwei Rechenblöcke.

- **Block 1:** Vorläufe mit Wegwerfskripten außerhalb des Repos, zusammen etwa vier Minuten Rechenzeit. Der größte Lauf zog 200 000 Zufallssysteme über GF(4) (58 s). Die Ergebnisse, die der Bericht benutzt, erzeugt das gelieferte Skript neu.
- **Block 2:** Der Lauf des gelieferten Skripts, 72 s (Anhang).

Ein Folgelauf ist nicht nötig, weil Schritt 2 ein Gegenbeispiel geliefert hat.

**übernommen (Quelle)** — Bezeichnungen und Rechenweg:

- Rahmen wie in T3 §0 und D (C7): V = ker(tr: Γ²F³⊗F³ → F), dim V = 17, X_P = P²⊗G_P, π₀(P²⊗h) = P⊗h, V_∞ = ker π₀.
- A_n = Σ_P n(P) pr_P mit P₀ = 1, W₃(n) = alt(n)⊗n^[2], F₄(n) = A_n W₃(n).
- C₄ ist der Spann der fünfzehn Koeffizientenvektoren von F₄ (T3 (T16), (T23)).
- Rechenweg wie im Anhang von OT, aber exakt über die Koeffizienten statt über Stichprobenwerte. W₃(n) = Σ_{l,k} n_l n_k² E_{lk} in der Basis E_{lk} des diagonalfreien Teils, also F₄(n) = Σ_{m,l,k} n_m n_l n_k² A_m E_{lk}.
- Die 15×17-Koeffizientenmatrix wird in Blockkoordinaten aufgestellt. Ihr Rang ist dim C₄.

## 1. Bedingungen an die Blockzerlegung (Schritt 1)

### 1.1 Erste Sorte: nur Blockzerlegung

| Nr. | Bedingung | Fundstelle | Im Skript |
|---|---|---|---|
| B1 | V = ⊕_P X_P direkt; X_P = P²⊗G_P; P₀ = 1; Punkte paarweise verschieden; G_P ⊆ (P^[2])^⊥; dim G_P ∈ {1,2}; Σ dim G_P = 17 | D (C7); SÄ §0; T3 §0 | `c4_matrix` (gibt None, wenn nicht direkt) |
| B2 | Ein Block der Dimension d trägt 2d der 34 Y-Stellen | SÄ §0 (Basis (z_s, β_s z_s) der 34 Y-Stellen), SÄ §1.3 (lokale Determinanten vom Grad 2 bzw. 4) | Gradbedingung in `triangle_designs` |
| B3 | Jede der zehn gesättigten Klassen sitzt an drei verschiedenen, nicht kollinearen Blockpunkten mit lokaler Vielfachheit eins | SÄ (S1), (S2); Opus SÄ Kontrollpunkt 1 | `triangle_designs` |
| B4 | Die Viererklasse hat vier Stellen. Die Matrix C hat Rang drei, also gibt es mindestens drei nicht kollineare Trägerpunkte. An einem Einerblock liegt höchstens eine ihrer Stellen (Typ I: zwei verschiedene Wurzeln), an einem Zweierblock höchstens zwei | SÄ (S19), §1.3 Typ I, §3.2 (Kapazität 2 dim G_P) | μ in `triangle_designs` |
| B5 | Aus B2–B4: P liegt in genau 2 dim G_P − μ_P Dreiecken, Σ μ_P = 4 | **hergeleitet (Prosa)** aus B2–B4 | wie B3 |
| B6 | (S18): Mindestens fünf, ohne Q-Block mindestens sechs Klassen haben eine Typ-III-Stelle außerhalb Q. Diese Stellen liegen an mindestens zwei Zweierblöcken mit vier verschiedenen lokalen Spektralwerten. Blockfassung: ≥ 5 Dreiecke mit einer Ecke an einem Zweierblock mit μ_P ≤ 1, an ≥ 2 verschiedenen Blöcken | SÄ (S16)–(S18); Opus SÄ Kontrollpunkt 6 | `type3_assignment` |
| B7 | ρ = 3; K = supp k hat mindestens fünf Punkte und ist nicht kollinear | T3 (T10); D (C16), §3.2, §4 | `analyse` |
| B8 | D⁺ = ⟨k,Tk,Nk⟩ ⊆ X_K ∩ V_∞ hat Dimension drei, und k hat vollen Träger K. Blockfassung: X_K ∩ V_∞ enthält einen dreidimensionalen Teilraum mit einem Vektor vollen Trägers | D (C12), (C13) | `full_support_count` |

**hergeleitet (Prosa)** — B8 ist nur die Blockfassung. Dass sich D⁺ als ⟨k,Tk,Nk⟩ schreiben lässt, ist eine Aussage über T und N und gehört nicht zu den Blockbedingungen.

### 1.2 Zweite Sorte: mit Ω-Geraden, ohne T, N und Υ

| Nr. | Bedingung | Fundstelle | Im Skript |
|---|---|---|---|
| L1 | Es gibt mindestens eine defekte Gerade. Jede Ω-Gerade enthält einen affinen Punkt (a_{L,0} = 1) | D §3 (erster Absatz); Opus SÄ Kontrollpunkt 3 | Gerade y = 0 |
| L2 | Defekte Gerade bei ρ = 3: K ∩ L = ∅, regulär (k_L ≤ 5), keine Markierung, kein Zweierblock auf L, U_L ∩ X_L = 0 | D (C13) mit Tabelle; T3 (T10) | `defect_line` |
| L3 | A_{n_L} U_L = D⁺. Gleichwertig: U_L ⊆ X_L ⊕ X_K, und der Träger der Komponenten außerhalb L ist genau K. **hergeleitet (Prosa):** A_n wirkt auf X_P als n(P) ≠ 0 für P ∉ L | D (C13), (C17) | `defect_line` |
| L4 | Bei mehreren defekten Geraden ist D⁺ für alle dieselbe | D (C13), (C21) | `omega_completion` |
| L5 | (T13) in der Fassung von Opus: Ein Dreieck mit einem Typ-III-Punkt in K hat mindestens zwei Punkte in K. Hat es genau zwei, liegt der dritte auf jeder defekten Geraden und ist ein Einerblock. Bei mindestens zwei nicht konkurrenten defekten Geraden liegt das Dreieck ganz in K | T3 §2.2; OT §3 (Korrektur) | `type3_assignment` |
| L6 | Zehn Ω-Geraden mit kubisch unisolventen Normalen, höchstens vier durch einen Punkt | SÄ §0; D §2 | `cubic_rank` |
| L7 | Für eine nichtdefekte Ω-Gerade gilt U_L ⊆ X_L, also regulär m_L = 3 oder Ausnahmegerade mit d_L = 8 | D (C6) mit s = 0, (C10), Tabelle nach (C13) | `omega_completion` (≥ 3 markierte Blöcke) |
| L8 | Volle Defektgleichung: A_{n_L}Tz_L = s_L Tk mit demselben Vektor Tk ∈ D⁺ für alle L | D (C12), (C21); T3 (T17) | nicht im Suchfilter (§1.3) |
| L9 | Rangbedingung (26): Die Projektionen der z_ω, ω ∈ Ω, spannen jedes X_P | D §6, nach (C21); Quelle „Hauptgrundlage“ nicht gelesen | nicht benutzt |

**hergeleitet (Prosa)** — Bewusst nicht aufgenommen, weil sie T, N, Υ, χ, g₁, g₂ oder Spektralwerte brauchen: (S3)–(S15), (S19) mit J und Δ, (S20), (T1)–(T7), (T8)/(T9), (T11), (T12), (T14)–(T22) und (C14)/(C15). Für eine volle Realisierung braucht man außerdem elf verschiedene F-rationale Spektralwerte (SÄ §5). Der Körper muss also mindestens elf Elemente haben, unter k ≤ 4 also GF(16). Rang, Kollinearität und Trägerbedingungen bleiben bei Körpererweiterung erhalten. Ein System über GF(4) ist deshalb auch eines über GF(16) ⊇ GF(4).

### 1.3 Warum die vollen Geradendaten dim C₄ ≤ 6 schon erzwingen

**hergeleitet (Prosa)** — Für jede Gerade L gilt W₃(n_L) = alt(n_L)⊗n_L^[2] ∈ U_L. Ist U_L ⊆ X_L, so folgt F₄(n_L) = A_{n_L}W₃(n_L) = 0. Unter L7 verschwindet F₄ daher an jeder nichtdefekten Normalen. U_L ⊆ X_L gilt insbesondere, wenn L drei verschiedene markierte Punkte P_i trägt: Die P_i²⊗n^[2] spannen dann U_L, weil die Quadrate dreier verschiedener Punkte einer projektiven Geraden unabhängig sind. Gibt es genau eine defekte Gerade L₀, so annulliert jede Linearform ℓ mit ℓ(F₄(n_{L₀})) = 0 die Funktion ℓ∘F₄ an allen zehn Normalen. ℓ∘F₄ liegt dann im fünfdimensionalen Kern von ev₄ (T3 (T22)). Also ist dim C₄ ≤ 5 + 1 = 6. Bei t ≥ 2 defekten Geraden folgt mit L4 nur dim C₄ ≤ 5 + min(t,3). Mit L8 liegen alle F₄(n_L) in F·Tk, und dim C₄ ≤ 6 gilt für jedes t. Das ist das Argument von (T23).

**hergeleitet (Prosa)** — Folgerung für die geometrische Fassung: Nimmt man L6–L8 in die Rahmenbedingungen auf, ist dim C₄ ≤ 6 für jedes zulässige System von selbst erfüllt. Dann besagt „zulässig ⇒ dim C₄ ≥ 7“ nur noch, dass es kein zulässiges System gibt, und ist nicht leichter als der volle Ausschluss (vgl. OT §5). Sinnvoll prüfbar ist die Fassung also nur mit B1–B8 und einem Teil von L1–L5. Genau dort habe ich gesucht.

### 1.4 Offene Punkte der Ablesung (Abbruchregel)

**offen** — Folgende Punkte ließen sich aus den Quellen nicht eindeutig ablesen:

- O1: Ob zwei gesättigte Klassen dasselbe Punktetripel haben dürfen. Ich verlange paarweise verschiedene Dreiecke, also die stärkere Fassung.
- O2: Die Lage von Q ist kein Blockdatum. Ich verlange B6 so, dass es auch ohne Q-Block, also mit mindestens sechs Klassen, erfüllt ist. Das Gegenbeispiel hat zehn.
- O3: Die Rangbedingung L9 stammt aus einer Quelle, die ich nicht gelesen habe. Ich habe sie nicht als Filter benutzt.
- O4: Der Vektor k muss F-rational sein. Ich prüfe den vollen Träger über dem Körper des Systems selbst, über GF(4).

## 2. Abgesuchte Familien (Schritt 2)

**hergeleitet (Prosa)** — Symmetrie: dim C₄ und alle Bedingungen B1–L7 sind unter AΓL(2,F) invariant, also unter affinen Abbildungen der Ebene P₀ = 1 zusammen mit Frobenius. Dabei geht P über in gP, G_P in (g^[2])^{−T}G_P und n in n g^{−1}. W₃ ist kovariant, weil in Charakteristik 2 die Diagonale von (gP)(gP)^T gleich g^[2]P^[2] ist. A_n ist kovariant, weil g die Koordinate P₀ festhält. Projektive Abbildungen, die die Ferngerade bewegen, skalieren A_n blockweise ungleich und sind keine Symmetrie. In einem Vorlauf habe ich die Invarianz an 220 Bildern von elf Treffern nachgerechnet. AGL(2,4) ist transitiv auf den affinen Geraden, daher darf die defekte Gerade L = {y = 0} sein.

| Abschnitt | Körper | Familie | Fälle | dim C₄ ≤ 6 | davon Stufe 2 erfüllt |
|---|---|---|---|---|---|
| S0 | GF(2) | alle | 0 (nur vier affine Punkte, mindestens neun nötig) | – | – |
| S1 | GF(4) | zufällig, b = 3…8 Zweierblöcke, ohne Geradenbedingung | 40 000 (davon 17 481 direkt) | 18 (b = 7: 1, b = 8: 17) | nicht untersucht (ohne Gerade) |
| S2 | GF(4) | **erschöpfend** für b = 8 und b = 7: L = {y = 0}, Zweierblöcke außerhalb L (Bahnvertreter unter Stab(L), Ordnung 288), Einerblöcke an allen Lagen mit allen auf L unmarkierten Richtungen | b = 8: 7 Vertreter, 252 Fälle; b = 7: 8 Vertreter, 63 248 Fälle | b = 8: 0; b = 7: 11 | 11 von 11 |
| S3 | GF(4) | wie S2, zufällig, b = 6, 5, 4, 3, 2, 1 | je 12 000 | 0 | – |
| S4 | GF(8) | wenige Geraden (2 bzw. 3), drei konkurrente Geraden, Frobenius-Kurve y = x², Frobenius-Kurve und Gerade, Einerblöcke mit G_P = Basisvektor von (P^[2])^⊥, viele Einerblöcke (b ≤ 3), zufällig | je 500 | 0 (nur 8, einmal 7) | – |
| S4 | GF(16) | dieselben acht Familien | je 500 | 0 (nur 8) | – |
| S6 | GF(16) | ein Block des Gegenbeispiels bewegt sich, alle anderen fest | 7 × 256 Lagen, 3 × 17 Richtungen | nur die Ausgangslage; einzige Ausnahme: Einerblock 7 auf L | – |

**hergeleitet (Prosa)** — Beobachtungen:

- Über GF(4) tritt dim C₄ = 6 nur mit sieben oder acht Zweierblöcken auf. Mit der Geradenbedingung bleibt nur b = 7.
- Kleiner als 6 kam dim C₄ nirgends vor.
- Strukturierte Familien über GF(8) und GF(16) gaben in diesen Stichproben stets 8, mit einer einzigen 7.
- Punkte auf der Frobenius-Kurve y = x² geben über GF(16) nie eine direkte Zerlegung, in keiner der 500 Proben.

## 3. Gegenbeispiel

### 3.1 Daten

**hergeleitet (Prosa)** — Körper GF(4) = GF(2)[w]/(w² + w + 1), w2 = w² = w + 1. Punkte P = (1, x, y), Blöcke X_P = P²⊗G_P:

| Block | P | dim | G_P | Lage |
|---|---|---|---|---|
| 0 | (1,0,1) | 2 | ⟨(0,1,0), (1,0,1)⟩ | K |
| 1 | (1,0,w) | 2 | ⟨(0,1,0), (w2,0,1)⟩ | K |
| 2 | (1,0,w2) | 2 | ⟨(0,1,0), (w,0,1)⟩ | K |
| 3 | (1,1,1) | 2 | ⟨(1,1,0), (1,0,1)⟩ | K |
| 4 | (1,1,w) | 2 | ⟨(1,1,0), (w2,0,1)⟩ | K |
| 5 | (1,w,1) | 2 | ⟨(w2,1,0), (1,0,1)⟩ | K |
| 6 | (1,w2,w) | 2 | ⟨(w,1,0), (w2,0,1)⟩ | K |
| 7 | (1,1,0) | 1 | ⟨(1,1,0)⟩ | auf L |
| 8 | (1,w,w) | 1 | ⟨(w,w,1)⟩ | K |
| 9 | (1,w2,1) | 1 | ⟨(w,w,1)⟩ | K |

- Defekte Gerade: L = {y = 0}, Normale n_L = (0,0,1). Auf L liegt nur Block 7, ein Einerblock. Er ist nicht markiert, denn (1,1,0) ist nicht proportional zu n_L^[2] = (0,0,1).
- K = {0,…,6, 8, 9}, |K| = 9, nicht kollinear. D⁺ = A_{n_L}U_L hat Dimension drei, liegt in V_∞ und enthält 21 Vektoren mit vollem Träger K.
- Viererklasse: μ = 1 an den Blöcken 6, 7, 8, 9. Die Blöcke 6, 8 und 9 sind nicht kollinear.
- Zehn Dreiecke (Blocknummern), in Klammern die gewählte Typ-III-Ecke: (0,1,3) [0], (0,2,3) [0], (0,1,4) [0], (0,1,5) [0], (1,2,3) [1], (2,3,4) [2], (2,5,6) [2], (4,5,6) [4], (4,5,7) [4], (6,8,9) [6].

### 3.2 Nachrechnung der Bedingungen

**hergeleitet (Prosa)** — Das Skript prüft in S5:

- B1: Die Zerlegung ist direkt, Σ dim G_P = 17, und G_P ⊥ P^[2] gilt an allen Blöcken.
- B3–B5: Jedes Dreieck ist nicht kollinear, die zehn sind paarweise verschieden, und jeder Block hat den Grad 2 dim G_P − μ_P.
- B6: Alle zehn Dreiecke haben eine zulässige Typ-III-Ecke, verteilt auf fünf verschiedene Zweierblöcke (0, 1, 2, 4, 6). Jeder davon hat μ ≤ 1.
- L5: Das Dreieck (4,5,7) hat genau zwei Punkte in K. Sein dritter Punkt, Block 7, liegt auf L und ist ein Einerblock. Die übrigen Dreiecke mit Typ-III-Ecke liegen ganz in K.
- B7, B8, L2, L3: wie in §3.1.

### 3.3 dim C₄

**hergeleitet (Prosa)** — Die 15×17-Koeffizientenmatrix hat über GF(4) den Rang 6. Also verschwinden alle 7×7-Minoren. Unabhängige Gegenrechnung nach dem Weg von OT: Über GF(16) mit der Einbettung w ↦ Wurzel von X² + X + 1 haben die 300 Werte F₄(n) an zufälligen n ebenfalls Rang 6, und π₀F₄(n) = 0 gilt an allen Stichproben. Die Koeffizientenrechnung über GF(16) gibt dim C₄ = 6.

### 3.4 Was dem Gegenbeispiel fehlt

**hergeleitet (Prosa)** — Stufe 3 (L4, L6, L7) ist nicht erfüllbar:

- Über GF(4) tragen sieben affine Geraden mindestens drei markierte Blöcke und kommen damit als nichtdefekte Ω-Geraden in Frage. Dazu kommt nur eine defekte Gerade mit demselben D⁺, nämlich L.
- Die acht Normalen haben kubischen Rang 8 < 10.
- Über GF(16) ändert sich das nicht: wieder sieben plus eine Gerade, kubischer Rang 8. Ausnahmegeraden (mehr als fünf Blöcke auf L) kommen nicht in Frage, weil jede Gerade über GF(16) höchstens vier Blöcke des Systems trägt.
- Zehn Ω-Geraden lassen sich also über GF(16) nicht unterbringen.

**hergeleitet (Prosa)** — Das Beispiel ist starr. Bewegt man einen der sieben Zweierblöcke an irgendeine andere Stelle von AG(2,16), so ist dim C₄ = 8 oder 7, oder die Zerlegung ist nicht direkt. Bei den Einerblöcken 8 und 9 gibt unter den 17 Richtungen nur die gewählte dim C₄ = 6. Nur die Richtung von Block 7 auf L ist frei: 16 von 17 Richtungen geben 6, die siebzehnte ist nicht direkt.

**hergeleitet (Prosa)** — Die übrigen zehn Treffer von S2 erfüllen Stufe 2 ebenso. Sechs davon haben |K| = 9, vier haben |K| = 6.

## 4. Was offen bleibt

**offen** — Folgende Fragen habe ich nicht beantwortet:

- Den Ort dim C₄ ≤ 6 habe ich nicht symbolisch bestimmt, weder als Minorenideal noch über SymPy. In den Ein-Punkt-Familien von S6 besteht er über GF(16) aus der Ausgangslage allein. Ob die zugehörigen Minorengleichungen in Erweiterungskörpern weitere Nullstellen haben, ist nicht untersucht.
- Ich habe kein Beispiel mit dim C₄ ≤ 6 gefunden, das nicht schon über GF(4) lebt. Über GF(8) und GF(16) gaben die strukturierten Familien in den Stichproben stets 8.
- Eine Erklärung, warum gerade die GF(4)-Konfigurationen den Rang senken, habe ich nicht. Im Gegenbeispiel verschwindet F₄ an sieben Normalen, nämlich an denen mit drei markierten Blöcken (§1.3). Das allein erklärt den Rang 6 nicht.
- Eine geometrische Fassung, die L7 und L6 teilweise aufnimmt, etwa „mindestens neun Geraden mit drei markierten Blöcken und unisolventen Normalen“, habe ich nicht formuliert und nicht abgesucht. §1.3 zeigt, dass die volle Fassung keine eigene Aussage mehr ist.

## Anhang: Aufruf, Laufzeit, Rohausgabe, Prüfsumme

**hergeleitet (Prosa)** — Rahmen des Laufs:

- Aufruf im Ordner `erkundung/char2-allgemein/claude/`: `python3 -I -B claudecode-c4-blocksysteme.py`.
- Python 3.13, nur Standardbibliothek, Seed 20261208.
- Laufzeit 72 s (real 1m11.9s).
- SHA-256 des Skripts: `6fac32df35cf1a1ee7de7497b810a6df58821bbd9d0d310a13bdd491f08cb0a9`.

Rohausgabe:

```
seed 20261208

== S0: GF(2) ==
affine points: 4 ; a block system needs 17 - b >= 9 points, so GF(2) has no case

== S1: GF(4), random block systems, no line condition ==
b=3 {'None': 2689, '7': 6, '8': 3972}
b=4 {'None': 2989, '7': 11, '8': 3667}
b=5 {'None': 3408, '7': 20, '8': 3239}
b=6 {'None': 3924, '7': 30, '8': 2713}
b=7 {'None': 4429, '6': 1, '7': 184, '8': 2052}
b=8 {'None': 5080, '6': 17, '7': 1031, '8': 538}
time 14.4 s

== S2: GF(4), defect line L = {y = 0}, two-blocks off L, one-blocks on L unmarked ==
AGammaL(2,4): 5760  stabiliser of L: 288
b=8: orbit representatives of two-block sets: 7; cases: 252; dim C4 distribution: {'None': 206, '7': 26, '8': 20}
b=7: orbit representatives of two-block sets: 8; cases: 63248; dim C4 distribution: {'None': 39200, '6': 11, '7': 1940, '8': 22097}
time 19.6 s
analysis of the hits with dim C4 <= 6:
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 21, Type-III triangles/blocks = (10, 5)
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 21, Type-III triangles/blocks = (10, 5)
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 21, Type-III triangles/blocks = (10, 5)
  b=7 dim=6 level-2 ok: |K|=6, full-support vectors in D+ = 27, Type-III triangles/blocks = (9, 4)
  b=7 dim=6 level-2 ok: |K|=6, full-support vectors in D+ = 27, Type-III triangles/blocks = (9, 4)
  b=7 dim=6 level-2 ok: |K|=6, full-support vectors in D+ = 27, Type-III triangles/blocks = (9, 4)
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 33, Type-III triangles/blocks = (10, 5)
  b=7 dim=6 level-2 ok: |K|=6, full-support vectors in D+ = 27, Type-III triangles/blocks = (9, 5)
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 33, Type-III triangles/blocks = (10, 5)
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 33, Type-III triangles/blocks = (10, 5)
  b=7 dim=6 level-2 ok: |K|=9, full-support vectors in D+ = 33, Type-III triangles/blocks = (10, 5)

== S3: GF(4), defect line y = 0, random sampling b = 6..1 ==
b=6: samples 12000, dim C4: {'None': 6742, '7': 53, '8': 5205}  level-2 ok among dim<=6: 0
b=5: samples 12000, dim C4: {'None': 6223, '7': 22, '8': 5755}  level-2 ok among dim<=6: 0
b=4: samples 12000, dim C4: {'None': 5626, '7': 17, '8': 6357}  level-2 ok among dim<=6: 0
b=3: samples 12000, dim C4: {'None': 5062, '7': 3, '8': 6935}  level-2 ok among dim<=6: 0
b=2: samples 12000, dim C4: {'None': 4656, '7': 6, '8': 7338}  level-2 ok among dim<=6: 0
b=1: samples 12000, dim C4: {'None': 4440, '7': 5, '8': 7555}  level-2 ok among dim<=6: 0
time 33.5 s

== S4: GF(8), GF(16), structured families (random within family) ==
GF(8) few lines (2)                                    {'8': 2, 'None': 474, 'too few points': 24}
GF(8) few lines (3)                                    {'7': 1, '8': 145, 'None': 354}
GF(8) concurrent lines (3, through origin)             {'8': 110, 'None': 381, 'too few points': 9}
GF(8) Frobenius curve y=x^2                            {'too few points': 500}
GF(8) Frobenius curve + line                           {'8': 135, 'None': 361, 'too few points': 4}
GF(8) one-blocks with G_P = coordinate perp basis vector {'8': 315, 'None': 185}
GF(8) many one-blocks (b<=3)                           {'8': 423, 'None': 77}
GF(8) subfield-free random                             {'8': 331, 'None': 169}
GF(16) few lines (2)                                    {'None': 500}
GF(16) few lines (3)                                    {'8': 187, 'None': 313}
GF(16) concurrent lines (3, through origin)             {'8': 193, 'None': 307}
GF(16) Frobenius curve y=x^2                            {'None': 500}
GF(16) Frobenius curve + line                           {'8': 192, 'None': 308}
GF(16) one-blocks with G_P = coordinate perp basis vector {'8': 418, 'None': 82}
GF(16) many one-blocks (b<=3)                           {'8': 470, 'None': 30}
GF(16) subfield-free random                             {'8': 427, 'None': 73}
time 3.6 s

== S5: counterexample (first level-2 hit of S2) ==
field GF(4) = GF(2)[w]/(w^2+w+1), w2 = w^2 = w+1;  two-blocks: 7  one-blocks: 3
  block 0: P = (1,0,1)  dim 2  G_P = <(0,1,0), (1,0,1)>
  block 1: P = (1,0,w)  dim 2  G_P = <(0,1,0), (w2,0,1)>
  block 2: P = (1,0,w2)  dim 2  G_P = <(0,1,0), (w,0,1)>
  block 3: P = (1,1,1)  dim 2  G_P = <(1,1,0), (1,0,1)>
  block 4: P = (1,1,w)  dim 2  G_P = <(1,1,0), (w2,0,1)>
  block 5: P = (1,w,1)  dim 2  G_P = <(w2,1,0), (1,0,1)>
  block 6: P = (1,w2,w)  dim 2  G_P = <(w,1,0), (w2,0,1)>
  block 7: P = (1,1,0)  dim 1  G_P = <(1,1,0)>  on L
  block 8: P = (1,w,w)  dim 1  G_P = <(w,w,1)>
  block 9: P = (1,w2,1)  dim 1  G_P = <(w,w,1)>
direct sum: True ; sum dim G_P = 17 ; G_P perp P^[2]: True
dim C4 = 6
defect line L: normal (0,0,1)  blocks on L: [7]  K = [0, 1, 2, 3, 4, 5, 6, 8, 9]  |K| = 9  dim D+ = 3  full-support vectors in D+ over GF(4): 21
4-class distribution mu: (0, 0, 0, 0, 0, 0, 1, 1, 1, 1)
triangles (block indices) and chosen Type-III vertex:
    (0, 1, 3) Type III at 0
    (0, 2, 3) Type III at 0
    (0, 1, 4) Type III at 0
    (0, 1, 5) Type III at 0
    (1, 2, 3) Type III at 1
    (2, 3, 4) Type III at 2
    (2, 5, 6) Type III at 2
    (4, 5, 6) Type III at 4
    (4, 5, 7) Type III at 4
    (6, 8, 9) Type III at 6
check degrees 2 dim G_P - mu_P: True ; triangles non-collinear: True ; pairwise distinct: True
(S18) Type-III triangles / distinct Type-III two-blocks: (10, 5)
GF(16): dim C4 (coefficients) = 6 ; rank of 300 values F4(n) = 6
pi0 F4(n) = 0 at all samples: True ; pi0 D+ = 0: True
7x7 minors: rank 6 < 7, so all 7x7 minors of the 15x17 coefficient matrix vanish
level 3 over GF(4): lines with >= 3 marked blocks: 7 ; defect lines with the same D+: 1 ; cubic rank of all their normals: 8 (ten Omega lines need 10)
level 3 over GF(16): lines with >= 3 marked blocks: 7 ; defect lines with the same D+: 1 ; cubic rank: 8

== S6: locus dim C4 <= 6 when one block of the counterexample moves (over GF(16)) ==
  two-block 0 moves over AG(2,16): {'None': 76, '6': 1, '8': 170} ; positions with dim<=6: 1 (original position: True )
  two-block 1 moves over AG(2,16): {'None': 76, '6': 1, '8': 170} ; positions with dim<=6: 1 (original position: True )
  two-block 2 moves over AG(2,16): {'None': 37, '6': 1, '7': 12, '8': 197} ; positions with dim<=6: 1 (original position: True )
  two-block 3 moves over AG(2,16): {'None': 76, '6': 1, '8': 170} ; positions with dim<=6: 1 (original position: True )
  two-block 4 moves over AG(2,16): {'None': 76, '6': 1, '8': 170} ; positions with dim<=6: 1 (original position: True )
  two-block 5 moves over AG(2,16): {'None': 76, '6': 1, '8': 170} ; positions with dim<=6: 1 (original position: True )
  two-block 6 moves over AG(2,16): {'None': 76, '6': 1, '8': 170} ; positions with dim<=6: 1 (original position: True )
  one-block 7, all 17 directions G_P: {'None': 1, '6': 16}
  one-block 8, all 17 directions G_P: {'None': 1, '6': 1, '7': 15}
  one-block 9, all 17 directions G_P: {'None': 1, '6': 1, '7': 15}
time 0.7 s

total time 71.9 s
```
