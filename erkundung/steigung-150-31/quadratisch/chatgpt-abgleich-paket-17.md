Außerhalb der Stufen, ungeprüft, kein Status.

# Abgleich von Lean-Paket 17 gegen die Prosa (Steigung 402/83)

**übernommen (Quelle)** — Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`, Repo `Justus42/matmul-rank-n2m`, Lesung am 06.12.2026. Alle verlangten Dateien waren auf `main` abrufbar; die Ausweichzweige waren nicht nötig. Unabhängige Lesung durch ChatGPT, nicht durch Claude Code. Keine Änderung im Repo, kein Lean-Lauf. Die fünf Kontrollpunkte werden in Auftragsreihenfolge behandelt.

## 0. Quellen und Abgrenzung

**übernommen (Quelle)** — Zur eindeutigen Identifikation der gelesenen Fassungen sind hier die von GitHub zurückgegebenen **Blob-SHAs** aufgeführt (keine Commit-SHAs). `P17` steht für `erkundung/steigung-150-31/lean/paket-17/`, `P14` für `erkundung/steigung-150-31/lean/paket-14/`, `Q` für `erkundung/steigung-150-31/quadratisch/`.

| Datei auf `main` | Blob-SHA |
|---|---|
| `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md` | `cb517ebb26d9b2f422ea5cce3eceef7a50564400` |
| `P17/SlopeKappa.lean` | `7ace5421532e1e5f1aae4259e7bc167eeb6d784f` |
| `P17/ChallengeSlope40283.lean` | `86eed77f98c499e6b3f6e61779e5bc2ff94287ca` |
| `P17/SolutionSlope40283.lean` | `c2da19090cc6268451ffbe39a3e282187ce5e3c8` |
| `P17/bericht-17.md` | `d3f016985ddb6132b8c3e88f549e56f378dad25b` |
| `lean/MatMulRank/Challenge.lean` | `487e8cf2a6a948cb03d4cad15bdafd475e4214ab` |
| `lean/MatMulRank/Definitions.lean` | `4d6e3167f22264304f87d393e94587b2b7cbeca2` |
| `Q/claudecode-606-char2.md` | `f6d3a792981934cba0f227ae0be8dda1a798f5d9` |
| `Q/chatgpt-gegenlesung-r43.md` | `32570bc384d786af219328bb3ec82314d7c5fb7b` |
| `P14/SlopeTwentyOne.lean` | `3f9e721a77b2e6ad43a1bbbf5ada276b982f003c` |
| `P14/bericht-14.md` | `8b3bd4a58a6f3a1e20d45d980417cfaa5d54ef12` |

**offen** — Die Lesung ist auf die erlaubten Dateien beschränkt. Insbesondere wurden die importierten Definitionsmodule der früheren Pakete, `MatMulRank/Solution.lean`, andere Challenge-Dateien, Prüfberichte, LOG, STATUS und Lage nicht zusätzlich geöffnet. Aus Paket 14 wurden nur relevante Satzköpfe und die berichteten Zuordnungen herangezogen. Ein einheitlicher Commit-SHA wurde nicht separat ermittelt; die Blob-SHAs identifizieren den tatsächlich abgerufenen Inhalt. Aussagen über importierte Definitionen und Laufresultate sind entsprechend von unmittelbaren Quelltextbefunden zu unterscheiden.

## 1. Kontrollpunkt 1 — Hauptaussage

**hergeleitet (Prosa)** — Urteil: **stimmt überein**. Die Challenge und die Solution formulieren denselben Satz, mit dem üblichen Tensorrang, für sämtliche Körper und sämtliche natürlichen Zahlen `m`.

**übernommen (Quelle)** — `P17/ChallengeSlope40283.lean`, Z. 50–51, Satzkopf wörtlich:

```lean
theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m := by
```

**übernommen (Quelle)** — `P17/SolutionSlope40283.lean`, Z. 15–16, Satzkopf wörtlich:

```lean
theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m := by
```

**hergeleitet (Prosa)** — Beide Deklarationen stehen im Namensraum `MatMulRank`. `K : Type u` mit `[Field K]` verlangt nur einen Körper; weder `CharP` noch `(2 : K) ≠ 0`, noch eine Annahme der Unendlichkeit oder algebraischen Abgeschlossenheit ist vorhanden. `m : ℕ` umfasst auch 0, 1, 2. Die Ungleichung benutzt natürliche Zahlen, keine abgerundete Division oder eine asymptotische Aussage. Inhaltlich lautet sie `402m ≤ 83 R_K(⟨3,2,m⟩)`.

**übernommen (Quelle)** — Der einschlägige Definitionsblock in `P17/ChallengeSlope40283.lean`, Z. 27–32 und 39–40, lautet wörtlich:

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k
```

