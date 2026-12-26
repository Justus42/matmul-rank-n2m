Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6BU: Budgetzeilen, Schlüsselauswahl und Sättigung im nichtbinären H6 bei θ ≥ 2

- **Ziel:** Lagen des nichtbinären H6 bei θ ≥ 2 über die Länge ausschließen (Profil 14.3, π′ = 2, Tupel (0,1,1), (1,1,1), (2,1,1)), zuerst bei u = 0.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-budget.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-budget.md` und der gleichnamige Ordner.
- **Was trägt:**
  - Die Ausrichtung der gesättigten Gruppen folgt aus der Ausrichtung der gewählten Gruppen (Lemma A).
  - Jede Punktrelation kostet zwei Einheiten Lücke, also β_c − w_c ≥ 2ρ′_c für alle k ≤ 4 (Lemma B). Damit sind beide Vermutungen aus §4.2 von `opus-14-3-h6-nichtbinaer.md` hergeleitet, und κ₀ ≤ 12, 14, 15 gilt ohne Vermutung.
  - Mit den Budgetzeilen von `gen.py` und den daraus erlaubten Schlüsselauswahlen fallen Muster (k, v, dim U_C) der n = 1-Masken. Die Prüfung läuft über UC2, UC3 und C ⊂ N mit Δ_f aus der Auswahl:
    - u = 0: (2,4,0) in allen 126 Masken, (1,4,1) in den 36 Masken mit gleichem Y-Punkt und δ ∈ {112, 121, 211}.
    - u = 1, 2: (2,4,0) fällt überall, weitere Muster teilweise (Bericht §6.2).
  - Die Budgetkapazität allein schließt bei u = 1 und u = 2 ganze Masken aus, die das alte Register behielt: bei u = 1 alle n = 4, bei u = 2 alle n = 2 mit θ = 2 und 456 n = 1-Masken.
- **Idee und Scheitern** (u = 0; dort schließt keiner der drei Ansätze eine ganze Maske aus):
  1. **Budgetkapazität:** Punktkapazität je lokaler Klasse aus β_c, w_c, t_c, Q_c und κ₀max aus Satz D mit Griesmer. Alle 126 n = 1-Masken haben eine zulässige Auswahl. Bei n = 2 fallen nur die 90 Masken, die das alte Register schon ausschloss.
  2. **UC1 mit Δ_f aus der Auswahl:** keine n = 1-Maske fällt, alle sechs Muster bleiben.
  3. **UC2, UC3 und C ⊂ N mit Δ_f aus der Auswahl:** zwei Muster fallen ganz oder teilweise, keine ganze Maske. Bei n = 2 lässt auch der KMC-Kurztest mit den gemischten Termen der Auswahl in V_vis alle 465 Masken stehen.
  - Zusätzlich hergeleitet: Sättigung S* für H6 (ρ′ = 0, β − m = 11). Für κ₀ = 12 folgt j ∈ {13, 14} und s_* ≤ 1, bei u = 0 mit gleichem Y-Punkt sogar s_* = 0. Für κ₀ ≤ 11 schränkt der Slotcode bei u = 0 und gleichem Y-Punkt s_* auf höchstens 3·(2^{11−t} − 1) ein. Einen Widerspruch gibt beides allein nicht.
- **Warum es hängt:**
  - In den übrigen Mustern lässt jede n = 1-Maske ein U_C zu, das UC1 bis UC3 und C ⊂ N mit einer Auswahl erfüllt.
  - Die Tests sind lineare Bedingungen an U_C und S_L. Sie sehen weder die Gesamtzahl t + g der Slots noch die Sättigungsgrößen j und s_*.
  - Die Brücke zwischen Maskenregister (Schlüssel, U_C) und Sättigungsrechnung (Gruppenrelationen, Slotcode) fehlt. Gebraucht würde eine Formel, die s_* oder t durch die Muster (k, v, dim U_C) begrenzt.
- **Was man daraus lernt:**
  - Die Auswahl der Schlüssel aus den Budgetzeilen ist bei n = 1 nicht monoton und trägt erst in UC3 (Fixpunkt über die Schlüssel) und in C ⊂ N.
  - UC1 allein bleibt auch mit Auswahl wirkungslos.
  - Die Muster mit großem v und kleinem U_C fallen zuerst.
- **Wiedereinstieg:**
  - Die überlebenden Muster (0,3,5), (0,4,2), (1,3,4), (2,3,3) bei u = 0 mit der Sättigung verbinden: dim U_C gegen j, s_* und den Slotcode.
  - Antigravitys Zweifarbenlemmas (`antigravity-saettigungsstarre.md`) und Dots Kern K₃,₂ (`chatgpt-14-3-h4-gruppencode.md` §2) auf die Lage u = 0 mit gleichem Y-Punkt anwenden. Beide habe ich nicht gelesen.
- **Nicht abgedeckt:** π′ ≠ 2; n ≥ 2 über KMC hinaus (UC2, UC3 nur bei n = 1); die Realisierbarkeit der übrigen Muster.
- **Runde und Datum:** außerhalb der Stufen, 2026-12-26.
