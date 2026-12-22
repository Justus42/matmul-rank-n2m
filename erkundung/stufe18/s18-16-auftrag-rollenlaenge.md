Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag S18-16 an Claude Code (Opus 5.5, Effort low): Rolle von A-10 auf höchstens 200 Zeichen

Repo: github.com/Justus42/matmul-rank-n2m. Lies zuerst `CLAUDE.md`. Arbeite auf einem eigenen Zweig von `stufe18` und öffne den Pull Request an `stufe18`. Der Titel beginnt mit der Auftragsnummer und enthält sonst keine Ziffern, Zahlwörter oder Urteile.

## Anlass

Palomars Vorprüfung beim Einreichen von `stufe18` bei 3d49078c meldete: „sources entry 1 contributor 6 role must be at most 200 characters.“ Gemeint ist in `lean/palomarRankNine/formalization.yaml` unter `sources[0].contributors` der sechste Eintrag, `Verfahrenssucher, A-10 (…)`, den S18-13 angelegt hat. Seine `role` hat 380 Zeichen. S18-10 hatte die Rollen schon einmal auf diese Grenze gekürzt.

## Änderung (genau diese, sonst nichts)

Ersetze den Wert von `role` dieses Eintrags durch genau diesen Text (194 Zeichen):

`Data search for verfahren/3x2x6-r30-hk71.json: the 18 products for pairs of rows (exhaustive search, coefficients -1, 0, 1), completion matrix, exact output coefficients over Q; script not kept.`

Der Name des Eintrags bleibt. Die ausführliche Beschreibung steht weiter in `automation.methods` (Eintrag mit `models: ["unknown"]`) und bleibt unverändert, ebenso der Hinweis auf Lacelle dort und in der Notiz der Lacelle-Quelle.

Ergänze im Kopfkommentar direkt nach der Zeile `# Revised by task S18-15 (complete list of revising tasks in automation.methods).` die Zeile:
`# Revised by task S18-16 (role of A-10 shortened to Palomar's limit of 200 characters).`

Ersetze außerdem im ersten Eintrag von `automation.methods` die Zeichenfolge `(S18-10 to S18-15)` durch `(S18-10 to S18-16)`. Sonst bleibt die Aufgabenliste falsch.

## Nicht ändern

- keine andere Stelle der YAML;
- nicht `OVERVIEW.md`, keine `.lean`-Datei, keine Comparator-Konfiguration, keine Workflows;
- nichts unter `verfahren/` oder `erkundung/` außer deinem Bericht.

## Prüfen vor dem Pull Request

- YAML ist gültig.
- Gib die Länge **jeder** `role` unter allen `sources[*].contributors` aus. Alle müssen höchstens 200 Zeichen haben.
- `project.description` ist unverändert (9 983 Zeichen).
- `git diff stufe18 --stat` zeigt genau `formalization.yaml` und deinen Bericht.
- `git diff stufe18 -- lean/palomarRankNine/formalization.yaml` zeigt genau die drei Änderungen. Gib ihn im Bericht vollständig wieder.

## Lieferung

Bericht `erkundung/stufe18/s18-16-bericht.md` mit:
- dem Diff;
- der Längentabelle aller Rollen;
- den Prüfungen von oben.

Keine Statuswörter außer „vermutet“. Keine Fremdmodelle, keine Einreichung.
