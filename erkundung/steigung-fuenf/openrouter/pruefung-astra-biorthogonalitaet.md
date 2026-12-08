Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `astra-biorthogonalitaet.md`

Antwort von Astra (`openai/gpt-6.2-astra`, Denkstufe high) über die Bridge, Batch `openrouter:batch-1796766634-QmV6G5REe1XnQszSz3Bg`, Auftrag `auftrag-astra-biorthogonalitaet.md`, Stand `adc13cb`. Abgelegt von der Bridge mit Kopf, vollständig (`stop`), Eingabe 32.113, Ausgabe 17.557 Tokens, 0,48 US-$ laut OpenRouter. Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Rangkosten in den Originalfaktoren (§1):** Ein Rahmen ist gleichwertig zu einer Darstellung F = Σ_λ α_λ ⊗ H_λ des Rests nach Abzug der Kernterme, mit Σ rk H_λ = n = 6m − 2ℓ. Die Konikbindung (ii) kommt aus der exakten Tensoridentität und der minimalen Rangsumme zurück; man muss sie nicht über projizierte Zeilen retten.
2. **Kopien eines Kerns (§2):**
   - Ist die Koeffizientenalgebra eines Rahmens auf k Kopien reduzibel, so tragen schon weniger Kopien einen Rahmen (Unterquotientenkriterium über blockoberdreieckige Ränge). Das gilt charakteristikfrei, ohne Annahme an |K|.
   - Bei minimaler Kopienzahl k > 1 wirkt die Algebra irreduzibel.
   - Über algebraisch abgeschlossenem K kann ein kommutativer Ansatz auf Kopien nichts gewinnen.
3. **Körpererweiterung als Mischung (§3):**
   - Ein Rahmen über L mit K-rationalen Etiketten ergibt einen Rahmen über K auf [L:K] Kopien. Umgekehrt kommt jeder kommutative Kopienrahmen so zustande.
   - Ein Gegenbeispiel zu (LR) nach diesem Prinzip bräuchte einen Kern ohne Rahmen über K, aber mit Rahmen über L und rationalen Etiketten. Ein solcher ist nicht bekannt.
   - Eine Verletzung von K₀ kann so nicht entstehen: Sie müsste über L schon vorliegen.
4. **Zwei verschiedene Kerne (§4):** Gemischte Terme bilden kreuzsummenfreie Pakete. Ein Paket mit nur einer unabhängigen Relation lässt sich ohne Mehrkosten lokalisieren, charakteristikfrei. Zerfallen alle gemischten Terme in solche Pakete, gilt (LR) für den vorgelegten Rahmen.
5. **Offen:** überlappende Relationen, die dieselben Terme benutzen. Dort entfällt der Schluss auf D_i ⊗ b_i ⊗ c_i. Teilfrage 1 schließt nicht; Teilfrage 2 nicht begonnen.

## Einordnung

**hergeleitet (Prosa)** —
- **Das ist der erste echte Fortschritt bei (LR).** Punkt 4 erledigt den einfachsten Fall gemischter Terme, und Punkt 1 gibt eine bessere Sprache als die Projektoren aus `chatgpt-rahmen-lokalisierung.md`: Gemessen wird in den Originalfaktoren, und neue Etiketten sind erlaubt.
- **Punkt 3 ist eine wichtige Begrenzung für den Kern m = 24.** Restriktion der Skalare erzeugt keine Verletzung von K₀; sie verschiebt sie nur zwischen Körpern. Für die F₄-Frage heißt das: Ein Rahmen über F₄ wäre schon für sich die Verletzung über F₄. Über eine Mischung von Kopien über F₂ käme keine hinzu.
- **Punkt 2 passt zum Hinweis aus der Literaturnotiz** (Büschel, Diagonalisierbarkeit): Gewinn durch Mischung braucht eine nichtkommutative, irreduzible Koeffizientenalgebra.
- **Gegenlesung nötig** durch ein Modell außerhalb von OpenAI, vor allem die Rangungleichung in §2 (blockoberdreieckige Minoren bei rechteckigen Tafeln), die Rückrichtung in §3 und der Paketschluss in §4 (Fall |J| = 3).

**offen** — (LR) bei überlappenden Relationen; K₀.
