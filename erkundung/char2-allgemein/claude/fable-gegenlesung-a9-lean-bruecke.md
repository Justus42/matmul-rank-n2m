> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 18:18
> - Batch: Auftrag claude:msgbatch_01DF8GnNKQs6k4ajG3a8189c, abgegeben 10.12.2026, 18:10, fertig 10.12.2026, 18:14
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 98.264 · Ausgabe 34.484 (davon Denken 28.691)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,08 US-$ (Eingabe 98.264 × 4 $/M, Ausgabe inkl. Denken 34.484 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Vorbemerkung.** Abgeglichen habe ich nur gegen die vier beigefügten Lean-Dateien. Die Zeilenangaben der drei Stellen stimmen nach Durchzählen: `K327Defs:175 mem_J30`, `:184 Theta_apply`, `FamBrent:51 brent_groups_gen`, `:124 decomp_gen`, `K327Operators:88 split_operators`, `K327Fibers:231 fiber_decomposition`. Alles, was der Bericht aus `Slope*`, `Fam3K*`, `R328*`, `SlopeSixteenCharTwoClose` bezieht, liegt nicht bei und ist unten als nicht nachgeprüfter Eingang markiert.

## Stelle 1 — §2.2 (iii)–(iv): **trägt** (bedingt auf §2.2 (i)–(ii) und die Zahlen aus §2.1)

**Θ-Abgleich.** `Theta_apply` lautet `Theta alg j = ∑ i, bVec alg i * j i`. Das Koszul-Tripel κ_{ij,l} (i<j) hat an Position i den Eintrag a_j h_l und an Position j den Eintrag −a_i h_l. Es liegt in J30 nach `mem_J30`: die Einträge sind in J, weil h_l∈H, und a_i a_j h_l − a_j a_i h_l = 0. Dann

Θ(κ_{ij,l}) = (a_j b_i − a_i b_j) h_l.

Mit n=a×b und a₀=1 ergibt das:
- Θ(κ_{01,l}) = −n₂h_l
- Θ(κ_{02,l}) = +n₁h_l
- Θ(κ_{12,l}) = −n₀h_l

Die zweite Form aus `decomp_gen` (`Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2` auf J30) liefert dasselbe, mit c₁=n₂ und c₂=−n₁:
- κ_{01,l} ↦ −c₁h_l
- κ_{02,l} ↦ −c₂h_l
- κ_{12,l} ↦ (c₁a₂−c₂a₁)h_l = (a₂b₁−a₁b₂)h_l

Auf Y ist b=b₀a, also sind alle drei Ausdrücke null. Die Behauptung „bis auf Vorzeichen/Permutation n_i h_l, auf Y null" stimmt mit beiden Lean-Formeln überein.

**Unabhängigkeit der neun Tripel.** Sei Σκ-Kombination = 0 mit Koeffizienten x_{ij,l}. Position 0 gibt Σ_l(x_{01,l}a₁h_l + x_{02,l}a₂h_l)=0, Position 1 danach Σ_l x_{12,l}a₂h_l=0. Mit der Basis a_ih_l von J aus (i) sind alle Koeffizienten null. `Set.InjOn (Theta alg) (J30 alg)` in `decomp_gen` hat nur die Hypothese `Scaled`. Die neun Θ-Spalten haben also Rang 9 über F.

**(iii).** Aus Σd_if_i=0 und f_i(ω)=λ_ω n_{ω,i}² folgt mit e_i²=d_i in Charakteristik 2:

λ_ω Σe_i²n_i² = λ_ω(e·n_ω)² = 0.

Also ist λ_ω=0 oder e·n_ω=0, in beiden Fällen (e·n_ω)f_j(ω)=0. Mit f_j=Σ_lφ_{jl}h_l≠0 ergibt das Σ_{i,l}e_iφ_{jl}(n_ih_l)=0 auf Ω und trivial auf Y. Der Koeffiziententensor e⊗φ_j ist nicht null, weil d≠0 und f_j≠0. Die Erweiterung F(√d₀,√d₁,√d₂) existiert (rein inseparabel), und der Rang bleibt 9. Widerspruch. Das Argument ist vollständig und braucht den Algorithmus über der Erweiterung nicht.

**(iv).** In den Koordinaten j_k=ΣT_{k,i,l}a_ih_l haben die Koszul-Tripel T_{k,k,l}=0, während j=(a_ih_i) den Eintrag T_{k,k,k}=1 hat. j liegt in J30, weil Σa_i²f_i=0. Das sind also zehn unabhängige Elemente von J30.

Die Identität Σa_ib_in_i²=n₀n₁n₂ habe ich ausmultipliziert. Das Produkt (a₁b₂+a₂b₁)(a₂b₀+a₀b₂)(a₀b₁+a₁b₀) hat acht Terme. Der Term a₀a₁a₂b₀b₁b₂ tritt doppelt auf und fällt weg. Übrig bleiben

a₁²a₂b₀²b₂ + a₀²a₁b₁b₂² + a₀a₁²b₀b₂² + a₀a₂²b₀b₁² + a₁a₂²b₀²b₁ + a₀²a₂b₁²b₂,

und das sind genau die sechs Terme von a₀b₀n₀²+a₁b₁n₁²+a₂b₂n₂². Die zehn Θ-Spalten sind also λ_ω mal die zehn kubischen Monome in n_ω (drei n_i³, sechs n_in_l², dazu n₀n₁n₂).

Aus der Bijektivität von Θ:J30→F^Ω folgt: keine Zeile ist null, also λ_ω≠0 für alle ω. Die Monom-Matrix ist invertierbar, also sind die Normalen unisolvent und projektiv paarweise verschieden.

**Was aus den Beilagen nicht nachprüfbar ist:**
- Die Basis a_ih_l von J (aus (i)).
- f(ω)=λ_ωn_ω^[2], also Σb_i²f_i=0 auf Ω (aus (ii), über `witness_kernel_diag` und `brentQ_apply`).
- dim J30=10=|Ω|.

Die restliche Bijektivität ist elementar: Z⊆F^Ω, weil c_i|_Y=0; injektiv nach `decomp_gen`.

## Stelle 2 — §2.4: **trägt** (zwei Präzisierungen, keine Reparatur)

**Satzkopf `split_operators`:**
```
(X : Finset (Fin r)) (M : Submodule K (Fin r → K)) (b : Fin r → K)
(hMX : M ≤ KOn X) (hspan : KOn X ≤ M ⊔ M.map (LinearMap.mulLeft K b))
(hdim : X.card = 2 * finrank K M) :
∃ τ ν, (∀ m ∈ M, τ m ∈ M ∧ ν m ∈ M) ∧ (∀ m ∈ M, b * b * m = b * τ m - ν m) ∧
  (∀ m ∈ M, ∀ m' ∈ M, ∀ m'' ∈ M, b * m' - m'' = b * b * m → τ m = m' ∧ ν m = m'')
```

Instanz: r=44, X=`Yset`, M=W=`(Kprime alg).map (onSet Y)`, b=`bVec alg 0`.

| Hypothese | Abgleich |
|---|---|
| `hMX` | Trivial (`onSet_mem_KOn`). |
| `hspan` | `decomp_gen`, 1. Konjunkt: `Kpp ⊔ (Kprime).map (mulLeft (bVec 0)) = ⊤`. Für v∈KOn Y: v=x+b₀k, also v=onSet_Y x + b₀·onSet_Y k. Nötig ist onSet_Y(K″)=W, das folgt aus K″=K′+F^Ω. Dasselbe Muster steht im Lean-Text von `operators` (`hKYeq`, `hspan`) für m=7. |
| `hdim` | 34=2·17. Nötig: dim K′=17, \|Y\|=34, Injektivität von onSet_Y auf K′. Letztere braucht U=0 und Y∪Ω=alles; das folgt aus SC, weil Rang ≥1 und eine 3×2-Matrix Rang ≤2 hat. |

Erfüllt, sofern dim K′=17, |Y|=34, U=0 und K″=K′⊕F^Ω aus §2.1 stehen (Beilagen fehlen). Aus `decomp_gen` selbst kommen Z⊆K″ (letztes Konjunkt mit ω_{0k}=c_k) und Z∩K′=0.

**Satzkopf `fiber_decomposition`:**
```
(a₁ a₂ : Fin r → K) (M : Submodule K (Fin r → K))
(hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M)
```

Einzige Hypothese ist die a-Invarianz von W. Sie folgt bereits aus K″=K′+F^Ω: a_iK′⊆K″ nach Definition von `Kpp`, a_iF^Ω⊆F^Ω, dann `onSet_mul`. Ein gesondertes `IsAModule C` aus `Fam3K1` ist dafür nicht nötig.

**Präzisierung 1.** Direkte Summe W⊕βW und Injektivität von β stehen im Docstring, aber nicht als eigene Konjunkte im Schluss. Sie folgen aus dem dritten Konjunkt bei m=0: βm′=m″ mit m′,m″∈W erzwingt m′=m″=0. Die Dimensionszählung des Berichts leistet dasselbe.

**Präzisierung 2.** „a_i kommutiert mit β" liefert zunächst nur τ(a_if)=a_iτf. Für die Fasertreue braucht man χ_P. Das 1. Konjunkt von `fiber_decomposition` gibt χ_PW⊆W. Dann ist β(χ_Pτf)−χ_Pνf=β²(χ_Pf), und die Eindeutigkeit gibt τ(χ_Pf)=χ_Pτf. Der Bericht sagt das nur in Klammern.

**Folgerungen nachgerechnet:**
- **Faserzahl.** χ_PF^Y=F^{Y_P}, χ_PW=W_P (3. Konjunkt), χ_PβW=βW_P. Also F^{Y_P}=W_P⊕βW_P und |Y_P|=2 dim W_P.
- **Dualisierung.** Ann(X_P)≅⊕_{P′≠P}W_{P′}, also dim X_P=dim W_P. ΣX_P=𝒱, weil die Y-Zeilen 𝒱 spannen, und die Dimensionssumme ist 17. Also ist die Summe direkt.
- **Identität auf Y.** l=βz−a⊗p und n^row=−βa⊗p geben βl−n^row=β²z, in jeder Charakteristik.
- **τ=T\*.** Für f_v=(⟨z_t,v⟩)_{t∈Y} liegen (⟨l_t,v⟩)_t und (⟨n^row_t,v⟩)_t in W (`brent_groups_gen` (B),(C)). Die Eindeutigkeit gibt τf_v=(⟨l_t,v⟩)_t=f_{T*v}. Weil τ den Raum ⊕_{P′≠P}W_{P′} erhält, erhält T dessen Präannihilator X_P. Für N analog.
- **Begleitmatrix.** [[0,I],[−N_P,T_P]](z,βz)=(βz,−Nz+βTz)=β(z,βz). Die Basiseigenschaft der Paare (z_t,β_tz_t) ist gleichwertig zu (φ,ψ)↦(φ(z_t)+β_tψ(z_t))_t als Isomorphismus (X_P²)*→F^{Y_P}, also zu W_P⊕βW_P=F^{Y_P}. Es gibt also eine Eigenbasis, ohne Annahme verschiedener Eigenwerte.

**Nebenbefund.** Die τ-Eindeutigkeit bei m=0 zeigt direkt l_t,n^row_t∈𝒱 für t∈Y: aus v⊥𝒱 folgt f_v=0, also (⟨l_t,v⟩)_t=0. Zusammen mit col Lmat⊆K′=col Zmat (braucht S=K′) folgt T∈End(𝒱) mit Tz_t=l_t an allen 44 Stellen. Der Umweg über AF (11) und u=w=0 in §2.3 ist für T und N entbehrlich.

X_P=P²⊗G_P mit dim≤2 hängt dagegen an §2.2 (H-Basis, Charakteristik 2). Die Blockzerlegung selbst hängt nicht daran.

## Stelle 3 — §2.5: **trägt**, ohne Annahme über u_Ω oder dim D

Nachgerechnet:
- Auf X_P⊆P⊗F⁹ mit P₀=1 ist π_i=P_iπ₀. Also π_i=π₀A_i auf 𝒱=⊕X_P und A₀=I. [A_i,T]=[A_i,N]=0 wegen Blocktreue.
- Für jede Stelle, weil z, l, n^row∈𝒱:
  BA_iz = (π_iz, π_il, π_in^row) = (a_iq, b_iq−a_ip, −b_ip).
- Mit Σn_ia_i=Σn_ib_i=0 an einer Ω-Stelle: BA_nz_L=((n·a)q, (n·b)q−(n·a)p, −(n·b)p)=0.
- Subtraktion: BA_iz−a_iBz=(0, b_iq−a_ip−a_ib₀q+a_ip, −b_ip+a_ib₀p)=(0, c_iq, −c_ip).
- π₀(A_i−a_i)z=a_iq−a_iq=0.
- Auf Ω ist c₁≠0 oder c₂≠0, sonst b=b₀a und Rang 1. Also (0,q_ω,−p_ω)∈B(ker π₀).
- D=ker B⊆ker π₀, weil π₀ die erste Komponente von B ist. Also dim B(ker π₀)=dim ker π₀−dim D.
- rk π₀=dim span(q_t)=Spaltenrang der q-Matrix=9. Dafür genügt `famBrent_qVec_linearIndependent` (FamBrent:38), hypothesenfrei. Das ist ein besserer Beleg als die zitierten `FamBasics:246`/`jL_injective`. Also dim ker π₀=17−9=8 und u_Ω≤8−dim D.

Benutzt werden nur:
- 𝒱=⊕X_P mit X_P⊆P⊗F⁹,
- Blocktreue von T, N,
- Tz=l und Nz=n^row an allen Stellen einschließlich Ω,
- dim 𝒱=17.

Weder Charakteristik 2 noch die Frobenius-Form noch Stelle 1 gehen ein. Die Aussage „exakt DQ (C5), (C6)" stimmt. Für sich genommen sagt die Ungleichung nur u_Ω≤8; Gehalt bekommt sie erst mit D≠0.

## Wichtigste Lücke

Die drei Stellen halten, gegeben ihre Eingänge. Unbestätigt bleibt vor allem §2.2 (ii): die Anwendbarkeit von `witness_kernel_diag` und Σb_i²f_i=0 auf Ω, also f=λn^[2]. Daran hängen (iii), (iv), (C7) und die gesamte DQ-Markierungszählung; die zugehörigen Lean-Köpfe lagen nicht bei. Für die Kette danach gilt: §2.5 gibt nur u_Ω≤8−dim D. D≠0 beruht allein auf der hier nicht geprüften DQ-Zählung, und der Zweig u_Ω≤6 ist nirgends behandelt.
