Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Abbau mit Zusammenlegen und Ausschlusstest der Ergänzung

Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator, Aufwand mittel. Am besten dieselbe Sitzung wie die Trägertabellen (`claudecode-traeger-deltaA0.md`), weil Daten und Skript dort schon geladen sind. Keine Subagenten, keine Fremdmodelle, höchstens drei Rechenblöcke von je 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/claudecode-zusammenlegen-ergaenzung.md` und Skript `erkundung/claudecode-zusammenlegen-ergaenzung.py`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Der ChatGPT-Zwischenbericht `erkundung/chatgpt-ergaenzung-kompression.md` enthält vier Dinge:
- Die exakte Einsparung einer formatgetreuen Restriktion (J, Q) mit Gruppenzusammenlegung: g = r − Σ_G h_G. Dabei ist h_G der Matrixrang des Gruppenanteils, für Gruppen mit gemeinsamer Faktorlinie in einem Slot (§A).
- Bei Koordinatenrestriktionen und Gruppen nach dem ersten Faktor bleibt das Maximum 4 bzw. 9 für k = 1, 2 bei m = 5 bis 8.
- Der im Chat gemeldete Abbau 40 → 35 ist **nicht reproduziert**.
- Für Teil B gibt es einen Projektortest (P = Σ c_i d_i, mit linearem Ausschlusszertifikat über E_x, F_y) und eine Positivkontrolle an HK5. Ausgeführt am F₅-Kern ist er nicht.

**übernommen (Quelle)** — Deine Trägertabellen (V3): Reines Löschen gibt ohne Block 5k − 1. Der fehlende Summand ist ein Ω-Summand.

## Ziel

1. **Abbau mit Zusammenlegen, vollständig für k = 1:**
   - Durchsuche für die vier HK-Dateien alle formatgetreuen Restriktionen der Kodimension 1, nicht nur Koordinatenrestriktionen. Nach Kriterium (C) aus `chatgpt-kompression.md` genügen die endlich vielen Kandidaten, die von Trägerlinien der Summanden erzeugt werden.
   - Erlaube Zusammenlegen in allen drei Slots, für Gruppen mit gemeinsamer projektiver Faktorlinie.
   - Gib je m den besten Gesamtgewinn g und, falls g ≥ 5, den Zeugen als JSON im Format von `verfahren/` mit Brent-Prüfung über ℤ.
   - Gibt es den gemeldeten Zeugen 40 → 35? Wenn nicht: Ist g ≤ 4 für k = 1 bei m = 8 vollständig gezeigt, im Rahmen dieser Kandidaten?
2. **k = 2:** dasselbe, soweit die Rechenzeit reicht. Sonst Abbruch mit Angabe des abgedeckten Teils.
3. **Test von (V3) mit Zusammenlegen:** Bringt Zusammenlegen den fehlenden Ω-Summanden zurück, und an welchen Verfahren?
4. **Teil B, Ausschlusstest:** Führe den Projektortest aus `chatgpt-ergaenzung-kompression.md` §B am Kern `m=4 F_5 alle-rkB2` aus `erkundung/abflachung-bloecke/allgemein/` aus, dort mit `suche_delta1.py` und `zeugen.py` erzeugt.
   - Bauen und dokumentieren: P, E_x für alle 31 Punkte x ∈ P²(F₅), F_y für alle 6 Punkte y ∈ P¹(F₅), den Spann H der Produkte ef.
   - Liegt vec(P) nicht in H, liefere das Funktional als Ausschlusszertifikat.
   - Liegt es in H, melde das als offen und, wenn möglich, prüfe die Länge 13 mit einer weiteren notwendigen Bedingung.
   - Positivkontrolle: dasselbe Programm an HK5 mit Δ_A = 0, dort muss vec(P) in H liegen.

## Lies

- `CLAUDE.md`
- `erkundung/chatgpt-ergaenzung-kompression.md` (ganz)
- `erkundung/chatgpt-kompression.md` §3, §5, Anhang A
- deine eigenen `erkundung/claudecode-traeger-deltaA0.md` und `.py`
- `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` §1, §4.7, §5 und die Skripte `suche_delta1.py`, `zeugen.py`, `span_engine.py`
- `verfahren/README.md` und die vier HK-Dateien

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Exakte Arithmetik (ℤ, ℚ oder F₅), Aufruf `python3 -I -B`, Rohausgabe im Anhang.
- Am Anfang je Teil ein Urteil, insbesondere ob der Zeuge 40 → 35 existiert.
