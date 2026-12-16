Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Stapleton + 1 in Lean (Erkundung), Etappen E1 und E2 bis zum Tor

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Hintergrund

Justus hat entschieden: Yang + 1 und Stapleton + 1 sollen als Bündel in Lean (Wunsch vom 16.12.2026). Den Plan beschreibt dein Bericht `erkundung/format-npm/opus-buendelung-stapleton-yang.md`:

- Etappen E1 bis E6 (§5);
- ein Tor nach E2;
- den Lean-Entwurf des Endsatzes (§7);
- die Abkürzung (7w) über Lemma 8 und `coupling_bound` (§3.3). Neon hat sie gegengelesen, sie trägt (`erkundung/n2n/antigravity-gegenlesung-astra-s0.md`, Teil 2). Dabei fiel auf: `lemma8` ist in Lean an `Fin 2` gebunden, der Beweis überträgt sich.

Die Prosa-Vorlage ist `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`. Gegengelesen haben sie Opus (#1298) und Antigravity (#1303).

Stapleton + 2 gehört nicht in dieses Paket. Es bleibt eine eigene, spätere Geschichte.

## Ziel dieses Auftrags

1. **Aussagen-Datei:** der Endsatz `stapleton_plus_one_all` mit den Voraussetzungen 4 ≤ n ≤ m, p ≥ 3 nach deinem Entwurf §7, nur mit `sorry`. Sie gehört ins neue Paket `erkundung/format-npm/lean/paket-stapleton/`. Den Namen wählst du selbst; „Bundle“ ist im Hauptbaum schon vergeben, also etwa `PlusOne…`.
2. **Etappe E1:** die mehrzeilige Normalform mit p Zeilen, SN1/SN2, die Objekte, Lemma 8 und Lemma 14 auf p Zeilen verallgemeinert und die Basisinvarianz. Übernimm, was sich aus `lean/YangBounds/` und `erkundung/n2n/lean/paket-n4/` übernehmen lässt, und benenne jede Übernahme.
3. **Etappe E2:** die Aussagen (3), (4) und (5), also Multiplikationsbudget, Dualraum und Mehrschnitt-Dualinklusion. Das ist das **Tor**.

## Regeln

- Jede `.lean`-Datei beginnt mit `module`.
- Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions nach dem Muster von `erkundung/n2n/lean/paket-*-module.txt` und `.github/workflows/erkundung-n2n.yml`. Lege eine eigene Bauliste an. Ändere den Workflow nur, wenn es nötig ist, so knapp wie möglich, und nenne die Änderung.
- Ändere keine Datei unter `lean/`.

## Abbruchregel und Tor

Höchstens zwei Sitzungsstunden. Geht E1 nicht vollständig durch, liefere den Stand mit einer genauen Beschreibung der Lücke. Am Ende sagst du ausdrücklich, ob das Tor erreicht ist, also ob E2 baut, und wie viel Aufwand E3 bis E6 nach deiner Erfahrung noch kosten.

## Form

Bericht `erkundung/format-npm/lean/paket-stapleton/bericht.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Er enthält:
- Lesestand, Gelesenes, Dateien;
- `#print axioms` der fertigen Lemmata;
- den Bauweg;
- den Stand am Tor.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
