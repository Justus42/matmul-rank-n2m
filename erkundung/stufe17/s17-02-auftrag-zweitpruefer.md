# Auftrag S17-02 (Stufe 17): zweites Prüfprogramm für die Zerlegung von ⟨2,4,5⟩ mit 32 Produkten

Auftraggeber: Begleitchat, Koordination in Stufe 17 (Protokoll Abschnitt 4, „Rollen in Stufe 17“). Grundlage ist Protokoll Abschnitt 3, Stufe 17, „Verfahren nach 5.2“. Lean (`decide +kernel` in `lean/YangBounds/Upper4x2x5.lean`) gilt dort als erstes Prüfprogramm. Du schreibst das zweite.

## Lesen (abschließend)

Du liest nur diese Dateien:
- `CLAUDE.md`;
- von `PROTOKOLL.md` nur Abschnitt 5;
- `erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json` auf `main`;
- aus `lean/YangBounds/Upper4x2x5.lean` auf dem Zweig `stufe17` **nur** die drei Tabellen `def u`, `def v` und `def w` mit ihren Doc-Kommentaren (Zeilen 83 bis 190). Diese Zeilen liest du als Daten.

Gesperrt sind:
- alle übrigen `.py`- und `.lean`-Dateien, besonders `generate.py` und der Rest von `Upper4x2x5.lean`;
- alle Berichte zu diesem Verfahren, `pruefer/`;
- `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`.

Du schreibst ohne Einsicht in vorhandene Prüfer oder Generatoren.

## Aufgabe

Schreibe ein Prüfprogramm in Python 3, nur mit der Standardbibliothek und mit exakter Arithmetik (`fractions.Fraction`, keine Gleitkommazahlen). Es prüft:

1. **SHA-256** der JSON-Datei. Sie muss `0cf6a9cb56216e221938bde7a1be8e52a8453339a0ccbfd902c22c9734f7d0fa` sein (Stand `main` bei `8cf7d60`). Weicht sie ab, prüfst du nicht und meldest das.
2. **Zahlbereich:** Alle Koeffizienten der Datei sind exakte Brüche. Gib den größten Nenner an und ob alle Nenner Potenzen von 2 sind (Koeffizienten in ℤ[1/2]).
3. **Brent-Gleichungen** in der Konvention des Felds `convention` der Datei (Spurform mit X: 2×4, Y: 4×5, Z: 5×2), alle 8·20·10 Gleichungen. Dazu prüfst du, dass `rank` gleich der Zahl der Terme ist und `format` gleich [2, 4, 5].
4. **Die Lean-Tabellen als Daten.** Lies die ganzzahligen Tabellen `u`, `v` und `w` aus den genannten Zeilen. Prüfe nach den Doc-Kommentaren dort:
   - a_r = Σ u r i j · A i j, mit A der Größe 4 × 2;
   - b_r = Σ v r p q · B p q, mit B der Größe 2 × 5;
   - C s t = Σ_r w r s t · a_r · b_r / 8.
   
   Diese Formel muss für alle A und B gleich dem gewöhnlichen Produkt A·B sein, und zwar exakt als Polynomidentität über ℚ. Prüfe sie über die Koeffizienten der Monome. Gib dazu die Zahl der Gleichungen an.
5. **Zusammenhang:** Prüfe, ob die Lean-Tabellen dieselben 32 Produkte wie die JSON-Datei beschreiben, nach Transposition ⟨2,4,5⟩ → ⟨4,2,5⟩ und Skalierung. Lege offen, wie du die Konventionen ineinander übersetzt hast. Gelingt der Nachweis nicht, ist das ein Befund, kein Abbruch, solange Punkt 3 und 4 je für sich bestehen.

Gib bei Punkt 3 und 4 je an, über welchen Körpern das Ergebnis gilt: Es reicht jeder Körper, in dem die auftretenden Nenner invertierbar sind.

## Ablage

Zweig aus `main`, Pull Request an `main`, Titel beginnt mit „S17-02“. Abgelegt werden:
- das Programm `pruefer/zweitpruefung-s17/pruefe.py`;
- der Bericht `pruefer/zweitpruefung-s17/bericht.md` mit SHA-256, Zahlbereich, Zahl der Gleichungen je Punkt, Ergebnis, Laufzeit und genauem Aufruf.

Statuswörter nur nach Regel 6, „bewiesen“ oder „gelöst“ gar nicht. Den Status setzt Justus.

## Grenzen

- Nichts außerhalb von `pruefer/zweitpruefung-s17/` ändern.
- Keine Fremdmodell-Anfragen, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Rückfragen an den Begleitchat, über Justus.
