Außerhalb der Stufen, ungeprüft, kein Status.

# Kernsatz für Pappus-Blöcke in Lean, Etappe 1: Ergänzung (Satz A)

Vorlage: `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` §1, §2 und „Plan für Lean“, Stufen 1 und 2, mit den Präzisierungen aus `erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-kernsatz.md` §1.2.

## Datei

- `KernsatzAlgebra.lean` (Modul `YangBounds.KernsatzAlgebra`), gebaut über `paket-a9-module.txt` und `.github/workflows/erkundung-pakete.yml`. Der Pfadfilter des Workflows nennt jetzt auch `paket-kernsatz/**`.
- Einzige Projekt-Abhängigkeit ist `MatMulRank.Definitions` (`BilinearAlgorithm`, `tensorRank`). Keine Zertifikatsdaten, kein `sorry`, kein `native_decide`, kein `decide`.

## Inhalt

- `pair X Y = ∑ i j, X i j * Y i j` ist die Eintragspaarung ⟨X, Y⟩.
- `nonempty_of_span` (Spannkriterium): Liegen für eine aufspannende Familie `Y κ` alle Funktionen `(A, B) ↦ ⟨Y κ, A B⟩` im Spann von `r` Produkten, so gibt es ein Verfahren der Länge `r`. Das ersetzt die duale Basis aus Fables Beweis: Die Ausgabematrizen entstehen aus den Koeffizienten der Matrixeinheiten.
- `KernTerm`, `Q`, `W`, `corner`, `vec`: Kernterm `(g, h, ρ, s)` mit `Q = g ρᵀ`, `W 0 = g sᵀ`, `W 1 = h ρᵀ`, `W 2 = (g + h)(ρ − s)ᵀ`. Die Farben heißen hier 0, 1, 2 statt 1, 2, 3.
- `sigU`, `sigV`, `tauU`, `tauV`: die Tabelle aus §1. `tauForm k` ist τᵏ als lineare Form in X, geschrieben als `X ↦ ⟨X, A (u vᵀ) B⟩`.
- `pair_mul_eq_sig_add_tau`: Gleichungen (1) und (2) mit der Tabelle, ⟨a bᵀ, AB⟩ = σᵏ + τᵏ, beide Summanden Produkte.
- `kern_prod`: Gleichung (3).
- `satzA`: Satz A. Abweichung von der Vorlage: (A1) wird nur als „die `Q t` und `X j` spannen den Matrizenraum auf“ verlangt, ohne Unabhängigkeit. Die Länge ist dann ℓ + 2|J|.
- `satzA_basis`: Satz A mit (A1) wie in der Vorlage (Basis). Länge `2 n m − ℓ`, für n = 3 also 6m − ℓ.
- `satzA'`: Folgerung A′ ohne jede Voraussetzung, als Zählung: R(⟨n,2,m⟩) ≤ ℓ + 2(dim P₀ + dim P₁ + dim P₂ + nm − dim U). Beweis wie in der Gegenlesung §1.2: Basen der Eckräume aus den Erzeugern `W k t`, dann Ergänzung der gemeinsamen Familie durch Matrixeinheiten (gewählt über den Quotienten nach U).
- `satzA'_direct`, `satzA'_direct_three`: Folgerung A′ in Dimensionsform. Die Voraussetzung dim U = ℓ + dim P₀ + dim P₁ + dim P₂ ist (Z1) und (Z2) zusammen. Dann R(⟨n,2,m⟩) ≤ 2nm − ℓ, für n = 3 also 6m − ℓ. Diese Form braucht Satz B, Schritt 4.

Alle Sätze gelten für beliebige Körper und beliebiges n (Zeilenzahl), nicht nur n = 3.

## Satzköpfe (wörtlich)

Gemeinsamer Rahmen: `namespace MatMulRank.Kernsatz`, `variable {K : Type*} [Field K]`, für die Sätze ab `satzA` zusätzlich `variable {n m : ℕ} {T J : Type*} [Fintype T] [Fintype J]`.

