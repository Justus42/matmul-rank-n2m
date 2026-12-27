Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6UNG: gesättigte Restlagen bei u = 0 ohne Gruppenrelation

- **Ziel:** die gesättigten Restlagen des nichtbinären H6 bei u = 0 ausschließen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-u-null-gesaettigt.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-u-null-gesaettigt.md` und der gleichnamige Ordner.
- **Was trägt (Bericht §§2, 4):**
  - Lemma R: In gesättigten Lagen gilt s = 14 − j, und Punktrelationen liegen im In-Teil. Mit Lemma S ist j ∈ {13, 14}.
  - Der z-Test mit einem Slot schließt bei gleichem Y-Punkt j = 13 aus, auch bei ρ′ = 1.
  - ρ′ = 1, κ₀ = 14 fällt (AGU Satz 2.1, mit korrigiertem Schritt bei j = 13).
  - ρ′ = 1, κ₀ = 13 fällt: Es gibt kein Inaktivmodell mit genau einer Punktrelation. Jeder Kandidat mit Relation verletzt K4.
- **Idee und Scheitern, ρ′ = 0, κ₀ = 11 ohne Gruppenrelation:**
  1. **Aufzählung wie in OHS, mit lokalem K4-Kriterium (Lemma V).**
     - Grund: Ohne Gruppenrelation gibt es keinen Träger. Eine Stichprobe gibt im Mittel einige 10⁴ lokal zulässige Codekombinationen je Geradentupel, davon sind gut ein Drittel volle Modelle. Hochgerechnet sind das etwa 10¹¹ bis 10¹² Modelle, zu viele für den Brent-Test.
  2. **z-Test auf Z = X/X_in.**
     - Grund: Er greift nur bei j = 13. Bei gleichem Y-Punkt war j = 13 schon ausgeschlossen. Bei verschiedenen Y-Punkten bestehen 2016 von 3969 Fällen.
  3. **Duale Form von Satz 1′ (Formen in Q* vom Rang eins geben Tests der Breite eins).**
     - Grund: Ob Q* ein Element vom Rang eins hat, hängt vom Modell ab. Ohne Modellliste lässt sich das nicht entscheiden.
- **Idee und Scheitern, ρ′ = 1, κ₀ = 12 ohne Gruppenrelation:**
  1. **Aufzählung:** wie oben, kein Träger.
  2. **z-Test:** schließt nur j = 13 bei gleichem Y-Punkt aus.
  3. **Vermutung P** (Punktrelation im In-Teil ⇒ K4 verletzt).
     - Grund: Bewiesen ist nur der Fall d = 0 (Bericht §5.2). Für d ≠ 0, also mit Defekt an Inaktiven in Gruppen mit lokaler Relation, fehlt ein Argument.
- **Was man daraus lernt:**
  - Bei κ₀ = 13 trat eine Punktrelation in 28 045 Kandidaten auf, und jedes Mal war K4 verletzt. Wahrscheinlich ist das ein allgemeiner Satz (Vermutung P). Er würde jede gesättigte Lage mit ρ′ = 1 erledigen, bei jedem u.
  - Lagen ohne Gruppenrelation brauchen einen Test, der nicht über die Modelle läuft.
- **Wiedereinstieg:**
  - Vermutung P im Fall d ≠ 0. Ansatz: ι⁽¹⁾ und λ⁽⁰⁾ (Bericht §5.2) haben dasselbe Defektmuster auf b- bzw. a-Koordinaten. Gesucht ist ein Element von A⊗K, das das Muster d auf die b-Koordinaten überträgt, etwa aus lokalen Wörtern der Farbe 1 an den Inaktiven mit d_i ≠ 0.
  - Für ρ′ = 0, κ₀ = 11: ein Test, der nur Teile des Modells benutzt (etwa die Gruppen einer Farbe), und die lokale Codeliste aus Lemma V als Baustein.
- **Nicht abgedeckt:** u = 1 und u = 2 (Antigravity), die ungesättigten Lagen.
- **Runde und Datum:** außerhalb der Stufen, 27.12.2026.
