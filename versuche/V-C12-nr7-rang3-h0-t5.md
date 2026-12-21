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
