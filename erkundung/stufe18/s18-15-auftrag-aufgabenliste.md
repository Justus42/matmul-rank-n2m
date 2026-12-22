Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag S18-15 an Claude Code (Opus 5.5, Effort low): Aufgabenliste im Claude-Code-Eintrag

Repo: github.com/Justus42/matmul-rank-n2m. Lies zuerst `CLAUDE.md`. Arbeite auf einem eigenen Zweig von `stufe18` und öffne den Pull Request an `stufe18`. Der Titel beginnt mit der Auftragsnummer und enthält sonst keine Ziffern, Zahlwörter oder Urteile.

## Anlass

Der Begleitchat hat den Stand `stufe18` bei 4ee9cddc vor der Einreichung durchgesehen. In `lean/palomarRankNine/formalization.yaml` nennt der erste Eintrag unter `automation.methods` (Claude Code, `claude-opus-5-5`) in seinem `tool_setup` die Aufgaben, die die Datei geändert haben, und endet mit „later revisions of this file (S18-10 to S18-13)“. Die Liste ist unvollständig:
- S18-14 hat die Datei ebenfalls geändert.
- S18-15, also dieser Auftrag, ändert sie auch.
- S18-11 und S18-13 haben außerdem `OVERVIEW.md` geändert (`git log stufe18 -- lean/palomarRankNine/OVERVIEW.md`).

## Änderung (genau diese zwei, sonst nichts)

1. Ersetze in `lean/palomarRankNine/formalization.yaml` die Zeichenfolge
   `later revisions of this file (S18-10 to S18-13)`
   durch
   `later revisions of this file and the overview (S18-10 to S18-15)`.
   Der Zeilenumbruch im YAML-Block darf sich dabei verschieben. Er muss gültig bleiben, und der Text darf sich nicht weiter ändern.
2. Füge im Kopfkommentar direkt nach der Zeile `# Revised by task S18-14 (separate entry for Sol).` eine Zeile ein:
   `# Revised by task S18-15 (complete list of revising tasks in automation.methods).`

## Nicht ändern

- keine andere Stelle der YAML, auch keine anderen Kommentarzeilen;
- nicht `OVERVIEW.md`, keine `.lean`-Datei, keine Comparator-Konfiguration, keine Workflows;
- nichts unter `verfahren/` oder `erkundung/` außer deinem Bericht.

## Prüfen vor dem Pull Request

- YAML ist gültig (`python3 -c "import yaml; yaml.safe_load(open('lean/palomarRankNine/formalization.yaml'))"`).
- `project.description` ist unverändert (Zeichenzahl vorher und nachher im Bericht).
- `git diff stufe18 --stat` zeigt genau zwei Dateien: `formalization.yaml` und deinen Bericht.
- `git diff stufe18 -- lean/palomarRankNine/formalization.yaml` zeigt nur die zwei Änderungen. Gib den Diff im Bericht vollständig wieder.
- `grep -n "S18-1" lean/palomarRankNine/formalization.yaml`. Liste jede Fundstelle im Bericht und sage, ob sie nach der Änderung stimmt (Abgleich mit `git log stufe18 --format='%h %s' -- lean/palomarRankNine/`).
  - Findest du eine weitere falsche Angabe, **ändere sie nicht**. Melde sie im Bericht und im Text des Pull Requests.

## Lieferung

Bericht `erkundung/stufe18/s18-15-bericht.md` mit:
- dem Diff;
- den Prüfungen von oben.

Keine Statuswörter außer „vermutet“. Keine Fremdmodelle, keine Einreichung.
