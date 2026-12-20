Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: binärer Schnitt ⟨3,2,16⟩ → ⟨3,2,15⟩

## Dot, Upload: `chatgpt-3215-binaerer-79er-schnitt.md` mit Prüfer-ZIP (20.12.2026)

Attribution: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Das ZIP liegt entpackt unter `pruefer/`.

**Ergebnis (übernommen).**
- Alle Schnittpaare der fünf verschiedenen binären 79er (sechs Dateien) auf m = 15: roh mindestens 76, nach Neubasierung je linkem Faktor genau 75. Kein binärer 74er auf diesem Weg.
- Lokale Neuzerlegung in linken Teilräumen bis Dimension 4 spart nichts (exakte ganzzahlige Verzweigung).
- Dimension 5 (Pilot, zwei Schnitte): 21 Fenster lassen einen Belegungsvektor für ein Produkt weniger zu; negative Fälle nur per MILP.
- 3 Millionen Flips ohne Kürzung (heuristisch).
- Der Rang von ⟨3,2,15⟩ über 𝔽₂ ist damit nicht entschieden.

**Nachgerechnet (Begleitchat).** `cut.py` über alle sechs Eingaben und `rawcheck.py`: Ausgaben zeichengleich mit `scan.out`/`scan-more.out` und `rawcheck.out`. Alle sechs 75er (`*.best`) bestehen die Brent-Prüfung. Nicht nachgelaufen: `all3.py`, `all4.py`, `pilot5*.py` (SciPy), `walk.cpp`.

**Einordnung.** Ein binärer 74er für m = 15 bleibt offen. Folgeauftrag an Dot: Faktorrealisierung in den 21 Fenstern (`auftrag-chatgpt-3215-fenster.md`).
