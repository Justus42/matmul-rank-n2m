Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Lässt sich Stapleton + 1 mit Yang + 1 bündeln, auch in Lean?

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Hintergrund

Es gibt zwei Ergebnisse vom Typ „+1 auf eine klassische allgemeine Schranke“:

- **Yang + 1** für ⟨n,2,m⟩, in Lean in der Erkundung: `erkundung/n2n/lean/paket-buendel/BundleSolution.lean`, Satz `yang_plus_one_all`. Dazu gehören `BundleStatements.lean`, `bericht.md` und die symmetrische Fassung `paket-buendel-astra/BundleSymmetric.lean`.
- **Stapleton + 1** für ⟨n,p,m⟩ mit p ≥ 3: R ≥ (n+p)m + n − 1 für n ≥ 4, p ≥ 3, m ≥ 4 und (p−1)m ≥ n−1. Bisher nur Prosa, in `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`. Gelesen haben es Opus (#1298) und Antigravity (#1303, Hydrogen); dazu gibt es eine Literaturwache. Die Teilfamilie Stapleton + 2 steht in `chatgpt-stapleton-plus-zwei.md`, gelesen von Opus (#1307).

Justus überlegt, beide Ergebnisse zusammen als eine Geschichte einzureichen. Seine Regel dafür lautet: erst Lean, dann die Einreichung.

## Fragen

1. **Gemeinsame Aussage.** Gibt es eine natürliche gemeinsame Formulierung, etwa eine Schranke für ⟨n,p,m⟩ mit p ≥ 2, die beide Sätze als Fälle enthält? Wenn nicht: Wie lassen sich zwei Sätze sauber nebeneinander stellen? Vergleiche dazu die Voraussetzungen, besonders die von `yang_plus_one_all` (4 ≤ n ≤ m) mit denen von (S+1).
2. **Beweisvergleich.** Lege die Schritte von (S+1) neben die Lemmata, die in Lean für Yang + 1 schon bewiesen sind. Welche Schritte sind dieselben oder sinngemäß dieselben? Welche sind neu? Kandidaten für Neues sind die mehrzeilige Schiefaugmentierung und alles, was p ≥ 3 braucht. Gib eine Tabelle: Schritt, Lean-Gegenstück mit Datei und Name, oder „neu“.
3. **Aufwand.** Schätze den Lean-Aufwand für (S+1) ab: neue Definitionen und Lemmata, voraussichtliche Länge und die heikelste Stelle. Lässt sich die vorhandene Infrastruktur wiederverwenden, oder braucht p ≥ 3 einen eigenen Rahmen?
4. **Stapleton + 2.** Fügt sich die Teilfamilie in dieselbe Formalisierung, oder bliebe sie Prosa?
5. **Empfehlung.** Bündeln oder nicht, und in welcher Reihenfolge?

Du darfst eine Lean-Aussage für (S+1) als Entwurf im Bericht angeben, gern auch geprüft, dass sie kompiliert. Schreibe keine Lean-Datei ins Repo.

## Form

Bericht `erkundung/format-npm/opus-buendelung-stapleton-yang.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Rechnen und Lean-Prüfläufe sind erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
