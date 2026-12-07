Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `antigravity-diagonalkern-messung.md` (Pull Request 681)

Bericht von Antigravity (Gemini 4 Neon, Reasoning hoch) zum Auftrag `auftrag-antigravity-diagonalkern-messung.md`. Bericht und fünf Skripte liegen im Pull Request 681, diese Notiz gehört dazu.

## Kern des Berichts

- **Hauptfrage δ_T > 2v + h\*:** Nullmessung an 81 Brent-geprüften Verfahren. Der Bericht sagt selbst, dass das kein Ausschluss ist.
- **Neu:** Erstmals sind echte Verfahren in Charakteristik 2 im kritischen Bereich gemessen, also mit B > 0, N ≥ 2, s > 0 und K₂ ≠ 0, dazu δ_T > 0 und ein B-Anteil des Kerns außerhalb von E. Gebaut sind sie aus Polynommodulen `PolyD(D)` und einer alternierenden Familie `AltS(a, b)`.
- **Geschlossene Form für `AltS(a, b)`:**
  - N = v = C(a+3,2)·C(b+2,2) + C(a+2,2)·C(b+3,2)
  - t = C(a+2,2)·C(b+2,2), B = s = δ_T = 3t, h\* = 0, δ_B = 2t
  - Damit gilt δ_T/N → 3/2 und δ_T/(2v) → 3/4.
  - Ab (a, b) = (4, 3), also m = 1605, wäre δ_T > N. Dieser Fall ist nicht gerechnet, nur aus der Formel abgeleitet.
- **Rang-3-Diagonaltripel:** existieren in `PolyD5` (m = 54).

## Nachrechnung

- Block 1 (`python3 -I -B`, 4,5 s) und Block 3 (152 s) aus einem frischen Auszug des Zweigs. Die Ausgaben stimmen bis auf Laufzeitangaben zeichengleich mit den Anhängen A.1 und A.3.
- **Eigener Zusatzfall `AltS(1,1)`.** Alle Fälle des Berichts haben b = 0, die Überschreitung bei (4, 3) braucht aber b > 0.
  - Ich habe `build_alts_bideg(1, 1, F_{2^12}, 540, 540, seed=42)` aus Block 2 gebaut und mit `analyze_diagonalkern(..., seed=7, check_brent=True, check_fe_poly=True)` gemessen. Laufzeit 344 s.
  - Die Brent-Prüfung lief ohne Fehler.
  - Ergebnis: m = 126, r = 1080, N = v = 36, t = 9, B = s = 27, h\* = 0, d = 216, ν = 0, dim K₂ = 27, δ_T = 27 (Koszul 0, diagonal 27), δ_B (W, H, ψ) = (18, 18, 18).
  - Das ist genau die Vorhersage der Formel.
  - Die Formel ist damit an einem ersten Fall mit b > 0 bestätigt. Die Fälle ab (3, 3) bleiben ungerechnet.

## Einordnung

1. **Kein Widerspruch zu den Prosa-Zeilen.**
   - Hält die Formel bei (4, 3), so ist δ_T ≤ N kein allgemeines Gesetz. Diese Deckelung war im GA-LP ein Weg zu 63/13.
   - Die RET-Zeile (`chatgpt-diagonalkern-2.md`) braucht δ_T ≤ N nicht: δ_T ≤ N + 4v + q_Y + 4R − 2EE + 2ν. Bei (4, 3) gibt das mindestens 435 + 1740 > 450, wenn die übrigen Glieder nicht negativ werden.
   - Die DK-Zeile ist hier nicht auswertbar, weil L und ℓ0 nicht gemessen sind.
2. **Für 606/125 bleibt δ_T ≤ 2v die offene Frage.** Alle Messungen liegen darunter, `AltS` asymptotisch bei drei Vierteln. Die drei Brent-Hindernisse in Abschnitt 5 erklären, warum die Konstruktionen dort steckenbleiben. Ein Beweis ist das nicht.
3. **Grenzen der Messung:**
   - Alle Fälle mit δ_T > 0 haben h\* = 0, ν = 0 und t_E = 0, und d bleibt weit über δ_T.
   - Die Familie deckt also nur einen schmalen Teil der Lage ab, die das LP freilässt.

## Skript des Zusatzfalls

```python
import sys, importlib, time
H = "erkundung/char2-allgemein"; sys.path.insert(0, H)
sys.path.insert(0, "erkundung/steigung-150-31/quadratisch")
b2 = importlib.import_module("antigravity-diagonalkern-block2-polynommodul")
dg = b2.dg
F = dg.FastGF2Ext(12, 0x1053)
alg = b2.build_alts_bideg(1, 1, F, 540, 540, seed=42)
res = dg.analyze_diagonalkern(*alg, F, seed=7, check_brent=True, check_fe_poly=True)
print({k: res[k] for k in ("m", "r", "n", "s", "v", "B", "N", "t", "h*", "d", "nu",
                           "dim_K2", "delta_T", "delta_T_koszul", "delta_T_diag",
                           "delta_B_W", "delta_B_H", "delta_B_psi")})
```

Aufruf aus dem Repo-Wurzelverzeichnis des Zweigs mit `python3 -I -B`.
