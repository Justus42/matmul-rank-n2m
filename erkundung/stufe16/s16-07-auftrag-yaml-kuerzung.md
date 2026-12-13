Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag S16-07: Metadaten des Pappus-Eintrags auf Palomars Grenzen kürzen

Für eine frische Claude-Code-Sitzung. Repo: github.com/Justus42/matmul-rank-n2m. Lies zuerst `CLAUDE.md` und `PROTOKOLL.md` (Abschnitt „Rollen in Stufe 16“). Rückfragen gehen an den Begleitchat.

## Anlass

Beim Einreichen auf Commit `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1` meldete Palomars Vorprüfung zwei Fehler in `lean/palomarPappus/formalization.yaml` (übernommen, Bildschirmfotos von Justus, 13.12.2026):

1. `project.description` darf höchstens 10000 Zeichen lang sein. Ist: 14584.
2. Die Rolle von Beitragendem 2 in Quelle 1 (ChatGPT) darf höchstens 200 Zeichen lang sein. Ist: 231.

## Was du tust

1. Arbeite auf einem eigenen Zweig von `stufe16`. Der Pull Request geht an `stufe16`.
2. Ersetze `lean/palomarPappus/formalization.yaml` durch `erkundung/stufe16/yaml-kuerzung/formalization.yaml` von `main`, Byte für Byte. Die SHA-256 der Vorlage ist `826442f30e1d63cb96ab56319525a1ac7dd18b1936144eab437c512433b31b93`.
3. Prüfe mit einem YAML-Parser und halte im Bericht fest:
   - `project.description` hat höchstens 9900 Zeichen;
   - jede Rolle unter `sources[*].contributors` hat höchstens 200 Zeichen;
   - nach dem Herausnehmen von `project.description` und dieser einen Rolle sind alte und neue Datei als Datenstruktur gleich;
   - jeder Satz der neuen Beschreibung kommt sinngemäß im Abschnitt I von `erkundung/stufe16/eintragstext-pappus.md` (auf `main`) vor. Keine neue Behauptung, keine neue Zahl.
4. Prüfe mit `git diff --stat`, dass sich gegenüber `bebced2` nur diese eine Datei ändert.
5. Bericht: `lean/prosa/s16_07_yaml_kuerzung.md` (deutsch, kurz). Committe Datei und Bericht, öffne den Pull Request an `stufe16`. Der Titel beginnt mit „S16-07“.

## Was du nicht tust

Keine anderen Dateien unter `lean/`, `.github/`, keine Lean-Dateien. Kein eigener Kürzungsvorschlag ohne Rückfrage. Wenn eine Prüfung in Schritt 3 scheitert, committe die YAML nicht und melde es dem Begleitchat.

## Danach (nicht Teil des Auftrags)

Justus merged den Pull Request. Die Workflows laufen auf dem neuen Kopf von `stufe16`. Er reicht dann mit dessen vollständiger Commit-ID ein.
