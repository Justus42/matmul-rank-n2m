Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): ⟨3,3,m⟩ ≥ 6m + 2 in Lean (Erkundung), Etappe 4: m = 5 und m = 6

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Stand

Im Paket `erkundung/format-npm/lean/paket-stapleton/` baut ohne `sorry` der Endsatz `MatMulRank.three_three_plus_one`: 6m + 2 ≤ R_K(⟨3,3,m⟩) für m ≥ 7 über jedem Körper (#1409, Etappen 1 bis 3, Bericht `bericht-333.md`).

Die Fälle m = 5 und m = 6 hat Astra in Prosa geschlossen (`erkundung/codex-astra-333-m5-m6.md`). Neon hat gegengelesen, alle vier Punkte tragen (`erkundung/antigravity-gegenlesung-333-m5-m6.md`). Neu sind dort zwei Schritte:
- **§2:** Gleichheit im höheren Abschluss. Ist dim J = C(k+3, 2), so gilt dim C_k ≤ 1. Das schließt bei m = 5 und g = 2 die Kette (6, 4, 2, 0) aus.
- **§3:** projizierte Zeilen bei t₀ = 1. Es gilt dim Q ≤ m + 2 für Q = (X ⊗ Y)*/S₀. Das schließt die drei Zeilen mit g = 3 aus.

Nach Astra §1 und Neon Punkt 1 braucht der Schluss die Zeilenraumbarriere (Z) nicht, weil §3 auch h = 3 erfasst.

## Ziel

1. **Profilrechnung für m ∈ {5, 6}** aus Astra §1 mit den vorhandenen Sätzen (Kette, (MAC2), (AS), `balance_rigid`, `gen_e_one_g_mem`, `l_le`). Prüfe, welche Voraussetzungen `m ≥ 6` oder `m ≥ 7` in den vorhandenen Sätzen wirklich gebraucht werden, besonders in `lemmaA_33_of_alg` und `gen_no_short_decomp`.
2. **Astra §2** (g = 2, m = 5) als Satz über C_k, angebunden an `ThreeThreeClosure`.
3. **Astra §3** (g = 3, t₀ = 1, dim Q ≤ m + 2), angebunden an Lemma A, `piQ` und die projizierte Brent-Gleichung aus `ThreeThreeLinkC`.
4. **Endsatz** in einer neuen Aussagen-Datei und einer neuen Lösungsdatei, mit eigener Comparator-Konfiguration:

   ```lean
   theorem three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) :
       6 * m + 2 ≤ tensorRank K 3 3 m
   ```

   Für m ≥ 7 genügt der vorhandene Satz. Die Dateien aus Etappe 3 bleiben unverändert.

Den Weg in Lean wählst du selbst. Lässt sich ein Prosa-Schritt nicht wörtlich übertragen, beschreibe die Abweichung im Bericht.

Reicht die Zeit nicht für alles, liefere in dieser Reihenfolge: 2, 3, 1, 4. Berichte den Stand.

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

Ergänze `bericht-333.md` um einen Abschnitt „Etappe 4“ mit:
- Lesestand;
- neuen Dateien;
- `#print axioms` des Endsatzes;
- Actions-Lauf;
- Stand;
- Hinweisen für die Portierung.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
