Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag S16-08: Laufangaben in den Metadaten des Pappus-Eintrags berichtigen

Für eine frische Claude-Code-Sitzung. Repo: github.com/Justus42/matmul-rank-n2m. Lies zuerst `CLAUDE.md` und `PROTOKOLL.md` (Abschnitt „Rollen in Stufe 16“). Rückfragen gehen an den Begleitchat.

## Anlass

Palomar hat die Einreichung auf Commit `0599b77ac64d9c50a2ed6e82860221038c405ffc` mechanisch verifiziert. Die automatische redaktionelle Prüfung fand kein blockierendes Problem, aber einen Hinweis (übernommen, Bildschirmfotos von Justus, 13.12.2026): `review.notes` sagt, die vier Workflows seien auf dem Einreich-Commit erneut gelaufen. Der verlinkte Bericht `lean/prosa/s16_06_schlusslauf.md` hält diese Läufe aber auf `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1` fest. Justus hat die Registrierung am 13.12.2026 um 21:08:18 UTC beantragt. Die Berichtigung geht später als neue Version derselben Palomar-ID ein, gebündelt mit der nächsten Änderung des Eintrags (etwa Paket O oder 54/11). Dieser Auftrag wird erst ausgeführt, wenn Justus ihn freigibt; bis dahin kann die Vorlage mit der nächsten Änderung zusammengeführt werden.

Die Vorlage ersetzt den Satz durch eine Angabe, die von keinem neuen Lauf abhängt: Die vier Workflows liefen auf `bebced2`. Der Einreich-Commit unterscheidet sich davon nur in der Metadaten-Datei und in Prosa unter `lean/prosa/`. Palomars eigene Verifikation prüft den eingereichten Commit. Dazu ist der Kopfkommentar (Zeilen 21–22) angepasst. Sonst ist nichts geändert.

## Was du tust

1. Arbeite auf einem eigenen Zweig von `stufe16`. Der Pull Request geht an `stufe16`.
2. Ersetze `lean/palomarPappus/formalization.yaml` durch `erkundung/stufe16/yaml-korrektur/formalization.yaml` von `main`, Byte für Byte. Die SHA-256 der Vorlage ist `8e1b5755d9b68cdfa328356d4bf58821f0c0a764f2f862b46551a295654fc82b`.
3. Prüfe mit einem YAML-Parser und halte im Bericht fest:
   - `project.description` hat höchstens 10000 Zeichen;
   - jede Rolle unter `sources[*].contributors` hat höchstens 200 Zeichen;
   - alte und neue Datei sind als Datenstruktur gleich bis auf `review.notes`;
   - in der ganzen Datei setzt kein Satz mehr den Einreich-Commit mit `bebced2` gleich oder kündigt einen Lauf auf dem Einreich-Commit an.
4. Prüfe die Angaben der neuen Sätze gegen das Repo:
   - die vier Lauf-IDs und ihr Ergebnis gegen die Tabelle in `lean/prosa/s16_06_schlusslauf.md`;
   - mit `git diff --stat bebced2bd2744fd7eef3a6438c330f8ff56bf6c1 HEAD` (nach deinem Commit), dass sich nur `lean/palomarPappus/formalization.yaml` und Dateien unter `lean/prosa/` unterscheiden; `.github/`, alle `.lean`-Dateien und die Lake-Dateien sind gleich;
   - die bestehende Aussage zu `1a47909bf84b3fef72128aaf38cec9155a4d4cb3` (Zeile 319 ff.) mit `git diff --stat 1a47909bf84b3fef72128aaf38cec9155a4d4cb3 HEAD`.
5. Bericht: `lean/prosa/s16_08_laufangaben.md` (deutsch, kurz). Committe Datei und Bericht, öffne den Pull Request an `stufe16`. Der Titel beginnt mit „S16-08“.

## Was du nicht tust

Keine anderen Dateien unter `lean/`, `.github/`, keine Lean-Dateien. Keine eigene Umformulierung ohne Rückfrage. Scheitert eine Prüfung in Schritt 3 oder 4, committe die YAML nicht und melde es dem Begleitchat.

## Danach (nicht Teil des Auftrags)

Justus merged den Pull Request. Die Workflows laufen auf dem neuen Kopf von `stufe16`; die Metadaten hängen davon nicht ab. Er reicht mit dessen vollständiger Commit-ID als neue Version derselben Palomar-ID ein.
