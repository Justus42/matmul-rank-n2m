> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 20:33
> - Batch: Auftrag claude:msgbatch_01GAvSZm73DtjzwxAtnvjkRv, abgegeben 12.12.2026, 20:15, fertig 12.12.2026, 20:20
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 233.634 · Ausgabe 31.641 (davon Denken 22.946)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,57 US-$ (Eingabe 233.634 × 4 $/M, Ausgabe inkl. Denken 31.641 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 233.617 Tokens (Ursprung: Eingabe 105.617, Ausgabe 128.000), gemeldet 233.634
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# e = 4, ℓ = 27 in 𝔐: Ein Beweis für ℓ ≥ 28 scheitert an Umleitungspunkten – Bauplan F27

## 0. Ergebnis

- **hergeleitet (Hand):** Einen Beweis für ℓ ≥ 28 habe ich nicht. Ich habe stattdessen die Stelle gefunden, an der er scheitern muss, und daraus einen vollständig ausgeschriebenen Kandidaten F27 gebaut (§5). Für ihn rechne ich von Hand: e = 4, ℓ = 27, D = 33, B1 an allen zwölf Punkten, s = 0, also σ_f = 0 und x = 0. Niemand hat das maschinell geprüft. Trägt es, dann gibt es den Block, und meine Vermutung ℓ ≥ 7e aus dem letzten Lauf ist falsch.
- **hergeleitet (Hand):** Satz R. Auf dem Neun-Geraden-Netz, auch mit Zusatzpunkten auf zwei Geraden, ist der Schlupfformraum genau {z ∈ ker C ⊗ E : z_c ∈ I_c}. Dabei ist I_c der Dreifachschnitt der Geradenräume am Punkt c.
- **hergeleitet (Hand):** Satz J. Für jede Familie 𝓛 verschiedener gefärbter Tripel und jeden gemeinsamen Unterraum J ⊆ ⋂ W_τ gilt s(Ω) ≥ dim J · s₁(𝓛). Das ist der Defekt der gemeinsamen Linie als allgemeine Untergrenze.
- **hergeleitet (Hand):** Satz N. Jedes reine Neun-Geraden-Netz (neun Punkte, je drei Geraden, kein Zusatzpunkt) hat bei (4, 27) x ≥ 3, gesättigt oder nicht. Das deckt alle 376 Messwerte.
- **hergeleitet (Hand):** Satz 7e. Liegen Zusatzpunkte nur in einer Farbe und haben die beiden anderen Farben vollen Rang, dann gilt ℓ ≥ 7e und x ≥ 3(7e − ℓ). Für den Bautyp des 64er ist die Schranke also richtig.
- **Wo der allgemeine Beweis scheitert:** Ein Rangdefekt an einem Netzpunkt kostet eine Schlupfform, wenn alle drei Geraden des Punkts in seiner Hyperebene liegen. Er kostet nichts, wenn eine Gerade herausragt und der herausragende Term über einen Zusatzpunkt derselben Farbe umgeleitet wird. F27 benutzt drei solche Zusatzpunkte, einen je Farbe.
- **Zweite Frage:** Der skalare Kern ist die Maxwell-Bilanz des Netzes als Parallelzeichnungs-System (Whiteleys Inzidenz-Matroid mit k = 2). Der gewichtete Defekt ist dessen Tensorprodukt mit J. Einzelheiten in §6.

## 1. Rahmen und Umformulierung

**übernommen** — 𝔐, Schlupfformen λ_{t,c}, x = s − σ_f, σ_f = 2ℓ − 2D + 3e, B1, Paarlemma, Satz K (repariert), Punktsatz.

**hergeleitet (Hand)** — Satz R. Voraussetzungen:

- Neun „Netzpunkte“ (drei je Farbe), jeder auf genau drei Netzgeraden.
- Die Spalten je Gerade sind unabhängig (das erzwingt F2 für Terme mit zwei gemeinsamen Punkten).
- Zusätzlich beliebig viele „Zusatzpunkte“: Schnittpunkte zweier Netzgeraden ohne gemeinsamen Netzpunkt. Ein Term auf τ darf in einer Farbe statt des Netzpunkts einen Zusatzpunkt benutzen („Umleitung“).

Bezeichnungen:

- W_{τ,c} ist der Spann der Spalten auf τ, die durch den Netzpunkt c laufen. W_τ ist der Spann aller Spalten auf τ.
- I_c = ⋂_{τ∋c} W_{τ,c}.
- κ_{c,τ} sind die Koeffizienten der einen Normalenrelation am Punkt c. C ist die 9×9-Matrix dieser Koeffizienten (Zeilen: Geraden).

Aussage: Der Schlupfformraum ist isomorph zu {(z_c) ∈ ⊕ I_c : Σ_{c∈τ} κ_{c,τ} z_c = 0 für jede Gerade τ}.

Begründung:

- An einem Zusatzpunkt mit zwei Geraden sind die Normalen unabhängig. Dort ist jedes λ null.
- An einem Netzpunkt erzwingt die eine Normalenrelation Σ_t λ_{t,c} a_t = κ_{c,τ} z_c auf jeder seiner Geraden, mit einem gemeinsamen z_c ∈ I_c.
- Die Termgleichungen einer Geraden sind wegen der Spaltenunabhängigkeit gleichwertig zu Σ_c κ_{c,τ} z_c = 0.

Das ist ChatGPTs komprimierte Matrix aus dem GKS-27-Bericht, erweitert um Umleitungen.

**hergeleitet (Hand)** — Folgerung für den Bau. Bei s = 0 und B1 gilt x = ℓ − 3e − Σ_c dim I_c. Ein Block ist also eine Belegung mit s = 0, deren Dreifachschnitte zusammen die größtmögliche Dimension ℓ − 3e erreichen.

## 2. Satz J: gemeinsamer Unterraum als Untergrenze

**hergeleitet (Hand)** — Sei 𝓛 eine Menge verschiedener gefärbter Tripel. W_τ sei der Spann der Spalten auf dem Tripel τ, und J ⊆ ⋂_{τ∈𝓛} W_τ. Sei s₁(𝓛) die Schlupfdimension des Ein-Gewichts-Kerns mit einem Term je Tripel. Dann gilt

s(Ω) ≥ dim J · s₁(𝓛) ≥ dim J · (2|𝓛| − 2p(𝓛) + 3),

wobei p(𝓛) die Zahl der farbigen Punkte von 𝓛 ist.

- Beweis: Schreibe j = Σ_t μ_t a_t auf τ. Für eine skalare Schlupfform u von 𝓛 setze λ_{t,c} = u_{τ,c} μ_t. Term- und Punktgleichungen gelten sofort. Die Abbildung u ⊗ j ↦ λ ist injektiv, weil Σ_t λ_{t,c} a_t = u_{τ,c} j.
- Der Satz braucht keine Sättigung und keine Spaltenunabhängigkeit.
- Im Neun-Geraden-Netz ist s₁ = 18 − 18 + 3 = 3. Das ergibt die gemessenen 3 · dim J.
- Acht der neun Geraden geben s₁ ≥ 1. In einem Block haben also je acht Netzgeraden Schnitt null.
- GKS sieht das nicht, weil J kein Flat aus Spalten ist. GKS und H bilanzieren Löschungen; hier versagt die Bilanz nach einer Projektion E → E/J.

## 3. Satz N: reine Neun-Geraden-Netze bei (4, 27)

**hergeleitet (Hand)** — Dual gerechnet: N_τ = W_τ^⊥ ⊂ E*, n_τ = 4 − m_τ, X_c = V_c^⊥, κ_c = 4 − k_c.

- Aus ℓ = 27 folgt Σ n_τ = 9. Aus D = 33 folgt Σ κ_c = 3.
- X_c liegt in N_τ für alle drei Geraden durch c.
- Sei U = ker C (Dimension ≥ 3) und L_τ ⊂ U* der Spann der drei Punktkoordinaten auf τ; wegen der Zeile von C ist dim L_τ ≤ 2. Nach Satz R ist s = e · dim U − dim R mit R = Σ_τ L_τ ⊗ N_τ.
- Sei F_τ = Σ_{c∈τ} X_c ⊆ N_τ und F = Σ F_τ. Dann gilt dim R ≤ 3 · dim F + 2 · (9 − Σ_τ dim F_τ). Für dim U > 3 wird die Schranke für s nur größer.

Alle Verteilungen von Σ κ = 3:

| Fall | Σ_τ dim F_τ | Schranke für dim R |
|---|---|---|
| ein Punkt mit κ = 3 | 9 | 9 |
| κ = 2 und κ = 1, gleiche Farbe | 9 | ≤ 9 |
| κ = 2 und κ = 1, verschiedene Farben, f = dim F | f + 6 | f + 6 ≤ 9 |
| dreimal κ = 1, gleiche Farbe | 9 | ≤ 9 |
| dreimal κ = 1, zwei gleichfarbig | d₁₃ + d₂₃ + 5 | 9, 8 oder 7 |
| dreimal κ = 1, drei Farben, kollinear | f + 6 | f + 6 ≤ 9 |
| dreimal κ = 1, drei Farben, Dreieck | d₁₂ + d₁₃ + d₂₃ + 3 | 9, 8 oder 9 |

In jedem Fall ist dim R ≤ 9, also s ≥ 3 und x ≥ 3. B1 und Sättigung gehen nicht ein. Damit sind alle unmutierten Neun-Geraden-Profile bei (4, 27) ausgeschlossen, nicht nur die gesättigten.

**vermutet** — Allgemein gilt für reine Neun-Geraden-Netze x ≥ 15e/2 − ℓ. Stützen:

- e = 4, ℓ = 27 gibt 3 (Messung: 376 von 376, dazu T4 „fast immer x = 3“).
- Gleichheit bei ℓ = 15e/2 ist das Vollrang-Regime mit 69/14.

## 4. Buchhaltung mit Zusatzpunkten und Satz 7e

**hergeleitet (Hand)** — Sei K die Rangsumme der Zusatzpunkte. Aus ℓ = 9e − Σ n_τ und D = 9e − Σ κ_c + K = ℓ + 3e/2 folgt

Σ κ_c = 15e/2 − ℓ + K.

- Jede Einheit Rangdefekt an Netzpunkten jenseits von K spart einen Term gegenüber ℓ = 15e/2.
- Der 64er hat K = 1 und Σ κ = 2. Zwei 64er haben K = 2 und Σ κ = 4. Bei (4, 27) ist Σ κ = 3 + K.

**hergeleitet (Hand)** — Satz 7e. Zusatzpunkte nur in Farbe B; alle A- und C-Netzpunkte haben Rang e.

- Jede Gerade trägt genau einen B-Netzpunkt b, also N_τ ⊆ Q_b = I_b^⊥.
- Für A- und C-Punkte ist I_c^⊥ = Σ N_τ. Alle I_c^⊥ liegen damit in Σ_b Q_b.
- dim Σ_b Q_b ≤ 3e − Σ δ_b = ℓ − 6e.
- Für ℓ < 7e enthalten alle I_c einen gemeinsamen Raum J der Dimension ≥ 7e − ℓ. Nach Satz R ist dann s ≥ 3(7e − ℓ).

**hergeleitet (Hand), mit Lücke** — Verlustregel.

- Hat ein Netzpunkt c eine Defektrichtung ξ ∈ X_c, die in N_τ aller drei Geraden liegt, so spannen die sechs zugehörigen Erzeuger L_τ ⊗ ξ nur drei Dimensionen auf. Die Bilanz erlaubt je Defekteinheit einen Verlust von zwei.
- Ragt eine Gerade aus ξ^⊥ heraus, ist der Verlust genau zwei.
- Daraus folgt κ_c ≤ Zahl der an c umgeleiteten Terme, summiert Σ κ ≤ 2K, also **K ≥ 15e/2 − ℓ**. Bei (4, 27) heißt das K ≥ 3.
- Lücke: Die Additivität der Verluste habe ich nur für unabhängige Defektrichtungen und für höchstens fünf Punkte gleicher Richtung geprüft.

Hier scheitert jeder Beweis von ℓ ≥ 7e: Die Buchhaltung gibt nur ℓ ≥ 15e/2 − K, und K ist nicht beschränkt.

## 5. Bauplan F27

**hergeleitet (Hand)** — Netz wie in `chatgpt-g2-e4-coupled-11-27.json` über GF(11):

- A1 = (1,0,0), A2 = (0,0,1), A3 = (1,5,9)
- B1 = (0,1,0), B2 = (1,10,1), B3 = (1,1,2)
- C1 = (1,1,0), C2 = (0,1,10), C3 = (1,10,9)

Zusatzpunkte, je Rang 1 auf zwei Geraden (Kreuzprodukte von Hand gerechnet):

- a′ = (1,1,10), Schnitt von A2C1 und A1C2
- b′ = (1,3,0), Schnitt von A1C1 und A3C2
- c′ = (1,9,7), Schnitt von A1C3 und A3C1

Gewichte in der Basis e₀, e_A, e_B, e_C von K⁴. Hyperebenen:

- H = ⟨e_A, e_B, e_C⟩
- H_A = ⟨e₀, e_B, e_C⟩
- H_B = ⟨e₀, e_A, e_C⟩
- H_C = ⟨e₀, e_A, e_B⟩

| Gerade | Terme: (Ecken) Gewicht | Zahl |
|---|---|---:|
| A1 C1 | (A1, B1, C1) e_B; (A1, b′, C1) e₀ + e_B | 2 |
| A1 C3 | (A1, B3, C3) e_C; (A1, B3, c′) e₀ + e_C | 2 |
| A2 C1 | (A2, B3, C1) e_A; (a′, B3, C1) e₀ + e_A | 2 |
| A2 C3 | (A2, B2, C3) dreimal, Basis von H | 3 |
| A2 C2 | (A2, B1, C2) dreimal, Basis von H | 3 |
| A3 C3 | (A3, B1, C3) dreimal, Basis von H | 3 |
| A1 C2 | (A1, B2, C2) dreimal, Basis von H_A; (a′, B2, C2) e₀ + e_A | 4 |
| A3 C1 | (A3, B2, C1) dreimal, Basis von H_C; (A3, B2, c′) e₀ + e_C | 4 |
| A3 C2 | (A3, B3, C2) dreimal, Basis von H_B; (A3, b′, C2) e₀ + e_B | 4 |

Die Basen sind beliebig; Koordinatenbasen genügen dem Argument.

**Rangprofil und Dreifachschnitte:**

| Punkt | V_c | Rang | Grad | I_c |
|---|---|---:|---:|---|
| A1 | H_A | 3 | 7 | ⟨e₀⟩ |
| A2 | H | 3 | 7 | ⟨e_A⟩ |
| A3 | K⁴ | 4 | 11 | H |
| B1 | H | 3 | 7 | ⟨e_B⟩ |
| B3 | H_B | 3 | 7 | ⟨e₀⟩ |
| B2 | K⁴ | 4 | 11 | H |
| C1 | H_C | 3 | 7 | ⟨e₀⟩ |
| C3 | H | 3 | 7 | ⟨e_C⟩ |
| C2 | K⁴ | 4 | 11 | H |
| a′, b′, c′ | je eine Linie | 1 | 2 | – |

- D = 3 · (3 + 3 + 4 + 1) = 33.
- Σ dim I_c = 15 = ℓ − 3e.
- An jedem Netzpunkt ist dim I_c = Grad − 2 · Rang. Das ist B1.

**Welche Geraden ungesättigt sind:** Jeder der sechs Rang-3-Punkte hat zwei Geraden in seiner Hyperebene und eine herausragende.

- A2 auf A2C1, C3 auf A1C3 und B1 auf A1C1 ragen aus H.
- A1 auf A1C2 ragt aus H_A, C1 auf A3C1 aus H_C, B3 auf A3C2 aus H_B.
- Der herausragende Term läuft jeweils über a′, c′ oder b′. Jeder Zusatzpunkt bedient zwei Netzpunkte seiner Farbe.

**Warum keine gemeinsame Linie entsteht (s = 0):**

- Die Geraden A2C3, A2C2, A3C3 liegen in H. Also sind z an A2, C3, B2, C2, B1, A3 in H.
- Je zwei der Geraden A1C1, A1C3, A2C1 legen z an A1, C1, B3 in H_A ∩ H_B ∩ H_C = ⟨e₀⟩.
- Zusammen mit I_c: z_{A2} ∈ ⟨e_A⟩, z_{C3} ∈ ⟨e_C⟩, z_{B1} ∈ ⟨e_B⟩.
- Die Geradengleichung auf A1C1 trennt die Richtungen e₀ und e_B, also z_{B1} = 0. Ebenso z_{C3} = 0 und z_{A2} = 0.
- Dann folgen z_{B2} = 0 (Gerade A2C3), z_{C2} = 0 (A2C2) und z_{A3} = 0 (A3C3).
- Gerade A1C2: κ · z_{A1} = 0. Danach z_{C1} = z_{B3} = 0.
- Benutzt wurde nur κ ≠ 0.

Die neun I_c schneiden sich in null. Die Defektrichtungen spannen ganz E* auf.

**gerechnet (Hand)** — Gegenproben an F27:

- Satz K, Koordinatenbasen: H enthält 18 Spalten, H_A enthält 19. Das Komplement von H_A hat 8 Terme auf 3 + 3 + 3 Punkten, die Gleichheitslage.
- Schnitt T = H, generische Basen: 15 Restterme, Budget 15, Σ L_C = 15. Der Rest ist ein Ein-Gewichts-Kern aus sechs Geraden mit drei Dreifachpunkten und hat s = 15.
- H an sechs Teilmengen von Hand: erfüllt.

## 6. Ist der Defekt bekannt?

**hergeleitet (Hand), Literatur aus der Erinnerung, nicht nachgeschlagen:**

- **Skalarer Kern.** Die Hebungsmatrix des Ein-Gewichts-Netzes hat zwei Unbekannte je Punkt und eine je Gerade. Das ist das System der Parallelzeichnungen (parallel redrawings) einer Punkt-Geraden-Konfiguration, bei Whiteley das Inzidenz-Matroid zu k = 2. Unabhängigkeit verlangt i ≤ 2p + l − 3 auf Teilmengen. Die 9₃-Konfiguration hat 27 > 24, also drei Selbstspannungen. Das ist die Maxwell-Bilanz, kein Sonderfall.
- **ker C** liefert neun Punkte in P², deren Tripel wieder kollinear sind. Das ist ein reziprokes Diagramm im Sinn von Maxwell–Cremona.
- **Gewichtete Form.** Die Bedingung „Σ_c u_c ⊗ I_c^⊥ = K³ ⊗ E*“ ist Spannen im Tensorprodukt-Matroid. Dafür gibt es die Namen bipartite rigidity (Kalai, Nevo, Novik) und Tensorprodukt-/Starrheitsmatroide (Brakensiek u. a.). Der Defekt ist ein Zählversagen nach Kontraktion (E → E/J) statt nach Löschung. Einen festen Namen für genau diese Kombination kenne ich nicht.

## 7. Tests für ChatGPT

- **T-A (zuerst; Ziel: Existenz entscheiden).** F27 aus §5 über GF(11) bauen, mit Koordinatenbasen und mit Zufallsbasen, dazu über GF(7) und GF(13) mit einem eigenen Netz. Mit dem vorhandenen Prüfer rechnen: B1 je Punkt, D, rank N, dim W, dim U, x. Erwartung: 33, 29, 48, 75, x = 0. Bei x = 0 abbrechen und das Tensorzertifikat getrennt bauen. Bei x > 0 die Tabelle aus §5 (Rang, Grad, dim I_c, rank C) ausgeben und den ersten abweichenden Eintrag melden.
- **T-B (Ziel: Satz R und Satz N prüfen).** Am 64er, an Kandidat 234 und an F27 s über die komprimierte Form aus §1 rechnen und mit der vollen Schlupfformmatrix vergleichen. In den T4-Daten prüfen, ob x ≥ 15e/2 − ℓ für jedes reine Neun-Geraden-Profil gilt.
- **T-C (Ziel: Verlustregel prüfen).** Für alle gespeicherten x = 0-Blöcke auf L9-Geometrie K, Σ κ und die Umleitungen je Netzpunkt ausgeben. Prüfen: Σ κ = 15e/2 − ℓ + K und κ_c ≤ Umleitungen an c.

## 8. Lücken

- Alles ist Handarbeit eines Laufs. Die Aussage x = 0 für F27 stützt sich allein auf §1 und §5.
- Satz R setzt genau drei Geraden je Netzpunkt und zwei je Zusatzpunkt voraus. Liegt ein Zusatzpunkt zufällig auf einer dritten Netzgeraden, ändert sich nichts an den Termen, aber ich habe es nicht geprüft.
- Aus x = 0 und σ_f = 0 schließe ich mit dem übernommenen Rahmen auf einen Block. Die Nebenbedingungen (N ∩ F_t = 0, direkte Farben, tatsächliches e) habe ich nicht einzeln nachgerechnet, und ein Tensorzertifikat liegt nicht vor.
- Satz N: Die Schranke dim R ≤ 3 dim F + 2 · Rest ist grob, aber sicher. Die Fallliste habe ich einmal durchgezählt.
- Die Verlustregel K ≥ 15e/2 − ℓ ist nur für unabhängige oder wenig geteilte Defektrichtungen hergeleitet.
- Ob K = 4 einen Block bei ℓ = 26 erlaubt, habe ich nicht untersucht. Eine Untergrenze für ℓ/e in 𝔐 habe ich damit nicht mehr.
- Nicht erfasst sind andere Geometrien als L9 und lokale Codes N_c ⊋ M|_c.
- Die Literaturnamen in §6 stammen aus der Erinnerung.

**Steigung:** unverändert 64/13 (übernommen), solange T-A nicht gelaufen ist.
