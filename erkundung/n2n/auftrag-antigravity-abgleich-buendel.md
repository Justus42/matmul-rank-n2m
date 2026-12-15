Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): zweiter Aussagen-Abgleich für Yang + 1

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit.

## Lies nur

- `erkundung/n2n/lean/paket-buendel/BundleStatements.lean`
- `erkundung/n2n/lean/paket-buendel-astra/BundleSymmetric.lean`
- `lean/MatMulRank/Definitions.lean`

## Eine Frage

Sagen die beiden Sätze `yang_plus_one_all` und `yang_plus_one_symmetric` genau Folgendes, und nichts Schwächeres?

- `yang_plus_one_all`: Für jeden Körper K und alle 4 ≤ n ≤ m gilt R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2.
- `yang_plus_one_symmetric` (in Lean als n·m + n + m + max(n,m) ≤ R + 2): Für jeden Körper K und alle n, m ≥ 4 gilt R_K(⟨n,2,m⟩) ≥ (a+2)b + a − 2 mit a = min(n,m), b = max(n,m). Prüfe auch, dass beide Schreibweisen gleich sind.

Prüfe dabei: Format und Reihenfolge der Faktoren in `BilinearAlgorithm`, die Definition von `tensorRank` (keine leere Lesart), natürliche Subtraktion, Körperbedingungen. Rechne für (n,m) = (4,4), (4,5), (5,4), (6,9) die Zahlen beider Sätze aus.

## Abbruchregel

Ein Durchgang. Kein Lean-Build.

## Form

Schreibe die Datei `erkundung/n2n/antigravity-abgleich-buendel.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main` (Titel ohne Urteil). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst: bestanden / nicht bestanden, mit Begründung. Keine anderen Dateien ändern.
