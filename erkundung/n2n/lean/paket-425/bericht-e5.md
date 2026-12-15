Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „425“, Etappe E5: Satz Z (algebraischer Teil)

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-425-e5.md`. Die Vorlagen sind:
- `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, im Folgenden „die Fassung“, vor allem §6;
- `erkundung/n2n/opus-bestandsaufnahme-lean-425.md`, im Folgenden „die Bestandsaufnahme“;
- `erkundung/n2n/lean/paket-425/Bilinear425.lean` mit `bericht-bilinear.md` (die bilineare Schranke über algebraisch abgeschlossenem Körper).

## Lesestand

Der Zweig startet auf `main` bei `93d4193` (Merge von #1227, dort liegt der Auftrag). Vor dem Push habe ich `main` bei `75bf472` (Merge von #1228) eingemischt. Dabei gab es keine Konflikte. Keine andere Etappe hat Dateien unter `paket-425/` neu angelegt, auch kein offener Pull Request.

**Gelesen habe ich:**
- `CLAUDE.md` und den Auftrag;
- `bericht-e1.md` ganz;
- die Bestandsaufnahme ganz;
- die Fassung §§1, 2, 4 und 6, dazu §7.1 (A1–A4, als Abnehmer von Z);
- `Bilinear425.lean` und `bericht-bilinear.md` ganz;
- die Aufträge E3 und E4, um die Schnittstelle zu E4 zu treffen;
- die benutzten Definitionen aus `lean/YangBounds/YangN4Haupt.lean` (`SN1`, `SN2`, `bvec`, `emb`, `J`), `paket-rechteck/RectFamily.lean` (`aform`, `avecsR`, `bmap`, `psi_nonsing_R`) und `paket-n4/N4Basis.lean`, `N4Coupling.lean` (Kopf und Bezeichnungen);
- von `paket-425` die Kopfzeilen und Namensräume aller Lean-Dateien, damit keine Namen kollidieren.

`versuche/` habe ich nach „Satz Z“, „Nullteiler“, „Spurlemma“ und „bilineare Schranke“ durchsucht. Die Treffer gehören zu Suchläufen der Stufen 2 und 4, nicht zu Lean und nicht zu Satz Z. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle Punkte des Ziels sind formalisiert:
- das Spurlemma;
- Z0 bis Z6;
- der Übergang zum algebraischen Abschluss für die bilineare Schranke;
- der Abstieg.

Fertige Sätze haben kein `sorry` und benutzen nur Standardaxiome. Die bilineare Schranke kommt aus `Bilinear425.lean` und wird nicht neu bewiesen. Einen Fehler in der Prosa habe ich nicht gefunden; die Abbruchregel greift nicht.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `Z425.lean` | 824 | Spurlemma; Z0–Z6 über algebraisch abgeschlossenem Körper für abstrakte X, Y; Abstieg linearer Systeme; Skalarerweiterung von (SN), A_t ≠ 0 und 𝔐̂; Satz Z über jedem Körper für X = F^n, Y = F^m; die Form von A4; der Fall ⟨4,2,5⟩ |
| `Z425Alg.lean` | 122 | Anschluss an die Normalform `alg` der Pakete: (SN) aus (SN2), A_t ≠ 0 aus (SN1), Satz Z an der Normalform |

`Z425.lean` importiert nur Mathlib und `Bilinear425`. `Z425Alg.lean` importiert dazu `RectFamily` (und damit Teile des Hauptbaums).

Bauliste: `erkundung/n2n/lean/paket-425-module.txt` hat einen neuen Block am Ende mit den beiden Dateien. Den Workflow habe ich nicht geändert.

## 1. Die Schlussaussage für Etappe E4

Alle Namen liegen im Namensraum `SatzZ425`. Das ist ein neuer Namensraum; er kollidiert mit keinem vorhandenen.

### 1.1 Bezeichnungen

- `⊙` ist das Produkt `*` von `Fin r → F` (koordinatenweise).
- `a : (Fin n → F) →ₗ[F] (Fin r → F)` ist x ↦ a(x) = (A_t(x))_t, und `b : (Fin m → F) →ₗ[F] (Fin r → F)` ist y ↦ b(y). B = b(Y) ist `LinearMap.range b`.
- `SN a b` ist `∀ x y, a x * b y = 0 → x = 0 ∨ y = 0`. Das ist (SN) der Fassung, über F.
- `AllNonzero a` ist `∀ t, ∃ x, a x t ≠ 0`, also A_t ≠ 0 für alle t.

An der Normalform `alg : BilinearAlgorithm K (d + 1) 2 m r` (x₀ = e₀) gilt:
- `aMap alg x t = aform alg t x`;
- b ist `Rect.bmap alg`, also b(y)_t = β_t(emb y);
- `sn_of_SN2` gibt `SN (aMap alg) (bmap alg)` aus (SN2);
- `allNonzero_of_SN1` gibt `AllNonzero (aMap alg)` aus (SN1).

### 1.2 Satz Z, wie E4 ihn einsetzt

```lean
theorem satzZ425_alg (alg : BilinearAlgorithm K 4 2 5 r) (h1 : SN1 alg) (h2 : SN2 alg)
    (M : Submodule K (Fin r → K)) (ϑ : Fin r → K)
    (hM : ∀ μ ∈ M, ∀ x, μ * aMap alg x ∈ LinearMap.range (bmap alg) ⊔ K ∙ ϑ) :
    finrank K M ≤ 3

theorem satzZ425_alg_B (alg : BilinearAlgorithm K 4 2 5 r) (h1 : SN1 alg) (h2 : SN2 alg)
    (M : Submodule K (Fin r → K))
    (hM : ∀ μ ∈ M, ∀ x, μ * aMap alg x ∈ LinearMap.range (bmap alg)) :
    finrank K M ≤ 2
```

Ausgeschrieben: An jeder Normalform von ⟨4,2,5⟩ mit (SN1) und (SN2), über jedem Körper K und bei jeder Länge r, hat ein Multiplikatorraum 𝔐̂ ⊆ K^r mit 𝔐̂ ⊙ a(X) ⊆ B + Kϑ höchstens Dimension 3. Gilt sogar 𝔐̂ ⊙ a(X) ⊆ B, dann höchstens 2. Das sind die beiden Schranken m − n + 2 und m − n + 1 der Fassung.

Gebraucht werden weder Generizität noch ein unendlicher Körper noch `QuadPolar` noch die Länge 31. E4 kann den Satz also an der generischen Normalform `genAlgR` und an jeder umnormierten Normalform aus E3 einsetzen, sobald dort (SN1) und (SN2) gelten.

### 1.3 Satz Z in der Form von A4

```lean
theorem satzZ425_alg_trace (alg : BilinearAlgorithm K 4 2 5 r) (h1 : SN1 alg) (h2 : SN2 alg)
    (Mξ : (Fin 4 → K) →ₗ[K] (Fin r → K)) (hinj : Function.Injective Mξ)
    (hinc : ∀ ξ x, ξ ⬝ᵥ x = 0 → Mξ ξ * aMap alg x ∈ LinearMap.range (bmap alg)) : False
```

Das ist A4 zusammen mit Z. Die Eingaben sind genau die Ausgaben von A2–A3:
- eine injektive lineare Abbildung M : X* → K^r;
- die Bedingung M(ξ) ⊙ a(x) ∈ B auf der ganzen Inzidenz ξ(x) = 0.

X* ist dabei als K^4 mit der Paarung `ξ ⬝ᵥ x` geschrieben. Der Beweis wendet das Spurlemma auf (ξ, x) ↦ [M(ξ) ⊙ a(x)] ∈ K^r/B an und hebt die Klasse [ϑ] nach K^r. Dann wendet er Satz Z auf 𝔐̂ = M(K^4) an, mit dim 𝔐̂ = 4 > 3.

Rechnet E4 mit `Module.Dual` statt mit K^4, steht das Spurlemma auch in dieser Form bereit (`trace_lemma`, §2). Dann setzt man es selbst mit `satzZ425_alg` zusammen; das sind wenige Zeilen nach dem Muster von `satzZ_trace`.

### 1.4 Allgemeinere Fassungen

| Lean | Aussage |
|---|---|
| `satzZ` | über jedem Körper F, X = F^n, Y = F^m, mit `SN a b`, `AllNonzero a`, 3 ≤ n ≤ m + 1: aus 𝔐̂ ⊙ a(X) ⊆ B + Fϑ folgt dim 𝔐̂ + n ≤ m + 2 |
| `satzZ_B` | ebenso mit 1 ≤ n ≤ m + 1 und 𝔐̂ ⊙ a(X) ⊆ B: dim 𝔐̂ + n ≤ m + 1 |
| `satzZ_trace` | die Form von A4 für allgemeine n, m mit m + 3 ≤ 2n |
| `satzZ425`, `satzZ425_B`, `satzZ425_trace` | (n, m) = (4, 5) für beliebige a, b |
| `satzZ_alg`, `satzZ_alg_B` | an der Normalform von ⟨d+1, 2, m⟩ mit 3 ≤ d + 1 ≤ m + 1 |
| `satzZ_closed`, `satzZ_closed_B` | über algebraisch abgeschlossenem k, für beliebige endlichdimensionale X, Y |

Die Ungleichungen stehen in ℕ ohne Subtraktion. dim 𝔐̂ + n ≤ m + 2 ist die Schranke dim 𝔐̂ ≤ m − n + 2 der Fassung.

## 2. Spurlemma (Fassung §6.1)

| Lean | Aussage |
|---|---|
| `trace_lemma` | β : X* × X → U bilinear, β(ξ, x) = 0 bei ξ(x) = 0 ⇒ β(ξ, x) = ξ(x) u₀ |
| `trace_lemma_dot` | dasselbe für K^n × K^n mit der Paarung ξ ⬝ x |

Der Beweis geht über eine Basis e_i und die duale Basis e_i*. Die Einträge β(e_i*, e_j) mit i ≠ j verschwinden. Aus β(e_i* + e_j*, e_i − e_j) = 0 folgt, dass die Diagonaleinträge gleich sind. Dann ist β = ⟨·,·⟩ · u₀ auf Basispaaren, also überall (`LinearMap.ext_basis`). Die Fassung argumentiert über u(ξ) für einzelne ξ; die Aussage ist dieselbe.

Die Fassung formuliert das Lemma für einen Teilraum V′ ⊆ X*. Lean hat nur V′ = X*, den Fall, den A4 braucht.

## 3. Satz Z über algebraisch abgeschlossenem Körper (Fassung §6.2)

Abschnitt `Zero` und `Closed` in `Z425.lean`. Über einem Körper k, für X, Y beliebig, mit `SN a b` und `AllNonzero a`.

| Lean | Schritt | Aussage |
|---|---|---|
| `mul_eq_zero_of_mem_range` | Kern von Z2 | μ ⊙ a(x₀) = 0 mit x₀ ≠ 0 und μ ⊙ a(x) ∈ B ⇒ μ ⊙ a(x) = 0 |
| `zd_structure` | Z1–Z2 | ist μ ⊙ a(X) ⊆ B + kϑ, ϑ ∉ B, und (μ, x₀) ein Nullteiler, dann gibt es eine Linearform ξ und w mit ξ(w) = 1, ν = μ ⊙ a(w), ν − ϑ ∈ B und μ ⊙ a(x) = ξ(x) ν |
| `zd_unique` | Z4 | zwei Nullteiler μ, μ′ mit Produkten in B + kϑ, ϑ ∉ B, dim X ≥ 3: μ′ ∈ kμ |
| `satzZ_closed_B` | Z0 | über algebraisch abgeschlossenem k: 𝔐̂ ⊙ a(X) ⊆ B ⇒ dim 𝔐̂ + dim X ≤ dim Y + 1 |
| `satzZ_closed_of_notMem` | Z3, Z5–Z6 | über algebraisch abgeschlossenem k, ϑ ∉ B: dim 𝔐̂ + dim X ≤ dim Y + 2 |
| `satzZ_closed` | Satz Z | beide Fälle zusammen |

`zd_structure` und `zd_unique` gelten über jedem Körper. Nur Z0, Z3 und Z6 brauchen die bilineare Schranke und damit einen algebraisch abgeschlossenen Körper. Sie gehen über `exists_zero_of_mem`, eine Hülle um `Bilinear425.exists_ne_zero_bilin_eq_zero` für bilineare Abbildungen mit Werten in einem Teilraum S.

**Gang von `satzZ_closed_of_notMem`.** Angenommen, dim 𝔐̂ + n ≥ m + 3. Dann gilt:

1. **Z3.** Die Produktabbildung 𝔐̂ × X → B + kϑ hat Zieldimension ≤ m + 1. Die Schranke gibt einen Nullteiler (μ*, x*).
2. **Z2.** `zd_structure` gibt ξ*, w und ν mit ν − ϑ ∈ B.
3. **Komplement.** Wähle t mit μ*_t ≠ 0. Der Raum C = 𝔐̂ ∩ {μ_t = 0} hat dim C ≥ dim 𝔐̂ − 1 und trifft kμ* nur in 0.
4. **Z6.** Die Abbildung C × X → k^r/kν, (μ′, x) ↦ [μ′ ⊙ a(x)], hat Werte im Bild von B, also Zieldimension ≤ m. Die Schranke gibt μ′ ∈ C, μ′ ≠ 0, x ≠ 0 mit μ′ ⊙ a(x) = cν.
5. **Z5.** Ist ξ*(x) ≠ 0, dann ist μ′ − (c/ξ*(x)) μ* ein Nullteiler außerhalb kμ*. Ist ξ*(x) = 0, dann ist c = 0, also μ′ selbst ein Nullteiler außerhalb kμ*. Beides widerspricht Z4.

## 4. Übergang zum algebraischen Abschluss und Abstieg

Abschnitt `Descent` und `AnyField` in `Z425.lean`. Sei F ein Körper und L ⊇ F ein Erweiterungskörper; in `satzZ` ist L = `AlgebraicClosure F`.

| Lean | Aussage |
|---|---|
| `exists_ne_zero_mulVec_of_map` | **Abstieg:** hat ein lineares System mit Koeffizienten in F eine Lösung v ≠ 0 über L, dann hat es eine Lösung u ≠ 0 über F |
| `up`, `bc`, `bc_up` | koordinatenweise Skalarerweiterung von Vektoren und von linearen Abbildungen F^n → F^r; bc(a)(up x) = up(a x) |
| `SN_bc` | (SN) über F ⇒ (SN) über L |
| `allNonzero_bc` | A_t ≠ 0 über F ⇒ über L |
| `linearIndependent_up`, `subBC`, `finrank_subBC` | 𝔐̂ ⊆ F^r ⇒ L-Spann einer Basis, mit derselben Dimension |
| `subBC_le_prodSub`, `up_mem_sup`, `up_mem_range` | aus 𝔐̂ ⊙ a(X) ⊆ B + Fϑ folgt dasselbe für den L-Spann über L |

Der Abstieg geht so: Ist das System über F nur trivial lösbar, dann hat seine Matrix A eine Linksinverse N mit NA = 1. Dieselbe Gleichung gilt nach Skalarerweiterung, also ist das System auch über L nur trivial lösbar.

**(SN) über L, Trägerargument.** Angenommen, a(x̄) ⊙ b(ȳ) = 0 mit x̄, ȳ ≠ 0 über L. Sei T = {t : a_t(x̄) = 0}. Dann gilt:
- Das System „a_t(x) = 0 für t ∈ T“ hat Koeffizienten in F. Es ist über L nichttrivial lösbar, also auch über F.
- Ebenso ist das System „b_t(y) = 0 für t ∉ T“ über F nichttrivial lösbar.
- Die beiden Lösungen x, y über F erfüllen a(x) ⊙ b(y) = 0. Das widerspricht (SN) über F.

Es ist das Trägerargument der Bestandsaufnahme §2.1, angewandt auf (SN) selbst.

**`satzZ` über F.** Man wendet `satzZ_closed` über L = F̄ an:
- auf bc(a) und bc(b), mit `SN_bc` und `allNonzero_bc`;
- auf den L-Spann von 𝔐̂, mit `finrank_subBC`, und auf up(ϑ).

Ebenso `satzZ_B` mit `satzZ_closed_B`.

## 5. Abweichungen von der Prosa

- **D1 Körper.** Die Fassung führt §6 ganz über k = F̄ und bekommt (SN) über k aus dem Minorenargument in §2. Lean beweist Z über einem beliebigen algebraisch abgeschlossenen Körper (`satzZ_closed`) mit (SN) als Voraussetzung. Über F folgt der Satz durch Skalarerweiterung nach `AlgebraicClosure F`. Dabei kommt (SN) über F̄ aus (SN) über F, mit dem Trägerargument und dem Abstieg linearer Systeme (§4), nicht über Minoren.
- **D2 Abstieg anders als in der Bestandsaufnahme vorgeschlagen.** Die Bestandsaufnahme §2.1 schlägt vor, Z1–Z6 über F zu führen und nur die Nullteiler aus der Schranke nach F abzusteigen. Für den Nullteiler aus Z3 trägt das Trägerargument. Für die Nullstelle aus Z6 nicht direkt, denn Ē(μ′, x) = 0 heißt μ′ ⊙ a(x) ∈ kν. Das ist keine Nullstelle eines koordinatenweisen Produkts, und ihre Nullstellenmenge ist keine Vereinigung von Produkten linearer Räume. Lean geht deshalb den umgekehrten Weg: Die Voraussetzungen ((SN), A_t ≠ 0, 𝔐̂ mit Dimension, die Inklusion in B + Fϑ) werden nach F̄ gehoben, und Z1–Z6 laufen dort. Das ist kein Fehler der Fassung, nur eine Ungenauigkeit im Plan der Bestandsaufnahme. Die Aussage über F ist dieselbe.
- **D3 Z2 ohne τ und ohne Träger.** Die Fassung zerlegt μ ⊙ a(x) = b(E(μ, x)) + τ(μ, x) ϑ und arbeitet mit dem Träger T* und den Faktoren c_t. Lean benutzt eine Linearform f mit f(B) = 0, f(ϑ) = 1 (`exists_dual_one`). ξ* ist f(μ* ⊙ a(·)), und ν = μ* ⊙ a(w) mit ξ*(w) = 1. Die Aussage supp ν = T* wird nicht gebraucht. Die Normierung „ersetze ϑ durch ν“ (Z3) steht als ν − ϑ ∈ B.
- **D4 Z4 ohne Fallunterscheidung.** Die Fassung unterscheidet ξ′ ∥ ξ* und ξ′, ξ* unabhängig. Lean nimmt in beiden Fällen ein x″ ≠ 0 mit ξ*(x″) = ξ′(x″) = 0 (wegen n ≥ 3). Daraus folgt a(x″) ⊙ (ν′ − ν) = 0, mit (SN) also ν′ = ν. Aus μ ⊙ a(x) = ξ*(x) ν und μ′ ⊙ a(x) = ξ′(x) ν folgt koordinatenweise μ′ = ξ′(w) μ*. Die Voraussetzung n ≥ 3 wird an derselben Stelle gebraucht wie in der Fassung.
- **D5 Quotient durch Komplement.** Statt Ē auf (𝔐̂/kμ*) × X → Y nimmt Lean C × X → k^r/kν mit C = 𝔐̂ ∩ {μ_t = 0}, μ*_t ≠ 0. Die Werte liegen im Bild von B, das Dimension ≤ m hat. Die Dimensionen sind dieselben wie in der Fassung.
- **D6 Kein Verkleinern auf d₀.** Die Fassung verkleinert 𝔐̂ auf Dimension d₀ = m − n + 3. Lean arbeitet mit dem ganzen 𝔐̂ unter der Annahme dim 𝔐̂ + n ≥ m + 3. Die Schranke verlangt nur „Zieldimension + 2 ≤ Summe der Argumentdimensionen“, und das gilt dann ebenso.
- **D7 Zweite Schranke.** „falls ϑ ∈ b(Y)“ steht in Lean als 𝔐̂ ⊙ a(X) ⊆ B (`satzZ_B`, `satzZ425_alg_B`). Das ist gleichwertig, weil B + kϑ = B ist, wenn ϑ ∈ B. `satzZ_closed` führt den Fall ϑ ∈ B auf Z0 zurück.
- **D8 Z0 enthalten.** Die Bestandsaufnahme §2.1 sagt, Z0 entfalle in der Anwendung. Lean beweist Z0 trotzdem (`satzZ_closed_B`, 15 Zeilen). So gilt `satzZ` ohne Fallunterscheidung über ϑ, und E4 braucht ϑ ∉ B nicht zu zeigen.
- **D9 Spurlemma nur für V′ = X*** (§2).
- **D10 Koordinaten.** Die Fassung über F wird für X = F^n, Y = F^m formuliert, weil die Skalarerweiterung in Koordinaten geschieht (`bc`). Die Fassung über algebraisch abgeschlossenem Körper (`satzZ_closed`) gilt für beliebige endlichdimensionale X, Y.

## 6. Befunde an der Prosa

Einen Fehler habe ich nicht gefunden. In Lean nachvollzogen sind:
- das Spurlemma;
- Z0;
- Z1–Z2 (Nullteiler mit ξ* ≠ 0, Struktur μ* ⊙ a(x) = ξ*(x) ν);
- Z3 (Zieldimension m + 1 = d₀ + n − 2);
- Z4 (dort wird n ≥ 3 gebraucht);
- Z5 (drei Fälle);
- Z6 (Argumentdimensionen d₀ − 1 ≥ 1 und n, Widerspruch m ≥ m + 1).

Die Randvoraussetzung m ≥ n − 1 der Fassung steht als `n ≤ m + 1` in den Sätzen. Sie wird für Z0 bei 𝔐̂ = 0 gebraucht und dafür, dass in Z6 das linke Argument positive Dimension hat.

Zur Bestandsaufnahme siehe D2. Die vorgeschlagene Körperkonvention ist umsetzbar, aber nicht als Abstieg des Nullteilers aus Z6.

## 7. Was fehlt

Nichts aus dem Ziel des Auftrags fehlt. Offen bleiben:
- A1–A3 (Etappe E4), die M und die Inzidenzbedingung liefern;
- das Einsetzen in `SatzA425` aus `E425End.lean`, ebenfalls Etappe E4.

## 8. Bau und Axiome

Gebaut habe ich lokal mit Lean v4.36.0 und Mathlib `fc4f59e` (Cache), wie der Workflow, mit der Bauliste `paket-425-module.txt` auf dem Stand nach dem Einmischen von `main`:
1. `erkundung_pakete.py stage`;
2. `lake build` für die 31 gelisteten Module;
3. `sorry-check`;
4. `gen-axioms` und `axiom-report`.

Ergebnis:
- Bau erfolgreich, `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=938|nonstandard=0`, für `Z425` 72 und für `Z425Alg` 9 Sätze einschließlich der Hilfssätze;
- keine Warnung aus den beiden neuen Dateien.

Die Werkzeugkette `elan` lädt die Toolchain sonst von `release.lean-lang.org`, das in dieser Sitzung gesperrt ist. Ich habe dieselbe Toolchain v4.36.0 von den GitHub-Releases von `leanprover/lean4` geladen und mit `elan toolchain link` eingebunden. Die Kopien unter `lean/YangBounds/` habe ich danach entfernt; `lean/` ist unverändert. Ein Lauf in Actions startet mit dem Pull Request.

`#print axioms` am Ende der beiden Dateien:

| Satz | Axiome |
|---|---|
| `trace_lemma`, `trace_lemma_dot` | propext, Classical.choice, Quot.sound |
| `zd_structure`, `zd_unique` | propext, Classical.choice, Quot.sound |
| `satzZ_closed_B`, `satzZ_closed_of_notMem`, `satzZ_closed` | propext, Classical.choice, Quot.sound |
| `exists_ne_zero_mulVec_of_map`, `SN_bc`, `finrank_subBC` | propext, Classical.choice, Quot.sound |
| `satzZ`, `satzZ_B`, `satzZ_trace`, `satzZ425`, `satzZ425_B`, `satzZ425_trace` | propext, Classical.choice, Quot.sound |
| `sn_of_SN2`, `allNonzero_of_SN1` | propext, Classical.choice, Quot.sound |
| `satzZ_alg`, `satzZ_alg_B`, `satzZ425_alg`, `satzZ425_alg_B`, `satzZ425_alg_trace` | propext, Classical.choice, Quot.sound |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`, kein `decide`.

## 9. Verbrauch

0 Subagenten, 0 Fremdmodell-Anfragen. Die Sitzung dauerte etwa 35 Minuten. Kein Rechenblock dauerte länger als 30 Minuten:
- Der längste Lauf war der erste Bau der Abhängigkeiten aus dem Hauptbaum und den Paketen.
- `Z425.lean` baut in etwa 4 Sekunden, `Z425Alg.lean` in etwa 2 Sekunden.

Die Etappe kam auf 946 Zeilen Lean in zwei Dateien. Die Bestandsaufnahme §4 hatte für E5 600 bis 900 geschätzt.
