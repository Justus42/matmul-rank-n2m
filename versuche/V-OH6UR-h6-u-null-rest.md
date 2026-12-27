Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6UR: Rest bei u = 0 im nichtbinären H6, ungesättigte Lage und ρ′ = 1 ohne Ausschluss

- **Ziel:** das nichtbinäre H6 bei u = 0 im Profil 14.3 (π′ = 2) ganz ausschließen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-u-null-rest.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest.md` und der gleichnamige Ordner.
- **Was trägt (Bericht §§3–5):**
  - Punkt 1 (ρ′ = 0, κ₀ = 12, s_* = 1, verschiedene Y-Punkte) fällt mit dem Brent-Test der Breite null. Hebel: Q = Q_in ⊕ Q_z, ein modellfreier z-Vortest und die platzierungsfreie In-Projektion.
  - Satz 1′: Die Brent-Bedingung verlangt in jeder Lage bei u = 0, dass die 17 korrigierten Kreuzklassen aller Ω eine Basis von E/B^E bilden. Das braucht weder Sättigung noch ρ′ = 0.
  - Sättigungskriterium: Gesättigt ist die Lage genau bei rank T = 11 + ρ′. Bei ρ′ = 0 heißt das κ₀ = 12 oder κ₀ = 11 ohne Gruppenrelation, bei ρ′ = 1 κ₀ ∈ {13, 14} oder κ₀ = 12 ohne Gruppenrelation.
- **Idee und Scheitern, Punkt 2 (κ₀ ≤ 11, ρ′ = 0):**
  1. **Satz 1′ allein.** Er gilt wörtlich, aber er prüft nur, ob die e_j den Quotienten Q = E/(B^E + C_in) aufspannen. Ohne die Inaktivmodelle (B_c und C_in) ist Q unbekannt.
     - Grund: Bei κ₀ ≤ 10 und bei κ₀ ∈ {9, 10, 11} mit einer Gruppenrelation erzeugen die Inaktiven J nicht. Die Struktur X_in = F₂^{2κ₀}/K legt dann X nicht fest, und es fehlen 12 − κ₀ + dim ker T Richtungen von J.
  2. **Transporterquotient aus `chatgpt-14-3-h4-sym.md` §§2–3.** Die Abbildung α: F₂^{κ₀} → M_F, e_i ↦ ν_i ist nach Lemma A (OBU §3.1) auch im nichtbinären H6 definiert, und L_c ⊂ ker α gilt.
     - Grund: Der Transporter koppelt die Schnittkerne eines festen formalen Raums V = F₂^{2g}/L über eine gemeinsame Defektlinie. Dafür braucht er eine endliche Liste von V, in H4 aus dem Register der Stützgruppen. Im ungesättigten H6 gibt es keine solche Liste: Ohne Gruppenrelation gibt es keine Träger, und elf Inaktive haben C(52, 11) ≈ 6·10¹⁰ Linienmultimengen, also mindestens etwa 6·10⁷ Bahnen unter GL₃(F₂) × S₃, jede mit vielen lokalen Codes. Der Brent-Test der Breite null hat zudem keine Schnittkerne, die man koppeln könnte.
  3. **Quotiententest auf Z = X/X_in mit den Slots.** Inaktive verschwinden, sichtbar bleiben die s_* Slots und die aktiven e_j.
     - Grund: Der Test ist monoton in der Slotmenge. Auf Breite eins besteht er an allen vier Punkten außerhalb der Y-Ebene (skalarer Filter in `opus-14-3-h6-rest.md` §4.2). Für Breite ≥ 2 braucht er die Slotrelationen R_* (dim R_* = 11 − t), und für sie gibt es kein Register.
- **Idee und Scheitern, Punkt 3 (ρ′ ≥ 1):**
  1. **Budgetzeilen.** Bei u = 0 gibt es Zeilen mit Farblücke 2 und 3 (`src/rows_u0.py`). ρ′ = 1 ist also nicht durch die Zeilen verboten. Es gilt nur ρ′ ≤ 1 und κ₀ ≤ 14.
  2. **Lemma B schärfen.** Eine Punktrelation kostet mindestens 2 in der Lücke ihrer Farbe. Die Zeilen lassen bis zu 3 zu.
     - Grund: Gegen die Zeilen mit Lücke 2 oder 3 ist das kein Widerspruch.
  3. **Gesättigte Unterlagen κ₀ ∈ {13, 14}** wie in Punkt 1 aufzählen.
     - Grund: Die gesättigten Gruppen haben dort eine Punktrelation. B_in ist nicht mehr direkt, und die Modellprüfung (Direktheit, K4) muss genau eine Relation zulassen. Die Stufen A bis C dafür habe ich nicht geschrieben. Für κ₀ = 12 ohne Gruppenrelation fehlt wie in Punkt 2 jeder Träger.
- **Was man daraus lernt:**
  - Gesättigte Lagen mit einer Gruppenrelation M sind aufzählbar und fallen bisher alle mit dem Brent-Test der Breite null. Die Hängestelle ist jedes Mal das Fehlen von M.
  - κ₀ = 11 ohne Gruppenrelation (ρ′ = 0) und κ₀ = 12 ohne Gruppenrelation (ρ′ = 1) sind gesättigt. Für den Brent-Test fehlt dort nur die Modellaufzählung, nicht die Theorie.
- **Wiedereinstieg:**
  - Eine Aufzählung der gesättigten Modelle ohne Gruppenrelation: X = G/J mit einer Basis von J aus elf (zwölf) Dreikomponententupeln. Mögliche Hebel: Lemma S farbweise, K4 schon auf Teilkonfigurationen, Symmetrie über GL₃(F₂) × S₃.
  - Für ρ′ = 1, κ₀ ∈ {13, 14}: Stufen A bis C mit Punktrelation in einer Farbe (Lücke 2 oder 3), dann derselbe Brent-Test mit dim Q = 4 bzw. 3.
  - Für die ungesättigten Lagen: eine Schranke für s_* oder dim R_* aus anderer Quelle, damit der Quotiententest auf Breite 14 − j endlich wird.
- **Nicht abgedeckt:** u = 1 und u = 2 (eigener Auftrag von Antigravity).
- **Runde und Datum:** außerhalb der Stufen, 27.12.2026.
