Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6UN: gesättigte Lagen ohne Gruppenrelation bei u = 0 im nichtbinären H6

- **Ziel:** die gesättigten Restlagen bei u = 0 im Profil 14.3 (π′ = 2) ausschließen: ρ′ = 0, κ₀ = 11 ohne Gruppenrelation; ρ′ = 1, κ₀ ∈ {13, 14}; ρ′ = 1, κ₀ = 12 ohne Gruppenrelation.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-u-null-gesaettigt.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-u-null-gesaettigt.md` und der gleichnamige Ordner.
- **Was trägt (Bericht §§2–4):**
  - ρ′ = 1, κ₀ = 13 fällt ohne Brent-Test: Es gibt kein Inaktivmodell. Hebel: Lemma P (eine Punktrelation in Farbe c_ρ gibt drei Zweifarbenrelationen in den anderen Farben, also dim(L_{c′} ∩ L_{c″}) ≥ 3 + dim ker T) und die Träger von M.
  - ρ′ = 1, κ₀ = 14 fällt mit Satz 2 (1) aus `antigravity-14-3-h6-u-eins-zwei.md`, ergänzt um den Teil mit einem fehlenden reinen Pfad.
  - Lemma S bei ρ′ = 1: Liegt die Punktrelation unter den Inaktiven, spannen die reinen Tensoren nur b′ − 1 auf. Dann ist j = 13 möglich und muss mitgeprüft werden.
- **Idee und Scheitern, ρ′ = 0, κ₀ = 11 ohne Gruppenrelation:**
  1. **Direkte Aufzählung** (elf Geraden, lokale Codes der Gesamtdimension 8 oder 9).
     - Grund: Es gibt keinen Träger als Anker. Schon die Geradenmultimengen haben mindestens etwa 6·10⁷ Bahnen (OUR §5.2), und jede trägt viele Codes.
  2. **K4 in Ebenenform als schneller Filter.** Die Endpunkt- und Kreuztensoren eines Inaktiven spannen H_i⊗F_i auf (H_i die Ebene seiner Geraden). B^E direkt und K4 heißt dann: Nur die erzwungenen Elemente p_λ⊗k_λ der lokalen Wörter liegen in A⊗K ∩ ⊕_i H_i⊗F_i. Auf 2 562 Zufallskandidaten stimmt das mit der direkten Prüfung überein (`src/plane_check.py`).
     - Grund: Der Filter ist schnell, aber er verwirft zu wenig. In der Stichprobe bestehen 18 % der Kandidaten. Die Zahl der Modelle bleibt außer Reichweite.
  3. **Anker über Zweifarbenrelationen** wie bei Lemma P.
     - Grund: Bei ρ′ = 0 gibt es keine Punktrelation. Eine Farblücke 1 gäbe über T⁻¹ eine Zweifarbenrelation, aber die Budgetzeilen erlauben die Lücken 000, und dort gibt es keine Relation, an der man ansetzen kann.
  - Nebenbei verworfen: ein Brent-Test auf Teilkonfigurationen. Er ist nicht monoton. Ein größeres B (mehr reine Tensoren) gibt nur eine schwächere Bedingung, und eine Teilmenge der Inaktiven hat einen anderen Rechtsraum X.
- **Idee und Scheitern, ρ′ = 1, κ₀ = 12 ohne Gruppenrelation:**
  1. **Lemma P als Anker:** R = {μ_φ} ≅ A* ist ein dreidimensionaler Code von Zweifarbenrelationen. An den Punkten mit L_{c_ρ,p} = 0 ist μ_φ auf der Gruppe (c_ρ, p) genau φ(p)·1_{S_p}. Das ergibt eine endliche Aufzählung (Ersatz für den Träger von M).
     - Grund: nicht geschrieben. Ein erster roher Versuch (alle Multimengen bis zwölf Geraden, nur Rangsummen als Schranke) war zu langsam.
  2. **Widerspruch allein aus den Rangsummen** (Σ der Ränge der Einschränkungen von R ≤ dim L_{c′} + dim L_{c″} ≤ 10, mindestens sechs Punkte in c_ρ).
     - Grund: kein Widerspruch. Zwei Gruppen vom Rang 2 je Farbe decken schon sechs Punkte ab, mit Rangsumme 8.
- **Was man daraus lernt:**
  - Punktrelationen sind teuer. Bei κ₀ = 13 hat kein einziger Kandidat überhaupt eine Punktrelation (Probe ohne Filter), und der Zweifarbenschnitt erreicht höchstens 2 statt 4.
  - Die Lagen ohne jede Relation (ρ′ = 0, ker T = 0, Lücken 000) haben keinen Anker. Dort hilft weder M noch Lemma P.
- **Wiedereinstieg:**
  - ρ′ = 1, κ₀ = 12 ohne Gruppenrelation: Stufe A für R ≅ A* (Träger von R mit S-Struktur, Rangsumme ≤ 10 − dim L_{c_ρ}), danach Ergänzung auf zwölf Geraden, Modellprüfung mit Zweifarbenfilter (Schranke 3), Brent-Test mit dim Q = 5. Teil j = 13 dazu.
  - ρ′ = 0, κ₀ = 11 ohne Gruppenrelation: zuerst die Lücken trennen. Bei Lücke 1 in einer Farbe gibt es eine Zweifarbenrelation als Anker (Gewicht ≥ 6 nach AGS). Bei Lücken 000 braucht es eine neue Struktur.
  - Die Herleitung für κ₀ = 13 benutzt u = 0 nur über Eingänge, die für alle u angegeben sind. Ein Übertrag auf u = 1 und u = 2 ist naheliegend, aber nicht geprüft.
- **Runde und Datum:** außerhalb der Stufen, 27.12.2026.
