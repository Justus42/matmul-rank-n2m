Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): ⟨3,3,m⟩ ≥ 6m + 2 in Lean (Erkundung), Etappe 4b: Dichotomie und Endsatz ab m = 5

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die unten genannten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`.

## Stand

In `erkundung/format-npm/lean/paket-stapleton/` baut ohne `sorry` der Satz `three_three_rank_ge_five_of_dichotomy`: 6m + 2 ≤ R_K(⟨3,3,m⟩) für m ≥ 5, unter der Voraussetzung `RowsDichotomy K` (#1419, Bericht `bericht-333.md`, Abschnitt „Etappe 4“, besonders E4.2 und E4.5). Prosa: `erkundung/codex-astra-333-m5-m6.md` §3.1–3.2, Gegenlesung `erkundung/antigravity-gegenlesung-333-m5-m6.md` §3.

## Ziel

1. **Formulierung prüfen.** Trifft `RowsDichotomy` genau das, was Astra §3.1–3.2 liefert? Prüfe besonders die Fälle Gᵢ = 0 für alle i und D_{r'}|sl = 0. Ist die Formulierung zu stark, darfst du sie in einer neuen Datei abschwächen und `rowBoundOne_of_dichotomy` entsprechend neu beweisen.
2. **`RowsDichotomy K` beweisen.** Der Weg nach E4.5:
   - der gemeinsame Polynomvektor G über K[z₁, z₂] mit Gᵢ = fᵢ G;
   - die ggT-Kürzung im faktoriellen Ring und Q₀ aus den Koeffizienten von G;
   - Grad 0 ist unmöglich, bei Grad 1 gilt dim Q₀ ≤ 3, bei Grad 2 sind die Faktoren konstant.
   
   Ein anderer Weg in Lean ist erlaubt, wenn er kürzer ist.
3. **Endsatz** in einer neuen Aussagen-Datei und einer neuen Lösungsdatei, mit eigener Comparator-Konfiguration, nach dem Muster von Etappe 3:

   ```lean
   theorem three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) :
       6 * m + 2 ≤ tensorRank K 3 3 m
   ```

   Dazu gehört ein Aussagen-Abgleich wie in E3.2 (pp.all, `diff`).

Reicht die Zeit nicht, liefere in dieser Reihenfolge und berichte den Stand. Lässt sich ein Teil von Ziel 2 abtrennen, lege ihn als eigenen Satz mit Voraussetzung ab, damit ein weiterer Lauf dort fortsetzen kann.

## Regeln

- Neue Dateien `ThreeThree…lean` im Paket, angehängt an die Bauliste.
- Fertige Dateien nur ergänzen.
- `module`-Kopf, höchstens 10 000 Zeilen je Datei.
- Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions.
- Nichts unter `lean/` ändern.
- Keine fremden Bibliotheken.
- Höchstens zwei Sitzungsstunden. Ein weiterer Lauf setzt mit derselben Datei fort.

## Form

Ergänze `bericht-333.md` um einen Abschnitt „Etappe 4b“ mit:
- Lesestand;
- neuen Dateien;
- `#print axioms` des Endsatzes;
- Actions-Lauf;
- Stand;
- Hinweisen für die Portierung.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Ziffern und ohne Urteil.
