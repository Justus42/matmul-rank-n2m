Außerhalb der Stufen, ungeprüft, kein Status.

# V-OOI: Untergrenze für Σ d_n^in auf der Inaktivseite bei u = 1 – drei Ansätze ohne Ergebnis

- **Ziel:** Eine untere Schranke für Σ_n d_n^in bei (u, dΩ, q) = (1, 1, 1), π′ = 2, m = 14, die zusammen mit N6Ω und SLOT Zeilen der u = 1-Register von Antigravity schließt (Gegenstück zu Klein und Graph aus `erkundung/char2-allgemein/chatgpt-f2-normalen-relationspreis.md` §4).
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-omega-inaktivseite.md`, Punkt 2.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-omega-inaktivseite.md` und der gleichnamige Ordner.
- **Vorab (trägt):** Bei ρ′ = 0 gilt genau Σ d_n^in + 7v − 4s = Σ_n r_n^in − 2, mit r_n^in = dim(J_in ∩ G_in^{(n)}), den Relationen der inaktiven reinen Rechten auf den vier Punkten außerhalb ker n. N6Ω mit SLOT verlangt also Σ_n r_n^in ≤ 8, in jeder Lage (j, s).
- **Idee und Scheitern:**
  1. **Klein übertragen (lokale Codes).** Jede lokale Abhängigkeit senkt die Normalenränge um höchstens 3, jede weitere Relation um höchstens 7: Σ d^in ≥ 2κ − 3 Tot_loc − 7e.
     - Grund des Scheiterns: Bei u = 1, ρ′ = 0 ist Tot′ = 3κ − b groß (bei κ = 11, b = 25 schon 8). Die Schranke ist in keinem der 113 zulässigen Tupel so groß wie die Schwelle τ (bei ρ′ = 1 in keinem der 317).
  2. **Punktrelation (r_α wie in NR §4).** Bei ρ′ = 0 gibt es keine reine Punktrelation, also keine r_α. Bei ρ′ = 1 liefert die Relation zwar ein Element von J′ ∩ G′^{(n)} für jede der sieben Normalen, aber genau dieser Beitrag steht als −4ρ′ in der Identität D_N = Σ ρ_n − 2 − 4ρ′.
     - Grund des Scheiterns: Im Restregister nach AG2 hat jede Zeile ρ′ = 0. Der Werkzeugkern von Klein und Graph (Gleichheit in Klein, alle a-Werte null) fehlt dort ganz.
  3. **Zählung über Projektionen.** ρ_n ≥ dim J_in − Σ_{P ∈ ker n} dim G_in,P, bei J_in = Bild von T zusätzlich r_n ≥ Σ_{c, P ∈ ker n} dim L_{c,P} − 2|I_n|.
     - Grund des Scheiterns: Summiert über n gibt das Σ d^in ≥ 7(κ − (b − j)) = 0, wenn T den Raum J_in ausschöpft.
- **Gegenmodell:** Modell A (`opus-omega-inaktivseite/ref/model-a.txt`): κ = 11 Inaktive, j = 14, b = 25, s = v = 0, ρ′ = 0, B^E direkt, K4, kein Nullwert, f₁ = 1, f₂ = 3, ker T = 0. Es hat Σ d_n^in = 1 (Schwelle 7) und besteht die Normalen-Lockerung CΩ in allen 828 Referenzlagen mit d_n ≤ i_n. Die Modelle B (j = 14, s = 1) und C (j = 13, s = 2) liegen ebenso unter ihrer Schwelle.
- **Was man daraus lernt:** Die Inaktivseite allein liefert bei u = 1, ρ′ = 0 keine Untergrenze, die mit N6Ω zusammen etwas schließt. Ein Ausschluss braucht die Brücke zwischen den aktiven Masken (Labels, Satz P, KMC) und den Inaktivdaten, die schon OBU §7 als fehlend benennt.
- **Wiedereinstieg:**
  - (a) Eine Untergrenze für D_N von der Aktivseite. N6Ω begrenzt D_N nur nach oben, und bei kleinem D_N ist die Spannbedingung (G) fast leer. Gesucht ist eine Aussage, die aus (G), K6 und den Masken D_N ≥ 7 erzwingt, oder ein Test, der die Hebung direkt angreift.
  - (b) In Modell A die Brent-Hebung mit den 828 Masken bei θ = 2, n = 1 versuchen (Breite null wie OST §4, aber κ₀ = 11).
- **Runde und Datum:** außerhalb der Stufen, 30.12.2026.
