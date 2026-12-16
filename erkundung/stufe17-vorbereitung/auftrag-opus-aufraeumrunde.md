Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Aufräumrunde vor Stufe 17

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die unten genannten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`.

## Hintergrund

Stufe 17 überführt die Lean-Beweise des nächsten Palomar-Eintrags zeichengleich aus `erkundung/` in den Hauptbaum `lean/`. Was dort ankommt, soll schlank und einheitlich sein. Das Aufräumen findet deshalb **vorher** statt, in der Erkundung. Der Umfang steht in `erkundung/stufe17-protokollentwurf.md`, Nachtrag von 22:30. Er besteht aus diesen Endsätzen:

| Satz | Datei |
|---|---|
| Yang + 1, `yang_plus_one_all` | `erkundung/n2n/lean/paket-buendel/` |
| Stapleton + 1, `stapleton_plus_one_all` und `plus_one_bundle` | `erkundung/format-npm/lean/paket-stapleton/` |
| ⟨3,3,m⟩ ≥ 6m + 2 ab m = 5, `three_three_plus_one_ge_five` | ebenda, `ThreeThreeFive…` |
| ⟨4,2,5⟩ = 32 bei 2 ≠ 0, `rank_four_two_five_eq_32` | `erkundung/n2n/lean/paket-425-obergrenze/` |

⟨4,2,4⟩ = 26 ist B-034 und liegt schon im Hauptbaum.

## Ziel

1. **Bestandsaufnahme.** Bestimme den Importabschluss der Endsätze in den Paketen unter `erkundung/`. Je Datei: Zeilen, wofür sie gebraucht wird, Kopien desselben Inhalts in mehreren Paketen (besonders aus `paket-n4`), Sätze, die kein Endsatz braucht, und Namenskonflikte (etwa `kerR`/`commonKer`). Lege eine Tabelle an.
2. **Ein aufgeräumtes Paket** `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` mit Bauliste `paket-plus-eins-module.txt`:
   - nur die nötigen Dateien;
   - Kopien zusammengeführt;
   - Sätze entfernt, die kein Endsatz braucht;
   - Namen vereinheitlicht.
   
   **Die bisherigen Pakete bleiben unverändert.** Lässt sich etwas nicht ohne Risiko zusammenführen, lass es getrennt und nenne es.
3. **Eine gemeinsame Aussagen-Datei** mit allen Endsätzen, unter 300 Zeilen, dazu Lösungsdatei, Comparator-Konfiguration und Aussagen-Abgleich (pp.all, `diff`) gegen die bisherigen Aussagen-Dateien.
   - Der gemeinsame Definitionsblock ist zeichengleich mit `lean/MatMulRank/Definitions.lean`.
   - Jeder Satz nennt seinen Bereich und seine Körperbedingung.
4. **Bau in Actions.** Erweitere dafür den Workflow der Erkundungspakete um das neue Paket, nur um diesen Eintrag. Ausgaben: `SORRY-COUNT`, `AXIOM-SUMMARY`, `#print axioms` jedes Endsatzes.

Reicht die Zeit nicht, liefere 1 vollständig und 2 so weit wie möglich. Ein weiterer Lauf setzt mit derselben Datei fort.

## Regeln

- `module`-Kopf, höchstens 10 000 Zeilen je Datei.
- Kein `sorry` außer in der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome, keine fremden Bibliotheken.
- Nichts unter `lean/` ändern.
- Beweise nur umordnen und umbenennen, nicht neu führen, außer zum Zusammenführen von Kopien.
- Höchstens zwei Sitzungsstunden.

## Form

Bericht `erkundung/stufe17-vorbereitung/bericht-aufraeumrunde.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Er enthält:
- Lesestand;
- die Tabelle aus Ziel 1;
- die Zuordnung alt → neu für Dateien und Namen;
- Zeilen vorher und nachher;
- `#print axioms`;
- Actions-Lauf;
- Stand.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Ziffern und ohne Urteil.
