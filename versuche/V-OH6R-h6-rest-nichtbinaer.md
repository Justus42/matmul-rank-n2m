Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6R: skalarer Filter, Sättigung und Slotcode im nichtbinären Teil von H6 bei θ ≥ 2

- **Ziel:** den nichtbinären Teil von H6 bei θ ≥ 2 (Profil 14.3, π′ = 2; Tupel (0,1,1), (1,1,1), (2,1,1); neun Labeltypen) über die H5-Kette angreifen. Erst der skalare Filter auf Breite eins, dann Sättigung, Slotcode und Farbpreis.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-rest.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-rest.md` (§4) und der gleichnamige Ordner (`src/scalar_h6.py`, `ref/scalar.txt`).
- **Was trägt:** Der skalare Filter lässt sich auf Typebene bestimmen, mit der großzügigsten Produktspanne nach `chatgpt-14-3-h5-ungesaettigt.md` §2.1. Die Referenzen sind die Y (Nullfarbe, Punkt) und die u wirklichen Ω-Referenzen. Ergebnis:
  - **u = 0, beide Y am selben Punkt:** kein Einzelslotwort, Zweiergraph mit ω = 3, wie in H5.
  - **u = 0, Y an verschiedenen Punkten:** Einzelslots an den vier Punkten außerhalb der Y-Ebene, ω = 13.
  - **u = 1:** Einzelslots an allen Punkten außer dem Y-Punkt, ω = 19.
  - **u = 2:** alle 21 Einzelslots, ω = 21.
  - Auf dieser Ebene hängt der Filter nicht vom Labeltyp ab.
- **Idee und Scheitern:**
  1. **Universeller Einzelslottest ohne Typdaten:** 1368 von 262144 Referenzpaaren lassen in jeder Slotfarbe einen Einzelslot zu. Kein Ausschluss.
  2. **Mit Labeltypbedingung** (Komponente von ν(d) im Slotspann, falls d ∈ K_c): in jedem Typ zulässige Einzelslots in jeder Farbe. Kein Ausschluss.
  3. **Mit Y-Nullfarben, Y-Lage und Zweiergraph:** Nur die Lage mit gleichem Y-Punkt verbietet Einzelslots. Selbst dort braucht die Cliquenschranke s_* ≤ (2^{dim R_*} − 1)·3 eine Schranke für dim R_* = 11 − t.
- **Warum es hängt:**
  - Es gibt kein Sättigungs- oder Schlüsselregister für den nichtbinären Teil von H6. Ohne es sind t und g unbekannt, also dim R_* = 11 − t und der Farbpreis δ = 11 − g in (D2).
  - Slotcode, (D2) und (D3) brauchen P1 (β_c − w_c ≤ 1) und die Ausrichtung P2 (`opus-gegenlesung-h5-kette.md`). P1 ist eine Registereigenschaft, und im binären H6 kommen Farben mit Lücke zwei vor. P2 kommt im binären Teil aus K(C) und fehlt im nichtbinären Teil.
  - Nach Satz M (FTZ) muss ein Ausschluss die Länge benutzen. Der skalare Filter enthält sie nicht.
- **Was man daraus lernt:**
  - Der Übertrag der H5-Kette auf H6 ist nicht nur ein neuer Filterlauf.
  - Gebraucht werden ein nichtbinäres Schlüsselregister mit Sättigung und ein Ersatz für P1 und P2 bei Lücke zwei oder ohne Ausrichtung.
  - Die einzige Lage, in der der Filter wie bei H5 aussieht, ist u = 0 mit gleichem Y-Punkt.
- **Wiedereinstieg:**
  - Ein Sättigungsregister für die nichtbinären H6-Zeilen, mindestens für u = 0 mit gleichem Y-Punkt, nach dem Muster von `chatgpt-14-3-h5-saettigung.md`.
  - Punktdirektheit ohne Ausrichtung: Gilt Σ_p p ⊗ w_p = 0 ⇒ alle w_p = 0 auch bei Keilrang r_σ = 1 mit dem Keilpunkt a₀ aus Lemma S1 (θ ≤ 2)?
  - Ein Einzelslotverbot aus der Länge (Rangschranke der projizierten Multiplikation) für u ≥ 1.
- **Nicht abgedeckt:** π′ ≠ 2; Schlüsselwerte jenseits der Typebene; die Realisierbarkeit.
- **Runde und Datum:** außerhalb der Stufen, 26.12.2026.
