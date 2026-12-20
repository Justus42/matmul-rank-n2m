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

## Dot, Upload: `chatgpt-3215-fenster.md` mit Prüfer-ZIP (20.12.2026)

Das ZIP liegt entpackt unter `fenster-pruefer/`.

**Ergebnis (übernommen).**
- Kein binärer 74er. Von den 21 Fenstern sind 8 exakt ausgeschlossen, auch das kleinste (41 → 40). 13 bleiben offen, meist weil die Zählersuche ihre Grenze erreicht hat, nicht weil ein Vektor durchkommt.
- Neue Werkzeuge: Koszul-Ränge der Quotienten als exakte Untergrenzen; bei Gleichheit erzwungene Faktorräume, dann drei exakte Ausschlüsse (Dimension, Spann, Quotient). Kein Ausschluss beruht allein auf MILP.

**Nachgerechnet (Begleitchat).** In einer frischen Kopie: `make.py` erzeugt die acht Fensterdateien zeichengleich; `exact` (C++, neu übersetzt) endet bei allen acht mit `complete 1`, die Logs sind zeichengleich; `realize.py` erzeugt die acht `.real`-Dateien zeichengleich; `checkcuts.py` (mit den mitgelieferten `.kill`-Dateien) und `summary.py` (mit dem mitgelieferten Basislauf `exact.out`) geben dieselbe Ausgabe.

**Einordnung.** Die Frage nach einem binären 74er für m = 15 bleibt offen. Die Abbruchregel ist erreicht. Weitere Fenster oder Starts nur auf ausdrücklichen neuen Auftrag.

## Dot, Upload: `chatgpt-3216-79er-naehte.md` mit Prüfer-ZIP (20.12.2026)

Ohne Auftragsdatei, von Justus weitergegeben. Das ZIP liegt entpackt unter `naht-pruefer/`. Die fünf Eingaben `s0`–`s5.json` sind als JSON gleich den Dateien unter `pruefer/` (nur der Zeilenumbruch am Dateiende fehlt).

**Ergebnis (übernommen).**
- Verklebt man Kopien der fünf binären 79er für ⟨3,2,16⟩ über gemeinsame Spalten und wählt eine Basis aus dem ganzen geklebten Produktspann, entsteht keine Rate unter 79/16. Das gilt für beliebige Koordinatenüberlappungen, auch mit Zyklen. Kleinere Teilräume, die nur die Ausgabescheiben tragen, sind nicht erfasst.
- Eine Einzelnaht verliert höchstens 4 Produkte (alle 65 535 Richtungen), eine Koordinatendreiernaht höchstens 14.
- Ein Spaltenring aus N ≥ 3 Blöcken spart höchstens 4N + 2 (mit der übernommenen Untergrenze R(⟨3,2,14⟩) ≥ 69).
- Schwelle: Eine lineare Dreiernaht mit Verlust 15 gäbe zugleich einen binären 64er für ⟨3,2,13⟩ und eine bessere Rate. Allgemeine Dreiernähte sind nur im markierten Teilbereich aufgezählt (größter Wert 14).

**Nachgerechnet (Begleitchat).** In einer frischen Kopie laufen `prep.py`, `allcoord.py`, `scan -l`, `triple` und `markedplane` (C++ neu übersetzt); alle Ausgaben sind zeichengleich mit den mitgelieferten.

**Einordnung.** Verkleben ist als Hebel für ⟨3,2,m⟩ über F₂ weitgehend erledigt. Offen bleibt genau eine Frage: eine lineare Dreiernaht mit Verlust 15 im 79er-Spann. Sie berührt den laufenden Auftrag `../3213-fanokern/auftrag-chatgpt-3213-69-gegen-65.md`, weil sie einen binären 64er für m = 13 liefern würde.
