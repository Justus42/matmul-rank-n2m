Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „rechteck“, Etappe 1: Bauplan, Aussagen-Datei und Bau

Gegenstand ist der Beweisvorschlag `erkundung/n2n/chatgpt-rechteck-dreierkette.md`, im Folgenden „die Prosa“, mit der Gegenlesung `erkundung/n2n/claude/nachtrag-rechteck-dreierkette.md`. Das Ziel ist der Satz

```lean
theorem rectangle_rank_ge (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m
```

**Lesestand.** `main` auf Commit `1a97673`. Gelesen habe ich:
- `CLAUDE.md`, die Prosa und die Gegenlesung;
- `erkundung/n2n/lean/paket-quadrat/` (alle `.lean`-Dateien und die Berichte der Etappen 1 bis 4), `erkundung/n2n/lean/paket-quadrat-module.txt`, `erkundung/n2n/claude/lean-bauplan.md` und `.github/workflows/erkundung-n2n.yml`.

Zum Nachschlagen von Namen und Signaturen habe ich außerdem gelesen:
- unter `lean/YangBounds/`: `YangN4Haupt.lean` (Signaturen, `exists_coords`, `lemma14`), `Lemma13Prime.lean`, `SatzC444Kern.lean` (`IsDeriv`) und `Basic.lean`;
- `YangN3Teil2.lean` (`outer`, `removeZeroAlpha`) und `Statements.lean` (`yang_theorem_two`);
- `lean/MatMulRank/Definitions.lean` für den Definitionsblock;
- `.github/scripts/erkundung_pakete.py`.

Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md`, `LOG.md` und die Lesenotizen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Der Bauplan ist kleiner ausgefallen als befürchtet. Die ganze Kette baut schon in dieser Etappe. Lokal habe ich die Schritte des Workflows mit `.github/scripts/erkundung_pakete.py` nachgespielt:
- Bau erfolgreich, ohne Warnung in den Paketdateien;
- `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=180|nonstandard=0`. Darin sind die fünf mitgebauten Dateien aus `paket-quadrat` enthalten.

Die Aussagen-Datei hat genau die vier erwarteten `sorry`, sonst keine. **Offene Lemmata mit `sorry` gibt es keine.** In Actions ist das Paket noch nicht gelaufen. Der Lauf kommt mit dem Pull Request.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `RectEquality.lean` | 121 | Gleichheitsschluss, gemeinsamer Kern mit dim N ≥ m − n + 1 (Prosa §1, (1)–(5)) |
| `RectChain.lean` | 206 | Kettenlemma: Existenz, Unabhängigkeit, Quadrikenrelation (Prosa §3.3, (13)) |
| `RectKern.lean` | 179 | (D) mit m Spalten, Rückkehridentität (R), Schluss (14) (Prosa §3.1, §3.4) |
| `RectFamily.lean` | 322 | Familie E_y, (SN), Verkürzung (9), `HasChain`, `hasChain_of_length` (Prosa §2, §3.2) |
| `RectGeneric.lean` | 311 | generischer Punkt mit m Spalten, (N1), (N2), `not_hasChain_genAlgR` |
| `RectEnd.lean` | 127 | Endschluss, Fall m = n über `paket-quadrat`, Abgleich mit dem Quadratsatz |
| `RectStatements.lean` | 124 | Aussagen-Datei, nur Mathlib-Importe, Beweise `sorry` |
| `RectSolution.lean` | 72 | Lösungsdatei zu `RectStatements.lean` |

## 1. Bauplan: was übernommen, was verallgemeinert, was neu ist

### 1.1 Unverändert übernommen

Die folgenden Sätze aus `lean/YangBounds/` sind schon für beliebiges m formuliert. Das Paket benutzt sie wörtlich.

| Prosa | Lean | Quelle |
|---|---|---|
| Gl. (1) | `ineq1`, `finrank_Kbar` | `YangN4Haupt` |
| Lemma 8′, Lemma 14 (m ≥ d) | `lemma8'`, `lemma14` | `YangN4Haupt` |
| Sternabschätzung (3) | `lemma13Prime` mit e = d − 2, `sDim` | `Lemma13Prime` |
| Koordinatenwahl für Lemma 14 und für (9) | `exists_coords`, `coordZero` | `YangN4Haupt` |
| Ableitungskalkül | `IsDeriv`, `IsDeriv.form_outer`, `map_dotProduct` | `SatzC444Kern` |
| Funktionenkörper, S, T, p, v, ∂/∂T₀₁ | `GField`, `Sg`, `Tg`, `prow`, `vT`, `Dg`, `isDeriv_Dg`, `Dg_xg` | `paket-quadrat/SquareGeneric` |
| Fall m = n | `Square.square_bound_algorithm` | `paket-quadrat/SquareEnd` |

