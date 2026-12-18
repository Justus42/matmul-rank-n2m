Außerhalb der Stufen, kein Status.

# Auftrag an ChatGPT (Dot): τ an den bekannten Zerlegungen und eine Obergrenze für τ

**Repo:** github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Liefere das Ergebnis als **.md-Bericht (Datei)**. Keine Repo-Änderung.

**Lies:**
- `erkundung/moonshots/openrouter/astra-32m-obere-steigung.md` (Astra), §§1–4 und §6;
- `erkundung/moonshots/opus-gegenlesung-zweite-differenz.md` (Opus, Pull Request 1628), vor allem §4, §6, §7 und den Anhang mit `zweite_differenz.py`;
- `erkundung/moonshots/chatgpt-486er-produktraum.md` (dein Bericht).

**Hintergrund in einem Satz.** Für jede exakte Zerlegung von ⟨3,2,m⟩ mit r = 5m − k gilt 2k ≤ dim H₂ − 2 dim H₁ + m ≤ τ (Opus: trägt). Dabei ist τ = dim U − dim U_lok die nicht auf Kegelschnitte lokalisierbare Dimension.

**Ein Ziel: τ von oben verstehen.**
1. **Rechnen.** Bestimme U_lok, den Spann aller U_Q über alle Kegelschnitte Q, und damit τ an den neun Zerlegungen aus Opus' §6: Hopcroft–Kerr m = 3, 4, 5, q13–q16 und den 486er. Rechne über einem Primkörper mit zufälliger Normalisierung und bei mindestens zwei verschiedenen Normalisierungen. Gilt τ = 2k? Wenn nicht, wie groß ist der Abstand, und hängt τ von der Normalisierung ab?
2. **Nur wenn 1 klar ist, die Frage nach einer Obergrenze:** Gibt es eine Schranke τ ≤ c·m für *jede* exakte Zerlegung (mit passend gewählter Normalisierung), die aus den Brent-Gleichungen folgt? Jedes c < 5/17 würde die bekannte Untergrenze 165/34 verbessern, jedes c < 1/2 gäbe überhaupt eine nicht triviale Steigungsschranke. Opus nennt zwei Ansatzpunkte:
   - die ungenutzte zweite Spalte, also X′, Y′ mit WX′U = ι₁ und WY′U = ι₂, und eine spiegelbildliche Kette mit V statt U;
   - das Minimieren von τ über alle Normalisierungen x.

   Liefere entweder eine Schranke mit Herleitung oder ein Gegenbeispiel-Muster, das zeigt, warum eine solche Schranke aus Brent allein nicht folgt.

**Abbruch.** Nach Teil 1, wenn τ an den Beispielen deutlich über 2k liegt. Dann ist Teil 2 auf diesem Weg aussichtslos, und das reicht als Ergebnis. Sonst nach Teil 2 mit Schranke oder klar benanntem Hindernis. Höchstens etwa zwei Stunden Rechenzeit.

**Form.** Kurztabelle oben (Aussage, Belegart, fehlender Schritt), Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Keine Statuswörter. Programme als Anhang, wie in deinem 486er-Bericht.
