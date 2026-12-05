Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe des Begleitchats außerhalb der Stufen (Stand 05.12.2026, nachmittags)

Diese Datei ist für den nächsten Chatverlauf, der den Begleitchat fortführt. Sie fasst Rolle, Regeln, Stand und offene Punkte zusammen. Maßgeblich bleiben `PROTOKOLL.md`, `CLAUDE.md` und `LOG.md`.

## Rolle

- Der Begleitchat liest und rechnet Ausgaben anderer Agenten nach: Claude Code, ChatGPT, Gemini, GPT 6.2 Astra, Claude Fable.
- Er legt sie mit Lesenotiz und LOG-Eintrag über eigene Pull Requests ab.
- Er schreibt Aufträge für die anderen Agenten und prüft die Literatur.
- Er setzt keinen Status und führt keine Prüfung nach Abschnitt 5 durch.
- Justus ist Arzt und kein Programmierer. Er will geduzt werden, schätzt ehrlichen Widerspruch und muss mit Tokens sparsam sein.

## Regeln für Ablagen

- Die erste Zeile jeder Datei lautet „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze tragen eine Marke: „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- PR-Titel und Commit-Betreff sind gleich. Sie enthalten keine Ziffern, keine Zahlwörter und kein Urteil.
- `LOG.md` wird nur ergänzt. Der nächste Teil ist der **neunundneunzigste**.
- Nicht geändert werden `PROTOKOLL.md`, `CLAUDE.md`, `lean/`, `ergebnisse/` und `lit/`. Kein Force-Push.
- Gegenlesungen macht ein anderes Modell als der Autor. Fable ist ein Claude-Modell; nach Fable liest ein Nicht-Claude-Modell.
- Bezahlte Modelle über die Bridge laufen nur nach ausdrücklichem „go“ von Justus.
- Urheberrechtlich geschützte PDFs kommen nicht ins öffentliche Repo.

## Arbeitsweise mit Git

- Arbeitskopie anlegen: `git worktree add -q -b ZWEIG ../logNN BASIS`. Ist ein LOG-PR noch offen, wird auf dessen Zweig aufgebaut. Den Zweig vorher holen mit `git fetch origin Z:refs/remotes/origin/Z`.
- Prüfen, dass die Arbeitskopie existiert, bevor etwas geschrieben wird.
- Pushen: `git -c push.negotiate=true push -q -u origin ZWEIG`.
- PR öffnen: `gh api repos/Justus42/matmul-rank-n2m/pulls -X POST -f title=… -f head=… -f base=main -f body=…`. GraphQL ist gesperrt.

## Werkzeuge

- **Gemini-Bridge:**
  - `ask_openrouter` mit Modell `openai/gpt-6.2-astra`, `batch: true` und Dateien aus dem Repo.
  - `ask_gemini` mit `gemini-4-neon` im Batch, `max_output` ≤ 32768. Synchrone Aufrufe brachen mit HTTP 524 ab.
  - Abholen mit `batch_job`: `id`, `repo`, `ref`, `save_to` (Ordner `openrouter` oder `gemini`).
- **Claude Console (Fable):** Justus fügt den Auftrag von Hand ins Playground ein.
  - Einstellungen: Modell `claude-fable-5-2`, max tokens 128000, Aufwand „Hoch“. Das Aufgabenbudget (Beta) ist zu empfehlen.
  - Ohne Aufgabenbudget hat ein Lauf alles mit Nachdenken verbraucht und keine Antwort geliefert. Ein Folgeauftrag im selben Verlauf hat dann funktioniert.

## Ziele und Stand

| Gegenstand | Stand |
|---|---|
| m = 9, Charakteristik ≠ 2 | Lean-Kette vorhanden (Pakete bis paket-11) |
| m = 9, Charakteristik 2, Fall B | ausgeschlossen über die zweite Hasse-Ableitung (Fable, Lean PR #499, Lesung C41 durch ChatGPT) |
| m = 9, Charakteristik 2, Fall A | **offen**, einzige Voraussetzung `NoCaseA (RatFunc K)` von `rank_3_2_9_of_noCaseA` |
| m = 10 | offen |
| m = 11 (11,14), u = 3 | offen: rk ρ ≥ 3 fehlt |
| Literatur | geprüft, keine Vorwegnahme (`erkundung/literatur/literatur-nachpruefung.md`) |

### Fall A in Charakteristik 2

- Das Profil ist (3,0,0,0,1,3,0) mit n = 3, dim S = 17 und U = 0.
- Fable (`erkundung/fable-char2/fable-char2-fallA-antwort.md`) gibt eine Normalform (N1)–(N6) und ein gleichwertiges Rangsystem (A*) über GF(2) an. Damit ist Fall A gleichwertig zum Ziel selbst.
- Eine Suche über GF(2^k) kann Fall A nur widerlegen. Ein Ausschluss braucht ein algebraisches Zertifikat.
- Offen in der Antwort (§5): ein Schnittzahlargument für die mindestens neun Doppelpunkte, also Paare von 7-dimensionalen Kernen in H⁰(E(2)) der Dimension 17.
- Es läuft eine Lesung von (N3), (N4) und der Gleichwertigkeit durch ChatGPT (C42), abgeschickt am 05.12.2026.

### m = 11

- dim D_inv = 3u + rk ρ.
- Fable hat eine Instanz mit (u, dim D_inv, rk ρ) = (3, 12, 3) angegeben. Der Chat hat sie bestätigt (`erkundung/fable-m11/pruefung-instanz.py`). Die Schranke ist scharf, es gibt keine Reserve.
- Die kleinste offene Teilaussage hat sechs Stellen, dim V = 4 und u = 1. Sie wäre ein Kandidat für eine Rechnersuche.

## Ausstehend

- **Astra-Batches** (GPT 6.2 Astra, abgegeben 05.12.2026 11:39, Frist des Betreibers 06.12.2026 11:39):
  - `openrouter:batch-1796467194-7jzEJBIueWoFCYlaPw6s`: Charakteristik 2, K52-Ersatz und Fall A. Ziel: `erkundung/astra-lage-10/openrouter/astra-char2-k52.md`.
  - `openrouter:batch-1796467195-sDLtUKkcrhxAYD45ox9T`: m = 11, rk ρ. Ziel: `erkundung/astra-lage-10/openrouter/astra-m11-rho.md`.
  - Abholen mit `ref` = `claude/astra-lage-10`, danach lesen, ablegen und ins Logbuch eintragen.
- **Antwort von ChatGPT C42** zu Fall A: ablegen als `erkundung/fable-char2/chatgpt-42-fallA-lesung.md`.
- **Merge-Reihenfolge:** #500 → #501 → #502.
- **Literaturnotiz:** Bei der nächsten Ablage eine Zeile zu Wu–Peng (arXiv 2612.00461, Hexagon-Verfahren für ⟨3,4,4⟩ und ⟨4,4,4⟩ über F₂, keine Berührung mit ⟨3,2,m⟩) ergänzen.
- **Entscheidung am Sonntag:**
  - Bündel A: m = 9 für Charakteristik ≠ 2 oder für jeden Körper, dazu Steigung 606/125 und Yang + 1 für m ≥ 17.
  - Bündel B: m = 10 und 11.
  - Stand jetzt: Bündel A mit m = 9 für Charakteristik ≠ 2 und dem ausdrücklichen Satz „in Charakteristik 2 ist Fall B ausgeschlossen, Fall A offen“.
- **Danach:** die Steigung.