Die Teile von `SquareGeneric` ohne Spaltenzahl werden importiert, nicht kopiert. Das Rechteckpaket hängt deshalb von fünf Dateien aus `paket-quadrat` ab. Die Modulliste nennt sie mit; geändert werden sie nicht.

### 1.2 Verallgemeinert (Spaltenzahl m statt n)

| Prosa | Quadrat | Rechteck | Änderung |
|---|---|---|---|
| §1.3 Gleichheitsschluss | `arith_square` | `arith_rect` | dim Q ≤ m + d − 2 statt 2d − 1; nach Einsetzen bleibt dieselbe Ungleichung d·a + 2s + (d−4)·b ≤ 0 |
| (5) gemeinsamer Kern | `exists_common_kernel` (ein Vektor) | `exists_common_kernel_rect` (Unterraum N, dim N + d ≥ m) | ker G statt eines Vektors; die Prosa fordert dim N = m − n + 1, gebraucht wird nur ≥ |
| (6), (S_y) | `isSymmSq_of_common_kernel` (Automorphismus) | `exists_family`, `family_injective` | E_y ist nur injektiv, kein Endomorphismus; `LinearEquiv.ofInjectiveEndo` fällt weg |
| (SN) | `psi_nonsing_sq` | `psi_nonsing_R` | m statt d + 1 |
| (D) | `Square.identD` | `identD_rect` | m statt d + 1 |
| generischer Punkt | `genAlgSq`, `genSN1Sq`, `genInj`, `genSN2Sq` | `genAlgR`, `genSN1R`, `genInjR`, `genSN2R` | Fin m auf der Seite des zweiten Faktors; der Minor in `genInjR` bleibt n × n |

### 1.3 Neu

| Prosa | Lean | Datei |
|---|---|---|
| (9) Verkürzung auf zwei Kerndimensionen | `ySub`, `finrank_ySub_ge`, `exists_truncation` | `RectFamily` |
| (11) enges Paar | `hdim` im Beweis von `hasChain_of_pair` | `RectFamily` |
| §3.3 Kettenlemma | `exists_chain`, `chain_pair_false`, `chain_linearIndependent` | `RectChain` |
| (13) Quadrikenrelation | `chain_quadric` | `RectChain` |
| (R) für beliebige x, x′ | `polar_return` | `RectKern` |
| (14) Schluss | `satzR_kern` | `RectKern` |
| Zusammenbau | `HasChain`, `hasChain_of_pair`, `hasChain_of_length`, `not_hasChain_genAlgR` | `RectFamily`, `RectGeneric` |

### 1.4 Schätzung und Ergebnis

Vor dem Bau hatte ich etwa 1 300 Zeilen in drei Etappen geschätzt:
- Etappe 1: Gleichheit, Kettenlemma, (R) und (14);
- Etappe 2: Familie, Verkürzung und generischer Punkt;
- Etappe 3: Endschluss und Aussagen.

Gebaut sind 1 338 Zeilen Lean in einer Etappe; mit der Aussagen-Datei sind es 1 462. Zwei Vereinfachungen haben das möglich gemacht (Abschnitt 3, Punkte 1 und 3):
- Das Kettenlemma braucht weder den gemeinsamen Träger S_* noch ein generisches y₀.
- (R) braucht keine bilineare Fortsetzung über eine Basis.

## 2. Der Beweisgang in Lean

Gegeben ist eine Zerlegung `alg` von ⟨d+1,2,m⟩ über einem Körper K, mit d ≥ 4, m ≥ d + 2 und r + 3 ≤ (d+3)m + (d+1), also r ≤ (n+2)m + n − 3. Daraus folgt ein Widerspruch:

1. `removeZeroAlpha` streicht alle Terme mit α_t = 0.
2. `genAlgR` ist die generische Normalform über `GField K d`. Dort gelten (N1) nach `genSN1R` und (N2) nach `genSN2R`.
3. `exists_common_kernel_rect` liefert N mit dim N ≥ m − d ≥ 2, auf dem F_1, …, F_d verschwinden.
4. `exists_truncation` liefert Z mit:
   - dim(N ∩ Y_Z) ≥ 2;
   - dim Y_Z + dim N ≤ m + 2, also dim Y_Z ≤ d + 2 = n + 1;
   - dabei ist Y_Z = {y : b_t(y) = 0 für t ∈ Z}.