```lean
theorem nonempty_of_span {n l m : ℕ} {ι κ : Type*} [Fintype ι]
    (α : ι → Matrix (Fin n) (Fin l) K →ₗ[K] K) (β : ι → Matrix (Fin l) (Fin m) K →ₗ[K] K)
    (Y : κ → Matrix (Fin n) (Fin m) K) (hY : span K (Set.range Y) = ⊤)
    (h : ∀ k, midForm 1 (Y k) ∈ span K (Set.range fun i => prodFun (α i) (β i))) :
    Nonempty (BilinearAlgorithm K n l m (Fintype.card ι)) := …

theorem kern_prod {n m : ℕ} (τ : KernTerm K n m)
    (AB : Matrix (Fin n) (Fin 2) K × Matrix (Fin 2) (Fin m) K) :
    pair τ.prodU AB.1 * pair τ.prodV AB.2 =
      midForm 1 τ.Q AB - tauForm 0 (τ.W 0) AB + tauForm 1 (τ.W 1) AB -
        tauForm 2 (τ.W 2) AB := …

theorem satzA (τ : T → KernTerm K n m) (a : J → Fin n → K) (b : J → Fin m → K)
    (col : J → Fin 3)
    (hA1 : span K (Set.range (Sum.elim (fun t => (τ t).Q) fun j => vecMulVec (a j) (b j))) = ⊤)
    (hA2 : ∀ t k, (τ t).W k ∈
      span K (Set.range fun j : {j // col j = k} => vecMulVec (a j) (b j))) :
    Nonempty (BilinearAlgorithm K n 2 m (Fintype.card T + 2 * Fintype.card J)) := …

theorem satzA_basis (τ : T → KernTerm K n m) (a : J → Fin n → K) (b : J → Fin m → K)
    (col : J → Fin 3)
    (hli : LinearIndependent K (Sum.elim (fun t => (τ t).Q) fun j => vecMulVec (a j) (b j)))
    (hA1 : span K (Set.range (Sum.elim (fun t => (τ t).Q) fun j => vecMulVec (a j) (b j))) = ⊤)
    (hA2 : ∀ t k, (τ t).W k ∈
      span K (Set.range fun j : {j // col j = k} => vecMulVec (a j) (b j))) :
    Nonempty (BilinearAlgorithm K n 2 m (2 * n * m - Fintype.card T)) := …

theorem satzA' (τ : T → KernTerm K n m) :
    tensorRank K n 2 m ≤ Fintype.card T +
      2 * (∑ k, finrank K (cornerSpace τ k) + (n * m - finrank K (termSpace τ))) := …

theorem satzA'_direct (τ : T → KernTerm K n m)
    (hdim : finrank K (termSpace τ) = Fintype.card T + ∑ k, finrank K (cornerSpace τ k)) :
    tensorRank K n 2 m ≤ 2 * n * m - Fintype.card T := …

theorem satzA'_direct_three {m : ℕ} (τ : T → KernTerm K 3 m)
    (hdim : finrank K (termSpace τ) = Fintype.card T + ∑ k, finrank K (cornerSpace τ k)) :
    tensorRank K 3 2 m ≤ 6 * m - Fintype.card T := …

```

Hilfsdefinitionen (wörtlich):

```lean
def cornerSpace (τ : T → KernTerm K n m) (k : Fin 3) : Submodule K (Matrix (Fin n) (Fin m) K) :=
  span K (Set.range fun t => (τ t).W k)

def termSpace (τ : T → KernTerm K n m) : Submodule K (Matrix (Fin n) (Fin m) K) :=
  span K (Set.range fun t => (τ t).Q) ⊔ ⨆ k, cornerSpace τ k
```

## Axiomausgabe

Lokaler Bau (Lean 4.36.0, Mathlib laut `lean/lake-manifest.json`), Ausgabe der `#print axioms` am Dateiende:

```
'MatMulRank.Kernsatz.nonempty_of_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.kern_prod' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.satzA' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.satzA_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.satzA'' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.satzA'_direct' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.satzA'_direct_three' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Lauf in Actions

Stand `dd58a777` (Commit „Kernsatz: Ergänzung in Lean“), beide Läufe grün:

- Pakete (`erkundung-pakete.yml`, baut `YangBounds.KernsatzAlgebra` mit Sorry-Prüfung und Axiomliste): https://github.com/Justus42/matmul-rank-n2m/actions/runs/49097944606
- Eigenes Projekt `lean/`: https://github.com/Justus42/matmul-rank-n2m/actions/runs/49097944613

Der folgende Commit ändert nur diesen Bericht.

## Offen

- Satz B, Netz, Satz F und die Endpunkte folgen in den Etappen 2 und 3.
- Nichts hiervon ist geprüft. Die Lean-Sätze stehen außerhalb von `lean/` und gehen in keinen Endsatz ein.
