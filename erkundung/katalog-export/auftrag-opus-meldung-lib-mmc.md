Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Meldung B-043 an Leaps in Bounds und MMC abschickfertig machen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Lies `CLAUDE.md` (besonders Regel 9: nichts abschicken, keine Pull Requests, Issues oder Discussions an fremde Repos) und vollständig `erkundung/katalog-export/meldung-b043/bericht.md` mit den Dateien dort. Lies die Beitragsregeln der beiden Kataloge im Original, nur lesend geklont:
- Leaps in Bounds: `daniel-munro/leaps-in-bounds`, `README.md` (Contributing) und `certificates/README.md`;
- MMC: `solven-eu/matmulcatalog`, `CONTRIBUTING.md` (vor allem „Wiring your repository“, die Dateilayouts, das Indexformat und die Lizenz) und `references/EXTERNAL_SCHEME_REPOSITORIES.md`.

**Ausgangslage:** Das Meldepaket (Pull Request 1472) liegt auf `main`. Justus will melden, aber ohne git oder Kommandozeile. Er kann im Browser kopieren, einfügen und Dateien hochladen. Ziel ist, dass er jeden Schritt so erledigen kann.

**1. Leaps in Bounds (LIB):**
- `texte/lib-discussion.md`: Text für eine GitHub Discussion, die fragt, ob die Familie `matmul-rank` für ⟨2,3,m⟩ bis m = 32 erweitert werden darf. Kurz, mit Verweis auf die 20 geprüften Zertifikate, Palomar-ID und KI-Herkunft wie in den Leaps-Regeln verlangt. Die Kategorie wählst du nach dem, was das Repo anbietet.
- `texte/lib-anleitung-browser.md`: eine Schritt-für-Schritt-Anleitung für den Pull Request, nur im Browser:
  - Fork anlegen;
  - die 20 Dateien hochladen („Add file → Upload files“ in `certificates/matmul-rank/`);
  - die Familiendatei im Browser bearbeiten, mit den genauen Zeilen vorher/nachher statt eines Patches;
  - Pull Request öffnen, mit Titel und Text aus `texte/leaps-pull-request.md`.
  
  Prüfe jeden Pfad und jede Zeile gegen den aktuellen Stand von Leaps.
- **Datum:** Setze `date` in den 20 Zertifikaten auf einen Platzhalter, den die Anleitung erklärt, oder lass die Dateien zum Einreichungstag mit `erzeuge.py` neu erzeugen. Wähle den Weg, der für Justus am einfachsten ist, und begründe ihn in einem Satz. Der Prüfer von Leaps muss danach weiter bestehen; lass ihn erneut laufen.

**2. MMC, nach dem Verfahren „Wire your repository“:**
- Lege die Verfahren so ab, wie MMC es verlangt: ein Verfahren je Datei, Format und Rang im Pfad, an einer festen Stelle im Repo.
- Lege die Indexdatei nach MMCs Format an eine feste Stelle. Prüfe Hashes, Lizenzangabe (das Repo hat `LICENSE`; passt sie zu MMCs Liste?) und Zitierweise.
- Lass MMCs eigenen Prüfer (Java/Maven) über die 20 Verfahren laufen, höchstens ein Rechenblock zu 30 Minuten. Halte das Ergebnis fest, oder warum er nicht lief.
- `texte/mmc-wire-issue.md`: Text für das Issue mit der Vorlage „Wire a scheme repository“. Er nennt Repo-URL, Index-URL an einem Commit (Platzhalter, bis der Commit nach dem Merge feststeht), Koeffizientenklasse und Zitierweise. Dazu Herkunft und Palomar-ID wie in den übrigen Texten.
- Ersetze den alten Text `texte/mmc-issue.md` nicht. Vermerke nur im Bericht, dass er überholt ist.

**3. Bericht:** Ergänze `bericht.md` um einen Abschnitt „Abschickfertig (Stand …)“. Er enthält:
- die Reihenfolge für Justus: 1. Discussion bei LIB, 2. Issue bei MMC, 3. Pull Request bei LIB nach Antwort des Maintainers;
- je Schritt die Datei mit dem Text;
- die Prüferergebnisse.

**Grenzen:** nichts abschicken, keine Änderung an fremden Repos, keine Fremdmodelle, keine Subagenten. `.lean`-Dateien und alles außerhalb von `erkundung/katalog-export/` bleiben unverändert. Ausnahme: eine Indexdatei, die MMC an einer bestimmten Stelle verlangt; dann begründe den Ort.

**Form:** Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.

## Nachtrag 17.12.2026 (Entscheidung von Justus): MMC holt nur, was wir freigeben

MMC importiert jede Datei, die die bei der Anbindung genannte Pfadvorlage trifft oder in der Indexdatei steht, auch später und automatisch. Eine Datei, die einmal abgeholt ist, wird dort festgehalten und lässt sich nicht zurücknehmen. Deshalb gilt:
- Lege die Verfahren für MMC in einen eigenen Freigabeordner `erkundung/katalog-export/freigabe-mmc/` mit eigener, enger Pfadvorlage. Nichts aus der übrigen Erkundung darf diese Vorlage treffen; prüfe das mit einem Skript über das ganze Repo.
- In den Freigabeordner und in die Indexdatei kommt nur, was im Repo geprüft ist und bei Palomar eingereicht oder registriert ist. Für jetzt sind das nur die 20 Verfahren zu B-043.
- Schreib diese Regel in eine kurze `README.md` im Freigabeordner.
