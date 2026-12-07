Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-zweiv.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-zweiv.md`. Er wurde nach Nachhaken abgegeben und ist unverändert abgelegt (SHA-256 beginnt mit `2e15c76123447ce7`). Die Lesebasis ist `main` bei `8b1cf6e`.

## Nachrechnung

Alle vier Anhangsrechnungen lief mit `python -I -B` in Claude Science. Die Ausgaben stimmen zeichengleich mit dem Bericht:

- **LP (Anhang A):** die Werte der Tabelle in §2 samt rationalen Dualen, außerdem der ungerade Fall 606/125.
- **PolyD und FullS (Anhang B):** Die Werte für PolyD3 (9, 3, 6, 3, 6, 3) und PolyD5 (18, 1, 17, 3, 15, 2) stimmen mit der Messung von Antigravity überein. ChatGPT hat dafür eigenen Code geschrieben, das ist also eine unabhängige Bestätigung.
- **CopyY (Anhang C):** bei Scherwert 1 und bei Scherwert 0. Den Code für den Wert 0 habe ich aus dem angegebenen Diff selbst erzeugt.

## Ergebnis

1. **LP:**
   - δ_T ≤ 2v + h\* genügt für 606/125. Die Zielkappe darf also um h\* schwächer sein als gedacht.
   - δ_T ≤ 2v + B/2 bzw. + B/3 gibt allein 969/200 bzw. 2859/590. Zusammen mit den DK- und RET-Zeilen bleibt es bei 63/13. Bruchteile von B helfen also nicht.
2. **Neue Strukturaussagen in Charakteristik 2**, plausibel, aber nur kurz gelesen:
   - **YI:** Die gepaarte Y-Abbildung auf dem fehlerfreien Eingaberaum ist injektiv. Den Kern des Arguments habe ich nachvollzogen: Auf Ω ist der Vektor 2B_iφ = 0, also folgt e_i ⊗ ξ + e₀ ⊗ η = 0.
   - **ZV1 bis ZV3:** Zwei Scherwerte z, z′ werden verglichen.
   - **SQY:** Die neue Zeile gibt allein 1347/278 und mit RET wieder 63/13. Sie bringt also keinen Steigungsgewinn.
3. **Die wichtigste Einsicht ist CopyY:**
   - Bei d = 7 und dem festen Scherwert z = 1 gilt δ_T = 1134 > 1080 = 2v, und der polynomiale Brent-Test ist lösbar (`badbasis = 0`).
   - Generisch, über das Halbstetigkeitsargument bei z = 0, ist dagegen n = N = v = 792 und s = 0. Dort ist δ_T ≤ 2N = 2v trivial erfüllt.
   - **Folge: Ein Beweis der Kappe muss benutzen, dass der Rahmen generisch bewegt ist.** Die Brent-Identitäten bei festem Rahmen reichen nachweislich nicht.
   - Das Halbstetigkeitsargument (die Nullität bei der Spezialisierung ist mindestens die generische) ist korrekt.
4. **Restlücke (§4, Bedingung „Rest“):** dim 𝒟_K ≤ 2v. Dabei ist 𝒟_K der Teil des Kerns, dessen Bild unter j im Bild der Koszul-Abbildung Δ liegt; er hat Kodimension höchstens h\*. Über die Abbildung F_K = ([f₀], [k]) nach V ⊕ V hieße das: Der tiefe Kern wird durch ungenutzte Randkoordinaten bezahlt.
   - Die naheliegende Abbildung nach V ⊕ V ist nicht injektiv. Ihr Kern ist 𝒟^(W), bei AltS mit Dimension 2t.

## Einordnung

- **Kein Durchbruch.** Die Zielkappe ist nicht hergeleitet, 63/13 bleibt der gemeinsame Prosastand.
- **Fortschritt für einen Folgelauf:**
  - die genaue Zielform (2v + h\* genügt);
  - die Restlücke als eine Dimensionsungleichung;
  - die Gewissheit, dass ein Beweis die Bewegung von z verwenden muss, etwa über Hasse-Ableitungen der H/W-Kette.
- **Ungeprüft sind** YI, ZV1 bis ZV3, SQY und die Existenzaussage für CopyY bei z = 1. Bei CopyY ist es ein Koeffiziententest ohne konkrete Γ-Matrix. Für eine Stufe bräuchten sie eine Gegenlesung.