```lean
noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

**hergeleitet (Prosa)** — Das sind genau `r` beliebige Paare linearer Formen auf den beiden Eingaberäumen und `r` beliebige Ausgabematrizen. Die Gleichung für alle Eingabematrizen identifiziert die bilineare Abbildung mit der üblichen Matrixmultiplikation. Durch Auswertung auf den jeweiligen Matrixeinheiten entspricht sie der Gleichheit der zugehörigen Koeffiziententensoren, auch über endlichen Körpern. Umgekehrt liefert jede Zerlegung in einfache Tensoren ein solches Verfahren. Nullsummanden sind zulässig; das ändert das Minimum nicht. Es gibt keine Normalisierung, Sparsitätsbedingung, Symmetrie, Rangbeschränkung der Formen oder Faserbedingung in der Definition.

**hergeleitet (Prosa)** — Die Längenmenge ist nicht leer: Das Schulverfahren summiert für jedes `(i,j,k)` die Produkte `A_ij B_jk` mit Ausgabematrix `E_ik`; es hat Länge `n·l·m`. Bei einer Nulldimension ist das leere Verfahren zulässig, soweit das Produkt identisch null ist. Weil die Längen natürliche Zahlen sind, ist das Infimum das tatsächlich angenommene Minimum. Die Konvention für `sInf ∅` schafft deshalb keine Ausweichmöglichkeit. Es geht um Tensorrang, nicht um Border-Rank oder eine andere Komplexitätsgröße.

**hergeleitet (Prosa)** — Der gemeinsame Definitionsblock der Challenge (Z. 12–44) stimmt im abgerufenen Text einschließlich der beiden Begrenzungszeilen exakt mit `lean/MatMulRank/Challenge.lean`, Z. 53–85, und `lean/MatMulRank/Definitions.lean`, Z. 26–58, überein. Alle drei verwenden dieselben vier Mathlib-Imports für die Definitionen. Die Solution importiert `MatMulRank.Definitions` und enthält den identischen öffentlichen Satzkopf. In ihrem Satzkörper (Z. 17–18) führt `rw [tensorRank_eq_yangBounds]` auf `YangBounds.lower_bound_slope_402_83 K m` zurück. Die Challenge enthält absichtlich den Platzhalter in Z. 52; er ist nicht Bestandteil des Satzkopfs oder der Solution.

**offen** — Der genaue Satzkopf und der Satzkörper von `tensorRank_eq_yangBounds` in `MatMulRank/Solution.lean` sind außerhalb der Leseliste. Die Verwendung des Gleichheitssatzes in Z. 17 und der berichtete erfolgreiche Lauf sind sichtbar; seine Implementierung wurde nicht erneut geprüft. Dasselbe gilt für die interne Definition von `YangBounds.tensorRank` und die Herleitung seiner Attainment-Eigenschaft. Dies ist kein Einwand gegen die direkt gelesene öffentliche Definition.

## 2. Kontrollpunkt 2 — Voraussetzungen und Rangbrücke

**hergeleitet (Prosa)** — Urteil: **stimmt überein**. Auf der öffentlichen Ebene gibt es keine versteckten Zusatzvoraussetzungen. Die interne Brücke stellt Skalierung, bewegten Rahmen und gute Richtung her, statt sie vom ursprünglichen Verfahren zu verlangen. Die Verifikation der importierten Brückenbausteine selbst bleibt auf die zulässigen Quellen begrenzt.

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 357–358 und 372–373:

```lean
theorem slope_402_83_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 402 * m ≤ 83 * r := by
```

```lean
theorem lower_bound_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * YangBounds.tensorRank K 3 2 m := by
```

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 337–338 (Kontext Z. 291–295: `k : Type u`, `[Field k]`, `m r : ℕ`, `alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`):

```lean
theorem slope_402_83_moving (hm : Moves alg M) (hs : Scaled M) :
    402 * (m : ℤ) ≤ 83 * (r : ℤ) := by
