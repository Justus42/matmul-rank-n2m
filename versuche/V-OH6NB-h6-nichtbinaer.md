Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6NB: Maskenregister, KMC und UC1 im nichtbinären Teil von H6 bei θ ≥ 2

- **Ziel:** den nichtbinären Teil von H6 bei θ ≥ 2 (Profil 14.3, π′ = 2; Tupel (0,1,1), (1,1,1), (2,1,1)) entscheiden.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-nichtbinaer.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-nichtbinaer.md` und der gleichnamige Ordner.
- **Was trägt:**
  - Ein Register auf Maskenebene: Labeltypen, Referenzlagen, Raum der skalaren Keilmodelle, Masken S mit n = dim S, erlaubte Schlüssel, Kapazität, Beziehungstypen J.
  - P1 gilt farbweise bei Lücke ≤ 1 auch bei k = 4. Mit gesättigten Gruppen gilt P2 von selbst, wenn die Keilausrichtung für sie gilt (vermutet). Die Länge geht dann über ρ′ ein: κ₀ ≤ 12, 14, 15.
  - Bei u = 0 fallen alle Masken mit n ≥ 3 am KMC-Kurztest, auch ohne Kapazitätsfilter.
- **Idee und Scheitern:**
  1. **Kapazität und KMC-Kurztest auf allen Masken:** Masken mit großem n fallen zum Teil. Bei n = 1 und bei den meisten Masken mit n = 2 fällt nichts.
  2. **UC1 bei n = 1:** Ausschlüsse nur bei θ ≥ 3. Bei θ = 2 besteht jede Maske. Eine Lösung ist k = 2, v = 4, U_C = 0, bei der UC1 leer ist und nur dim Δ = 6 verlangt wird.
  3. **Schärfere Länge über P1 und ρ′:** Die Kapazität bindet die n = 1-Masken nicht, denn ihre Kapazität ist mindestens 12.
- **Warum es hängt:**
  - KMC und UC1 sind monoton in den aktiven Schlüsseln. Bei n = 1 ist V_vis = C fest. Ein Test mit allen erlaubten Schlüsseln ist dort also schon der stärkste Auswahltest.
  - Ein Ausschluss braucht einen nicht monotonen Eingang, der die Länge benutzt (Satz M): Eichung, Sättigung S*, Slotcode und Farbpreis mit den Budgetzeilen β_c, w_c, t_c.
- **Was man daraus lernt:**
  - Bei n ≥ 2 ist das V_vis aus den aktiven Schlüsseln die einzige noch ungenutzte Verschärfung auf Maskenebene.
  - Bei n = 1 hilft nur die Verknüpfung mit den Budgetzeilen.
- **Wiedereinstieg:**
  - n = 1-Masken mit den Zeilen von `gen.py` verknüpfen und in Farben mit Lücke ≤ 1 die Sättigung S* ansetzen.
  - Dots Einzelgruppenpreis bei u = 0 mit gleichem Y-Punkt anwenden.
  - Prüfen, ob β_c − w_c ≥ 2ρ′_c bei mehreren Relationen gilt.
- **Nicht abgedeckt:** π′ ≠ 2; die Budgetzeilen; Bahnen unter der vollen Symmetrie; die Realisierbarkeit.
- **Runde und Datum:** außerhalb der Stufen, 26.12.2026.
