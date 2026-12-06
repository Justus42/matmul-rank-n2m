Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-e11-deltaA-eins-gram.md`, `chatgpt-a9-substitutionspivot.md` und `openrouter/astra-a-familie.md`

## E₁₁ mit Δ_A = 1 (ChatGPT)

**übernommen (Quelle)** — Δ_A = g + u + d_Ω + q stimmt. Bei Δ_A = 1 gilt u = 0, ℓ₀ = 1, und der ganze Paarraum 𝒟 ist eindimensional, ℒ = Ff. Es bleiben acht Hilfstupel bei 2 = 0 und sechs bei 2 ≠ 0, in vier bzw. drei Zweigen. Alle Zweige führen zum Widerspruch:
- (11,21,0,1,1,0): Spuridentität α = 2α bei α ≠ 0, in jeder Charakteristik.
- (11,21,1,0,1,0) und (10,18,1,0,1,0): nichtnulliger affiner Annullator in K′, gegen das Annullatorverbot (25). Dessen Beweis ist in §5.1 nachgeholt und charakteristikfrei.
- (9,15,1,0,1,0) bei 2 = 0: fehlerfreier Diagonalkern der Dimension ≥ 2 gegen ≤ 1.

Auch Δ_A = 0 ist unmöglich. Folgerung in Prosa: Ein Verfahren mit Profil E₁₁ hat Δ_A ≥ 2, also |Ω| ≥ 14.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- Das Abzählskript (§7) ausgeführt, die Ausgabe ist identisch (8 und 6 Tupel).
- (G3) nachgerechnet: ℓ₀ = 2(21 − u) − 41 = 1 − 2u.
- Der Spurschluss (G12)–(G13) nachvollzogen: Aus u_B(a_i j) ∈ Ff und der Unabhängigkeit von f, a₁f, a₂f folgt φ_i(e_k) = αδ_{ik} für k = 1, 2. Die Spur ergibt α = 2α.

**offen** — Nicht nachgerechnet: die Gram-Identifikation (G6)–(G10), das Annullatorverbot §5.1, §6. ChatGPT nennt diese Stellen selbst als Kontrollpunkte. Gegenlesung durch ein Modell außerhalb von OpenAI nötig. E₁₁ mit Δ_A ≥ 2 ist unberührt.

## A₉, Substitution m = 9 → 8 (ChatGPT)

**übernommen (Quelle)** — Beide Substitutionsschranken sind korrekt, aber redundant. Die Blocknormalform bestimmt die Defekte exakt: p_P = d_P bei der Fasersubstitution; p_v = 1 genau bei einem Paar gleichgerichteter Rang-eins-β-Terme. Neu und exakt sind die Ω-Ränge (20), (21) und die Coloop-Regel (23) als lineare Vorfilter. Ein Ausschluss von A₉ folgt daraus nicht. Der Hebel aus dem Methodentransfer (§2.3) ist damit ausgeschöpft.

**hergeleitet (Prosa)** — Die Längenrechnungen nachvollzogen: 44 − s_v − (3 − p_v) ≥ 40 ergibt s_v − p_v ≤ 1; bei der Faser ergibt 35 − 2d_P + d_P ≥ 32 eine Reserve von 3 − d_P.

## A-Familie (GPT 6.2 Astra, Batch, 0,67 US-$)

**übernommen (Quelle)** — Hinlänglichkeit in §3.3 und (35)–(39) bestätigt, mit Präzisierungen:
- Die Eigenbasis muss über dem Körper des Verfahrens liegen.
- Für (39) wird zusätzlich die Untergrenze 49 gebraucht.

Neu:
- **Rangtest (A):** u_Ω = rk[(q_ω, −p_ω)] ≤ m − 1. Bei Gleichheit gilt vollständige Inzidenz (B): Jeder Block trägt nur zu Ω-Stellen bei, deren Gerade durch seinen Punkt läuft.
- **A₉, 2 = 0:** Vollständige Inzidenz (I) ist ausgeschlossen, über eine Zählung markierter Punkte gegen die Kubikbedingung. Notwendig sind also D ≠ 0 und u_Ω ≤ 7. Bei u_Ω = 7 erzeugt ein einziger Vektor alle Nichtinzidenzen.
- **Gegenprobe:** Ein Teilsystem mit sechs vollständig gekoppelten Ω-Stellen ist erfüllbar. Ein Ausschluss allein aus sechs Spalten ist daher unmöglich.
- **Starrheit:** Die Punktprojektoren liegen im Kommutanten von T und N. Kommutativität folgt nicht, mit einem 2×2-Beispiel.
- **δ_H:** Ein Gegenbeispiel zeigt, dass die Y-Struktur allein δ_H = 0 nicht erzwingt (j = 1, 2). Ob (24) es erzwingt, bleibt offen.
- **A₁₀, L = 18:** Der verschobene GF(7)-Kandidat aus Anhang A verletzt (A), denn u_Ω ≥ 10 > 9.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- Die zehn Zeilen h ⊗ r_i aus §4 mit den Daten und Verschiebungen des Anhangs A abgeglichen.
- Ihr Rang über GF(7) ist 10.

**offen** — Nicht nachgerechnet: die Herleitung von (A) und (B), insbesondere π₀ mit Rang m und dim ker π₀ = m − 1; die Markierungszählung zu (I); die Konstruktion mit sechs Stellen; das δ_H-Gegenbeispiel. Astra ist ein OpenAI-Modell, die Gegenlesung muss außerhalb von OpenAI erfolgen.
