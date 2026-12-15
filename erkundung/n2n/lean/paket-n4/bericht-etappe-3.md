Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „n4“, Etappe 3: Matrixbüschel, Defektbilanz, δ ≤ 2 und Ausschluss von δ = 2

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-n4-etappe3.md`. Die mathematische Vorlage ist `erkundung/n2n/chatgpt-n4-beweisfassung.md`, im Folgenden „die Prosa“, §4.1 und §5.4. Die Büschelschranke steht außerdem in `erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md`, im Folgenden „die Lesenotiz“.

**Lesestand.** `main` auf Commit `ab17370`, darauf habe ich aufgesetzt. Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- `bericht-etappe-1.md` und `bericht-etappe-2.md` ganz;
- die Lean-Dateien `N4Basis.lean` und `N4Quotient.lean` ganz, von `N4Quadric`, `N4Barrier` und `N4Coupling` nur, was die Bauliste und die Berichte über sie sagen;
- aus `lean/YangBounds/` die Definitionen `sumMap`, `skewExt`, `rkComb`, `quotF`, `mixF` und `sCore`;
- die Prosa §1 bis §3.3 und §4.1 bis §5.4, dazu den Anfang von §6;
- die Lesenotiz ganz.

`versuche/` habe ich per Stichwortsuche („Büschel“, „pencil“, „4,2,m“) durchgesehen. Die Treffer betreffen andere Probleme früherer Stufen, nichts davon ist eine Lean-Arbeit zu ⟨4,2,m⟩. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle drei Punkte des Auftrags sind formalisiert, ohne `sorry` und nur mit Standardaxiomen. Die Abbruchregel greift nicht: Einen Fehler in der Prosa habe ich nicht gefunden.

| Datei | Zeilen | Punkt | Inhalt |
|---|---:|---|---|
| `N4Pencil.lean` | 296 | 1 | Polynomargument in λ, Kettenlemma für f + λg, (MP) in allen Ordnungen, (MPmix) |
| `N4Defect.lean` | 532 | 1, 2, 3 | (Def), (BS), δ ≤ 2, Gleichheit in (BS) erzwingt δ = 0, (D1) δ ≤ 1, Anwendung auf f_{w_j} auf U = Y/D, Existenz einer Ergänzung mit maximalrangiger erster Richtung |

Die Bauliste `erkundung/n2n/lean/paket-n4-module.txt` hat zwei neue Zeilen. Der Workflow bleibt unverändert. Die Etappe kam auf 828 Zeilen, geschätzt hatte ich in §1.4 von Etappe 1 600 bis 900.

Die Endaussagen:

```lean
theorem n4_delta_le_two (hmax : ∀ x, finrank K (LinearMap.range (starMap alg x)) ≤
      finrank K (LinearMap.range (starMap alg (w 0))))
    (h1 : SN1 alg) (hr : r ≤ 6 * m + 1)
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin 4 → Fin 4 → K)) :
    sCore (fun j => starMap alg (w j)) ≤ 2

theorem n4_delta_le_one (hmax : …) (h1 : SN1 alg) (hr : r ≤ 6 * m + 1) (hw : …) :
    sCore (fun j => starMap alg (w j)) ≤ 1
