Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe des Begleitchats außerhalb der Stufen (Stand 06.12.2026, 12 Uhr)

Diese Datei ist für den nächsten Chatverlauf, der den Begleitchat fortführt. Sie fasst Rolle, Regeln, Stand und offene Punkte zusammen. Maßgeblich bleiben `PROTOKOLL.md`, `CLAUDE.md` und `LOG.md`.

## Rolle

- Der Begleitchat liest und rechnet Ausgaben anderer Agenten nach: Claude Code, ChatGPT, Gemini, GPT 6.2 Astra, Claude Fable.
- Er legt sie mit Lesenotiz und LOG-Eintrag über eigene Pull Requests ab.
- Er schreibt Aufträge für die anderen Agenten und prüft die Literatur.
- Er setzt keinen Status und führt keine Prüfung nach Abschnitt 5 durch.
- Justus ist Arzt und kein Programmierer. Er will geduzt werden, schätzt ehrlichen Widerspruch und muss mit Tokens sparsam sein.
- Modellwahl: Der Begleitchat läuft mit Opus 5.5 (high). Claude Fable und GPT 6.2 Astra nur für Grundsatzentscheidungen und Engstellen. ChatGPT (Abo, ohne Kosten je Anfrage) ist der Hauptrechner für Prosa; Antigravity (Gemini 4 Neon, Modell und Reasoning-Stufe immer angeben) für Gegenlesungen außerhalb von OpenAI; Claude Code (Opus) für Lean und Rechnerläufe.
- Merge: Justus mergt selbst. Vor jedem Push prüfen, ob der Ziel-PR schon gemergt ist; dann neuer Zweig von `main`.

## Regeln für Ablagen

- Die erste Zeile jeder Datei lautet „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze tragen eine Marke: „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- PR-Titel und Commit-Betreff sind gleich. Sie enthalten keine Ziffern, keine Zahlwörter und kein Urteil.
- `LOG.md` wird nur ergänzt. Der nächste Teil ist der **hundertundfünfundzwanzigste**.
- Nicht geändert werden `PROTOKOLL.md`, `CLAUDE.md`, `lean/`, `ergebnisse/` und `lit/`. Kein Force-Push.
- Gegenlesungen macht ein anderes Modell als der Autor. Fable ist ein Claude-Modell; nach Fable liest ein Nicht-Claude-Modell.
- Bezahlte Modelle über die Bridge laufen nur nach ausdrücklicher Freigabe **der einzelnen Anfrage** durch Justus. Eine allgemeine Absprache („Astra als Rückfall“) genügt nicht.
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

Siehe `erkundung/lage-n2m.md` (Lagebild, wird überschrieben). Das Inhaltsverzeichnis `erkundung/README.md` ist auf dem Stand vom 06.12.2026.

## Ausstehend

- **Paket 16** (Claude Code, PR #531, Zweig `claude/auftrag-lean-c16-22b6od`): Für „B ≠ 4“ fehlt das Zusammenstecken (drei gute Richtungen, Fallunterscheidung §2, Anschluss von `pencil_rank_one` an `common_kernel_false` und `image_line_false`). Danach B = 3, §3, Zusammenbau. Lesenotiz bis zum dritten Block: `char2-allgemein/pruefung-paket-16-teil.md`.
- **Laufend bei ChatGPT:** A₉, Fall u_Ω = 7 mit dim D = 1 (Fenster A-Familie). Laufend bei Claude Code: Paket 16, Etappen B ≠ 4, B ≠ 3, Zusammenbau für 2 ≠ 0.
- **Gegenlesung außerhalb von OpenAI:** Die erste (E₁₁ mit Δ_A = 1, Astras Rangtest) liegt als PR #539 vor, Lesenotiz `char2-allgemein/pruefung-gegenlesung-e11-astra.md`. Ausstehend ist dieselbe Gegenlesung für `chatgpt-b10-b11-deltaA-zwei-gram.md` (Antigravity, Gemini 4 Neon, Reasoning hoch). Offener Punkt daraus: der fehlende Satz zur reduziblen Kubik in `openrouter/astra-a-familie.md`.
- **Vorschlag an Justus:** Stufe 13 „Übernahme der Erkundungspakete 12 bis 15“ (Prüfung nach Abschnitt 5) und ein Abschnitt zur Erkundung im Protokoll. Ein Entwurf für Protokoll 0.15 kommt vom Begleitchat; beschließen kann nur Justus.
- **LOG.md** hat rund 2900 Zeilen; Archivierung der Stufen 7 bis 12 nach Regel 8 nur auf Anweisung von Justus.
