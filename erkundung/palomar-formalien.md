Außerhalb der Stufen, ungeprüft, kein Status.

# Palomar: Formalien für künftige Einträge (Stand 13.12.2026)

Zusammengestellt vom Begleitchat am 13.12.2026 als Nachschlagedatei für alle künftigen Einträge aus diesem Repo. Maßgeblich sind die Seiten von Palomar selbst. Sie können sich ändern, deshalb vor jeder Einreichung die Quellen unten neu lesen.

## Quellen

**übernommen (Quelle)** — Gelesen am 13.12.2026 über die Websuche des Begleitchats. Abgerufen wurden zwischengespeicherte Fassungen vom 12.12.2026.

- https://palomar-registry.org/how-to-submit
- https://reservoir.lean-lang.org/@PalomarRegistry/PalomarTemplate (Vorlage `PalomarTemplate`)
- Nebenquelle: https://palomar-registry.org/about (über eine Zusammenfassung zitiert, nicht selbst gelesen)

## Was Palomar verlangt

**übernommen (Quelle)** — Snapshot und Layout:

- Eingereicht wird ein öffentliches GitHub-Repo mit voller 40-stelliger Commit-ID. Geprüft wird nur dieser feste Stand, kein Zweig und kein Tag.
- Je Projektverzeichnis gibt es genau eine Lakefile, `lean-toolchain` (mindestens `v4.35.0-rc2`) und einen eingecheckten `lake-manifest.json`.
- Dazu kommen `Challenge.lean` (kurz, lesbar, ein `sorry` je verglichener Deklaration), `Solution.lean`, `comparator.json` (nennt jede verglichene Deklaration) und `formalization.yaml` (Pflicht, darf per Pfad außerhalb liegen).
- Im Wurzelverzeichnis liegt genau eine Lizenzdatei. Die Vorlage verlangt `Apache-2.0`, passend zur `LICENSE`.

**übernommen (Quelle)** — Größen:

- **Jede** reguläre `.lean`-Datei im **ganzen Repo** braucht den `module`-Kopf und darf höchstens **10.000 physische Zeilen** haben. Das gilt auch für ungenutzte Dateien, erzeugte Zertifikate und Dateien unter `erkundung/`. Leer- und Kommentarzeilen zählen mit.
- Für `Challenge` gilt eine harte Grenze von 1.000 Zeilen und 100 KiB, bevorzugt höchstens 300 Zeilen und 32 KiB.
- Für Rechenzeit und Speicher bei der Verifikation nennt Palomar keine Grenze. Geprüft wird mit dem Lean-Kern und dem unabhängigen Kern NanoDa.

**übernommen (Quelle)** — Axiome und Importe:

- Die Lösung darf nur von `propext`, `Classical.choice` und `Quot.sound` abhängen. `sorry` und `native_decide` (`Lean.ofReduceBool`) sind verboten. Annahmen werden als Hypothesen übergeben, nicht als Axiome.
- `decide +kernel` erwähnt Palomar nicht. Es steht im registrierten Eintrag zu ⟨3,2,7⟩ (`lean/YangBounds/Upper3x2x7.lean`) und hat dort die Prüfung bestanden.
- `Challenge` darf transitiv nur Lean-Kern und das freigegebene Mathlib importieren, die Rangdefinition muss dort also ausgeschrieben stehen. **Registrierte Projekte dürfen von späteren Einreichungen nicht importiert werden.**

**übernommen (Quelle)** — `formalization.yaml`:

- Pflicht sind Projektname, Autoren, Lizenz und verantwortliche Maintainer.
- Anzugeben ist, ob das Ergebnis original oder quellenbasiert ist (`original-proof` mit `relationship: other`), und ob das Repo eine substanzielle Entwicklung oder ein dünner Wrapper ist.
- Dazu kommen ein oder zwei arXiv-Kategorien, ein bis acht MSC2020-Codes, die verwendeten Automatisierungsmethoden und der Review-Status.
- Für die redaktionelle Prüfung braucht jeder verglichene Satz eine verständliche Darstellung: was neu oder übernommen ist, welche Rolle KI und menschliche Durchsicht hatten, sowie Lücken in der Treue, Zusatzannahmen und Grenzen des Geltungsbereichs.
- `sources[].authors` ist nur für bibliografische Autorschaft. Weitere Beiträge gehören nach `sources[].contributors`, jeweils mit Name und frei formulierter Rolle. Dort lässt sich festhalten, welche Idee von welchem Modell stammt.
- Eine ORCID-iD ist freiwillig und kommt ins Feld `orcid`. Palomar prüft nur Prüfziffer und Existenz.

