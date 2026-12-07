Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-zweiv.md` (Pull Request 693)

Bericht und zwei Skripte von Claude Fable in Claude Code, zum Auftrag `auftrag-fable-zweiv.md`. Die Sitzung lief ohne den Nachtrag zur Lockerung auf 9/2 v.

## Nachrechnung

Ich habe `fable-zweiv-generisch.py all` (40 s) und `fable-zweiv-lp.py` mit `python -I -B` in einem frischen Auszug laufen lassen. Die Ausgaben stimmen bis auf Laufzeitangaben zeilengleich mit den Anhängen B und C (71 bzw. 33 Zeilen).

Mit dem LP-Code aus `chatgpt-zweiv.md` habe ich unabhängig nachgerechnet:
- **Zeile 2t ≤ N + 2R im GA-Modell über jedem Körper (`all`): 1392/287 ≈ 4,85017.** Das gilt auch zusammen mit den DK- und RET-Zeilen und **ohne jede Kappe für δ_T**.
- Im ungeraden Modell gibt dieselbe Zeile 747/154 ≈ 4,85065.
- Mit der gelockerten Kappe δ_T ≤ (9/2)v + h* zusammen ebenfalls 747/154.

## Ergebnis

1. **Urteil: offen.** Weder die Kappe noch Z2-2 ist hergeleitet.
2. **Der wichtigste neue Punkt ist der Schritt S.**
   - S besagt: T₀ = E₀ ∩ W hat an zwei unabhängigen Scherwerten in den konstanten Eingaben trivialen Schnitt.
   - Aus S folgt 2t₀ ≤ N₀ und damit 2t ≤ N + 2R (§3.5, FR).
   - **Diese Zeile allein würde 606/125 übertreffen.** Sie ist damit ein besseres Ziel als die Kappe für δ_T.
   - Die Rechnung im generischen Rahmen (Scherwerte in GF(4), GF(8), GF(16)) stützt S bei CopyY, AltS und PolyD.
3. **Werkzeuge** (Prosa, ungeprüft):
   - FN: Normalenidentität.
   - FE: E(z) ∩ H(z′) = G₀.
   - FP: Pollemma mit Gradschranke, unter der Zusatzgenerizität (G1)/(G2) der ersten linken Zeile. Es ist dasselbe Argument wie in `chatgpt-zweiv-2.md` §2.3.
   - FK: Büschelkriterium über die Kronecker-Normalform.
   - FG: Identität an zwei Scherwerten.
   - Ob der SC/FE-Rahmen die Zusatzgenerizität zulässt, ist nicht nachgewiesen.
4. **Zweiter fehlender Teil für die Kappe:** In der Zerlegung δ_T = rkD2 + h2 ist h2 nicht durch h* gedeckt. Bei PolyD(5) bis PolyD(21) ist h2 = 2, 6, 21, 20, 57 bei h* = 0.
   - Mit der Lockerung aus `openrouter/astra-zweiv.md` genügt δ_T ≤ (9/2)v + h*. Mit S und rkD2 ≤ 3t ≤ 3v reicht dann h2 ≤ (3/2)v + h*.
   - In den gerechneten PolyD-Fällen hält das bis PolyD(13): Dort ist v = 178, also (3/2)v = 267 ≥ 21. Für PolyD(17) und (21) stehen die v-Werte in Anhang B, ich habe sie nicht eigens verglichen.
5. **Gegenbeispielsuche:** Ketten aus AltS-Blöcken scheitern am rohen Brent-Test. Das ist kein allgemeiner Ausschluss.

## Einordnung

- **Neues Hauptziel: Schritt S.** Er ist kleiner als die Kappe und gäbe allein 1392/287 über jedem Körper, falls die Herleitung unabhängig von der Charakteristik trägt oder in ungerader Charakteristik ein Gegenstück hat.
- Offen sind zwei Punkte: ob die Zusatzgenerizität im Rahmen erlaubt ist, und ob S auch in ungerader Charakteristik gilt.
- Ungeprüft: alles in §3. Für eine Stufe bräuchte es eine Gegenlesung durch ein Modell außerhalb von Claude.
