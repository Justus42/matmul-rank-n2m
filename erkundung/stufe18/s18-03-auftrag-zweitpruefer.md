# Auftrag S18-03 (Stufe 18): zweites Prüfprogramm für die Zerlegung von ⟨3,2,9⟩ mit 45 Produkten

Auftraggeber: Begleitchat, Koordination in Stufe 18 (Protokoll Abschnitt 4, „Rollen in Stufe 18“). Grundlage ist Protokoll Abschnitt 3, Stufe 18, „Verfahren nach 5.2“. Lean (`decide +kernel` in `lean/YangBounds/Upper3x2x6.lean` und `lean/YangBounds/Upper3x2x9.lean`) gilt dort als erstes Prüfprogramm. Du schreibst das zweite.

## Lesen (abschließend)

Du liest nur diese Dateien:
- `CLAUDE.md`;
- von `PROTOKOLL.md` nur Abschnitt 5;
- `verfahren/3x2x6-r30-hk71.json` auf `main`;
- aus `lean/YangBounds/Upper3x2x6.lean` auf dem Zweig `stufe18` bei Commit `8eb2e64a4a8f6723b4b3778af101e0f9463a515d` **nur** die drei Tabellen `def u`, `def v` und `def w` mit ihren Doc-Kommentaren (Zeilen 50 bis 151);
- aus `lean/YangBounds/Upper3x2x9.lean` im selben Commit **nur** die Zeilen 17 bis 52 (`restrictColumns`, `appendColumns`) und 60 bis 108 (`u₃`, `v₃`, `w₃`, `algorithmThree`, `algorithm`).

Diese Lean-Zeilen liest du als Daten und als Beschreibung des Aufbaus, nicht als Beweis. Gesperrt sind alle übrigen Dateien, besonders `pruefer/`, alle Berichte zu diesem Verfahren, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und `erkundung/`. Du schreibst ohne Einsicht in vorhandene Prüfer oder Generatoren.

## Aufgabe

Schreibe ein Prüfprogramm in Python 3, nur mit der Standardbibliothek und mit exakter Arithmetik (ganze Zahlen oder `fractions.Fraction`, keine Gleitkommazahlen). Es prüft:

1. **SHA-256** der drei Dateien. Erwartet:
   - `verfahren/3x2x6-r30-hk71.json`: `6c8fb92da3a05092040def6619c09798ee3352b65b6b869c1efe37622dd7ba16`;
   - `lean/YangBounds/Upper3x2x6.lean`: `1a8764c09690a2e0f71ee4dcc90f2eadf90dc0db3cf0b2ed79bcd3ce60c6717a`;
   - `lean/YangBounds/Upper3x2x9.lean`: `6cab3f21fc72953abb9a648d64672ed34b200b9b3b7dfc27fa92b7a3d89b96c7`.
   Weicht eine ab, prüfst du nicht und meldest das.
2. **Zahlbereich:** Alle Koeffizienten der JSON-Datei und der Lean-Tabellen sind ganze Zahlen. Gib den Wertebereich an.
3. **⟨3,2,6⟩ mit 30 Produkten:** Die Brent-Gleichungen der JSON-Datei als Verfahren für A (3 × 2) mal B (2 × 6), alle Gleichungen, exakt über ℤ. Lege die Konvention offen, in der du u, v und w liest. Prüfe, dass `rank` gleich der Zahl der Produkte ist.
4. **Die Lean-Tabellen als Daten:** Lies `u`, `v` und `w` aus `Upper3x2x6.lean`. Prüfe nach den Doc-Kommentaren dort (a_r = Σ u r i j · A i j, b_r = Σ v r j l · B j l, C i l = Σ_r w r i l · a_r · b_r), dass die Formel für alle A, B gleich A·B ist, als Polynomidentität über ℤ. Prüfe außerdem, ob die Tabellen dieselben 30 Produkte wie die JSON-Datei sind.
5. **⟨3,2,9⟩ mit 45 Produkten:** Baue nach der Beschreibung in `Upper3x2x9.lean` (Zeilen 17 bis 52 und 60 bis 108) die 45 Produkte: die 30 Produkte auf den Spalten 0 bis 5 von B und C, dazu die ersten 15 Produkte, eingeschränkt auf die Spalten 0 bis 2, auf den Spalten 6 bis 8. Prüfe alle Brent-Gleichungen für A (3 × 2) mal B (2 × 9) exakt über ℤ. Prüfe getrennt auch den Block der Länge 15 als Verfahren für ⟨3,2,3⟩. Gib die Zahl der Gleichungen je Prüfung an. Weicht deine Lesart des Aufbaus von den Lean-Zeilen ab, ist das ein Befund.

Gib bei Punkt 3, 4 und 5 an, über welchen Körpern das Ergebnis gilt (bei ganzzahligen Koeffizienten: über jedem Körper).

## Ablage

Zweig aus `main`, Pull Request an `main`, Titel beginnt mit „S18-03“. Abgelegt werden:
- das Programm `pruefer/zweitpruefung-s18/pruefe.py`;
- der Bericht `pruefer/zweitpruefung-s18/bericht.md` mit SHA-256, Zahlbereich, Konvention, Zahl der Gleichungen je Punkt, Ergebnis, Laufzeit und genauem Aufruf.

Statuswörter nur nach Regel 6, „bewiesen“ oder „gelöst“ gar nicht. Den Status setzt Justus.

## Grenzen

- Nichts außerhalb von `pruefer/zweitpruefung-s18/` ändern.
- Keine Fremdmodell-Anfragen, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Rückfragen an den Begleitchat, über Justus.
