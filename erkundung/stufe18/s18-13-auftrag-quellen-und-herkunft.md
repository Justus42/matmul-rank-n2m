Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag S18-13 an Claude Code (Opus 5.5, Effort medium): Yang, Stapleton und die Datensuche in formalization.yaml

Repo: github.com/Justus42/matmul-rank-n2m. Lies zuerst `CLAUDE.md`. Arbeite auf einem eigenen Zweig von `stufe18` und öffne den Pull Request an `stufe18`. Der Titel beginnt mit der Auftragsnummer und enthält sonst keine Ziffern, Zahlwörter oder Urteile.

## Anlass

Eine Probedurchsicht mit Palomars Modell auf `stufe18` bei 65c5d389 hat drei blockierende Punkte gemeldet (`erkundung/stufe18/s18-probedurchsicht-erste.md`). Alle drei betreffen nur `lean/palomarRankNine/formalization.yaml`. Lies diese Datei ganz, die Probedurchsicht ganz und `verfahren/3x2x6-r30-hk71.json` (Feld `origin`).

## Änderungen

1. **Yang (`arXiv:2609.14393`):** Setze `relationship: background` auf `relationship: other`. Die Notiz bleibt; ergänze sie nur, falls sie den Gebrauch nicht klar nennt (Schranke 44, Normalform, im Repo formalisierte Lemmata, keine Datei von Yang benutzt).
2. **Prüfe dann jede andere Quelle unter `sources:`:** Passt `relationship` zu dem, was ihre Notiz und die Beschreibung über ihren Beitrag zum Beweis sagen? `background` bleibt nur, wo die Quelle allein zum Vergleich genannt wird. Liste das Ergebnis für jede Quelle im Bericht auf, auch wo nichts zu ändern ist.
3. **Stapleton (`doi:10.5281/zenodo.24732045`):**
   - Nenne in der Notiz den genauen Satz und die Voraussetzung, die ⟨3,2,9⟩ in jeder Orientierung ausschließt. Ohne Einschränkung ergäbe (n+l)m + n − 2 hier 46.
   - Belege die Voraussetzung aus der Quelle selbst oder aus den Lesungen im Repo (`lit/`, `erkundung/stufe18/s18-02-literaturwache.md`, `erkundung/stufe18/redteam/`).
   - Lässt sie sich nicht belegen, schreibe den Satz in der Beschreibung so um, dass er nur noch sagt, was belegt ist, und melde das im Bericht.
   - Den Titel änderst du nicht.
4. **Datensuche (`verfahren/3x2x6-r30-hk71.json`, `origin`):**
   - Nenne in den strukturierten Feldern zur Automatisierung (`automation.methods` oder dort, wo die Datei die Beiträge der Modelle führt) den Urheber, den das Feld `origin` angibt („Verfahrenssucher, A-10“). Beschreibe seinen Beitrag: die 18 Paarprodukte durch Suche über Koeffizienten −1, 0, 1, die Ergänzungsmatrix, die exakte Lösung über Q. Erwähne, dass das Suchskript nicht aufbewahrt ist.
   - Welches Modell hinter A-10 stand, suchst du in `archiv/`, `versuche/` und `LOG.md`. Ist es nicht feststellbar, schreibe „unknown“.
   - Die Unterscheidung „12 Produkte wörtlich aus Lacelle, 18 hier gefunden“ bleibt.
   - Passe den Abschnitt „AI PROVENANCE“ in `project.description` nur an, wenn er sonst den strukturierten Feldern widerspräche.
5. **OVERVIEW.md:** Ersetze „axiom report of the statement“ (oder gleichbedeutend) durch „axiom report for the Solution theorem“. Sonst nichts an OVERVIEW.
6. **Kopfkommentar der YAML:** Ergänze eine Zeile „revised by task S18-13 after a probe review“ im Stil der vorhandenen.

## Nicht ändern

- keine `.lean`-Datei, also auch nicht den Docstring der gemeinsamen Definitionen;
- keine Comparator-Konfiguration, keine Workflows;
- `verfahren/` und `erkundung/stufe18/eintragstext-a9-fassung4.md` bleiben unverändert;
- keine weiteren Hinweise der Probedurchsicht umsetzen.

## Prüfen vor dem Pull Request

- `formalization.yaml` ist gültiges YAML.
- `project.description` hat höchstens 10 000 Zeichen (Zahl im Bericht).
- `git diff stufe18 --stat` zeigt nur `formalization.yaml`, `OVERVIEW.md` und deinen Bericht.
- Jede Stelle, die du änderst, widerspricht keiner anderen Stelle in YAML, OVERVIEW oder `eintragstext-a9-fassung4.md`. Suche dazu nach „Yang“, „Stapleton“, „A-10“, „Verfahrenssucher“ und „background“. Liste das Ergebnis im Bericht.

## Lieferung

Bericht `erkundung/stufe18/s18-13-bericht.md` mit:
- jeder Änderung als Vorher/Nachher;
- dem Ergebnis der Quellenprüfung aus Schritt 2;
- den Prüfungen von oben.

Keine Statuswörter außer „vermutet“. Keine Fremdmodelle, keine Einreichung.