5. Wähle y₀ ≠ 0 und y₁ ∉ K·y₀ in N ∩ Y_Z. `exists_family` gibt E₀ und E₁ mit a_{t,0} b_t(E_i u) = a_t(u) b_t(y_i). Die Bilder von E₀ und E₁ liegen in Y_Z. Daraus folgt dim(E₀X + E₁X) ≤ n + 1, das ist (11).
6. Aus `exists_chain` folgen ξ₀ ≠ 0, ξ₁, ξ₂ mit E₁ξ₀ = E₀ξ₁ und E₁ξ₁ = E₀ξ₂. In Koordinaten heißt das b_t(y₁) a_t(ξ₀) = b_t(y₀) a_t(ξ₁), und ebenso für das nächste Glied.
7. Die Kette ist unabhängig (`chain_linearIndependent`). Die Voraussetzungen sind (SN) für y₀ und für y₁ − κy₀, das ist (12). Mit μ_t = b_t(y₀)/a_{t,0} gilt μ_t (a_t(ξ₀) a_t(ξ₂) − a_t(ξ₁)²) = 0 nach `chain_quadric`.
8. `satzR_kern` am generischen Punkt (`not_hasChain_genAlgR`) gibt den Widerspruch. Dort ist D = ∂/∂T₀₁, p = (T₀₀, T₀₁) und v = T⁻¹e₁.

Für m = n gilt die Schranke nach `Square.square_bound_algorithm`. Arithmetisch ist (n+2)·n + n − 2 = n² + 3n − 2. Mit `le_tensorRank_iff` folgt `rectangle_rank_ge`.

## 3. Abweichungen von der Prosa

1. **Kein gemeinsamer Träger S_\*, kein generisches y₀, keine Spektralprojektionen.** Die Prosa setzt M = diag(b(y₁)/b(y₀)) auf S_* und schließt mit Spektralprojektionen. `chain_linearIndependent` arbeitet dagegen mit den Gewichten l₀ = b(y₀) und l₁ = b(y₁) in allen Koordinaten:
   - Eine Abhängigkeit ξ₂ = αξ₀ + βξ₁ ergibt c₀(l₁² − βl₀l₁ − αl₀²) = 0 in jeder Koordinate.
   - Hat x² − βx − α eine Nullstelle κ in F, dann ist ξ₁ − (β − κ)ξ₀ ein Eigenvektor zu κ. Das widerspricht (12), und dann auch ξ₁ ∈ Fξ₀.
   - Sonst ist l₀ ⊙ a(ξ₀) = 0, und das widerspricht (SN).
   - Koordinaten mit l₀ = 0 brauchen keine Sonderbehandlung, denn dort geben die Kettenrelationen schon l₁c₀ = l₁c₁ = 0.

   Gebraucht wird nur, dass F ein Körper ist. Algebraischer Abschluss, verschiedene Diagonaleinträge und Unendlichkeit von F für die Wahl von y₀ sind nicht nötig.
2. **Existenz der Kette durch eine Zählung.** Die Prosa zählt 𝒞₂ ⊆ 𝒞₁ ⊆ 𝒞 mit je höchstens Kodimension 1. `exists_chain` nimmt stattdessen den Kern von (x₀, x₁, x₂) ↦ (E₁x₀ − E₀x₁, E₁x₁ − E₀x₂):
   - Das Bild liegt in S × S mit S = E₀X + E₁X.
   - Der Kern hat deshalb Dimension mindestens 3n − 2(n+1) = n − 2 ≥ 1.
   - Aus x₀ = 0 folgt x = 0, weil E₀ injektiv ist.
