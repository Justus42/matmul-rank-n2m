Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „quadrat“, Etappe 1: Gleichheitsschluss und Lemma V

Gegenstand ist der Bauplan `erkundung/n2n/claude/lean-bauplan.md`, §3.1 und §3.2. Er gehört zum Beweisvorschlag `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, im Folgenden „die Prosa“.

**Lesestand.** `main` auf Commit `3ed6d7b`. Gelesen habe ich `CLAUDE.md`, die Prosa, den Bauplan und die dort genannten Lean-Dateien unter `lean/YangBounds/`. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Gebaut sind zwei Lean-Dateien, ohne `sorry`. Jeder Satz hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab.

| Datei | Inhalt | Zeilen |
|---|---|---:|
| `SquareEquality.lean` | `arith_square`: die Rechnung von Prosa §1.4 in ℕ; `exists_common_kernel`: gemeinsamer Kernvektor von F_1, …, F_d (Prosa (6)) | 104 |
| `SquareSymm.lean` | `IsSymmSq`; `isSymmSq_of_common_kernel` (Lemma V′ für n = d + 1, Prosa §2.1); `isSymmSq_of_length` | 162 |

**Hauptsatz der Etappe.** Jede normalisierte Zerlegung von ⟨n,2,n⟩ mit n = d + 1 ≥ 5 und Länge r ≤ n² + 3n − 3 ist symmetrisch. Dabei ist K ein beliebiger Körper, und normalisiert heißt (N1) und (N2):

```lean
theorem isSymmSq_of_length {K : Type u} [Field K] {d r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) (h1 : SN1 alg) (h2 : SN2 alg) (hd : 4 ≤ d)
    (hr : r + 3 ≤ (d + 1) * (d + 1) + 3 * (d + 1)) : IsSymmSq alg
```

`IsSymmSq alg` bedeutet: Es gibt einen Automorphismus e von K^{d+1} und Skalare μ_t mit β_t(emb (e y)) = μ_t · (a_t · y). Das ist (S) der Prosa mit E = e.

**Benutzte Sätze.** Alle stammen unverändert aus `lean/YangBounds/`:
- `ineq1` (Yangs Gl. (1)), `finrank_Kbar`, `lemma8'`, `lemma14` und `exists_isGreatest_rkComb` aus `YangN4Haupt`;
- `lemma13Prime` mit `e = d − 2`, `sDim` und `exists_common_kernel_of_sDim_eq_zero` aus `Lemma13Prime`.

`YangN4Lemma13` und `YangN4Haupt` definieren `skewExt` und `sumMap` jeweils für sich. Die Brücke zwischen beiden geht wie in `SatzA444` per Definitionsgleichheit durch. `lean/` ist unverändert.

## Abweichungen von der Prosa

1. **l ≥ d statt l ≥ ρ.** Die Prosa schließt die Abschätzung mit l ≥ ρ. Hier steht an dieser Stelle Lemma 8′ (l ≥ d), wie in `YangN4Haupt.arith_ge5`. Mit d = e + 4, ρ = d + a und l = d + b liefert die Rechnung 4a + 2s ≤ 0, also s = 0 und ρ = d. Für n ≥ 5 ist das Ergebnis dasselbe.
2. **Ohne Yangs Satz 2.** Verlangt wird nur r ≤ n² + 3n − 3, nicht r = n² + 3n − 3. Der Fall r < n² + 3n − 3 ist in derselben Rechnung widersprüchlich. Das hatte der Nachtrag zur Gegenlesung (§1.6) schon bemerkt.
3. **μ_t ≠ 0 nicht bewiesen.** Die Prosa zeigt zusätzlich μ_t ≠ 0, also vollen Träger von b(y_*). Das wird nicht bewiesen und nicht gebraucht: `IsSymmSq` lässt μ_t = 0 zu, wie `SatzB444.IsSymm`, und der Satz-C-Kern der Etappe 2 wird μ_t = 0 zulassen, wie `SatzC444Kern.satzC_kern`.
4. **Generischer Punkt statt K(z)** (vom Begleitchat freigegeben). Die Sätze dieser Etappe gelten über jedem Körper für jede Zerlegung mit (N1) und (N2). Angewendet werden sie in Etappe 3 auf die generische Normalform über dem Funktionenkörper in den (d+1)² + 4 Einträgen von S und T. Die Ableitung ist dort ∂/∂T₀₁. Die Prosa nimmt stattdessen K(z) mit p = (1, z) und d/dz. Den algebraischen Abschluss braucht das Paket nicht.

## Bau

**Lokal.**
- Lean `v4.36.0` laut `lean/lean-toolchain`. elan und die Toolchain kamen direkt aus den GitHub-Releases, weil der elan-Installer einen gesperrten Host anfragt. Den Mathlib-Cache lieferte `lake exe cache get`.
- `lake build YangBounds.SquareEquality YangBounds.SquareSymm` lief erfolgreich, ohne Warnung in den beiden Dateien.
- Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` lokal nachgespielt: `stage`, `sorry-check`, `gen-axioms`, `axiom-report`. Ergebnis: `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=21|nonstandard=0`.
- Die Dateien waren dafür nur zeitweise nach `lean/YangBounds/` kopiert und sind wieder entfernt.

**Actions.** Der neue Workflow `.github/workflows/erkundung-n2n.yml` ist eine Kopie von `erkundung-pakete.yml`. Geändert sind nur die Auslösepfade (`erkundung/n2n/lean/paket-quadrat-module.txt`, `erkundung/n2n/lean/paket-quadrat/**`, die Workflow-Datei selbst und das gemeinsame Skript) und `MODULE_LIST`. Die Modulliste ist `erkundung/n2n/lean/paket-quadrat-module.txt`.

**Hinweis zum Workflow.** Weil nur Pfade und Modulliste geändert sind, tragen beide Workflows denselben Anzeigenamen und dieselbe `concurrency`-Gruppe. Ein Push, der beide Pfadmengen zugleich berührt, könnte deshalb einen der beiden Läufe abbrechen. Ändern sollte das nur jemand mit Freigabe.

## Nächste Etappe

Etappe 2 ist `SquareKern.lean`: `satzC_kern` auf `Fin (d + 1)` verallgemeinert, mit dem Zähllemma `2 · #{i ≤ j} = n(n+1)`, nach Bauplan §3.3. Der Teil von Etappe 3 bis `genSN2Sq` hängt nicht davon ab.
