Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket G (`erkundung/steigung-150-31/lean/paket-a9-g/`, PR #947)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und der Stand der Actions. Den Lean-Code habe ich nicht gelesen.

**übernommen (Quelle)** — Drei neue Dateien mit zusammen rund 2.040 Zeilen, ohne `sorry`, nur Standardaxiome:

- **`RigidIncidenceG.lean`:** die vier Kapazitätsfälle als endliche Inzidenzzählung, nur mit Mathlib.
- **`RigidQuarticG.lean`, Nr. 17:** `quartic_cut` (dim X_L = m + j und dim(U ⊓ X_L) = dim X_L − min(5, j), über Interpolation einschließlich Fernpunkt) und die Dichotomie `classify_line`.
- **`RigidDefectG.lean`, Nr. 15:** `defect_ne_bot` für 0, 1, 2 und ≥ 3 Ausnahmegeraden. Mit F′ folgt `defect_line`, also dim D = 1 und u = 7.

Abweichung: Die Voraussetzung `hinc` ist mitbewiesen (`UL_le_XL_of_Dsp_eq_bot`), `defect_ne_bot` braucht nur `hA hf`.

**hergeleitet (Prosa)** — Beide Actions-Läufe sind grün. Damit ist der Teil des Starrheitssatzes bis u = 7 und dim D = 1 in Lean. Das ist der Abschnitt, den die DQ-Prosa und die Neon-Gegenlesung trugen. Paket G ist rund viermal so lang wie geschätzt. Insgesamt liegen nach A bis G rund 6.600 Zeilen vor. Es fehlen H bis O, laut Bauplan zusammen rund 1.500 bis 2.700 Zeilen, nach den bisherigen Erfahrungen eher das Doppelte.
