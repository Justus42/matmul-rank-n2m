Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-lr-ueberlappend.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-lr-ueberlappend.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `0dfd78199cca1164`), Lesestand `b43cfdf`. Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Paketweises Budget (§1):** Ein kreuzsummenfreies Paket J gibt einen blockdiagonalen Projektor E_J = E₁ ⊕ E₂ mit h₁ + h₂ = |J|. Jede Reparatur kostet in Gruppe i genau h_i. Eine lokale Faktorisierung von E_i mit h_i reinen Paaren erhält die Kerngleichungen. Charakteristikfrei.
2. **Paketlemma P (§2.1):** Ist eine Seite (Bild oder Zeilenraum von E_i) ganz rein, lässt sich das Paket lokal reparieren. Das greift bei fester b-, c-, x- oder y-Richtung.
3. **Erledigt sind:**
   - alle Pakete mit α-Spann höchstens zwei, also alle mit höchstens vier Termen, zusammen mit Astra §4;
   - zwei Relationen mit nur zwei Richtungen der Koeffizienten;
   - zwei Relationen mit festen Richtungen in beiden Gruppen.
4. **Erster offener Typ:** fünf Terme, α-Spann drei, zwei Relationen. Beide Kreuzabbildungen haben Rang zwei, und die festen Richtungen liegen in derselben Gruppe. Dort bleibt ein Rang-drei-Projektor E₁ mit Faktoren b_{s1} = f(a_s), c_{s1} = g(a_s).
   - Fehlend ist **LR(5,2)**: E₁ hat eine reine Faktorisierung mit drei Termen.
   - Die Relationsgeometrie allein verbietet diesen Typ nicht (Lagrange-Beispiel über Körpern mit mindestens fünf affinen Punkten). Ein Rahmenzeuge ist das aber nicht.
   - Auch Fälle mit einseitigen Nullanteilen bleiben offen.
5. **Gemini-Hinweis** nicht benutzt und nicht geprüft.

## Einordnung

**hergeleitet (Prosa)** —
- **Solider Fortschritt bei (LR), aber kein Abschluss.** Die Methode erledigt kleine Pakete und benennt den ersten offenen Typ genau. Das Scheitern einer Paketreparatur wäre noch kein Gegenbeispiel zu (LR), weil eine globale Neuetikettierung andere Pakete mitreparieren könnte. ChatGPT trennt das sauber.
- **Verhältnis zu Fable:** Fable gibt für Rahmen mit Δ_B = 0 eine Paarzerlegung, also eine viel starrere Normalform. Mit ihr wird (LR) für p ≥ 4 zu einem Schrumpflemma (Fable §4, Punkt 4). Beide Wege sind zu verbinden: Hat ein Rahmen Δ_B = 0, sind alle B_s vom Rang eins, und Paketlemma P greift oft schon über feste Richtungen. Ob der offene Fünfertyp bei Δ_B = 0 überhaupt vorkommen kann, ist eine konkrete Frage.
- **Für den Strang ist (LR) derzeit zweitrangig.** Am Kern 24 hängt die Entscheidung an Lemma C, (P1) und (B2), nicht an (LR). (LR) braucht man erst für einen Induktionsbeweis von K₀ über Blocksummen.

**offen** — LR(5,2); Fälle mit einseitigen Nullanteilen; Verbindung zu Fables Paarzerlegung.
