Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6GL: Gleichheit in Lemma S und die Klassen R_α bei u = 0, ρ′ = 1 – Ansätze ohne Ergebnis

- **Ziel:** Die offenen Fälle aus `opus-14-3-h6-rho-eins-rest.md` §9 schließen: (a) r = 0 mit Gleichheit in Lemma S, (b) r ≥ 1 mit den Klassen R_α, α ∉ ker r̄.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-gleichheit.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-gleichheit.md` und der gleichnamige Ordner. Dort steht, was getragen hat: Lemma E, Satz Q (Brent-Test modulo X_in), der Ausschluss aller Zeilen mit slackS = 0 und j = 11, Lemma A und Lemma K. Hier stehen nur die Ansätze, die nicht oder nur teilweise getragen haben.
- **Idee und Scheitern:**
  1. **AG2s r_α-Konstruktion übertragen** (Vorschlag aus `opus-gegenlesung-h6-antigravity.md` §7, Punkt 1): (r_α, r_α) ∈ ker Φ, ker Φ = K_loc aus der Dimensionszählung, Einzelindizes.
     - Grund des Scheiterns: dim K/K_loc = e (Bericht, Lemma E (5)).
       - In Fall I mit r ≥ 1 ist e ≥ r ≥ 1, also nie K = K_loc. Die r_α sind dort selbst die nichtlokalen Relationen (Lemma K).
       - In Fall II ist r_α nicht definiert, weil w_P an einem Punkt von V_r keine Summe von Inaktivwerten ist.
       - Bei r = 0 ist K = K_loc, aber die Konstruktion gibt dort nur Lemma Z (4), (5) zurück.
       - Offene Zeilen mit r = 0 und j = 14, für die der Vorschlag gedacht war, gibt es nicht.
  2. **Satz Q bei j = 12** (Fall (12, 1, 12) und alle Zeilen mit slackS = 0, j = 12).
     - Grund des Scheiterns: 53 von 111 Slotbahnen in Fall I (65 von 129 mit Fall II) haben eine Y-Form und Y-Rechte mit (BR). Das Ziel (A⊗Q̄)/φ_E(B^E) hat nur die Dimension 3 oder 4, und fünf Aktive reichen dafür.
  3. **Satz Q bei j = 10** (Fall (11, 1, 10)).
     - Grund des Scheiterns: zu groß. Auch mit Lemma A (jeder Punkt von Q̄ in höchstens einer Slotgruppe) gab es nach 2 Minuten 4,2 Mio. rohe Zuweisungen und 372 820 GL₃-Bahnen, ohne Ende. GL(Q̄) = GL₄(F₂) ist für die Kanonisierung je Kandidat zu teuer. Der ū-Raum hat 2¹⁶ Elemente, etwa 30 s je Slotbahn.
  4. **Struktur der Gleichheitsfälle über optimale Verfahren.** Gleichheit in Lemma S heißt: Der eingeschränkte Produktspann hat genau die Dimension R(⟨3,2,14−j⟩).
     - Nicht verfolgt: Eine Klassifikation optimaler Spanne für ⟨3,2,k⟩ über F₂ (k = 2, 3, 4) steht im Bestand nicht zur Verfügung.
- **Was man daraus lernt:**
  - Die Gleichheit in Lemma S trägt im Quotienten X/X_in (Lemma E). Dort wird die Brent-Bedingung zu einer kleinen endlichen Aufgabe. Sie wirkt, wo sie zählerisch straff ist (j = 11, vermutlich j = 10), und nicht bei j = 12, 13.
  - Für j = 10 braucht es eine bessere Kanonisierung, etwa zuerst die Lage der Slotvektoren in PG(3, 2) bis auf GL₄, dann die Gruppen, oder einen Handbeweis von (BR) über die Formel ē ≡ p⊗ȳ + Σ t_k ψ′_k (Bericht §4).
  - Für j = 12 braucht es Information aus A⊗X_in (Punktrelation in B_in, K = K_loc, Q_in-Anteil).
- **Wiedereinstieg:**
  - (a) j = 10 mit orbitweiser Erzeugung der Slotlagen.
  - (b) j = 12 mit dem Q_in-Anteil: dim Q_in = 5 − dim Ziel, und die fünf e_j müssen eine Basis von Q sein.
  - (c) Für Fall I mit slackS = 0 die r_α aus Lemma K mit den Spalten verbinden.
- **Runde und Datum:** außerhalb der Stufen, 28.12.2026.
