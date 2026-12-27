Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6PRR: Restfälle (B), (C) und j = 13 bei u = 0, ρ′ = 1, κ₀ = 12 – Ansätze ohne Ergebnis

- **Ziel:** Die Fälle (B), (C) und j = 13 aus `erkundung/char2-allgemein/opus-14-3-h6-punktrelation.md` §5 schließen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-punktrelation-rest.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-punktrelation-rest.md` und der gleichnamige Ordner. Der Ausschluss dort ist eine vollständige Aufzählung über Spaltenkonfigurationen. Hier stehen nur die Ansätze, die nicht getragen haben.
- **Idee und Scheitern:**
  1. **Übertrag von Antigravitys Fall A** (`antigravity-14-3-h6-u-eins-zwei-rest.md` §3, Schritte 3–5).
     - Trägt bis dim(L₁ ∩ L₂) ≥ dim⟨Relationspunkte außerhalb der Sondergruppen⟩ ≥ 3.
     - Grund des Scheiterns: Die übrigen Schritte brauchen das Kernwort M (dim L₂ = n₂(M), Wörter M|_{c,p} im Kern der Projektion, Rohtest über n = (3, 3, 3)-Träger). Bei ker T = 0 gibt es kein M, und die Dimensionen allein geben keinen Widerspruch (dim L₁ + dim L₂ ≥ 8 ≥ 3 + 3).
  2. **Ein gemeinsamer Endomorphismus g von A** mit g(c_j) ∈ ℓ_j für alle Inaktiven (dann wäre die Injektivität in einer Gruppe der Farbe 1 oder 2 verletzt, außer g tötet alle Spalten).
     - Grund des Scheiterns: Die Relationsmitglieder außerhalb der Sondergruppen haben Spalten p_i, die A aufspannen. g ist dort nur bis auf die Wahl eines Punkts von ℓ_i festgelegt, und verschiedene Mitglieder desselben Punkts können verschiedene Geraden haben. Ein allgemeines g habe ich nicht gefunden.
  3. **Strukturbeweis von Hand** („unter voller Injektivität tragen höchstens |Σ| + 2 Punkte eine Relation“).
     - Grund: Für dim L₀ = 1 ist das Satz 1 aus dem Vorbericht. Für dim L₀ = 2 zeigt die Rechnung die Aussage mit Budget 8 (höchstens drei Punkte außerhalb von Σ), aber ein Argument habe ich nicht. Ein Lauf ohne Budget bei dim L₀ = 2 lief nicht innerhalb von 30 Minuten zu Ende.
- **Was man daraus lernt:**
  - Lemma Ü (nur die Projektion π) ist zu schwach. Die volle Injektivität auf dem Spaltencode (Rang 2 dim U der Tensoren c_j⊗n_j) zusammen mit dem Budget Σ dim U ≤ dim L₁ + dim L₂ schließt alles aus.
  - Für ein Strukturargument wäre die Frage: Wie viele Richtungen von Hom(U, A/Q) kann ein Defektträger in seinen beiden Gruppen (Farbe 1 und 2) zugleich decken?
- **Wiedereinstieg:** Für die ungesättigten Lagen mit ρ′ = 1 fehlt die Zerlegung der Punktrelation. Für ρ′ = 0, κ₀ = 11 gibt es keine Spalten als Hebel.
- **Runde und Datum:** außerhalb der Stufen, 27.12.2026.
