Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Aussagen-Abgleich für den Bündelsatz Yang + 1 (m ≥ n ≥ 4)

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, nur lesen). Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn.

## Lies

- `erkundung/n2n/lean/paket-buendel/BundleStatements.lean` (Aussagen-Datei, Satz `yang_plus_one_all`)
- `erkundung/n2n/lean/paket-buendel/BundleSolution.lean` und `erkundung/n2n/lean/paket-buendel/bericht.md`
- `lean/MatMulRank/Definitions.lean` (Definitionsblock)
- `erkundung/n2n/chatgpt-aussagenabgleich-rechteck.md` (dein Abgleich für das Rechteck, als Vorbild)
- Yang, arXiv:2609.14393v3, Satz 2 (Form der Schranke und Bereich)

## Ziel (eines)

Drückt `yang_plus_one_all` genau aus: „Für jeden Körper K und alle natürlichen Zahlen n, m mit 4 ≤ n ≤ m gilt R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2, also Yangs Satz 2 plus eins in seinem ganzen Bereich“?

Zwei Teilfragen:

1. **Definitionen:** Ist der Definitionsblock in `BundleStatements.lean` zeichengleich mit `lean/MatMulRank/Definitions.lean`? Misst `tensorRank` den gewöhnlichen Tensorrang (Format, Reihenfolge der Faktoren, Körper beliebig)? Gibt es eine leere Lesart (etwa sInf der leeren Menge, natürliche Subtraktion in n − 2)?
2. **Bereich:** Deckt 4 ≤ n ≤ m genau Yangs Bereich ab? Was gilt für m < n, und wie wäre der Satz dafür zu formulieren? Stimmt die Zahl mit Yangs Satz 2 plus eins überein?

## Abbruchregel

Ein Durchgang. Kein Lean-Build. Liefere bei Unklarheit den Punkt, an dem es hängt.

## Form

Markdown-Datei `chatgpt-aussagenabgleich-buendel.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst, jeder Absatz markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
