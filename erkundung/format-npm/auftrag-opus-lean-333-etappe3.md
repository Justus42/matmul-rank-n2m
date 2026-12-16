Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): ⟨3,3,m⟩ ≥ 6m + 2 in Lean (Erkundung), Etappe 3: Zusammensetzen und Endsatz

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Stand

Im Paket `erkundung/format-npm/lean/paket-stapleton/` bauen ohne `sorry`:
- **Etappe 1:** `ThreeThreeChain`, `ThreeThreeBalance`, `ThreeThreeHalf`, `ThreeThreeClosure` mit Bericht `bericht-333.md`. Darin stehen Kette, (MAC2), Bilanz und (AS), dazu die Hälfte g ≤ 2 (`gen_half_g_le_two'`) und `gen_e_one_g_mem` (e = 1 ⇒ g ∈ {3, 4}).
- **Etappe 2 Teil A:** `ThreeThreeLemmaA` mit Bericht `bericht-333-teil-a.md`, Lemma A abstrakt.
- **Etappe 2 Teil B:** `ThreeThreeLemmaB` mit Bericht `bericht-333-teil-b.md`, Lemma B abstrakt, mit der Hypothese `hgen`.

Lies zuerst die drei Berichte, besonders die Abschnitte „Was Etappe 3 zum Anschluss braucht“ und §7 von `bericht-333.md`. Die Prosa steht in `erkundung/fable-333-plus-eins.md` §§5–6.

## Ziel

1. **Lemma A anbinden.** Die Zerlegung über K und ihre Skalarerweiterung nach `GField K 2 2`, also `WdualL` über K und über F mit `e = Matrix.map · (algebraMap K F)`. Dazu q, x₀ und L = `Dv alg_F`. Die Invarianz 𝒜L = L folgt aus der Bilanz bei ε₂ = 0, die Inklusion S₀ ⊗ F ⊆ S aus (N). Bericht Teil A, Punkte 1–5.
2. **Lemma B anbinden.** π mit Kern S₀ und die Hypothese `hgen` am generischen Punkt (rk ≤ t₀ = 2m + l − 2 dim S₀), auf einem der zwei Wege aus Bericht Teil B, Punkt 2. Dazu der Abgleich `Lmap`/`Bmap` mit `avec`/`bvec`.
3. **Die Hälfte g ∈ {3, 4}, e = 1**, nach Fable §6.2, mit `omega` nach Fallunterscheidung.
4. **Endsatz** in einer Aussagen-Datei und einer Lösungsdatei, nach dem Muster von `PlusOneStatements`/`PlusOneSolution`:

   ```lean
   theorem three_three_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 7 ≤ m) :
       6 * m + 2 ≤ tensorRank K 3 3 m
   ```

   Den Satz bekommst du so: von einer beliebigen Zerlegung über K zum generischen Punkt, mit den Mustern aus `PlusOneLast`/`PlusOneEnd` (`removeZeroAlpha`, Auffüllen, Brücke `tensorRank_eq_yangBounds`). Dazu gehört die Comparator-Konfiguration. Prüfe, ob die Normalform ohne `3 ≤ d` auskommt.

Reicht die Zeit nicht für alles, liefere in dieser Reihenfolge und berichte den Stand.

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

Ergänze `bericht-333.md` um einen Abschnitt „Etappe 3“ mit:
- Lesestand;
- neuen Dateien;
- `#print axioms` des Endsatzes;
- Actions-Lauf;
- Stand;
- Hinweisen für die Portierung in den Hauptbaum.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
