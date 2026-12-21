# V-C12-nr7-rang3-h0-t5 · `H₀ / 𝒟_rel / (T₄, T₅)` mit `(E, E′, j₀, k)` für C₁₂ Nr. 7 (Rang 3)

- **Ziel (übernommen aus [`auftrag-antigravity-c12-nr7-nr8.md`](../erkundung/a10-a12/auftrag-antigravity-c12-nr7-nr8.md)):** Ausschluss des verbleibenden Rang-3-Astes von C₁₂ Nr. 7 über F₂ (`(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1), rk R = 3`, `U_F = E j₀ = E′ k`, `j₀` binär auf `{P₀, Q₁} ⊂ {E = 0}`).
- **Idee (hergeleitet):** Übertragung der in Nr. 8 erfolgreichen Reduktion auf den binären Fehlerkern `H₀ = ker Λ` (`dim 3`), den Raum `𝒟_rel` (`dim 5`, Basis `T₄ = e₂ ⊗ j₀` und `T₅` mit `s ∣ V₀` und `s(A_t × T₅(Q_t)) = t V₀`) und die binäre Koordinatenrelation von `T₅` in `W*`, gekoppelt mit `U_F = E′ k` (wo `k` für `P₀ ∈ {E′ = 0}` binär ist) und der Frobenius-Kürzung an `r₄ U_F`.
- **Was trägt (hergeleitet und nachgerechnet in [`verify_nr7_r3.txt`](../erkundung/a10-a12/antigravity-c12-nr7-nr8/verify_nr7_r3.txt)):**
  - Unterfall I (`α · Q₁ = 0` und entweder `j₀ ∈ H₀ P₁` oder `c_g = 0`) fällt vollständig wie Nr. 8.
  - Für `P₀ ∈ {E′ = 0}` ist `k = k₀` binär (`Z_{E′}` injiziert via `E′` in `U`).
  - In Unterfall II (`j₀ ∈ H₀ P₁, α · Q₁ = 1`) ist `κ = 1 + ζ` eindeutig; bei `P₀ ∈ {E′ = 0}` fallen `4` von `8` `(E′, r₄)`-Paaren (`r₄ = E′` mangels `supp(U)`-Rahmen, `r₄ = E′ + Y₀` wegen dreier nichtkollinearer Nullstellen von `p`).
- **Woran es scheiterte (hergeleitet):**
  - Anders als in Nr. 8 liegt `j₀` in `H P₁` (statt außerhalb). Dadurch bleiben zwei nicht durch den lokalen `T₅`-/`Frobenius`-Filter allein ausgeschlossene Unterfälle:
    1. **Unterfall II** (`j₀ ∈ H₀ P₁, α · Q₁ = 1`): `r_j = s_j + μ_j r₄ + ζ p_j` enthält den `ζ p_j`-Term, sodass `κ = 1 + ζ` auf `2` Farbe-1- und `10 + 2` Farbe-2-Rahmen (`1 + 3` bei den `4` überlebenden Paaren mit `P₀ ∈ {E′ = 0}`) konsistent bleibt.
    2. **Unterfall III** (`j₀ ∉ H₀ P₁, (α · Q₁, c_g) ≠ (0, 0)`): `α · a` legt `r₄` nicht mehr fest (`γ j₀ = (α · a) h₄ + ∑(s_j + μ_j (α · a)) h_j`); die lokale Rahmenkompatibilität ist für alle `4` Farbe-1- und `12` Farbe-2-Rahmen erfüllt.
- **Was fehlt:** Für Unterfall II ein gemeinsamer Lift / `Z₄`- und Brent-Filter in `W = F₂¹²` für `(H₀, T₅, j₀)` mit `Q = c Q_F + E j₀ + B′ R`; für Unterfall III eine Kopplung von `r₄` an `α · a` (bzw. `Q₄ = E E′`) sowie bei `P₀ ∉ {E′ = 0}` ein Umgang mit einem möglichen reinen `p`-Wert von `k` am Defektatom von `P₀`.
- **Runde und Datum:** `antigravity-c12-nr7-nr8`, 21.12.2026.

## Fortsetzung `antigravity-c12-nr7-unterfaelle` (21.12.2026)

