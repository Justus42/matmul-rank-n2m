Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): 14.3 H6 – Abgleich des Restregisters mit dem x.3-Satz, dann Brent-Test vollständig

Auftragsnummer: `opus-14-3-h6-abgleich-x-drei`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

- Dein Bericht `erkundung/char2-allgemein/opus-14-3-h6-fall-zwei.md` lässt bei 14.3, H6, u = 0, ρ′ = 1 noch 82 Zeilen offen: k = 0 in Fall I 4 Zeilen, Fall II 78 Zeilen.
- Dots x.3-Satz behandelt die Profile 13.3, 14.3 und 15.3 einheitlich:
  - Teil I `chatgpt-f2-x-drei-satz.md`: gegengelesen;
  - Teil II `chatgpt-f2-x-drei-zwei.md`: gegengelesen (`antigravity-gegenlesung-x-drei-zwei.md`);
  - Teil III `chatgpt-f2-x-drei-drei.md`: nicht gegengelesen.
- Nach Teil III §7 gibt es für 13 ≤ m ≤ 15 kein Verfahren mit θ = 1 und (u, d_Ω, q) = (0, 0, 1) in einer Paarbasis (Rest 1 leer).

## Ziel

**Teil A (zuerst).** Ordne jeder der 82 offenen Zeilen die Größen des x.3-Rahmens zu: θ, u, d_Ω, q, π′ und, wo bestimmt, die Lage der Kollisionen.
- Leite die Zuordnung her (Wörterbuch zwischen deinen Größen und Dots Größen), nicht nur behauptet.
- Kennzeichne jede Zeile als:
  - (i) in Rest 1, also relativ zu X3 I bis III ausgeschlossen;
  - (ii) in Rest 2 (θ = 1, (u, d_Ω, q) ≠ (0, 0, 1));
  - (iii) θ ≥ 2;
  - (iv) nicht zuordenbar, mit Grund.
- Liefere ein Register mit dieser Spalte und ein Programm, das die Zuordnung aus dem alten Register erzeugt.

**Teil B (nur wenn nach A noch Zeilen von Fall I mit k = 0 offen sind).** Ersetze die Stichprobe in §4 durch eine vollständige Aufzählung des Brent-Tests für (9, 0, 3, I, 13) und (10, 0, 2, I, 13).
- Rechenblöcke höchstens 30 Minuten.
- Reicht das nicht, gib die genaue Zahl der verbleibenden Modelle und die Laufzeitschätzung an und hör auf.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Schlüsse, die an Teil III hängen, kennzeichnest du.

**Abbruchregel:** Gibt es in Teil A nach drei Ansätzen kein tragfähiges Wörterbuch, benenne die Hängestelle und hör auf.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-14-3-h6-abgleich-x-drei.md` mit Ergebnistafel am Anfang.
- Programme und Referenzen in `erkundung/char2-allgemein/opus-14-3-h6-abgleich-x-drei/`:
  - POSIX-`run.sh`, Rückgabecode 0;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V] wie in deinen Vorberichten.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