**übernommen (Quelle)** — Ablauf und Versionen:

- Erst läuft die mechanische Prüfung als öffentlicher Actions-Lauf. Die redaktionelle Prüfung folgt angestrebt innerhalb einer Stunde.
- Danach registriert oder zieht man zurück. Eine Registrierung ist praktisch endgültig.
- Korrekturen werden neue Versionen derselben ID, ein neues mathematisches Ergebnis bekommt eine neue ID. Den Link zur Statusseite aufbewahren, er ist der einzige Rückweg zur Einreichung.

## Folgen für den Pappus-Eintrag

**hergeleitet (Prosa)** — Die Pappus-Dateien liegen unter `erkundung/` und werden nur in Actions nach `lean/` kopiert (`erkundung-pakete.yml`). Für Palomar müssen sie im eingereichten Projekt liegen. Die bisherigen Einträge kamen alle aus dem Projekt `lean`, jeweils mit eigener Comparator-Datei. Ein eigenes Projekt unter `erkundung/` dürfte `lean/` wegen der Importregel vermutlich nicht nutzen. Die exakten Ränge brauchen aber Yang + 1 aus `lean/`. Der erprobte Weg ist daher: Dateien nach `lean/`, neue Comparator-Datei, neue Metadaten. Nach `PROTOKOLL.md` und `CLAUDE.md` geht das nur über eine Stufe oder eine Entscheidung von Justus.

**gerechnet (Programm)** — Am 13.12.2026 hatte `main` 305 `.lean`-Dateien, alle mit `module`-Kopf und höchstens 10.000 Zeilen. Erzeugte Zertifikate, etwa die F108-Daten, müssen in Dateien unter dieser Grenze aufgeteilt werden. Sonst scheitert jeder spätere Commit des Repos, auch für andere Einträge.

**hergeleitet (Prosa)** — Vorlage für `Solution` ist die Schlusssatz-Datei `PappusHeadline.lean` (PR #1047). Ihre Sätze `slope_bounds` und `slope_bounds_of_third` sind mit `∃ L` formuliert und brauchen in `Challenge` keine Definition von `rankSlope`. Die Rechenzeit von NanoDa für große `decide +kernel`-Prüfungen (F108) sollte vorher mit `comparator.yml` geprobt werden.

**offen** — Ob Palomar für Prüfung oder Replay eine Zeitgrenze hat, die F108 überschreitet. Die Seiten nennen keine.

## Nachtrag 16.12.2026, 19:20 (Begleitchat): laufende Einreichungen und mehrere Repos

Anlass: Justus fragt, ob ein zweites Repo eine parallele Einreichung erlaubt. Gelesen wurden `palomar-registry.org/about` und `/how-to-submit`, gespeicherte Fassung vom 16.12.2026, 13:35 UTC. Eine FAQ-Seite war nicht abrufbar.

**übernommen (Wortlaut der Seiten):**
- „A repository with several registered entries also has a badge“: Ein Repo kann also mehrere Einträge haben, nacheinander.
- „Separately declared substantive source repositories receive the same checks“ und „A thin wrapper must identify the substantive formalization repository at an immutable commit“: Eine Einreichung kann aus einem dünnen Wrapper-Repo bestehen, das auf ein Quell-Repo an einem festen Commit verweist. Das Quell-Repo wird dann ebenso geprüft.
- Einreichende müssen „a responsible author or maintainer of the substantive formalization“ sein oder dessen Zustimmung haben.
- KI-geschriebene Formalisierungen sind ausdrücklich zugelassen.
- Abgelehnte Einreichungen dürfen nach einer Wartezeit erneut eingereicht werden. Die Wartezeit wächst bei Wiederholung steil.

**festgestellt:** Die beiden Seiten nennen **keine** Grenze für gleichzeitig laufende Einreichungen, weder je Repo noch je Person. Sie sagen nichts über mehrere Repos einer Person und nennen keine Gebühren. Die Regel „pro Repo nur eine Einreichung gleichzeitig“ stammt aus Justus' Erfahrung mit dem Einreichformular und steht nicht auf diesen Seiten. Ob sie für ein Wrapper-Repo gilt, wenn das Quell-Repo schon eine Einreichung hat, ist offen. Das kann nur Justus bei Palomar erfragen; nach Regel 9 schreibt kein Agent dorthin.