- **Ansatz (hergeleitet und nachgerechnet in [`antigravity-c12-nr7-unterfaelle.md`](../erkundung/a10-a12/antigravity-c12-nr7-unterfaelle.md)):** Globale Normierung `E ∩ E′ = Q₂` (`E′ = Y₁ + Y₂` ohne Binaritätsannahme an `k`), explizite Kopplung von `r₄` an `(α, β)` in Unterfall III (inkl. Bestimmung von `E′(A_t)` über `h₄′ ∈ {ζ, 1+ζ}` bzw. `{0, 1}` auf `supp(U)` und Ausschluss von `rk(s′) ≤ 2`), anschließend gemeinsamer Lift im 11-dimensionalen Quotienten `W₀ = W / ⟨w₀⟩` mit exakter `T₅`-Pfadsignatur `Σ₅`, eindeutigen 7-Punkt-`Sym₂(A)`-Schifts, Punkt-Direktheit, `Z₄`- und Brent-Filter.
- **Was trägt ([`verify_reductions.txt`](../erkundung/a10-a12/antigravity-c12-nr7-unterfaelle/verify_reductions.txt), [`check_ii.txt`](../erkundung/a10-a12/antigravity-c12-nr7-unterfaelle/check_ii.txt), [`check_iii.txt`](../erkundung/a10-a12/antigravity-c12-nr7-unterfaelle/check_iii.txt)):**
  - Sämtliche `SINGLE`-Fälle fallen (`IIa-1`, `IIa-2`, `IIb` sowie alle 9 `III SINGLE`-Fälle mit `leaves = 0, surv_all = 0`).
  - `IIa-1 TRIPLE`, `IIa-2 TRIPLE` sowie 4 der 6 `III TRIPLE`-Modelle mit `rk(s′) = 3` (`c_λ = 0, β = Y₀` und `c_λ = 1, β ∈ {Y₀, Y₁, Y₀+Y₁}`) fallen (`surv_all = 0`).
- **Woran der vollständige Ausschluss scheiterte:** Im `W₀`-Quotienten überleben genau **zwei** `TRIPLE`-Modelle (mit `E′ = Y₁ + Y₂` und Dreier-Defektatom bei `P₀`, jeweils mit `dim = 20`-Zeuge):
  1. **`IIb TRIPLE`:** `r₄ = E′`, `p = (P₁, Y₂, E′)`, `s = (P₁, Y₂, 0)` (`E′ · T₅ = P₁ T₁ + Y₂ T₂`).
  2. **`III TRIPLE` (`c_λ = 0, β ∈ {Y₁, Y₀+Y₁}`):** ein Modell bis auf `M(x₀,x₁,x₂) = (x₀, x₁+x₀, x₂+x₀)`, `s′ = (Y₀+Y₂, Y₂, E′)`, `E′ · T₅ = 0`, `β · T₅ = s′ · T + j₀`.
- **Was fehlt:** Ein vollständiger 12-dimensionaler Lift in `W = W₀ ⊕ ⟨w₀⟩` (inkl. der zwölften Koordinate `w₀` bzw. `g`), die explizite Kompatibilität der drei Produkte `(Q₁, Q₂, Q₃)` des Dreier-Defektatoms bei `P₀` (`P₀ ⊗ R`-Relation in der vierten Koordinate und `T₅(Q_c)` am Punkt `P₀`) sowie der volle 36-dimensionale Brent-Ausgangsrang auf `20` guten Paaren, `3` Dreier-Produkten und `16` `Ω`-Produkten.


## Fortsetzung `opus-c12-nr7-a1` (21.12.2026)

- **Lücke A1, Weg über die Rahmenzählung (gescheitert, nachgerechnet in [`a1_kegelschnitt.txt`](../erkundung/a10-a12/opus-c12-nr7-a1/a1_kegelschnitt.txt)):** Ich habe alle Quadriken `Y₀ℓ + μY₁Y₂` mit `μ ≠ 0` gegen die 24 Farbrahmen aufgezählt. Es bleiben 612 maximale Rahmenmengen mit beiden Farben, bis zu acht Rahmen groß. Ohne Kenntnis der Rahmen auf `supp(U)` schließt dieser Weg nicht.
- **Lücke A1, formaler Weg (hergeleitet in [`opus-c12-nr7-a1.md`](../erkundung/a10-a12/opus-c12-nr7-a1.md) §1.2):** Er benutzt die übernommenen Kerne in den Graden 2 und 3 aus `chatgpt-c12-f2-e11-hebel.md` §3. Damit liegt jede annullierende Quadrik in `E·P₁`, und `q = 0` folgt. Der Weg ist nicht gescheitert. Er steht hier nur, damit klar ist, dass die Rahmenzählung unnötig ist.
- **IIa:**
  - Die Normalformen habe ich nachgerechnet und dabei ein drittes Modell `IIa-3` gefunden: `r₄ = Y₀+Y₁+Y₂`.
  - `IIa-1` und `IIa-2` fallen am Projektionstest `(L, j₀)` (vermutet).
  - **Woran der Ausschluss von `IIa-3` scheiterte:** Es besteht den κ-Test. Es besteht den Projektionstest `(L, j₀)` mit `m = s`, weil es zwei Farbe-1-Rahmen mit `Y₁(A) ∈ {0, s}` und zwei Typ-0-Rahmen hat. Es besteht auch den allgemeinen Projektionstest über `span(T_j, T₅)`; dort tragen bei konservativem Y-Träger nur drei Paare.
- **Was fehlt:** ein Lift für `IIa-3` mit `r₄(P₀) = 1`, der nur notwendige Filter benutzt.