```

Beide gelten über jedem unendlichen Körper K (`[Infinite K]`) für eine normalisierte Zerlegung `alg` von ⟨4,2,m⟩. `n4_delta_le_one_gen` ist (D1) am generischen Punkt `genAlgR alg` einer Zerlegung ohne Nullterme. Dort ist der Körper `GField K 3`, und der ist für jedes K unendlich (`infinite_GField`).

## 1. Punkt 1: Blockform, (MP) und (MPmix)

### 1.1 Blockform ohne Blöcke

Die Prosa wählt Komplemente U = P ⊕ N_U und Q = I ⊕ Q′ und schreibt f₁ = diag(1_P, 0) und f_i = (A_i B_i; C_i Z_i). In Lean wähle ich die Komplemente nicht. Die Produkte der Blöcke lassen sich basisfrei ablesen, für n ∈ N = ker f₁:
- Z_g n = 0 heißt g n ∈ I = im f₁;
- B_g n ist ein p mit f₁ p = g n, und C_g B_g n = 0 heißt g p ∈ I;
- A_g B_g n ist ein p′ mit f₁ p′ = g p, und C_g A_g B_g n = 0 heißt g p′ ∈ I.

Wegen g(N) ⊆ I hängt keine dieser Aussagen von der Wahl von p oder p′ ab. Lean beweist sie für jede Wahl.

### 1.2 Das Polynomargument

Die Prosa schließt so: Alle (ρ+1)-Minoren von f₁ + λg verschwinden für unendlich viele λ, also identisch, und dann verschwindet der Schurkomplementblock über F(λ). Lean geht einen anderen, gleichwertigen Weg ohne Minoren und ohne F(λ).

1. `finite_not_injective_add_smul`: Ist T injektiv, so ist T + λS für alle λ außerhalb einer endlichen Menge injektiv. Beweis: Mit einer Linksinversen L von T folgt aus (T + λS)v = 0 die Gleichung LS v = −λ⁻¹ v, also ist −λ⁻¹ ein Eigenwert von LS. Ein Endomorphismus eines endlichdimensionalen Raums hat nur endlich viele Eigenwerte (`Module.End.finite_hasEigenvalue`, über das Minimalpolynom).
2. `finite_finrank_range_lt`: rk(T + λS) < rk T gilt nur für endlich viele λ. Man wendet Schritt 1 auf ein Komplement des Kerns von T an.
3. `pencil_apply_sum`: Entlang einer Kette mit f p₀ = 0 und f p_{j+1} = g p_j für j < k gilt die Teleskopidentität
   (f + λg)(∑_{j ≤ k} (−λ)^j p_j) = −(−λ)^{k+1} g(p_k).
   Für λ ≠ 0 liegt deshalb g(p_k) im Bild von f + λg.
4. `pencil_chain`: Angenommen, rk(f + λg) ≤ rk f für alle λ im unendlichen Körper, aber g(p_k) ∉ I. Setze T(u, a) = f u + a·g(p_k) und S(u, a) = g u auf U × K. Dann gilt rk T = rk f + 1. Für λ ≠ 0 liegt das Bild von T + λS nach Schritt 3 im Bild von f + λg und hat deshalb Rang ≤ rk f < rk T. Das widerspricht Schritt 2 für ein λ ≠ 0 außerhalb der endlichen Ausnahmemenge.

Im Bild der Prosa ist das Kettenlemma das Verschwinden aller Koeffizienten des Schurkomplements λZ_g − λ²C_g(1 + λA_g)⁻¹B_g. k = 0 ist Z_g = 0, und k ≥ 1 ist C_g A_g^{k−1} B_g = 0. Die Prosa braucht nur k ≤ 2.

### 1.3 Die Sätze

Hier ist f : Fin (d+1) → V → Q eine Familie mit f 0 in der Rolle von f₁. Die Voraussetzung `hmax` lautet: Keine Linearkombination der f_i hat größeren Rang als f 0.

| Lean | Aussage | Prosa §4.1 |
|---|---|---|
| `pencil_of_max` | rk(f₁ + λg) ≤ ρ für jede Kombination g und jedes λ | „hat f₁ + λg Rang höchstens ρ für alle λ“ |
| `pencil_chain` | Kettenlemma, alle Ordnungen | Schurkomplement, formale Entwicklung |
| `mp_Z` | g(N) ⊆ I | Z_g = 0 |
| `mp_CB` | n ∈ N, f₁p = g n ⟹ g p ∈ I | C_g B_g = 0 |
| `mp_CAB` | dazu f₁p′ = g p ⟹ g p′ ∈ I | C_g A_g B_g = 0 |
| `mp_single` | die Fälle g = f_i | Einzelgleichungen |
| `mp_mix` | f₁p_i = f_i n, f₁p_j = f_j n ⟹ f_i p_j + f_j p_i ∈ I | (MPmix) C₂B₃ + C₃B₂ = 0 |
| `n4_mp`, `n4_mp_mix` | dasselbe für f_j = f_{w_j} auf U = Y/D | — |

(MPmix) folgt wie in der Prosa aus `mp_CB` für g = f₂ + f₃ mit p = p₂ + p₃, abzüglich der beiden Einzelgleichungen.

Für die Anwendung auf ⟨4,2,m⟩ ist f_j = `fX alg (w j)`. Dabei ist `fX` linear in x (`fX_sum`), und es gilt im f_x = im F_x (`range_fX`). Daraus folgt `hmax` für die f_{w_j}, sobald w₁ maximalen Sternrang hat:

```lean
hmax : ∀ x, finrank K (LinearMap.range (starMap alg x)) ≤
  finrank K (LinearMap.range (starMap alg (w 0)))
