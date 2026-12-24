Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Induktionsrahmen und Register für den F₂-Eintrag in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` und `versuche/`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Auftrag

Führe **Auftrag L-A** aus `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6 aus. Dort stehen Ziel, Lesestoff, Datei, Endsätze, Umfang und Abbruch. Die gemeinsamen Regeln am Anfang von §6 gelten:
- kein `sorry`, `admit` oder `native_decide`, keine neuen Axiome;
- `#print axioms` für jeden Endsatz;
- bestehende Dateien bleiben unverändert;
- eine Bauliste im Format von `paket-a9-module.txt`;
- `decide`-Stücke nach der Stückregel aus §2.1.

Andere Aufträge aus diesem Plan laufen parallel. Fass ihre Paketordner nicht an.

## Bauen

Baue lokal, wie es §6 beschreibt: Dateien der Bauliste nach `lean/YangBounds/` des eigenen Arbeitsbaums kopieren, aber nicht committen. Dann `lake exe cache get` und `lake build YangBounds.<Name>` für jedes Modul. **Lege keine Workflow-Datei an und ändere keine.** Ob ein Workflow den Bau wiederholt, entscheidet Justus. Der Bericht nennt Rückgabecode, Bauzeit, die Zeilen mit `sorry` (soll: keine) und die Ausgabe von `#print axioms`.

## Lieferung

- Den Paketordner mit Lean-Datei, Bericht und Bauliste, wie im Plan genannt.
- Bei Abbruch dazu einen Eintrag unter `versuche/`.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `opus-lean-f2-induktion` und nennt keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
