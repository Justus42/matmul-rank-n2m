Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): Reste bei ⟨4,2,6⟩ und ⟨4,2,7⟩ aus den Paketen A und B

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`, besonders `V-R4M-astra-paket-a.md` und `V-R4M-paket-b-faser.md`.

## Ziel

Bei Länge 38 (m = 6) und Länge 44 (m = 7) haben die beiden Astra-Pakete die meisten Zustände geschlossen. Offen sind noch rund 20, und zwar:

- **aus Paket A:** die Tabelle in `erkundung/n2n/codex-astra-4m-m6-m7-paket-a.md` §7,
- **aus Paket B:** die Tabelle in `erkundung/n2n/codex-astra-4m-m6-m7-paket-b.md` §6.

Schließe so viele davon aus wie möglich. Neue Ideen sind ausdrücklich erwünscht. Den Weg wählst du selbst. Gelingt das für alle, bleiben bei m = 6 und 7 nur noch die zurückgestellten Gruppen aus der Vorsortierung (§4.4: SAT2-open, UNSAT2, Δ ≥ 3).

Du hast bei m = 8 mehrere Werkzeuge beigesteuert: SPEC-t, die Eigenwerttechnik und den Ausschluss von (7,9,15,0,1). Einige Reste hier haben dieselbe Gestalt, bei kleinerem m.

## Achtung

Astra stellt in Paket A §5 fest: Die allgemeine Schranke **e ≤ 1 bei γ = 1, dim S = 2** aus `opus-vorsortierung-4m-m6-m7.md` §2.2 ist nicht begründet. Benutze sie nicht. Leite sie entweder im konkreten Fall her oder verwende Astras e ≤ l − q − 2.

## Material

Alle Dateien liegen unter `erkundung/n2n/`.

- Die beiden Astra-Berichte samt Programmordnern.
- Die Vorsortierung `opus-vorsortierung-4m-m6-m7.md` mit Programm.
- `codex-astra-rest-4m.md` mit den Gegenlesungen `opus-gegenlesung-astra-rest-4m.md` und `antigravity-neon-gegenlesung-astra-rest-4m.md`, wegen der Reparatur des Zähllemmas.
- Deine Berichte `antigravity-rest-4m-m8*.md`.
- `opus-rest-4m-*.md`.
- Die Pakete A8 und A9.

Die Berichte zu m = 6 und 7 sind noch nicht gegengelesen. Nenne, was du aus ihnen übernimmst.

## Regeln

- Höchstens zwei Ansätze je Zustandsgruppe. Eine Teilantwort ist zulässig.
- Kennzeichne jede Aussage als hergeleitet, übernommen (mit Quelle), vermutet oder offen.
- Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2.
- Gescheiterte Ansätze legst du nach Regel 7 als eigene Datei unter `versuche/` ab.
- Keine Mails, keine Posts, keine Einreichung.

## Form

Arbeite in Teilschritten, Gruppe für Gruppe. Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-rest-4m-m6-m7.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende steht eine Tabelle der Zustände, die danach noch offen sind.

Arbeite auf einem eigenen Branch von `main` und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil. Ändere außer dem Bericht und der Datei unter `versuche/` keine Dateien.
