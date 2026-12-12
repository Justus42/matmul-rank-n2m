> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 12:25
> - Batch: Auftrag claude:msgbatch_01EkE1YAeL5zYF8EcWECyDpM, abgegeben 12.12.2026, 12:15, fertig 12.12.2026, 12:20
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 243.775 · Ausgabe 23.223 (davon Denken 13.965)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,44 US-$ (Eingabe 243.775 × 4 $/M, Ausgabe inkl. Denken 23.223 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 243.178 Tokens (Ursprung: Eingabe 115.178, Ausgabe 128.000), gemeldet 243.775
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Dichte der Ersparnis bei ⟨3,2,m⟩: Verklebungssatz, Kantenlemma, Grenze der Pappus-Klasse

## 0. Ergebnis in Kürze

- **Die Abbruchregel greift nicht ganz.** Für Körper außer F₂ verschiebe ich keine Seite der Lücke [63/13; 69/14]. Neu sind eine exakte Bilanz, ein Verklebungssatz und eine Klassengrenze.
- **hergeleitet (Prosa):** Die Zahl der Relationen, die keine Fächer sind, ist x = (ẽ − 3e) + (2D − D̃). Dabei ist ẽ die Dimension eines zweiten Tanner-Codes mit verdrehten lokalen Codes (§1). Es gilt dim U = 4ℓ − D − x, und das formale σ ist dim U^⊥ − x.
- **hergeleitet (Prosa):** Verklebungssatz (§2). Zwei Kerne mit σ = 1 lassen sich genau dann entlang eines gemeinsamen Teilkerns Ω₀ zu einem Kern mit σ = 0 verkleben, wenn σ(Ω₀) = 2 ist und die beiden Schlupfformen auf Ω₀ linear unabhängig sind.
  - Für einen gemeinsamen Term folgt daraus 69 bei m = 14 über jedem Körper mit mindestens drei Elementen, allein aus Satz 3.
  - Der Satz sagt bei den M7-Fehlschlägen über GF(3) den Anteil 1/4 voraus; gemessen sind 128 von 512.
- **hergeleitet (Prosa):** Kantenlemma (§3). Die Schlupfform jedes Pappus-Keims nimmt auf den beiden Termen durch einen Punkt mit zwei Geraden entgegengesetzte Werte an. Das ist ChatGPTs Kreuztensor-Lemma, hier unabhängig über die Schlupfform gerechnet.
- **hergeleitet (Prosa):** Erhaltungssatz in der Pappus-Klasse (§4). Hat jeder Keim einen privaten Term und ist der Kern linear, dann lässt sich D in einem zulässigen Kern gar nicht unter 9k senken. Jeder Versuch erzeugt mindestens eine Relation mit Q-Anteil. In dieser Klasse ist 69/14 die Grenze.
- **offen:** Außerhalb dieser Klasse liefert meine Bilanz nur e ≤ ℓ/3, also die Steigung 24/5. Das ist schwächer als 63/13. Einen allgemeinen Erhaltungssatz habe ich nicht.
- **hergeleitet (Prosa), bitte zuerst messen:** Über F₂ lassen sich zwei Fano-Keime entlang eines Terms verkleben (§5). Das gäbe ⟨3,2,16⟩ mit 79 Produkten über F₂, also 79/16 statt 84/17.
- Der Verweis „Prüfung nach Abschnitt 5“ im Auftrag hat dort kein Ziel. Zum Fall Δ > 0 habe ich nichts Neues.

## 1. Exakte Bilanz

**übernommen (Quelle)** — Bezeichnungen aus `fable-pappus-mechanismus.md` §1: F, N, ŝ_{t,i}, Ω_c, N_c, D, M, e, η_t, U.

**hergeleitet (Prosa)** — N sei von Fächern erzeugt. Neue Bezeichnungen:

- L_c ⊂ K^{Ω_c} ist der Code der Linearformen auf K³/K·x_c, ausgewertet an den Geraden η_t durch x_c. Seine Dimension ist 2, sobald zwei verschiedene Geraden vorkommen.
- Ñ_c = N_c ∗ L_c ist das komponentenweise Produkt, D̃ = Σ_c dim Ñ_c ≤ 2D.
- M̃ ⊂ K^Ω besteht aus allen ω mit ω|_{Ω_c} ∈ Ñ_c für alle c, ẽ = dim M̃.
- G ⊂ K^Ω ist der Code der Vektoren (η_t(z))_t mit z ∈ K³.

**Satz 7.**

1. Es gilt m = 2ℓ − D + e und dim U^⊥ = 2ℓ − D̃ + ẽ.
2. Ist D̃ = 2D, so ist M ∗ G ⊂ M̃ mit dim(M ∗ G) = 3e. Also ist 3e ≤ ẽ ≤ ℓ.
3. Es gilt dim U = 4ℓ − D − x mit x = (2D − D̃) + (ẽ − 3e) ≥ 0.
4. Der Kern ist genau dann farbdirekt mit unabhängigem Q, wenn x = 0 ist. Dann ist σ = 2ℓ − 2D + 3e.

*Beweis.*

- Eine Schlupfform ist eine Familie λ ∈ K^{3ℓ} mit Summe null je Term und Σ_t n_t λ_{t,c} η_t = 0 für alle n ∈ N_c. Die zweite Bedingung heißt λ|_{Ω_c} ⊥ Ñ_c.
- Der Raum der Schlupfformen ist also der Annihilator von Rep + ⊕Ñ_c, wobei Rep die je Term konstanten Vektoren sind. Der Schnitt Rep ∩ ⊕Ñ_c ist M̃. Das gibt Punkt 1.
- Für Punkt 2: Der Vektor zu μ ⊗ z hat am Term t den Eintrag μ_t·η_t(z). Verschwindet eine Summe solcher Vektoren, so liegt ihre t-Zeile in K³ auf allen drei Eckpunkten von t und ist null.
- Punkt 3 ist 3m − dim U^⊥. Die Relationen zwischen den 4ℓ Erzeugern enthalten die D Fächer, x zählt den Rest. ∎

**Bilanz.** Mit δ_c = |Ω_c| − 2·dim N_c ≥ 0 ist das formale σ gleich Σ_c δ_c − (ℓ − 3e).

- Jeder Punkt vom Typ [2,1] oder [4,2] kostet nichts, ein Dreierfächer kostet 1, ein Punkt [5,2] kostet 1.
- Aus Punkt 2 folgt ε − σ ≤ e ≤ ℓ/3 für jeden zulässigen fächererzeugten Kern. Das gibt nur 6m − ℓ ≥ 24m/5.

**Erblichkeit (H).** In einem zulässigen Kern gilt für jede Teilmenge Ω′:

D(Ω′) ≤ |Ω′| + (3/2)·e(Ω′).

Dabei zählt D(Ω′) die Fächerrelationen mit Träger in Ω′ und e(Ω′) die Gewichte mit Träger in Ω′. Der Grund: Die Relationen des Teilkerns sind genau diese Fächer, und dim R_{Ω′} ≤ 2|Ω′| − D(Ω′) + e(Ω′).

## 2. Verklebungssatz

**hergeleitet (Prosa)** —

**Satz 8.** Seien zwei zulässige Kerne mit σ₁ = σ₂ = 1 und Schlupfformen Λ₁, Λ₂ gegeben. Sie sollen einen Teilkern Ω₀ gemeinsam haben (gleiche gefärbte Tripel, Zeilenraum V₀ identifiziert). Verklebt wird über V = V₁ ⊕_{V₀} V₂. Dann sind gleichwertig:

- (i) der verklebte Kern ist zulässig mit σ = 0;
- (ii) σ(Ω₀) = 2, und Λ₁|_{V₀}, Λ₂|_{V₀} sind linear unabhängig.

Dann ist ℓ = ℓ₁ + ℓ₂ − ℓ₀ und m = m₁ + m₂ − m₀.

*Beweis.*

- U₁ ∩ U₂ liegt in K³ ⊗ V₀ und ist dort der gemeinsame Kern der beiden Einschränkungen.
- Bei Unabhängigkeit ist dim(U₁ ∩ U₂) = 3m₀ − 2, also dim(U₁ + U₂) = 3m.
- Neue Relationen gibt es genau dann nicht, wenn U₁ ∩ U₂ = Σ_{t∈Ω₀} T_t ist, also wenn die beiden Einschränkungen U₀^⊥ aufspannen.
- Geometrische Übereinstimmungen außerhalb von Ω₀ spielen keine Rolle, solange dort keine Zeilen identifiziert werden. ∎

Fälle:

| Ω₀ | σ(Ω₀) | gesparte Terme | Bedingung |
|---|---:|---:|---|
| eine Zeile (Satz 4a) | – | 0 | Bilder unabhängig |
| ein Term t | 2 | 1 | λ¹_t, λ²_t unabhängig in F_t* |
| Kante (voller Zweierfächer) | 2 | 2 | Endwerte (a₁:b₁) ≠ (a₂:b₂) |
| Pfad aus j Termen über Kanten | 2 | j | Endwerte unabhängig |

- Auf einem Pfad verschwindet jede Schlupfform an den inneren Termen. Es bleibt je ein Wert an den beiden Endtermen.
- Ein Term, dessen drei Eckzeilen alle Kanten sind, kommt in keinem zulässigen Kern vor. Für die drei Fächer gibt es dort vier unabhängige Relationen statt drei. Gemeinsame Bäume sind also Pfade.

**Folgerung (m = 14 über jedem Körper).** Nach Satz 3 verschwindet Λ an den Punkten mit zwei Geraden und ist an den anderen von null verschieden. Sei K ein Körper mit mindestens drei Elementen.

- Lege den Term (0,0) eines zweiten Keims farbtreu auf den Term (2,0) des ersten. PGL₃ wirkt transitiv auf geordneten kollinearen Tripeln.
- Dann hat λ¹_t die Farbe-1-Komponente null und λ²_t nicht.
- Also gilt R_K(⟨3,2,14⟩) ≤ 69.

**Kontrolle an M7.** Im Keim haben sechs Terme eine Nullecke, je zwei pro Farbe. Die Terme (0,0) und (1,1) haben keine.

- Abhängig sind λ¹_t und λ²_t in zwei Fällen: bei gleicher Nullecke und bei zwei vollen Termen mit proportionalen Werten.
- Über F₃ ist die einzige Richtung ohne Null (1,1,1).
- Das sind 12 + 4 = 16 von 64 Rollenpaaren, bei gleichmäßiger Verteilung also 1/4. Gemessen sind 128 von 512.
- Über GF(4) erwarte ich etwa 12/64 plus die Hälfte von 4/64, also rund 1 180 von 5 414. Gemessen sind 1 180 und 1 190.

## 3. Kantenlemma

**hergeleitet (Prosa), Handrechnung** — Normalform mit Rahmen am Punkt A₂, Parameter p, q ∉ {0, 1}:

- A₂ = (0,0,1), B₀ = (1,0,0), B₁ = (0,1,0), C₂ = (1,0,1), C₀ = (0,1,1),
- A₀ = (1,p,p), A₁ = (q,1,q), B₂ = (q,p,p+q−1), C₁ = (q,p,pq).

Die acht Kollinearitäten und die neunte (A₂, B₂, C₁) habe ich nachgerechnet. Rahmen (g, h) je Term:

| Term | g | h |
|---|---|---|
| (2,0) | A₂ | B₀ |
| (2,1) | A₂ | B₁ |
| (0,0) | A₀ | −B₀ |
| (1,1) | A₁ | −B₁ |
| (0,1) | A₀ | (p(1−q)/q)·B₁ |
| (1,0) | p·A₁ | q(1−p)·B₀ |
| (0,2) | A₀ | −B₂ |
| (1,2) | A₁ | −B₂ |

Mit η_t = g_t × h_t und Λ(ŝ_{t,i}) = λ_{t,i}·η_t ist die Schlupfform, bis auf den Faktor u:

| Term | (λ₁, λ₂, λ₃) |
|---|---|
| (2,0) | (0, 1, −1) |
| (2,1) | (0, −1, 1) |
| (1,0) | (−1, 1, 0) / (pq(1−p)(1−q)) |
| (0,1) | (1, −1, 0) · q / (p(1−p)(1−q)) |
| (0,2) | (1, 0, −1) / ((1−p)(1−q)) |
| (1,2) | (−1, 0, 1) / ((1−p)(1−q)) |
| (0,0) | (q−1, 1, −q) / (p(1−q)) |
| (1,1) | (1−p, −1, p) / (q(1−p)) |

Die Fächergleichungen an B₀, B₁, C₂, C₀ legen alles durch die Werte u an (2,0) und w an (2,1) fest. Die Gleichung an A₀ erzwingt w = −u. Die Gleichung an A₁ ist dann erfüllt; ich habe sie als Probe gerechnet.

**Satz 9 (Kantenlemma).** Für jeden Pappus-Keim und jede Kante {t₁, t₂} mit gemeinsamem g gilt h₂ ⊗ ρ₁ − h₁ ⊗ ρ₂ ∈ U, unabhängig von p und q.

- Gleichwertig: P ⊗ (ρ₁ + ρ₂) ∈ U mit dem Diagonalpunkt P = B₀B₁ ∩ C₀C₂.
- Das ist der Kreuztensor aus ChatGPTs Lemma. Zwei Keime mit gemeinsamer Kante und proportionalen Gewichten haben auf Ω₀ beide den Endwert (1 : −1). Nach Satz 8 fehlt genau ein Rang: 38 statt 39.
- Die Eigenschaft gehört zu Pappus, nicht zu Kanten allgemein. In der Rechnung entsteht sie erst beim Schließen des Sechserkreises.

## 4. Erhaltungssatz in der Pappus-Klasse

**hergeleitet (Prosa)** — Klasse 𝔓: linear, fächererzeugt, M hat eine Basis aus k Gewichten mit Pappus-Trägern S₁, …, S_k, und jeder Keim hat einen privaten Term. Sei s = 8k − ℓ und f = 9k − D. Dann ist das formale σ gleich k − 2s + 2f.

**Satz 10.** In jedem zulässigen Kern aus 𝔓 gilt:

1. Zwei Keime teilen höchstens einen Term.
2. f = 0.
3. Kein Term liegt in drei Keimen, und die Paare mit gemeinsamem Term bilden ein Matching. Also ist s ≤ k/2.
4. 6m − ℓ ≥ (69/14)·m, mit Gleichheit nur für disjunkte M7-Paare.

*Beweis.* Wegen der privaten Terme ist e = k′ für jede Teilfamilie aus k′ Keimen. (H) lautet dann s′ ≤ k′/2 + f′.

- **Zu 1.** Für ein Paar mit ℓ₀ gemeinsamen Termen und f₀ gemeinsamen Fächern gibt (H) ℓ₀ ≤ 1 + f₀. Die gemeinsamen Fächer liegen im Schnitt.
  - Im Keim liegt jeder Term in drei Fächern, die Kanten sind disjunkt, und zwei Terme teilen höchstens einen Fächer.
  - Für ℓ₀ = 3, …, 6 passen deshalb höchstens ℓ₀ − 2 Fächer in den Schnitt.
  - Bei ℓ₀ = 7 müsste der achte Term des zweiten Keims das gefärbte Tripel des fehlenden Terms tragen. Das ist nicht linear.
  - Bei ℓ₀ = 2 und f₀ = 1 ist der Schnitt eine gemeinsame Kante. Das schließt Satz 9 aus.
- **Zu 2.** Sei G* eine kleinste Teilfamilie mit f > 0, aus k* Keimen.
  - Jede Abhängigkeit an einem Punkt c braucht dann alle k* Fächer. Jeder beteiligte Term liegt in mindestens zwei von ihnen. Also ist s* ≥ k*.
  - k* = 2 widerspricht Punkt 1.
  - Bei k* = 3 sind die drei gemeinsamen Terme die Kanten eines Dreiecks an c. Ein zweiter abhängiger Punkt bräuchte dieselben drei Terme, also ist f* ≤ 1 und (H) verletzt.
  - Bei k* ≥ 4 hat jedes Tripel f = 0, also s′ ≤ 1. Die Paare bilden ein Matching, also s* ≤ k*/2 < k*.
- **Zu 3 und 4.** Mit f = 0 gibt (H) für Tripel s′ ≤ 1. Dann ist ℓ ≥ 15k/2 und ℓ − m ≤ k/2. ∎

**Antwort auf die Frage nach dem Erhaltungssatz.**

- In 𝔓 gilt mehr als „eine Q-Abhängigkeit je gesenktem D“: Jeder Block mit D < 9k hat x ≥ 1. Der Grund ist entweder eine gemeinsame Kante (Satz 9) oder eine Teilfamilie mit negativem formalem σ.
- Der Viererblock mit ℓ = 29, D = 35 passt dazu.
  - Die Zahlen entstehen zum Beispiel aus einem Kantenpaar (ℓ = 14, Rang 38) und einem M7-Paar (ℓ = 15, Rang 42), zusammen 80 statt 81.
  - Sie entstehen ebenso aus einem Dreieck mit formalem σ = −1 und einem freien Keim.
  - Welche Lage vorliegt, steht in den Daten und nicht in meiner Herleitung.
- Dass x ≥ f gilt, habe ich nicht hergeleitet. Hergeleitet ist nur x ≥ 1 bei f ≥ 1.
- Allgemein ist nur die Bilanz aus Satz 7 exakt. Sie verbietet das Senken von D nicht.

**Umgehungen.** Alle liegen außerhalb von 𝔓.

- **Andere Keime mit Kanten oder Pfaden.** Nach Satz 8 kostet ein gemeinsamer Pfad aus j Termen dasselbe σ wie ein Term.
  - Für m = 13 braucht es zwei Keime mit ℓ₁ + ℓ₂ − j = 14.
  - Pappus hat nur disjunkte, starre Kanten und scheidet aus.
  - Es bleiben etwa (9, 9, 4), (9, 10, 5), (10, 10, 6). Nötig sind verschiedene Endwerte.
- **Keime ohne privaten Term.** Das sind dichte Systeme, in denen jeder Term in mehreren Gewichten liegt. Lokal sind das Punkte vom Typ [4,2] und [5,2] statt [3,1].
- **Nichtlineare Kerne** mit wiederholten Geraden und **Relationen, die keine Fächer sind**.

## 5. F₂: zwei Fano-Keime mit gemeinsamem Term

**übernommen (Quelle)** — Der Fano-Keim aus §4 der Vorgängerdatei trägt (Codex, PR #985).

**hergeleitet (Prosa)** — Seine Schlupfform ist an den Termen (i,i) gleich (0,1,1) und an den Termen (i,j) mit i ≠ j gleich (1,1,0).

- Die Abbildung g(x,y,z) = (x+z, y+z, z) hält a₀, a₁, a₂ fest und bildet b₀ ↦ b₁, b₁ ↦ b₀, b₂ ↦ w, w ↦ b₂ ab.
- Der Term (0,0) des Bildkeims ist das gefärbte Tripel (a₀, b₁, b₂), also der Term (0,1) des ersten Keims.
- Dort stehen (1,1,0) und (0,1,1). Über F₂ sind sie unabhängig.
- Nach Satz 8 entsteht ℓ = 17, m = 16, σ = 0, also **⟨3,2,16⟩ mit 79 Produkten über F₂**.
- Fünf weitere Tripel fallen geometrisch zusammen. Sie bleiben getrennte Terme mit eigenen Zeilen.
- Kantenverklebung scheidet über F₂ aus. Beide Endwerte sind dort (1 : 1).

## 6. Messaufträge für Codex

Vor jeder Messung die Blockkontrolle, bei Verfahren alle Brent-Gleichungen.

- **F1, zuerst.**
  - Die zwei Fano-Keime aus §5 bauen, nur die Zeilen des gemeinsamen Terms identifizieren.
  - Erwartung: ℓ = 17, m = 16, dim(W + Q) = 48, nach Ergänzung 79 Produkte.
  - Danach alle 168 · 6 Bilder mit genau einem identifizierten Term durchlaufen.
  - Erwartung: Der Rang ist genau dann voll, wenn die beiden Typen verschieden sind.
- **K1, Satz 8 an M7.**
  - Die 512 Paare über GF(3) und die 5 414 je Parametersatz über GF(4) nach den Rollen des gemeinsamen Terms sortieren.
  - Erwartung: Rang 41 genau bei gleicher Nullecke oder bei zwei vollen Termen mit proportionalem λ.
- **K2, Tabelle aus §3.**
  - Symbolisch über ℤ[p,q] und F₂[p,q] nachrechnen: die Tabelle, w = −u, den Entartungsort.
  - Die Umrechnung auf (t, v) angeben.
- **K3, Satz 7.**
  - Für alle Blöcke im Bestand D̃, ẽ, x ausgeben und dim U = 4ℓ − D − x kontrollieren.
  - Am Viererblock: f, x, die Teilfamilie mit kleinstem formalem σ, und ob eine gemeinsame Kante vorliegt.
- **K4, Satz 10.**
  - Suche nach einem Gegenbeispiel: Pappus-Keime mit privaten Termen, linear, D < 9k, x = 0, bis k = 6.
  - Erwartung: keines.
  - Dazu x gegen f tabellieren.
- **G1, Keime mit neun und zehn Termen.**
  - Alle dreigefärbten Strukturen mit einem Gewicht, ℓ + 1 Punkten, Graden ≥ 2, linear und nichtlinear, über GF(3) bis GF(8).
  - Je Keim: Λ, die Kanten und Pfade, die Endwerte je Pfad.
  - Dann Paare nach Satz 8 mit ℓ₁ + ℓ₂ − j ≤ 14 verkleben. Ziel sind 64 Produkte bei m = 13.
- **G2, dichte Systeme.**
  - Blöcke mit e = 4, ℓ ≤ 29 ohne private Terme.
  - Vorfilter: Σ_c δ_c = ℓ − 12 und (H) für alle Teilmengen.

## 7. Lücken

**offen** —

- Satz 8 bis 10 und die Tabelle sind Handrechnungen. Die Übereinstimmung mit M7 (1/4) und mit ChatGPTs Lemma ist ein Indiz, aber kein Ersatz für K1 und K2.
- Die gleichmäßige Verteilung der Rollenpaare in der M7-Kontrolle habe ich angenommen.
- Satz 10 braucht private Terme und Linearität.
- Eine Schranke für ε − σ außerhalb von 𝔓, die besser als ℓ/3 ist.
- Der Fall Δ > 0.
- Die Neuheit habe ich nicht recherchiert.

## 8. Schlusszeile

**Steigung:** Für jeden Körper außer F₂ liegt lim R/m weiter zwischen 63/13 (Lean, übernommen) bzw. 354/73 (Erkundung, übernommen) und 69/14 (übernommen; hier aus Satz 3 und Satz 8 für jeden Körper mit mindestens drei Elementen hergeleitet). In der Klasse 𝔓 ist 69/14 die Grenze (hergeleitet, Satz 10). Für F₂ gilt dieselbe Untergrenze; die Obergrenze ist 84/17 (übernommen) und 79/16 = 4,9375, falls F1 trägt (hergeleitet). Gerechnet habe ich nichts außer den Handrechnungen in §3 und §5.