3. **(R) direkt für beliebige Vektoren.** Die Prosa leitet (R) für konstante Basisvektoren her und setzt bilinear fort. `polar_return` gilt gleich für beliebige x, x′. Die Ableitung von x hebt sich mit β_t(v (E Dx)ᵀ) = μ_t α_t((Dx) pᵀ) aus (S) weg.
4. **(14) über Unabhängigkeit statt über eine Linearform ℓ.** Spalte j von (14) ist die lineare Relation (Eξ₂)_j ξ₀ − 2(Eξ₁)_j ξ₁ + (Eξ₀)_j ξ₂ = 0. Daraus folgt Eξ₂ = 0, also ξ₂ = 0, ein Widerspruch zur Unabhängigkeit. Durch 2 wird nicht geteilt, und die Charakteristik spielt keine Rolle.
5. **μ_t = 0.** Dann ist Dμ_t = D0 = 0. `satzR_kern` braucht keine Voraussetzung `hb` wie `satzC_kern_sq`. Deshalb wird `beta_eq_zero_of_vT` nicht verallgemeinert.
6. **Generischer Punkt statt K(z)**, wie im Quadratpaket (dort vom Begleitchat freigegeben). Gerechnet wird über dem Funktionenkörper in den Einträgen von S und T mit D = ∂/∂T₀₁. Die Prosa nimmt K(z) mit p = (1, z) und d/dz.
7. **Ohne Yangs Satz 2.** Verlangt wird r ≤ (n+2)m + n − 3, nicht Gleichheit. Kürzere Längen sind in derselben Rechnung widersprüchlich.
8. **m = n über das Quadratpaket**, wie in Prosa §5 vorgesehen: Für m = n ist s = 1, und der Zweierkern fehlt.

## 4. Aussagen-Datei und Abgleich mit dem Quadratfall

`RectStatements.lean` folgt dem Muster von `SquareStatements.lean`:
- Sie importiert nur Mathlib, mit genau den Importen von `lean/MatMulRank/Definitions.lean`.
- Ihr Block zwischen `-- BEGIN SHARED DEFINITIONS` und `-- END SHARED DEFINITIONS` ist per Skript aus `SquareStatements.lean` übernommen und gegen `Definitions.lean` geprüft (zeichengleich).

| Satz | Aussage |
|---|---|
| `rectangle_rank_ge` | `(n + 2) * m + n - 2 ≤ tensorRank K n 2 m` für `5 ≤ n`, `n ≤ m` |
| `rectangle_rank_ge_algorithm` | jedes `alg : BilinearAlgorithm K n 2 m r` hat `(n + 2) * m + n - 2 ≤ r` |
| `rectangle_yang_plus_one` | `(n + 2) * m + (n - 3) + 1 ≤ tensorRank K n 2 m` |
| `rectangle_square_case` | `n * n + 3 * n - 2 ≤ tensorRank K n 2 n` für `5 ≤ n` |

**Abgleich mit `square_rank_ge`.**
- `rectangle_square_case` hat denselben Typ wie `square_rank_ge` aus `SquareStatements.lean`. Die Ausgaben mit `pp.all` sind gleich (je 10 Zeilen, Vergleich per Skript).
- In der Lösungsdatei wird `rectangle_square_case` aus `rectangle_rank_ge` mit m = n bewiesen, nicht aus dem Quadratpaket.
- In `RectEnd.lean` prüft `rectangle_square_case_eq : @rectangle_square_case = @Square.square_rank_ge_of_five_le := rfl`, dass die Rechteckaussage bei m = n Zeichen für Zeichen der Quadrataussage entspricht. `rfl` geht nur durch, wenn beide Typen übereinstimmen.

**Abgleich zwischen Aussagen- und Lösungsdatei** (lokal, Comparator ist nicht gelaufen):
1. **Text.** Beide Dateien deklarieren dieselben vier Namen, und die Satzköpfe von `theorem` bis `:=` sind gleich (normalisierte Leerzeichen).
2. **Ausgearbeitete Typen.** Zwei getrennte Dateien importieren je `RectStatements` oder `RectSolution` und geben mit `pp.all` die vier Sätze sowie `BilinearAlgorithm` und `tensorRank` aus. Die beiden Ausgaben (je 430 Zeilen) sind nach `diff` gleich.

`RectStatements.lean` steht absichtlich nicht in der Modulliste, aus demselben Grund wie `SquareStatements.lean`: Sie enthält `sorry` und deklariert dieselben Namen wie die Lösungsdatei. Lokal baut sie mit genau den vier erwarteten `sorry`-Warnungen.

## 5. Offene Lemmata

Keine. Kein Lemma des Pakets enthält `sorry`, und auch im Endsatz ist keines versteckt. `sorry` steht nur in den vier Sätzen der Aussagen-Datei, so wie es das Muster verlangt.

## 6. Modulliste und Workflow

