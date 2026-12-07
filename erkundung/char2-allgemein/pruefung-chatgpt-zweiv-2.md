Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-zweiv-2.md`

Zweiter und letzter ChatGPT-Lauf zur Kappe δ_T ≤ 2v + h* in Charakteristik 2, Auftrag `auftrag-chatgpt-zweiv-2.md`. Abgelegt unverändert (SHA-256 beginnt mit `68ad33e21783ca75`), Lesebasis `main` bei `99e2a2d`.

## Nachrechnung

- **A.1 (CopyY(7), tiefer Kern):** Der Patch auf den Code aus `chatgpt-zweiv.md` Anhang C lief bei z = 1 und z = 0. Die Ausgabe ist zeichengleich mit dem Bericht.
- **A.2 (AltS(1,1), Roh-Brent-Test und Kernrechnung):** Die Ausgabe ist zeichengleich, `badbasis = 0`.
- **Unabhängige Bestätigung:** Die Profilwerte von AltS(1,1), also (n, s, v, N, δ_T) = (63, 27, 36, 36, 27), stimmen mit meiner eigenen Messung mit dem Antigravity-Code überein (`pruefung-antigravity-diagonalkern-messung.md`).

## Ergebnis

1. **Z2-1:** ker F_K wird genau beschrieben. Er besteht aus den f ∈ 𝒟 mit f₀ ∈ W und a₁f₁, a₂f₂ ∈ H.
2. **Z2-3 bis Z2-8:** genaue Hasse-Tests erster und zweiter Ordnung für das Verlassen des tiefen Kerns. Das ist der erste ausdrückliche Gebrauch der Bewegung in z.
3. **CY0, CopyY(7):** Generisch und bei z = 0 ist 𝒟_K = 0. Bei z = 1 ist dim 𝒟_K = 1134, dort ist die Restkappe um 54 verletzt. Damit ist erklärt, warum CopyY generisch scheitert: Die Domäne H schrumpft auf einen konstanten Block.
4. **AS5/AS6, AltS(a, b):**
   - Der tiefe Kern hat die Dimension C(a+1,2)·C(b+1,2), auch generisch.
   - Bei (1,1) verschwindet die erste Hasse-Ableitung, erst die zweite verlässt den Kern.
   - **Damit ist widerlegt, dass die Bewegung den tiefen Kern immer tötet.** Die Kappe hält bei AltS trotzdem, weil die freie Reserve von V ⊕ V zahlt.
5. **§2.3:** Ausschluss konstanter tiefer Schnitte unter einer zusätzlichen Generizität der ersten linken Zeile. Die Aussage ist schwächer als nötig, das sagt der Bericht selbst.

## Einordnung

- **Die Kappe ist nicht hergeleitet.** Der fehlende Schritt ist eine lineare Rangkopplung zwischen dem Quotienten der Hasse-Restkarte und dem Kokern von F_K, die auch die nicht fehlerfreien Tripel erfasst. Der natürliche Weg, ein Abschluss über Hasse-Ableitungen, ist durch AltS(1,1) als allgemeiner Nullschluss ausgeschlossen.
- **Nach der Absprache vom 07.12.2026 war dies der letzte Lauf zu dieser Kappe.** Gemeinsamer Prosastand bleibt 63/13.
- **Ungeprüft:** Z2-1 bis Z2-8, CY0, AS1 bis AS6 und §2.3 brauchen eine Gegenlesung, falls die Linie wieder aufgenommen wird.