```

Das zeigen `rkComb_fXFamily_le` und, für die F_{w_j} auf Y, `rkComb_starFamily_le`. Dass eine solche Ergänzung existiert, sagt `exists_maxRank_completion`: Es gibt ein w mit linear unabhängigem (x₀, w) und maximalem rk F_{w 0}. Der Beweis nimmt ein x mit maximalem rk F_x. Liegt es nicht in K x₀, ergänzt `exists_completion` aus Etappe 2 es zu einer Basis. Liegt es in K x₀, sind alle Ränge null, und jede Ergänzung tut es.

## 2. Punkt 2: (Def), (BS) und δ ≤ 2

### 2.1 Übersetzung der Blockgrößen

Bezeichnungen: N = ker f₁, I = im f₁, ρ = dim I, und f̄_i ist f_i modulo I (`quotF`). Unter I ≅ P entsprechen die Prosagrößen den folgenden Lean-Größen:

| Prosa | Lean | Begründung |
|---|---|---|
| T_i = im B_i | S_i = f_i(N) ⊆ I | B_i n ist das Urbild von f_i n in P |
| b_i^rk = dim T_i | dim f_i(N) | — |
| δ = dim(T₂ + T₃) | `sCore f` = dim(f₂(N) + f₃(N)) | dieselbe Zahl, in Q gemessen |
| R_i = im C_i | im f̄_i | wegen f_i(N) ⊆ I ist im C_i = im f̄_i |
| q = dim(R₂ + R₃) | `qRank f` | — |
| C_i B_i = 0, also T_i ⊆ ker C_i | f₁⁻¹(f_i(N)) ⊆ ker f̄_i (`comap_le_ker_quotF`) | — |
| ker C_i = T_i | ker f̄_i = f₁⁻¹(f_i(N)) (`ker_quotF_eq`) | — |
| e_T = dim(T₂ ∩ T₃) | dim(f₂(N) ∩ f₃(N)) | — |
| e_R = dim(R₂ ∩ R₃) | dim(im f̄₂ ∩ im f̄₃) | — |

Die Dimensionsformel dim f₁⁻¹(S) = dim N + dim S für S ⊆ I ist `finrank_comap_of_le_range`.

### 2.2 Die Sätze

Die abstrakten Sätze setzen nur Z_i = 0 und C_i B_i = 0 voraus (`hZ`, `hCB`). Die Fassungen mit `pencil_` holen diese aus `hmax` über einem unendlichen Körper.

| Lean | Aussage | Prosa |
|---|---|---|
| `defect_single` | b_i + c_i ≤ ρ, also ε_i ≥ 0 | „ε_i = ρ − b_i − c_i ≥ 0“ |
| `defect_balance`, `pencil_defect_balance`, `n4_defect_balance` | δ + e_T = b₂ + b₃, q + e_R = c₂ + c₃, δ + q + (ε₂ + ε₃ + e_T + e_R) = 2ρ | (Def) |
| `defect_bound`, `pencil_bound`, `n4_pencil_bound` | q + δ ≤ 2ρ, l + δ ≤ 3ρ | (BS) |
| `n4_delta_le_two` | δ ≤ 2 bei r ≤ 6m + 1 | §4.1, letzte Zeile |

(Def) steht in ℕ ohne Subtraktion auf der linken Seite. Die ε_i sind als ρ − b_i − c_i in ℕ geschrieben. Das ist erlaubt, denn `defect_single` gibt b_i + c_i ≤ ρ.

**δ ≤ 2.** Aus (Zahl) folgt 3ρ + 2δ ≤ l + 6 (`n4_count` aus Etappe 2), aus (BS) folgt l + δ ≤ 3ρ, also 3δ ≤ 6.

## 3. Punkt 3: δ = 2 ausgeschlossen

| Lean | Aussage | Prosa §5.4 |
|---|---|---|
| `ker_quotF_eq` | aus ε_i = 0 folgt ker f̄_i = f₁⁻¹(f_i(N)) | „ker C_i = T_i“ |
| `defect_eq_zero` | q + δ = 2ρ und (MPmix) erzwingen δ = 0 | der Schluss von §5.4 |
| `pencil_eq_zero` | dasselbe unter `hmax` | — |
| `n4_delta_le_one`, `n4_delta_le_one_gen` | δ ≤ 1 bei r ≤ 6m + 1 | (D1) |

**Beweisgang von `defect_eq_zero`**, wie in der Prosa:
1. Aus q + δ = 2ρ und (Def) verschwinden alle vier Summanden: ε₂ = ε₃ = 0, f₂(N) ∩ f₃(N) = 0 und im f̄₂ ∩ im f̄₃ = 0.
2. ε_i = 0 gibt ker f̄_i = f₁⁻¹(f_i(N)): Die Inklusion ⊇ ist C_i B_i = 0, und die Dimensionen stimmen überein.
3. Sei n ∈ N, und seien p₂, p₃ mit f₁p₂ = f₂n, f₁p₃ = f₃n gewählt. (MPmix) sagt f̄₂(p₃) = −f̄₃(p₂). Das liegt in im f̄₂ ∩ im f̄₃ = 0, also sind f̄₂(p₃) = 0 und f̄₃(p₂) = 0.
4. Nach Schritt 2 liegt p₃ in f₁⁻¹(f₂(N)). Also liegt f₃n = f₁p₃ in f₂(N) und damit in f₂(N) ∩ f₃(N) = 0. Ebenso ist f₂n = 0. Dann ist δ = 0.

**Beweisgang von (D1).** Angenommen δ = 2. Aus 3ρ + 4 ≤ l + 6 und l + 2 ≤ 3ρ folgt l = 3ρ − 2. Mit l = ρ + q (`finrank_range_sumMap_eq`) folgt q + δ = 2ρ. Nach `pencil_eq_zero` ist dann δ = 0, ein Widerspruch.

## 4. Abweichungen von der Prosa

1. **Polynomargument über Eigenwerte statt über Minoren und F(λ)** (Abschnitt 1.2). Die Aussage ist dieselbe. Lean zeigt außerdem alle Ordnungen der Entwicklung, nicht nur die ersten drei Koeffizienten.
2. **Keine Wahl von Komplementen P, Q′.** A_i, B_i, C_i, Z_i kommen nicht vor; ihre Produkte stehen basisfrei (Abschnitte 1.1 und 2.1). T_i ⊆ P wird durch das isomorphe Bild f_i(N) ⊆ I ersetzt, und e_T ist dim(f₂(N) ∩ f₃(N)).
3. **Maximalität statt Generizität von x₁.** Lean verlangt von w₁ nur rk F_{w₁} = max_x rk F_x (`hmax`), nicht, dass x₁ generisch gewählt ist. Mehr braucht §4.1 nicht: Benutzt wird nur, dass f₁ + λg für jede Kombination g Rang ≤ ρ hat.
4. **(MP) für jede Kombination g = ∑ γ_j f_j**, auch mit einem f₁-Anteil. Die Prosa nimmt nur Kombinationen von f₂ und f₃. Das ist allgemeiner, aber gleichwertig.
5. **δ-Schranken auf Y statt auf U.** `n4_delta_le_two` und `n4_delta_le_one` sprechen über δ = `sCore` der Familie F_{w_j} auf Y, wie `n4_count`. Dieselbe Zahl ist δ auf U (`sCore_qF`, `n4_quotient_ranks` aus Etappe 2). (MP), (MPmix), (Def) und (BS) stehen zusätzlich auf U, wie in der Prosa. Die abstrakten Sätze gelten für jede Familie, also für beide Lesarten.
6. **r ≤ 6m + 1 statt r = 6m + 1** für δ ≤ 2 und δ ≤ 1, wie in Etappe 2.
7. **Ohne h.** Die Prosa notiert für δ = 2 auch h = 3ρ + 1. Der Ausschluss braucht nur l und q; h geht nur über (Zahl) ein.
8. **Unendlicher Körper als Voraussetzung `[Infinite K]`** der abstrakten Sätze und der n = 4-Fassungen. Am generischen Punkt ist sie für jedes K erfüllt (`infinite_GField`). Die Prosa hat dafür F = K(z).

## 5. Lesung der Prosa an den formalisierten Stellen

Ich habe die Schritte von §4.1 und §5.4 und die Büschelschranke der Lesenotiz mit den Lean-Beweisen verglichen. Einen Fehler habe ich nicht gefunden. Im Einzelnen:
- **(MP).** „Da F unendlich ist, verschwinden alle (ρ+1)-Minoren identisch“ setzt voraus, dass ρ das Maximum über alle x ist, nicht nur über die gewählte Basis. Die Prosa definiert ρ so (§2.1), und Lean verwendet es so.
- **(MPmix).** Die Herleitung aus g = f₂ + f₃ und den Einzelgleichungen stimmt.
- **(Def).** Die Bilanz stimmt, auch die Identifikationen δ = dim T und q = dim(R₂ + R₃) aus Z_i = 0.
- **(BS) und δ ≤ 2.** Die Rechnung stimmt. Die Lesenotiz nennt die Büschelschranke ein Ergebnis des Begleitchats, das gegengelesen werden müsse. Die Lean-Fassung ersetzt keine Gegenlesung im Sinn des Protokolls. Sie zeigt aber, dass die Schlüsse von §4.1 aus (MP), (Zahl) und den Dimensionsformeln folgen.
- **§5.4.** Der Schluss ist vollständig, und er braucht keine positive Kerndimension, wie die Prosa sagt. `n4_delta_le_one` hat keine Voraussetzung an s = dim D.

## 6. Workflow, Bauliste und Bau

**Bauliste.** `N4Pencil` und `N4Defect` stehen in dieser Reihenfolge nach `N4Coupling`. `N4Pencil` importiert `N4Quotient` und `Mathlib.LinearAlgebra.Eigenspace.Minpoly`, `N4Defect` importiert `N4Pencil`. Keine bestehende Datei ist geändert.

**Workflow.** Unverändert. Die Pfade `paket-n4/**` und `paket-n4-module.txt` lösen ihn schon aus.

**Lokaler Ablauf.** Lean `v4.36.0` kam aus den GitHub-Releases, der Mathlib-Cache über `lake exe cache get`. Die Schritte des Workflows habe ich mit `.github/scripts/erkundung_pakete.py` und der neuen Liste nachgespielt:
- `stage` hat alle 16 Dateien kopiert;
- `lake build` der 16 Module endete mit Exit 0;
- die beiden neuen Dateien erzeugen keine Warnung;
- `sorry-check` meldet `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report` melden `AXIOM-SUMMARY|theorems=423|nonstandard=0`, davon 27 Sätze in `N4Pencil` und 44 in `N4Defect`, Hilfssätze eingeschlossen.

Danach habe ich die Kopien unter `lean/YangBounds/` wieder entfernt; `git status` zeigt unter `lean/` nichts. In Actions läuft das Paket mit dem Pull Request.

**Axiome.** `#print axioms` am Ende der beiden neuen Dateien, lokal:

| Satz | Axiome |
|---|---|
| `YangBounds.N4.finite_not_injective_add_smul` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finite_finrank_range_lt` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.pencil_apply_sum` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.pencil_chain` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.pencil_of_max` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.mp_Z` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.mp_CB` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.mp_CAB` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.mp_single` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.mp_mix` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_comap_of_le_range` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.defect_single` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.defect_balance` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.defect_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.defect_eq_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.pencil_defect_balance` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.pencil_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.pencil_eq_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.starMap_sum` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.fX_sum` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.rkComb_starFamily_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.rkComb_fXFamily_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.exists_maxRank_completion` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_mp` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_mp_mix` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_defect_balance` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_pencil_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_delta_le_two` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_delta_le_one` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_delta_le_one_gen` | `propext`, `Classical.choice`, `Quot.sound` |

Das Paket benutzt weder `sorryAx` noch eigene Axiome oder `native_decide`.

## 7. Offene Punkte

- **Nicht geschafft, nicht im Paket:** nichts aus diesem Auftrag.
- **Prüfung.** Prüfen müsste man vor allem, ob die Aussagen die Prosa-Objekte richtig wiedergeben:
  - die Voraussetzung `hmax` als Lesart von „x₁ maximalrangig“;
  - die basisfreie Übersetzung der Blöcke (Abschnitt 2.1), besonders T_i ↦ f_i(N);
  - δ als `sCore` der Familie auf Y.

  Die Beweise hat Lean geprüft.
- **Für Etappe 4.** Etappe 4 (Moonshot §§2–4) und Etappe 5 (Prosa §§4.2–6) können auf `n4_delta_le_one` und `exists_maxRank_completion` aufsetzen. Die Blockfakten, die Etappe 5 braucht ((Tline), (SI), rk C_i ≤ ρ − 1), lassen sich in derselben basisfreien Sprache schreiben: rk C_i = rk f̄_i, ker C_i ⊇ f₁⁻¹(f_i(N)). Für den Basiswechsel x₃ ↦ x₂ + λx₃ aus §4.3 dürfte `finite_finrank_range_lt` genügen, angewandt auf die C-Anteile von f₂ + λf₃: Ein bei λ = 0 erreichter Rang bleibt außerhalb endlich vieler λ erhalten.

## Verbrauch

| Posten | Wert |
|---|---|
| Subagenten | 0 |
| Fremdmodell-Anfragen | 0 |
| längster Rechenblock | Download des Mathlib-Caches und Bau der Abhängigkeiten, je unter fünf Minuten |
| Paketbau | wenige Sekunden pro neue Datei |
