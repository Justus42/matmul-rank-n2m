Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung von Dots A₁₀-Berichten „Viererbogen“ und „kollineare Stützen“

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Schreibe deine Ergebnisdatei selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Ändere nur deine Zieldatei.

## Gegenstand

Beide Berichte stammen von Dot (OpenAI), alle Pfade liegen unter `erkundung/char2-allgemein/`. Sie bauen auf `chatgpt-a10-hesse-y.md` auf (Sätze O, T, I, D3). Dessen Gegenlesung liegt vor: `opus-gegenlesung-a10-hesse-y.md`, #2254.

1. **V4** = `chatgpt-a10-hesse-vierpunkt.md` mit Ordner:
   - Satz V4 (Rang 2: (A4) und die Eckkoeffizienten in §2.2; Rang 1: Lemmata FP und CP, §§4–5 mit dem Split-Lemma und den Koinzidenzlagen in §5.4);
   - Lemma EP (§6);
   - Satz EK (§7, Veronese-Konik, höchstens drei Punkte bei drei aktiven Seiten).
2. **KL** = `chatgpt-a10-hesse-kollinear.md` mit Ordner:
   - Satz RD und RD+ einschließlich des P*-Faktors (Gradtafel §1.4);
   - §3 (gewöhnliche und spezielle C, Koinzidenzen);
   - §4 (Lemmata M2 und KR, Markertest `price.cpp` als Relaxation, Dline-Gleichheit, Abschluss §4.4);
   - Satz ZP (§5).

Dot bittet selbst um eine Lesung vor allem dieser Stellen:

- in V4: die Preisgleichheit §6 und die Doppel-Koinzidenz §5.4;
- in KL: RD+ mit P*, die Reinheit KR und der Gleichheitspreis für fünf Punkte.

Nicht dazu gehört `chatgpt-a10-hesse-bueschel-kegelschnitt.md`, diese Lieferung ist unvollständig.

## Teil 1: Urteil (zuerst und vollständig)

- Je Satz bzw. Abschnitt: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ die genaue Stelle.
- Prüfe beim Markertest, ob die Relaxation wirklich schwächer ist als die Geometrie, also jede echte Lage als Auswahl enthalten ist.
- Lass beide `run.sh` laufen (Rückgabecode, Laufzeit, Referenzen).

Am Ende eine Zeile: Ist danach jede Defektstütze mit höchstens vier Punkten und jede kollineare Stütze im Hesse-Zweig (A₁₀, L = 18) relativ zu gegengelesenen Eingängen ausgeschlossen? Was bleibt offen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/antigravity-gegenlesung-a10-hesse-v4-kl.md`, Pull Request gegen `main`.
- Der Titel beginnt mit `antigravity-gegenlesung-a10-hesse-v4-kl`. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet. In Urteilsspalten nur „trägt“, „trägt mit Präzisierung“, „trägt nicht“. Das Wort „geprüft“ ist dem Status vorbehalten.
