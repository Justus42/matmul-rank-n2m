Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT-6.2 Astra): Wo lässt sich Lean für die 70 deutlich einkürzen? Dazu ein dritter Anlauf auf den Sechzehner-Satz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `astra-lean-kuerzung`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 10, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Der Weg für R₂(⟨3,2,14⟩) ≥ 70 steht in `erkundung/weg-siebzig.md` (Stand 01.01.2027). Alle Blätter B1–B41 stehen auf gegengelesenen Eingängen. Einzige Ausnahme ist R1, die Lesart Hopcroft–Kerr über GF(2) (E9, Lean-Paket J9); `erkundung/char2-allgemein/antigravity-restliste-siebzig.md` (#2253) hat R2–R6 gelesen. Für einen Palomar-Eintrag soll der Beweis möglichst ganz in Lean stehen.

Der Zuschnitt in Wegdatei §4 schätzt:

- 50–110 Sitzungen für die 41 Blätter samt Brücken und Zusammenbau [V];
- dazu die Eingänge (IH₁₄) als Lean-Sätze: die 55, die 60 und die 65, allein für 60 und 65 etwa 56–106 Sitzungen.

Das ist zu viel.

Zwei Piloten von Dot zeigen erste Hebel:

- `erkundung/char2-allgemein/chatgpt-methodenpilot-zertifikat.md`: ein allgemeiner kernelgeprüfter Regelraum statt Karte-für-Karte-Argumenten, 362 Karten mit `by decide`;
- `erkundung/char2-allgemein/chatgpt-methodenpilot-hermite.md`: binäre Hermite-Jets statt Arithmetik in Erweiterungskörpern.

Vorhandene Lean-Infrastruktur liegt unter `lean/` (Hauptbaum, Comparator-Konfigurationen) und `erkundung/steigung-150-31/lean/`. Das Paket `f2-lean-ten-rank-50` baut in Actions.

## Teil A: Kürzungen (Hauptziel)

Finde die größten Hebel, die den Lean-Aufwand für die 70 deutlich senken. Dazu gehört, gemeinsame Strukturen zu finden, nicht Blatt für Blatt abzuschätzen. Mögliche Richtungen, ausdrücklich keine Vorgabe:

- ein gemeinsamer zertifikatsgeprüfter Rahmen für alle endlichen Register (wie viele Blätter passen in eine Form wie Dots Skalartest?);
- Sätze, die mehrere Blätter oder mehrere Eingänge (55, 60, 65) auf einmal erledigen, etwa eine einheitliche Induktion über m;
- Umordnung des Beweisbaums, sodass teure Brücken (69er → Register) nur einmal allgemein bewiesen werden;
- Werkzeuge außerhalb des Repos: Lean-Taktiken, SAT/LRAT-Zertifikate, Reflexion, Mathlib-Teile. Fremder Code nur nach Protokoll 11.3. Nenne Lizenz und Fundstelle, importiere nichts ohne Freigabe.

Für jeden Hebel:

- welche Blätter oder Eingänge er ersetzt;
- grobe Einsparung;
- Risiko;
- ein kleiner Nachweis, dass er trägt: ein Lean-Stück, das baut, oder eine Rechnung.

Am Ende eine neue grobe Schätzung des Gesamtaufwands mit den besten Hebeln und eine Reihenfolge.

## Teil B: Sechzehner-Satz (Nebenziel, nach Teil A)

Frage wie in `erkundung/moonshots/auftrag-astra-sechzehner.md`: Ein Verfahren für ⟨3,2,m⟩ über F₂ habe die Länge 5m − 1. Folgt m ≥ 16?

Stand:

- `astra-sechzehner.md`, `astra-sechzehner-zwei.md` und die Gegenlesungen `opus-gegenlesung-starre-astra.md` und `opus-gegenlesung-sechzehner-zwei.md`. Der Zeuge bei m = 176 widerlegt V1′, V1 und V2 auch mit Lemma S. Der Knoten ist nach Opus die Verdrehung, siehe `astra-verdrehung.md` und `astra-vh-14-8.md`.
- Dazu `fable-sechzehner-satz.md`, `fable-sechzehner-eins.md`, `claude/opus-sechzehner-*.md` und `erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md`.
- Die Werkzeuge seit dem 27.12. sind neu und nicht an m gebunden:
  - x.3-Teile I–XIV und Kernkosets (`chatgpt-f2-x-drei-*.md`, `chatgpt-m15-kernkosets.md`);
  - die 14.8-Reparatur (`chatgpt-f2-14-8-luecke.md`, `opus-f2-14-8-b-gleich-j.md`);
  - die Hesse/A₁₀-Sätze (`chatgpt-a10-*.md`), alle unter `erkundung/char2-allgemein/`.

Schätze zuerst, wie viel ein Sechzehner-Satz (oder eine schwächere Form, die für m = 14 reicht) vom Lean-Aufwand aus Teil A erspart. Versuche ihn nur, wenn die Ersparnis groß ist. Unwahrscheinliche Wege sind erwünscht. Teilergebnisse zählen.

**Abbruch:** Bringen drei Ansätze keinen Fortschritt, benenne die Hängestelle und lege die Ansätze unter `versuche/` ab.

## Eingänge und Kennzeichnung

- Maßgeblich sind die gegengelesenen Dateien. Hängt ein Schluss an einem nicht gegengelesenen Werkzeug, kennzeichne das.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. „geprüft“ nicht für eigene Rechnungen.

## Lieferung

- Bericht `erkundung/moonshots/astra-lean-kuerzung.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, am Anfang eine Tafel der Ergebnisse.
- Falls gerechnet oder Lean geschrieben wird: Ordner `erkundung/moonshots/astra-lean-kuerzung/` mit POSIX-`run.sh`. Bedingungen:
  - Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen;
  - Referenzen als `.txt`;
  - mindestens eine absichtlich verfälschte Gegenprobe;
  - der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Lean-Stücke bauen mit der Toolchain des Repos, ohne `sorry` und ohne `native_decide`.
- Ändere nichts unter `lean/`, `ergebnisse/`, `lit/`, `verfahren/`.
- Schreibe Bericht und Programme selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