```

**hergeleitet (Prosa)** — Die Rangbrücke lässt sich in Z. 359–369 direkt verfolgen:

| Zeile | Operation | Logische Bedeutung |
|---:|---|---|
| 360 | `let : Infinite (RatFunc K) := infinite_ratFunc K` | Unendlichkeit wird für die Erweiterung erzeugt, nicht für `K` angenommen. |
| 361 | `alg.baseChange (RatFunc K)` | Das gegebene Verfahren wird über dem Erweiterungskörper betrachtet, mit unveränderter Ausgangslänge. |
| 362–365 | `r'`, `removeZeroAlpha`, `htrimmed`, `hUpper` | Null-α-Summanden werden entfernt; alle verbleibenden α sind ungleich null und `r' ≤ r`. |
| 366 | `Fam.frame_gen trimmed htrimmed` | Erzeugt ein skaliertes Verfahren und `hs`; die beiden weiteren Resultate werden verworfen. |
| 367 | `exists_moving_frame scaled hs` | Erzeugt `M`, `hsM` und `hMoves` im bewegten Rahmen. |
| 368–369 | `slope_402_83_moving hMoves hsM`; `omega` | Überträgt die Schranke von der verkürzten Länge auf die ursprüngliche. |
| 374–375 | `tensorRank_attained`; `slope_402_83_algorithm_length` | Wendet den Satz auf ein Verfahren minimaler Länge an. |

**hergeleitet (Prosa)** — Wichtig ist die doppelte Verwendung von `RatFunc`: Zunächst wird `K` durch `RatFunc K` ersetzt, damit das Skalierungsargument über einem unendlichen Körper stattfinden kann. Der Satz über den bewegten Rahmen arbeitet anschließend über `RatFunc k`, hier mit `k = RatFunc K`. Dass der Beweis so eine weitere Erweiterung verwenden kann, ist unschädlich: Ein Verfahren über `K` bleibt über jeder Körpererweiterung ein Verfahren derselben Länge, und die benötigte Ungleichung wird an dieser Länge gewonnen. Es wird nicht behauptet, dass sich der Tensorrang bei Erweiterung des Körpers nicht ändern könne.

**hergeleitet (Prosa)** — In Z. 339–340 des bewegten Satzes wird wiederum `Infinite F` lokal bereitgestellt und mit `exists_good_direction M (k := F) hs` eine gute Richtung gewählt. Dieselbe Richtung geht in `weighted_C1`, `three_s_le`, `s_le_R43`, `rank_EE_le` und über `hgood.1` in die Paarrangschranke ein. Es werden weder zwei verschiedene gute Richtungen zusammengeführt noch richtungsabhängige Maxima aus verschiedenen Rahmen addiert.

**hergeleitet (Prosa)** — Keine Annahme `FiberProp M` ist im Satzkopf des bewegten Satzes vorhanden; sie wird auch nicht als Parameter in `three_s_le` oder `weighted_C1` weitergereicht. Die Faser-Eigenschaft kann als Nebenprodukt einer Rahmenkonstruktion anfallen, ist für diese Kette jedoch nicht als Prämisse nötig. Der Unterschied zu den profilspezifischen Ausschlüssen in Paket 14 ist sichtbar: Deren Satzköpfe nennen `FiberProp M`, `m = 21`, kurze Länge oder Charakteristik ausdrücklich, während die hier verwendete allgemeine `nu_add_sigma_le` das nicht tut. Eine Verwendung des speziellen Frobeniuszweigs oder eines Dreieckszeugen ist in Paket 17 nicht erforderlich.

**offen** — `baseChange`, `removeZeroAlpha`, `frame_gen`, `exists_moving_frame`, `exists_good_direction` und `tensorRank_attained` sind importiert. Ihre jeweiligen internen Deklarationen bzw. Herleitungen liegen nicht vollständig in der Leseliste. Der Befund ist eine Prüfung der konkret sichtbaren Aufrufkette und ihrer öffentlichen Voraussetzungen, kein neuer Audit aller Abhängigkeiten. Die berichteten Vergleichs- und Lean-Läufe sind davon getrennt.

## 3. Kontrollpunkt 3 — Definitionen und gute Richtung

**hergeleitet (Prosa)** — Urteil: **stimmt mit Abweichung (nur Darstellung und Prüfweite)**. `C_T` und `κ` sind unmittelbar exakt bzw. kanonisch äquivalent zur Prosa. Die additive Schranke vermeidet problematische Subtraktion in ℕ. Die früher eingeführten Größen stimmen nach ihren sichtbaren Verwendungen, den Dimensionsidentitäten und dem Bericht 14 mit der Prosa überein. Nicht alle ihre Definitionskörper sind im erlaubten Material enthalten; diese Einschränkung ist offengelegt und kein festgestellter mathematischer Widerspruch.

### 3.1 C_T und κ

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 51, 54–55, 58, 61–62, 65–66, wörtliche Definitionen und Satzköpfe:

```lean
def CT : Submodule K V := LinearMap.range (tPair M)
```

```lean
theorem finrank_CT (hs : Scaled M) : finrank K (CT M) = 2 * finrank K (Tsp M) :=
  finrank_range_tPair M hs
```

```lean
def kappa : ℕ := finrank K ((LinearMap.range (psi M)).map (CT M).mkQ)
```

```lean
theorem kappa_le_bE : kappa M ≤ bE M :=
  Submodule.finrank_map_le _ _
```

```lean
theorem kappa_add_two_T_le (hs : Scaled M) :
    kappa M + 2 * finrank K (Tsp M) ≤ bE M + finrank K (EE M) := by
