Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6ST: Brent-Test der Breite null in der gesättigten H6-Lage, Teilansätze ohne Ergebnis

- **Ziel:** die gesättigte Lage bei u = 0 ausschließen (Profil 14.3, π′ = 2, κ₀ = 12, s_* = 0).
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-saettigt.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-saettigt.md` und der gleichnamige Ordner.
- **Was trägt:** die vollständige Aufzählung der Inaktivmodelle, Satz 1 (die e_j der Aktiven erzeugen Q = E/(B^E + C_in)) und der exakte Test über den Flachverband der Lösbarkeitsräume U_κ (Bericht §§3–5).
- **Idee und Scheitern** (Teilansätze auf dem Weg dahin):
  1. **Spann mit freien Y-Rechten je Schlüssel:** Jeder Schlüssel darf seine eigenen Y-Rechte wählen, gefragt ist nur, ob die Summe der möglichen e-Bilder Q ist. Das verwirft 1 253 280 der 1 570 632 Fälle bei gleichem Y-Punkt. In 317 352 Fällen ist der Gesamtspann aber fünf.
     - Grund: Die Y-Rechte sind für alle fünf Aktiven dieselben. Erst die gemeinsame Wahl schließt aus.
  2. **Direkte Aufzählung der Y-Rechte:** Die Y-Rechte haben 56 Bit. Nach Herausnehmen der Richtungen, die in keinem Schlüssel etwas ändern, bleiben 50 bis 56 wirksame Bit.
     - Grund: zu groß für eine Aufzählung. Abhilfe war der Flachverband: Nur die Schnitte der U_κ zählen. Im Volllauf sind das im Mittel etwa 170 Flachstellen je Fall.
  3. **Python für den Volllauf:** etwa 0,2 bis 1 Sekunde je Fall, also Tage für alle Fälle.
     - Abhilfe: C++, etwa 1 Millisekunde je Fall. Python bleibt als unabhängige Referenz auf Stichproben.
- **Was man daraus lernt:**
  - Die Breite-null-Lage ist starr. In den Stichproben erreichen gemeinsame Y-Rechte nie Spann vier und nur selten Spann drei.
  - Ob der Spann-Vortest greift, hängt nur vom Y-Punkt ab, nicht vom Nullfarbentyp (nachgerechnet, nicht hergeleitet).
- **Wiedereinstieg:**
  - u = 0, verschiedene Y-Punkte, s_* = 1 (j = 13): Satz 1 gilt wörtlich. Es fehlen die Modelle mit Σ_c dim L_c = 12 und die 21 Lagen des fehlenden reinen Pfads.
  - κ₀ ≤ 11: Dort fehlt die Struktur X = F₂²⁴/K mit einer einzigen Relation M. Gebraucht wird ein Quotiententest wie in `chatgpt-14-3-h5-saettigung.md` §3 auf größerer Breite.