- **Modulliste.** `erkundung/n2n/lean/paket-rechteck-module.txt` ist neu. Sie nennt zuerst die fünf Abhängigkeiten aus `paket-quadrat` (`SquareEquality`, `SquareSymm`, `SquareKern`, `SquareGeneric`, `SquareEnd`), dann die sieben Rechteckdateien ohne die Aussagen-Datei.
- **Workflow (benannt, wie der Auftrag verlangt).** `.github/workflows/erkundung-n2n.yml` las bisher eine fest eingestellte Modulliste und löste nur auf Pfade von `paket-quadrat` aus. Damit das Paket wie `paket-quadrat` in Actions baut, habe ich drei Dinge geändert:
  - eine Matrix `package: [paket-quadrat, paket-rechteck]` mit `fail-fast: false`;
  - `MODULE_LIST: erkundung/n2n/lean/${{ matrix.package }}-module.txt`;
  - die Pfade von `paket-rechteck` als Auslöser, außerdem den Jobnamen und den Kopfkommentar. Der Kommentar nannte vorher noch `paket-a9`.

  Die Schritte selbst und das Skript sind unverändert. `paket-quadrat` baut weiter mit seiner eigenen Liste.
- **Erste Zeile.** Die Lean-Dateien beginnen mit der Kommentarzeile `-- Außerhalb der Stufen, ungeprüft, kein Status.` vor `module`, die Modulliste mit derselben Zeile als `#`-Kommentar. Lean und das Skript nehmen beides an. Der Rest des Lean-Codes ist englisch.

## 7. Bau

**Toolchain.** Lean `v4.36.0` laut `lean/lean-toolchain`:
- elan und die Toolchain kamen aus den GitHub-Releases, weil `release.lean-lang.org` gesperrt ist;
- den Mathlib-Cache lieferte `lake exe cache get`.

**Lokaler Ablauf.** Ich habe die Workflow-Schritte mit `.github/scripts/erkundung_pakete.py` und der neuen Liste nachgespielt: `stage`, `lake build` der zwölf Module, `sorry-check`, `gen-axioms` und `axiom-report`. Die Ergebnisse stehen in der Kurzfassung. Danach habe ich die Kopien unter `lean/YangBounds/` wieder entfernt; `lean/` ist unverändert. `stage` mit `paket-quadrat-module.txt` läuft ebenfalls durch.

**Axiome.** Jeder Satz der Rechteckdateien hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab; `chain_pair_false` braucht nicht einmal `Classical.choice`. Das gilt auch für:
- `YangBounds.Rect.rectangle_rank_ge`, `rect_bound_algorithm` und `rectangle_square_case_eq`;
- die vier Sätze in `MatMulRank`, die `RectSolution.lean` beweist.

Am Ende jeder Datei steht `#print axioms`.

## 8. Vorschlag für Etappe 2

1. **Actions-Lauf.** Prüfen, ob beide Matrixeinträge des Workflows auf dem Pull Request grün sind. Bei einem Fehler nur die Ursache beheben.
2. **Unabhängige Prüfung des Lean-Pakets**, vor allem der neuen Teile `RectChain` und `RectKern`, der Verkürzung in `RectFamily` und der Aussagen in `RectStatements.lean`. Gegenstand sind die Aussagen, nicht die Beweise: Lean hat die Beweise geprüft. Zu prüfen ist, ob `rectangle_rank_ge` das sagt, was die Prosa behauptet.
3. **Comparator** nach dem Muster von `comparatorPappus.json`. Das liegt unter `lean/` und `.github/`, also außerhalb dieses Auftrags, und braucht eine Freigabe.
4. **Optional: Transposition.** Der Fall m < n folgt aus der Symmetrie ⟨n,2,m⟩ ≅ ⟨m,2,n⟩. Ob `lean/YangBounds/` dafür schon einen Satz hat (etwa in `Transponiert444`), habe ich nicht geprüft.
5. **Optional: Aufräumen.** `Rect.psi_nonsing_R` und `Rect.exists_family` überschneiden sich mit `Square.psi_nonsing_sq` und `Square.isSymmSq_of_common_kernel`. Das Quadratpaket ließe sich auf diese Sätze zurückführen. Das lohnt nur, wenn beide Pakete überführt werden sollen.

## Verbrauch

| Posten | Wert |
|---|---|
| Subagenten | 0 |
| Fremdmodell-Anfragen | 0 |
| längster Rechenblock | Download des Mathlib-Caches, unter 30 Minuten |
| längster Bau | Abhängigkeiten aus `lean/YangBounds/`, unter 30 Minuten |
| Paketbau | jeweils wenige Sekunden pro Datei |