```

**hergeleitet (Prosa)** — Sei `V = K^r`, `ℬ = ψ(H)`, `W = V₀`, `E = ker(ψ|H)` und `T = E ∩ W`. `CT` ist das Bild der Paarabbildung `(x,y) ↦ c₁x+c₂y` auf `T×T`. Die Formel `dim CT = 2t` ist genau die Injektivitätsaussage. Paket 14 liefert hierzu den Satzkopf `finrank_range_tPair` (Z. 191–192) sowie die in §4.1 unten zitierte Injektivität modulo `K′`. Bericht 14, Z. 51 und 100, ordnet `tPair` ausdrücklich dieser Paarabbildung zu.

**hergeleitet (Prosa)** — Die Projektion `q : V → V/CT` hat Kern `CT`. Daher gilt ohne jede Inklusion `ℬ ⊆ CT`:

\[
q(\mathcal B)=q(\mathcal B+C_T)\cong(\mathcal B+C_T)/C_T,
\qquad
\dim q(\mathcal B)=\dim(\mathcal B+C_T)-2t.
\]

**hergeleitet (Prosa)** — Dies ist gerade κ aus der Prosa R43, Z. 114, und Gegenlesung §1.1. Die Definition in Lean ist in dieser Hinsicht sogar robuster: sie ist für beliebige `M` als Rang eines Bildes sinnvoll; die Gleichsetzung mit der Differenz `dim(ℬ+C_T)−2t` benutzt dann die unter `Scaled M` feststehende Dimension von `CT`. `kappa_le_bE` ist die Rangschranke für das Bild einer Projektion, und braucht keine Skalierung. Bei `kappa_add_two_T_le` verwendet Z. 67–72 Rang-Nullität auf `ℬ+CT`, Z. 73–82 die Inklusion in `ℬ+tErr` und den Rang der Ω-Projektion von `EE`. Z. 83–85 ersetzen `dim CT` durch `2t`. Es wird also die korrekte, subtraktionsfreie Fassung `κ+2t≤B+dim EE` gewonnen. Insbesondere ist `B+dim EE−2t≥0` unter diesen Voraussetzungen. Die Prosa-Schranke `κ≤min(B,B+dim EE−2t)` ist genau die Zusammenfassung der beiden Lean-Ungleichungen; kein Informationsverlust.

### 3.2 Größen, Definitionsbereiche und Typen

**übernommen (Quelle)** — Die folgende Zuordnung benutzt `Q/chatgpt-gegenlesung-r43.md`, Z. 31–43, 278–306, `P14/bericht-14.md`, Z. 44, 98–106, sowie die expliziten Anwendungen in `P17/SlopeKappa.lean`. Die festen Dimensionsdefekte werden in Paket 17 nicht neu definiert.

| Prosa | Lean | Lesebefund |
|---|---|---|
| `H` | `S8.f0N M` | lokales Notationskürzel Z. 46, 296; laut Bericht 14 der Raum `f₀(N)` |
| `W=V₀`, `s=dim W` | `V0 M`, `V0H M`, `s M` | `V0H` als Unterraum von H; `finrank_V0H` Z. 192; `unfold s` Z. 324 |
| `ℬ=ψ(H)`, `B=dim ℬ` | `LinearMap.range (psi M)`, `bE M` | Z. 58, 62, 84; Bericht 14 Z. 44 |
| `E=ker ψ`, `T=E∩W`, `t=dim T` | `HE M`, `Tsp M`, `finrank K (Tsp M)` | Bericht 14 Z. 44; Z. 249–250, 272–273, 277–279 nutzen Kerne und Unterraumzugehörigkeit |
| `EE=u₁(E)+u₂(E)` | `EE M` | Summe der beiden Fehlerbilder auf E; Z. 77–82 und Bericht 14 Z. 44 |
| `R=rk(u_λ|E)` | `rE M l` | Bericht 14 Z. 44, 100; Z. 303, 318, 331 |
| `ν=rk(u_λ|_{H_λ} auf Y)` | `nu M l` | Z. 153–161 verwendet `directionalU` auf dem größeren Definitionsbereich; nicht nur `uOnH` |
| `v=dim H−s` | `v M` | Prosa §0; bestehender Defekt in DIM1; Verwendung Z. 330, 342 |
| `g,d,e,h*` | `g M`, `d M`, `e M`, `hStar M` | dieselben Defekte der DIM1/DIM2-Kette; Z. 318, 330, 333, 342 |
| `x=5r−24m` | `x M` | Z. 343 zeigt diese Gleichheit ausdrücklich durch `rfl` |

**hergeleitet (Prosa)** — Die Unterscheidung zwischen `uOnH M l` und `directionalU M l` ist substanziell und korrekt: Für die R43-Kosten genügt die Kontrolle auf H; die Zahl ν ist die größere, auf `H_λ` definierte Ranggröße. Lean nutzt zunächst die Inklusion des Bildes einer Einschränkung in das Bild auf H, dann die Maximalität der guten Richtung auf H, dann die Inklusion in das Bild auf `H_λ`. Damit wird nicht irrtümlich der Rang auf H mit dem auf `H_λ` gleichgesetzt. `B`, `R`, `t`, `κ`, `ν` sind Rang- bzw. Dimensionszahlen in ℕ. Im bewegten Rahmen werden sie für die Defektungleichungen in ℤ verwendet (in Q19 ausdrücklich `(bE M : ℤ)`). Die rechte Seite mit negativen Koeffizienten ist also nicht abgeschnittene natürliche Subtraktion. Die Interpretation stimmt mit den ganzzahligen Prosa-Ungleichungen überein.

**hergeleitet (Prosa)** — Für `g,d,e,h*` und `v` ist der entscheidende Abgleich der **gemeinsam verwendeten** Dimensionsidentitäten: Bericht 14 Z. 104 nennt `x=v+g+2d+2e+h*` (DIM1) und `5s=3m−8x+10g+15d+15e+5h*` (DIM2). In `weighted_C1` werden genau beide über `slope_dimension_identities M hs` gleichzeitig eingesetzt; in `slope_402_83_moving` die Nichtnegativitäten aus `koszul_defects_nonneg M hs`. Es findet keine Umdefinition von x oder der Defekte im neuen Modul statt.

**offen** — Die ursprünglichen Definitionskörper von `psi`, `Tsp`, `EE`, `GoodDirection`, `nu`, `s`, `v`, `g`, `d`, `e`, `hStar` sowie die wörtlichen Satzköpfe von `slope_dimension_identities` und `koszul_defects_nonneg` stehen in früheren, nicht zum Lesen freigegebenen Modulen. Ein termweiser Vergleich dieser Körper mit allen älteren Prosa-Definitionen ist daher nicht möglich. Die angegebene Zuordnung ist für `x` unmittelbar, für die übrigen importierten Größen teils direkt über ihre Verwendung, teils über Bericht 14 und die genannten Prosa-Identitäten abgestützt. Insbesondere ist hier keine neue unabhängige Prüfung der geometrischen Definitionen von `g,d,e,h*` beansprucht.

### 3.3 Gute Richtung

**hergeleitet (Prosa)** — In `s_le_R43` verlangt der Satzkopf `GoodDirection M l`. Z. 157 verwendet `hgood.2.2 i` für den Vergleich der beiden Koordinatenrichtungen auf H, Z. 165 `tErrY_rank_le_nu M l hgood i`. Die Rangabschätzungen beziehen sich damit auf dieselbe gute Richtung `l`. In `three_s_le` nutzt Z. 322 die Schranke `rank_EE_le M l hgood` für den E-Anteil und Z. 323 `hgood.1` für das Nichtverschwinden von `cLam` auf Ω in Q19. Bericht 14 Z. 100 und 102 beschreibt dieselbe Maximalität und Nichtnullbedingung. Die gute Richtung wird in Z. 340 über dem unendlichen Körper gewählt. Eine vorausgesetzte gute Richtung über einem beliebigen endlichen Grundkörper ist nicht erforderlich.

## 4. Kontrollpunkt 4 — Satz für Satz

**hergeleitet (Prosa)** — Urteil: **stimmt mit Abweichung (Q19 komprimiert; R43 linear fortgesetzt)**. Alle fünf benannten Sätze liefern exakt die für den Prosaweg benötigten Aussagen. Bei Q19 fehlt lediglich der mittlere Ausdruck als Teil der Schlussaussage; er wird im Satzkörper benutzt. Die lineare Fortsetzung der Paarinversen in R43 ist eine zulässige technische Wahl, die keinen neuen mathematischen Inhalt voraussetzt.

### 4.1 `s_le_R43` — R43

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 116–117, wörtlich:

```lean
theorem s_le_R43 (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (V0 M) ≤ finrank K (Tsp M) + 3 * kappa M + 4 * nu M l := by
```

**übernommen (Quelle)** — Zwei einschlägige Satzköpfe aus `P14/SlopeTwentyOne.lean`, Z. 117–119 und 150–151:

```lean
theorem psi_liftH_eq (hs : Scaled M) (l : Fin 2 → K) (h : H M) (hv : (h : V) ∈ V0 M) :
    psi M (liftH M l h hv) =
      lVec M l * psi M h + onSet (Om M) (uOnH M l h) - cLam M l * (h : V) := by
```

```lean
theorem c_comb_Kprime (hs : Scaled M) {h₁ h₂ : V} (hh₁ : h₁ ∈ H M) (hh₂ : h₂ ∈ H M)
    (hK : cVec M 1 * h₁ + cVec M 2 * h₂ ∈ Kprime M) : h₁ = 0 ∧ h₂ = 0 := by
```

**hergeleitet (Prosa)** — Das ist R43 aus `Q/claudecode-606-char2.md`, Z. 114–128, und der Gegenlesung §1 ohne Änderung der Konstanten. Der Definitionsbereich der Liftformel ist ausdrücklich `h∈V₀`; so liegt `a_i h` in H und die ψ-Werte liegen im richtigen Bildraum. Die Bedingungen des R43-Kerns werden in Paket 17 nicht als voneinander unabhängig angenommen:

| Prosa | Lean (Z. 131–139) | Rangkappe (Z. 182–190) |
|---|---|---|
| C1: `ψ(h) ∈ CT` | `φ0` | κ |
| C2: `ψ(a₁h) ∈ CT` | `φ1` | κ |
| C3: `ψ(a₂h) ∈ CT` | `φ2` | κ |
| C4: `u₁(h)|Y=0` | `φ3` | ν |
| C5: `u₂(h)|Y=0` | `φ4` | ν |
| C6: `u₁(y)|Y=0` | `φ5`, zweite Komponente der Paarinversen | ν |
| C7: `u₂(x)|Y=0` | `φ6`, erste Komponente der Paarinversen | ν |

**hergeleitet (Prosa)** — Die Prosa definiert `(x,y)` auf dem C1-Unterraum über die Inverse von `tPair : T×T → CT`. Lean wählt in Z. 120–123 ein Komplement zu CT, projiziert auf CT und komponiert mit der linearen Inversen. Die Identität `ρ(tPair(p))=p` wird in Z. 124–130 eingerichtet. Dadurch sind auch `φ5,φ6` auf ganz `V0H` linear. Auf dem gemeinsamen Kern gilt C1, also stimmt die Fortsetzung dort mit der ursprünglichen Paarinversen überein (Z. 203, 209, 212–215). Die Rangschranken der Kompositionen gelten unabhängig von der Wahl des Komplements. Dies ist keine zusätzliche Annahme über ψ oder CT.

**hergeleitet (Prosa)** — Z. 167–192 legt sieben aufeinanderfolgende Kernschnitte an. Für jeden gilt Rang-Nullität auf dem jeweils vorherigen Unterraum; die Kosten summieren sich zu höchstens `3κ+4ν`. In Z. 194–275 werden die Liftgleichungen auf dem gemeinsamen Kern ausgewertet. Für `p=(x,y)`, `p1=(x′,y′)` ergibt die erste Richtung die Kombination

\[
c_1(x'-a_1x+h)+c_2(y'-a_1y)=u_1(h)\in K'.
\]

**hergeleitet (Prosa)** — Entscheidend: Die Ersetzung des Ω-Anteils durch den gesamten Fehlervektor wird durch C4 (`hY0`) in Z. 219 gerechtfertigt, nicht ohne Voraussetzung vorgenommen. Beide Klammern gehören zu H (Z. 225–242). Der Satz `c_comb_Kprime` liefert insbesondere `y′=a₁y`; weil `y′∈T`, ist `ψ(a₁y)=0`. Zusammen mit C6 folgt über `T_zero_of_lift` `y=0`. Die zweite Richtung liefert analog `x=0` (Z. 252–274). Der abschließende Schnitt liegt also in T (Z. 277–281). Damit `s≤t+3κ+4ν`. Vorzeichen, Kreuzzuordnung der beiden letzten Bedingungen und Zugehörigkeit zu `K′` stimmen mit der Gegenlesung §1.2 überein. Es wird nicht lediglich punktweise durch ein c dividiert. Der charakteristikfreie Satzkopf entspricht der Stärke von R43 genau.

### 4.2 `bE_add_rE_le_nu` — Q19 ohne Halbierung

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 301–303:

```lean
theorem bE_add_rE_le_nu (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (bE M : ℤ) + rE M l ≤ 2 * g M + 4 * d M - nu M l := by
```

**übernommen (Quelle)** — `P14/SlopeTwentyOne.lean`, Z. 555–558, wörtlich:

```lean
theorem nu_add_sigma_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (nu M l : ℤ) + finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) ≤
      g M + 2 * d M := by
```

**hergeleitet (Prosa)** — Gegenlesung §4 enthält `B+R≤ε+σ≤2g+4d−ν`. Lean verwendet im Satzkörper Z. 304–309 die Ranggleichung auf H, die Inklusion in den Paarraum auf `H_λ` und die Paar-Rangformel. Mit `ε≤g+2d` (Z. 310–311) und `ν+σ≤g+2d` (Z. 312) folgt die äußere Ungleichung exakt. Die letztere Schranke aus Paket 14 verlangt nur `Moves`, `Scaled` und das Nichtverschwinden von `c_λ` auf Ω; es gibt keine charakteristische Halbierung.

**hergeleitet (Prosa)** — Der deklarierte Schluss ist im Wortlaut schwächer als die gesamte dreigliedrige Kette, da er `ε+σ` nicht eigens nennt. Für die spätere Elimination ist er genau gleich stark wie die benötigte Folgerung. Zudem ist die Richtungsanforderung hier geringer als `GoodDirection`: Nur deren Nichtnullklausel wird gebraucht. Die Prosa §4 sagt dasselbe. Die ältere Zwischenbehauptung `σ≤ε−ν` wird nicht herangezogen und auch keine Identifikation `W_λ=im u_λ∩U` vorausgesetzt.

### 4.3 `three_s_le` — (C8)

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 316–318:

```lean
theorem three_s_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    3 * s M ≤ 8 * g M + 16 * d M - 2 * nu M l - rE M l := by
```

**hergeleitet (Prosa)** — Genau (C8) aus Gegenlesung §5.2, Z. 290. Unabhängige algebraische Kontrolle des Satzkörpers Z. 319–325 (mit `D_EE=dim EE`):

\[
\begin{aligned}
s&\le t+3\kappa+4\nu\\
 &\le 3B+3D_{EE}-5t+4\nu,\\
t&\ge s-B,\\
6s&\le8B+3D_{EE}+4\nu\\
 &\le8(2g+4d-\nu-R)+6R+4\nu\\
 &=16g+32d-4\nu-2R.
\end{aligned}
\]

**hergeleitet (Prosa)** — Division der ganzzahligen Ungleichung durch den positiven Faktor 2 liefert `3s≤8g+16d−2ν−R`. Das ist eine Rechnung über Dimensionszahlen in ℤ und keine Division durch ein Körperelement 2. Alle fünf Eingänge entsprechen den sichtbaren `have`-Zeilen (R43, κ-Schranke, `s≤t+B`, `D_EE≤2R`, Q19). Keine Ungleichung `t≤n−B` und kein LP ist nötig. Insbesondere keine Abschwächung oder Veränderung von C8.

### 4.4 `weighted_C1` — (C1)

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 328–331:

```lean
theorem weighted_C1 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    18 * (m : ℤ) + 35 * v M + 15 * g M + 160 * e M + 65 * hStar M + 20 * nu M l +
      10 * rE M l ≤ 83 * x M := by
```

**hergeleitet (Prosa)** — Der Satz ist exakt die gewichtete Form (C1) aus Gegenlesung §5.2, Z. 303, einschließlich des zusätzlichen `35v`-Terms. Zur Kontrolle der Koeffizienten: Mit DIM2 und C8 ergibt sich

\[
\begin{aligned}
15s &=9m-24x+30g+45d+45e+15h^*,\\
15s &\le40g+80d-10\nu-5R,\\
9m &\le24x+10g+35d-45e-15h^*-10\nu-5R.
\end{aligned}
\]

**hergeleitet (Prosa)** — Nach Verdoppeln und Einsetzen von `2d=x−v−g−2e−h*` aus DIM1:

\[
\begin{aligned}
18m&\le48x+20g+70d-90e-30h^*-20\nu-10R\\
&=83x-35v-15g-160e-65h^*-20\nu-10R.
\end{aligned}
\]

**hergeleitet (Prosa)** — Umstellen ergibt die zitierte Lean-Aussage. Die Form ist nicht nur die ungewichtete Steigung, sondern behält alle in der Gegenlesung vorgesehenen positiven Restterme. Der Satzkörper Z. 332–334 verwendet C8, die beiden Dimensionsidentitäten und `omega`; dies entspricht der direkten Elimination im Bauplan. Die Rechnung braucht keine Nichtnegativität der einzelnen Defekte bis zum nächsten Schritt.

### 4.5 `slope_402_83_moving` — die Steigung

**übernommen (Quelle)** — `P17/SlopeKappa.lean`, Z. 337–338 (wie in §2):

```lean
theorem slope_402_83_moving (hm : Moves alg M) (hs : Scaled M) :
    402 * (m : ℤ) ≤ 83 * (r : ℤ) := by
```

**hergeleitet (Prosa)** — C1, die Nichtnegativitäten von `v,g,e,h*` und der Rangzahlen `ν,R` ergeben `18m≤83x`. Aus `x=5r−24m` folgt

\[
18m\le415r-1992m,
\quad 2010m\le415r,
\quad 402m\le83r.
\]

**hergeleitet (Prosa)** — Z. 339–344 wählen genau eine gute Richtung, wenden C1 an, holen die Nichtnegativität der Defekte und die definitorische Identität für x und schließen mit `omega`. Der Satz ist exakt die ungewichtete Steigung im bewegten Rahmen; er ist noch kein Satz über beliebige Verfahren, aber die Rangbrücke in §2 entfernt diese interne Beschränkung. Die schwächere allgemeine Steigung 150/31 und die stärkere, charakteristikabhängige Schranke 606/125 werden hier nicht als Voraussetzungen gebraucht. Auch die separat diskutierte Kette C2/C9 und der Dreieckszeuge gehören nicht zum kritischen Pfad.

## 5. Kontrollpunkt 5 — Bericht und Abgleich mit den Dateien

**hergeleitet (Prosa)** — Urteil: **stimmt überein, soweit durch die erlaubte Lesung kontrollierbar**. Die Zeilenangaben, die Behauptung über identische öffentliche Satzköpfe, die gemeinsame Definition und die mathematische Gliederung stimmen. Angaben zu Bauzeit, Axiom-Ausgaben und Probe sind übernommene Laufberichte, keine eigenen Laufresultate.

**hergeleitet (Prosa)** — Vollständiger Zeilenabgleich der Tabelle in `P17/bericht-17.md`, Z. 24–39, gegen `P17/SlopeKappa.lean` und `P17/SolutionSlope40283.lean`:

| Name | Bericht | Gelesene Zeile | Abgleich |
|---|---:|---:|---|
| `finrank_le_inf_ker_add` | 32 | 32 | stimmt |
| `CT` | 51 | 51 | stimmt |
| `finrank_CT` | 54 | 54 | stimmt |
| `kappa` | 58 | 58 | stimmt |
| `kappa_le_bE` | 61 | 61 | stimmt |
| `kappa_add_two_T_le` | 65 | 65 | stimmt |
| `liftW` | 90 | 90 | stimmt |
| `T_zero_of_lift` | 97 | 97 | stimmt |
| `s_le_R43` | 116 | 116 | stimmt |
| `bE_add_rE_le_nu` | 301 | 301 | stimmt |
| `three_s_le` | 316 | 316 | stimmt |
| `weighted_C1` | 328 | 328 | stimmt |
| `slope_402_83_moving` | 337 | 337 | stimmt |
| `slope_402_83_algorithm_length` | 357 | 357 | stimmt |
| `lower_bound_slope_402_83` | 372 | 372 | stimmt |
| öffentlicher Solution-Satz | 15 | 15 | stimmt |

**übernommen (Quelle)** — Ergänzende Hilfssatzköpfe, `P17/SlopeKappa.lean`, Z. 32–35, 90–92 (Definition), 97–99:

```lean
theorem finrank_le_inf_ker_add {K : Type*} [Field K] {A P : Type*} [AddCommGroup A] [Module K A]
    [FiniteDimensional K A] [AddCommGroup P] [Module K P] [FiniteDimensional K P]
    (S : Submodule K A) (f : A →ₗ[K] P) :
    finrank K S ≤ finrank K ↥(S ⊓ LinearMap.ker f) + finrank K (LinearMap.range f) := by
```

```lean
def liftW (i : Fin 2) : V0H M →ₗ[K] H M :=
  ((LinearMap.mulLeft K (lVec M (direction i))).comp ((H M).subtype.comp (V0H M).subtype)).codRestrict
    (H M) (fun w => lVec_mul_mem_f0N M _ w.2)
```

```lean
theorem T_zero_of_lift (hs : Scaled M) (i : Fin 2) (y : Tsp M)
    (hE : psi M (liftH M (direction i) y y.2.2) = 0)
    (hY : onSet (Yset M) (uOnH M (direction i) y) = 0) : (y : V) = 0 := by
```

**hergeleitet (Prosa)** — Auch die drei Hilfsbausteine entsprechen dem Bericht: Rang-Nullität für eine Einschränkung (mit einer Rangobergrenze auf dem ganzen Definitionsraum), Lift von V₀ nach H, Verschwinden eines T-Vektors bei den beiden angegebenen Fehlerbedingungen. `SlopeKappa.lean` endet mit der nichtleeren Z. 396; die abschließende leere Split-Zeile ist keine zusätzliche Deklaration. Namensräume und zehn `#print axioms`-Anweisungen (Z. 380, 382, 384, 386, 388, 390, 392, 394–396) stimmen mit dem berichteten Ausgabeausschnitt überein. Die Solution enthält in Z. 22 `#check` und in Z. 23 `#print axioms`. Der für die Challenge angegebene Platzhalter steht tatsächlich in Z. 52.

**hergeleitet (Prosa)** — Der Abgleich der inhaltlichen sechs Schritte (Bericht Z. 43–72) ergibt: (1) Quotientenrang für κ, (2) sieben lineare Kerne und die beiden Liftargumente, (3) charakteristikfreie Q19-Folgerung, (4) die zwei ganzzahligen Eliminationen und Nichtnegativität, (5) Rangbrücke, (6) öffentlicher Solution-Satz. Diese Gliederung entspricht den tatsächlich sichtbaren Aufrufen. Bericht Z. 72 benennt die einzige wesentliche Formänderung bei κ zutreffend. Die Formulierung in Z. 46 über `tErr ⊆ EE|_Ω` ist im neuen Code durch die rangrelevante Bildkonstruktion Z. 77–82 umgesetzt. Es gibt keinen Widerspruch zur Rechnung.

**hergeleitet (Prosa)** — Der direkte Textvergleich der drei erlaubten gemeinsamen Definitionsblöcke ergab Gleichheit, jeweils 33 Zeilen inklusive Marker. Die beiden neuen Dateien `SlopeKappa.lean` und `SolutionSlope40283.lean` enthalten im gelesenen Text keine Treffer auf die im Bericht genannte Liste der Platzhalter bzw. problematischen Deklarationsformen. Das bestätigt nur den lokalen Textbefund; Axiomfreiheit von Platzhaltern in sämtlichen transitiven Abhängigkeiten lässt sich daraus allein nicht folgern.

**übernommen (Quelle)** — Bericht 17 Z. 74–134 berichtet erfolgreiche Builds, übereinstimmende `#check`-Ausgaben, für die Solution die Axiome `[propext, Classical.choice, Quot.sound]`, für die Challenge zusätzlich `sorryAx`, sowie erfolgreiche Proben mit `ZMod 2` und `ZMod 3`. Die aufgeführten Ausgabepositionen stimmen mit den tatsächlichen Anweisungspositionen überein. Das ist konsistent mit den charakteristikfreien Satzköpfen. Die gemeldete Definitionblock-SHA-256 stimmt in Bericht 14 und Bericht 17 als Textwert überein.

**offen** — Es wurde auftragsgemäß kein Lean-Lauf wiederholt. Bauzeiten, Toolchain, transitive Axiommenge, externe Probe, SHA-256 der drei vollständigen Dateien, externer `cmp` gegen die Paket-14-Challenge und Aufräumzustand wurden nicht unabhängig reproduziert. Die dafür nötigen weiteren Dateien und Laufartefakte sind nicht Teil der Leseliste. Die Regelabweichung bei Commit-Betreffzeilen in Bericht 17 Z. 150 wird als berichtete Abweichung zur Kenntnis genommen; Commit-Historie nicht eigens inspiziert. Diese Punkte beeinträchtigen den festgestellten inhaltlichen Abgleich der lesbaren Aussagen nicht.

## 6. Bilanz für die Abnahme

**hergeleitet (Prosa)** — Zusammenfassung der fünf Urteile:

| Kontrollpunkt | Urteil | Maßgeblicher Befund |
|---|---|---|
| 1 — Hauptaussage | stimmt überein | Identische Challenge/Solution, gewöhnlicher Tensorrang, alle Körper und m. |
| 2 — Voraussetzungen | stimmt überein | Keine zusätzlichen öffentlichen Prämissen; Skalierung, bewegter Rahmen und gute Richtung werden erzeugt; Länge steigt nicht. |
| 3 — Definitionen | stimmt mit Abweichung | κ als Bilddimension und additive Schranke sind äquivalent; importierte Defektdefinitionen nur im erlaubten Umfang abgleichbar. |
| 4 — Satz für Satz | stimmt mit Abweichung | R43, C8, C1 und Steigung exakt; Q19 als benötigte äußere Ungleichung, lineare Fortsetzung der Paarinverse ohne Mehrannahme. |
| 5 — Bericht | stimmt überein, soweit lesbar | Alle Satzzeilen, Definitionblock, Satzköpfe und Kette stimmen; Laufangaben bleiben Quellenangaben. |

**hergeleitet (Prosa)** — Der wichtigste Befund ist positiv: Paket 17 realisiert genau den kurzen charakteristikfreien Weg aus Gegenlesung §6, nämlich `R43 + κ-Schranke + s≤t+B + dim EE≤2R + Q19 → C8 → C1 → 402m≤83r`, gefolgt von der Rangbrücke. Weder der Dreieckszeuge noch eine LP-Realisierbarkeit noch eine Halbierung im Grundkörper wird eingeschleust. Die zusätzliche Gewichtung `35v` bleibt erhalten. Der öffentliche Satz schränkt weder den Körper noch m ein. In den gelesenen neuen Aussagen ist kein mathematisch störender Unterschied zur Prosa erkennbar.

**offen** — Diese Lesung ersetzt nicht die Prüfung der nicht geöffneten Abhängigkeiten, nicht die Kontrolle der Build-Artefakte und nicht die formale Abnahme durch Claude. Insbesondere ist der eingeschränkte Definitionsabgleich von Kontrollpunkt 3 nicht als neuer vollständiger Audit der früheren Pakete auszugeben. Keine Statusänderung empfohlen oder vorgenommen; die weitergehenden Aussagen der Prosa (C2/C9, Dreieckszeugen, Restprofile) sind nicht Gegenstand dieses Auftrags.
