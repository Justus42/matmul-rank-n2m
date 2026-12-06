Außerhalb der Stufen, ungeprüft, kein Status.

# Projizierte Rangschranke (9): Herleitungsversuch, LP-Auswertung, Gegenprobe und Einschätzung für Charakteristik 2

Auftrag: `erkundung/steigung-150-31/auftrag-fable-rangschranke.md`. Eine Sitzung, keine Subagenten, keine Fremdmodelle. Datum: 06.12.2026.

## 0. Ergebnis vorab

**Urteil Teil A: nicht erreicht.** Ich habe weder (9) noch eine schwächere lineare Form hergeleitet, die im LP über 606/125 liegt. Eine erreichte Steigung gibt es deshalb nicht.

Was der Bericht stattdessen enthält:

1. Eine charakteristikfreie Umformulierung von t_λ und t_all als Rang einer zweiten Fundamentalform (§2.1–§2.3), im reinen d-Stratum als Rang einer dreigliedrigen Komposition `H_λ → S/J → V_d → W_d`. Sie reproduziert (4c) und FP2, liefert aber keinen Faktor kleiner als eins.
2. Für den ersten Test `d = d_Ω = 1, g = d_Y = 0` eine Normalform mit zwei Linearformen φ und ψ auf J. Der Test ist gleichwertig zu einer Proportionalitätsaussage zwischen beiden auf einem bestimmten Teilraum (§2.4). Diese Aussage bleibt offen.
3. Eine LP-Landkarte der Zielformen (§3): Welche Koeffizienten und welche Zusatzterme in einer künftigen Zeile die Steigung noch über 606/125 halten. Zwei Befunde daraus: Der Koeffizient 3/4 vor g in (9) wird für 39/8 gebraucht (mit Koeffizient eins endet es bei 243/50), und die auf den ersten Blick gleichwertige Zielform `t_λ ≤ τ/4` scheidet aus, weil das echte Beispiel von Antigravity sie verletzt.
4. Die Gegenprobe (§4) am Beispiel m = 15 und am HK-Profil, dazu eine Stichprobe echter kurzer Verfahren für m = 3. Dort ist überall H_λ = 0, die Stichprobe testet (9) also nicht.
5. Die Einschätzung für Charakteristik 2 (§5): (9) selbst und alle Teilschritte dieses Berichts sind charakteristikfrei, wenn man Hasse-Ableitungen benutzt. Im charakteristikfreien LP ist die Fehlerkopplung nach (9) der wertvollere der beiden Zusatzbausteine.

### Offenlegung

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/README.md`, `versuche/V-M3-moduldefekt.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-Q2-kleinstfall-strassen-bloecke.md`, `quadratisch/chatgpt-grenzanalyse-steigung.md` (ganz), `quadratisch/chatgpt-8-rangschranke.md` (ganz), `quadratisch/antigravity-rangschranke.md` (ganz), `quadratisch/claudecode-606-char2.md` §0–§3, `quadratisch/chatgpt-gegenlesung-r43.md` §0 und §5.
- Von `versuche/` habe ich die übrigen Dateien (`V-S1-…`, `V-S2-…`, `s2-…`, `s4-…`, `s5-…`) nur dem Namen nach gesehen, nicht geöffnet.
- Von `erkundung/steigung-bauplan/bauplan.md` habe ich nur die Überschriften aufgelistet und einmal nach „L4" gesucht (kein Treffer). Gelesen habe ich die Datei nicht.
- Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, ebenso `astra-rangschranke/` (steht nicht auf der Leseliste). Die Aussagen (K), (G1), D1a und L4 kenne ich deshalb nur aus den Zitaten in den gelesenen Quellen.
- Rechenblöcke: drei (Gegenprobe 0,5 s; Stichprobe rund 50 s; LP rund 5 s), einschließlich der Probeläufe derselben Skripte wenige Minuten. Für das LP habe ich `scipy` und `sympy` per `pip` nachinstalliert.
- Eingeblendetes Projektgedächtnis: keines.

## 1. Rahmen und Bezeichnungen

**übernommen (Quelle)** — R8 = `chatgpt-8-rangschranke.md`, AG = `antigravity-rangschranke.md`, GA = `chatgpt-grenzanalyse-steigung.md`. Ein Verfahren der Länge r für ⟨3,2,m⟩ hat Spalten A_i, B_i ∈ F₀^r (i = 0,1,2) und Koeffizientenabbildungen p, q: F₀^m → F₀^r. Über F = F₀(z): A_i(z) = A_i + zB_i, q_z = q − zp, D = A₀(z), C = ker W_out, 𝒬 = Σ A_i(z)C. Roh-Brent: A_i(z)q_zξ ∈ C, B_ipξ ∈ C, B_iq_zξ − A_i(z)pξ ∈ C, W_out(B_iq_zξ) = e_i⊗ξ. Skaliert: a_i = A_i(z)/D, b_i = B_i/D, c_i = b_i − a_ib₀, J = im q_z, π(q_zξ) = pξ, K′ = D⁻¹C, S = J + a₁J + a₂J, g = dim K′/S, K″ = K′ + a₁K′ + a₂K′ = D⁻²𝒬 mit dim K″ = 3m + g + d, P die Projektion modulo K″. Ω sind die Summanden mit Rang-2-Eingabeform, Y die übrigen. U = K′ ∩ F^Ω, M_Ω = K″ ∩ F^Ω, Z = Θ(Syzygien), Θ(j₀,j₁,j₂) = Σ b_ij_i = c₁j₁ + c₂j₂ für Σ a_ij_i = 0. V_d = M_Ω/(U ⊕ Z) hat Dimension d_Ω, W_d = F^Ω/M_Ω Dimension τ (in GA: q), d_Y = d − d_Ω. Für die Richtung λ = (1, T) mit T ∈ F₀ generisch: ℓ = a₁ + Ta₂, c_λ = c₁ + Tc₂, H_λ = {h ∈ J : ℓh ∈ J}, u_λ(h) = π(ℓh) − ℓπ(h) + c_λh, t_λ = dim P(b₀c_λH_λ), t_all = dim P(b₀Z). Bekannt: (4c) t_λ ≤ d_C + g_λ ≤ d_Ω + g; FP1; FP2 t_λ ≤ t_all ≤ min(τ, κ_p); FP3; FP4/FP5 bei d_Ω = 1. Ziel:

```text
(9)   4 t_λ ≤ 4 d_Y + d + 3 g      ⟺      4 D_verl ≥ 3 d_Ω + g − 5 d_Y,   D_verl = d_Ω + g − t_λ.
```

## 2. Teil A — was sich herleiten ließ

### 2.1 Ein Zusammenhang auf dem skalierten Rahmen

**hergeleitet (Prosa)** — Sei ∂ die koordinatenweise Ableitung nach z auf F^r und ∂^[k] die k-te Hasse-Ableitung (Taylor-Koeffizient bei ε^k; in Charakteristik ≠ 2 ist ∂² = 2∂^[2]). Setze

```text
∇^[k] := D⁻¹ ∘ ∂^[k] ∘ D,        ∇ := ∇^[1] = ∂ + b₀.
```

(N1) K′ ist unter allen ∇^[k] stabil: K′ = D⁻¹(C ⊗ F), und C = ker W_out hat eine Basis aus konstanten Vektoren. Ebenso sind F^Ω, F^Y und damit U stabil.

(N2) Aus a_i(z+ε) = (a_i + εb_i)/(1 + εb₀) folgt charakteristikfrei

```text
∂^[k] a_i = (−b₀)^(k−1) c_i   für k ≥ 1,   insbesondere  ∂a_i = c_i,  ∂^[2] a_i = −b₀c_i.
```

(N3) Für konstantes ξ und j = q_zξ ist D·a_ij = A_i(z)q_zξ ein Polynom vom Grad 2 in z. Seine Taylor-Koeffizienten sind

```text
∇^[1](a_i j) = b_i j − a_i π(j),     ∇^[2](a_i j) = −b_i π(j),     ∇^[k](a_i j) = 0  für k ≥ 3.
```

Die drei Roh-Brent-Familien in K′ sind also genau die Hasse-Bahn von S. Bei 2 ≠ 0 genügt die gewöhnliche zweite Ableitung; bei 2 = 0 ist ∇² = 0 auf diesen Vektoren, und die Familie b_iπ(J) ⊂ K′ ist nur über ∇^[2] sichtbar.

(N4) Für beliebiges j = q_zξ mit ξ ∈ F^m gilt ∇j = b₀j − π(j) + q_zξ′. Mit κ(j) := π(j) − b₀j ∈ K′ ist also ∇j ≡ −κ(j) modulo J, und j ↦ ∇j mod J ist F-linear.

### 2.2 t_all und t_λ als zweite Fundamentalform

**hergeleitet (Prosa)** — Für x ∈ K″ ist II(x) := ∇x mod K″ F-linear in x, denn ∇(fx) = f′x + f∇x. Nach (N1) verschwindet II auf K′. FP1 aus R8 B.1 lautet skaliert P(b₀ζ) = −P(∇ζ) für ζ ∈ Z (mit ζ = D⁻¹v ist D²b₀ζ = B₀v und D²∇ζ = Dv̇). Also

```text
t_all = rk( II | Z ),        t_λ = rk( II | c_λH_λ ).
```

**hergeleitet (Prosa)** — Fassung im Ausgaberaum O = F^{3m}. Die Abbildung W_out∘D: F^r → O ist surjektiv mit Kern K′. Sie bildet Z isomorph auf den Syzygienraum Syz = ker N(z) ab, N(z) = (A_i(z)q_z)_i, denn W_out(Σ B_iq_zξ_i) = (ξ_i)_i. Sei 𝒮₂ := W_out(D·K″). Dann gilt Syz ⊂ 𝒮₂ und dim 𝒮₂ = dim K″ − dim K′ = ρ_J + d. Für eine Syzygie ξ(z) ist W_out(D∇ζ) = W_out(v̇) = ξ′, weil W_out(B_ipξ_i) = 0. Damit

```text
t_all = rk( Syz → O/𝒮₂,  ξ ↦ ξ′ ),          ε_all = rk( Syz → O/Syz,  ξ ↦ ξ′ ),
t_λ   = rk( Syz_λ → O/𝒮₂, ξ ↦ ξ′ ),         ε_λ   = rk( Syz_λ → O/Syz, ξ ↦ ξ′ ),
```

mit Syz_λ = {(−η, ξ, Tξ)} ≅ H_λ. Der erste Fehler ist die zweite Fundamentalform des bewegten Syzygienraums, t ist ihr Rang nach dem zusätzlichen Herausteilen von 𝒮₂/Syz, einem Raum der Dimension d. Die vier Gleichungen sind in §4 an beiden Beispielen nachgerechnet (Zeilen „II:"). 𝒮₂ ist kein Bild eines linearen Büschels in z, weil a_i koordinatenweise gebrochen von z abhängt; ein Kronecker-Argument greift an dieser Stelle nicht.

### 2.3 Faktorisierung im reinen d-Stratum

**hergeleitet (Prosa)** — (P1) Für h ∈ H_λ liegen h und ℓh in J ⊂ K′. Die Hasse-Leibniz-Regel zweiter Ordnung gibt mit (N2)

```text
∇^[2](ℓh) = ℓ ∇^[2]h + c_λ ∇h − b₀c_λ h,
```

und nach (N1) liegen ∇^[2](ℓh) und ∇^[2]h in K′. Also

```text
(P1)    b₀c_λ h ≡ c_λ ∇h   (mod K′ + ℓK′),   charakteristikfrei.
```

Mit der gewöhnlichen zweiten Ableitung erhält man nur das Doppelte dieser Kongruenz. Wegen c_iJ ⊂ K′ + a_iK′ (aus c_ij = (b_ij − a_iπ(j)) − a_i(b₀j − π(j))) und (N4) folgt

```text
t_λ = rk( h ↦ P(c_λ κ(h)) ),      h ∈ H_λ,   κ(h) = π(h) − b₀h ∈ K′.
```

Das ist an beiden Beispielen nachgerechnet (Zeile „t_lam = rk(h -> P(c_lam kappa(h)))").

(P2) Die erste Ordnung gibt ∇(ℓh) = c_λh + ℓ∇h ∈ K′, also

```text
(P2)    ℓ κ(h) ≡ c_λ h   (mod K′),      insbesondere  ℓκ(h) ∈ K′ ⊕ Z.
```

(P3) Sei nun g = 0, also K′ = S. Schreibe κ(h) ≡ a₁j₁ + a₂j₂ modulo J. Setze C_i(j) := [c_ij] ∈ V_d und T_i[x] := P(a_ix) für x ∈ M_Ω. T_i ist auf V_d wohldefiniert, weil a_iU ⊂ K″ und a_iZ ⊂ K″ (Letzteres aus A_i(z)·ΣB_kq_zξ_k = ΣΔ_ik q_zξ_k ∈ 𝒬, R8 B.1). Die Symmetrie T_iC_k = T_kC_i (T17 in R8 B.4) folgt aus (a_ic_k − a_kc_i)j = a_i(b_kj − a_kπ(j)) − a_k(b_ij − a_iπ(j)). Die Abbildung

```text
C : S/J → V_d,      C(a₁j₁ + a₂j₂) := C₁(j₁) + C₂(j₂)
```

ist wohldefiniert, weil für eine Syzygie c₁j₁ + c₂j₂ = Θ(j) ∈ Z ist. Mit T_λ = T₁ + T·T₂ ergibt sich

```text
(P3)    t_λ = rk( T_λ ∘ C ∘ κ̄ | H_λ ),       H_λ —κ̄→ S/J —C→ V_d —T_λ→ W_d      (g = 0).
```

Daraus liest man t_λ ≤ d_C ≤ d_Ω und t_λ ≤ τ ab, also (4c) und einen Teil von FP2. Für g > 0 liegt κ(H_λ) nur bis auf einen Raum der Dimension g_λ in S; das ist der Summand g_λ in (4c).

**hergeleitet (Prosa)** — Deutung. Aus ∇(a₁j₁ + a₂j₂) ∈ K′ folgt C(a₁j₁ + a₂j₂) = −[a₁∇j₁ + a₂∇j₂], gelesen als Klasse in K″/(K′ ⊕ Z) ⊇ V_d. Bis aufs Vorzeichen ist C also die koeffizientenweise Fortsetzung Ñ von N := ∇ mod J auf den Grad-1-Teil. Ebenso gilt II(a_ia_kj) = T_iC_k(j). Formal wäre

```text
T_λ C κ̄(h) = X_λ Ñ N h = Ñ N (X_λ h) = 0,
```

weil X_λh = 0 in S/J für h ∈ H_λ. Der Schluss scheitert genau daran, dass Ñ auf dem Grad-2-Teil K″/K′ nicht wohldefiniert ist: Relationen vom Grad 2, die nicht von linearen Syzygien erzeugt werden, werden von Ñ nicht respektiert. t_λ misst diesen Defekt auf den Elementen ℓκ(h). Das ist eine Umformulierung, keine Schranke.

### 2.4 Der erste Test d = d_Ω = 1, g = d_Y = 0

**übernommen (Quelle)** — R8 B.4: V_d = F·ω. Ist t_λ > 0, so sind T₁ und T₂ linear abhängig, und eines der C_i ist nicht null.

**hergeleitet (Prosa)** — Schreibe T_iω = τ_i·w mit (τ₁,τ₂) ≠ 0 und w ≠ 0 in W_d. Die Symmetrie T₁C₂ = T₂C₁ gibt dann C_i = τ_i·φ mit einer Linearform φ ≠ 0 auf J. Wegen d_Y = 0 ist K″ = K′ ⊕ Z ⊕ Fω. Definiere q_ik(j) ∈ F durch a_ia_kj ≡ q_ik(j)·ω modulo K′ ⊕ Z. Multiplikation mit a_l gibt P(a_la_ia_kj) = q_ik(j)·τ_l·w, symmetrisch in (l,i,k). Also q_ik = τ_iτ_k·ψ mit einer zweiten Linearform ψ auf J. Mit κ(h) ≡ a₁j₁ + a₂j₂ und j* := τ₁j₁ + τ₂j₂ liefern (P2) und (P3) für generisches λ (τ₁ + Tτ₂ ≠ 0):

```text
(P2) ⟹  ψ(j*) = 0   für alle h ∈ H_λ,
(P3) ⟹  t_λ = 0  ⟺  φ(j*) = 0   für alle h ∈ H_λ.
```

Differenziert man a_ia_kj = q_ik(j)ω + k′ + ζ_ik(j) (k′ ∈ K′, ζ_ik(j) ∈ Z), so erhält man

```text
τ_iτ_k φ(j)·w = τ_iτ_k ψ(j)·II(ω) + II(ζ_ik(j)).
```

Summiert über die Darstellung von ℓκ(h) ergibt das wieder nur II(c_λh) = T_λCκ̄(h), also keine neue Information. Der Test ist damit gleichwertig zur Aussage, dass φ auf den Vektoren j* ein Vielfaches von ψ ist.

**offen** — Diese Proportionalität konnte ich nicht herleiten. Die Symmetrie, (P1), (P2) und FP1 sind mit φ(j*) ≠ 0 verträglich, soweit ich sehe. AG gibt für d_Ω = 1 die Schranke t_λ ≤ v + h* an (über (K), (G1), D1a aus Quellen außerhalb meiner Leseliste); für v + h* = 0 wäre der Test damit erledigt, für v + h* ≥ 1 nicht.

### 2.5 Trägerbedingung und Kettenlänge

**hergeleitet (Prosa)** — (T1) J enthält keinen von null verschiedenen Vektor, der auf einer einzigen a-Faser getragen ist. Wäre h = q_zξ ≠ 0 so ein Vektor mit a_ih = α_ih, dann wäre (−α₁ξ, ξ, 0) eine Syzygie mit v = (B₁ − α₁B₀)q_zξ und W_out(v) = (−α₁ξ, ξ, 0) ≠ 0. Auf einer Y-Faser ist aber B₁ − α₁B₀ = 0, also v = 0. Auf einer Ω-Faser ist b₁ − α₁b₀ nach FE konstant, also v ein Vielfaches von A₀(z)q_zξ ∈ C und W_out(v) = 0. Beides ist ein Widerspruch.

(T2) Folge: Der Durchschnitt der Kette J ⊇ H ⊇ W ⊇ I ⊇ … (GA §5.2, J_j = {f : P_j(a)f ⊂ J}) ist null, denn er wäre ein a-stabiler Raum und enthielte einen gemeinsamen Eigenvektor der Diagonaloperatoren a₁, a₂. Insbesondere erzwingt n ≥ 1 schon v ≥ 1. Das Grenzprofil mit n = s aus GA §2.1 ist nur asymptotisch erreichbar, mit unbeschränkter Kettenlänge. Für H-Vektoren ist (T1) schwächer als die in `versuche/V-Q1` genannte Aussage K35a; neu ist höchstens die Fassung für ganz J. Eine lineare Zeile folgt daraus nicht, weil dim J_j/J_{j+1} mit j wachsen darf (höchstens j·v).

(T3) Für h ∈ H_λ ∩ J_k gilt P_{k+2}(a)h ⊂ K″. Stimmt b₀c_λ auf den a-Fasern im Träger von h mit einem Polynom vom Grad ≤ k+2 in (a₁,a₂) überein, so ist P(b₀c_λh) = 0. Das ist die H-seitige Entsprechung der Interpolation in FP3.

### 2.6 Warum daraus kein relativer Verlust folgt

**offen** — Die Ansätze und ihre Hindernisse (auch in `versuche/V-R9-relativer-rangverlust.md`):

1. *Wachstum des graduierten Moduls.* Im reinen Stratum ist ⊕ JP_k/JP_{k−1} ein graduierter F[X₁,X₂]-Modul, erzeugt im Grad 0. Wachstumsschranken beschränken dim(X₁V + X₂V), nicht den Rang von X_λ auf V_d. X_λ kann auf V_d injektiv sein.
2. *Symmetrie allein.* Die Daten T₁ = id, T₂ = Σ, C₂ = Σ∘C₁ mit beliebigem Σ und surjektivem C₁ erfüllen T_iC_k = T_kC_i mit invertierbarem T_λ. Aus der Symmetrie folgt deshalb kein Faktor. (Das sind lineare Daten, kein Verfahren.)
3. *Weiteres Ableiten.* Ableiten von (P2) gibt wieder (P1); die Identität in §2.4 gibt wieder (P3). Höhere Ordnungen bringen ∇^[3]h und neue Unbekannte. R8 B.1 zieht für FP1 denselben Schluss.
4. *Büschel und κ_p.* t_all ≤ κ_p zählt positive Minimalindizes eines Büschels auf F^Ω/T₀. Einen Zusammenhang mit d_Ω/4 habe ich nicht gefunden. Eine blockweise Fassung von κ_p entlang der FP3-Blöcke bräuchte, dass die Blockindikatoren T₀ stabilisieren; das folgt nicht aus ihrer Definition über M_Ω. Die im Auftrag genannte Verzahnung von FP3 und κ_p habe ich deshalb nicht zustande gebracht.
5. *Grad-0- und Grad-1-Fall in FP5.* Dazu habe ich nichts Neues. Die Bedingung, dass eine neue Normierungszeile auf Y nirgends verschwindet, ist weiter nötig.
6. *Test an echten Verfahren.* In allen abgetasteten kurzen Verfahren ist H_λ = 0 (§4.2). Das einzige verfügbare Beispiel mit t_λ > 0 liegt wegen g = 64 weit von der Grenze von (9).

## 3. LP-Auswertung

**übernommen (Quelle)** — LP aus GA Anhang A, unverändert (Normierung m = 1, minimiert x, r/m = (24+x)/5). Referenzwerte: ohne Zusatz 606/125 (odd) und 591/122 (alle, two); mit (9) 39/8 (odd) und 165/34 (alle, two).

**hergeleitet (Prosa)** — Skripte `lp_runs.py`, `lp_runs_b.py` und Rohausgabe im Anhang A.5–A.7. Die Referenzwerte kommen wieder heraus. Alle folgenden Zeilen sind hypothetisch; keine ist hergeleitet.

Familie A, `t_λ − d_Y ≤ c·d + β·g`:

| c | β = 3/4, odd | β = 3/4, alle | β = 1, odd | β = 1, alle |
|---|---|---|---|---|
| 0 | 161/33 | 34/7 | 243/50 | 165/34 |
| 1/8 | 356/73 | 636/131 | 243/50 | 165/34 |
| 1/4 | 39/8 | 165/34 | 243/50 | 165/34 |
| 3/8 | 852/175 | 228/47 | 243/50 | 228/47 |
| 1/2 | 462/95 | 354/73 | 243/50 | 354/73 |
| 5/8 | 996/205 | 732/151 | 996/205 | 732/151 |
| 3/4 | 267/55 | 63/13 | 267/55 | 63/13 |
| 7/8 | 228/47 | 11415/2356 | 228/47 | 8595/1774 |
| 15/16 | 2352/485 | 7897/1630 | 2352/485 | 6017/1242 |
| 1 | 606/125 | 6138/1267 | 606/125 | 591/122 |

Lesart:

- Jedes c < 1 liegt im odd-LP über 606/125. Die Werte für β = 3/4 stimmen mit den Formeln aus R8 C.1 überein.
- Mit β = 1 sättigt die odd-Steigung für c ≤ 1/2 bei 243/50. Für 39/8 wird der Koeffizient 3/4 vor g wirklich gebraucht; eine Zeile der Bauart (4c) mit vollem g reicht dafür nicht.
- Die Familien `t_λ ≤ c·d_Ω + d_Y + g` und `t_λ ≤ c·d_Ω + g` geben dieselben Werte wie β = 1 (243/50 für c ≤ 1/2, 267/55 für c = 3/4).

Weitere Formen (odd, sofern nicht anders gesagt):

| Zeile | r/m |
|---|---|
| (9′) `12(t_λ − d_Y) ≤ 3d + 10g + 15e + 4h* + 2ν` | 39/8 (alle: 165/34) |
| (9) mit Zusatz `+ h*` auf der rechten Seite von `4t_λ ≤ 4d_Y + d + 3g` | 39/8 |
| (9) mit Zusatz `+ 4e` rechts | 39/8 |
| (9) mit Zusatz `+ v` rechts | 1191/245 |
| (9) mit Zusatz `+ 4v` rechts | 3009/620 |
| (9) mit Zusatz `+ ν` rechts | 6312/1295 |
| (9) mit Zusatz `+ 4ν` rechts | 2064/425 |
| (9) mit Zusatz `+ n` oder `+ s` rechts | 606/125 |
| (9) mit Zusatz `+ u`, `+ τ`, `+ ε`, `+ σ` rechts | 849/175, 243/50, 34/7, 34/7 |
| (9) mit Zusatz `+ 4u`, `+ 4τ`, `+ 4ε`, `+ 4σ` rechts | 606/125 |
| `t_λ ≤ g + d_Y + v + h*` | 267/55 (alle: 747/154) |
| `t_λ ≤ d_Ω/4 + g + d_Y + v + h*` | 3009/620 (alle: 354/73) |
| `t_λ ≤ τ/4` | 39/8 (alle: 165/34) |
| `t_λ ≤ τ/2` | 462/95 (alle: 354/73) |
| `t_λ ≤ 3τ/4` | 267/55 (alle: 63/13) |

Lesart:

- Eine Herleitung darf Verluste in e und h* in dem Umfang von (9′) machen, kleine Verluste in v und ν kosten Steigung, Verluste in n, s oder größere in u, τ, ε, σ machen die Zeile wertlos.
- Eine allgemeine Fassung von AGs Sonderfall, `t_λ ≤ g + d_Y + v + h*`, läge bei 267/55.
- **Die Formen `t_λ ≤ c·τ` mit c < 1 sind keine zulässigen Ziele:** Im Beispiel von AG ist t_λ = τ = 1 (§4.1).

## 4. Gegenprobe

### 4.1 Beispiel m = 15 (AG) und HK(3,2,3)

**hergeleitet (Prosa)** — Skript `profil.py` (eigene exakte Rechnung über GF(2³¹ − 1) mit zufälligem Rahmen G ∈ GL₃, zufälligem z und zufälliger Richtung; drei Saaten), Aufruf `block1.py`, Rohausgabe im Anhang A.3. Das Verfahren m = 15 wird mit `build_alg` aus AG Skript 2 erzeugt, die HK-Formen stammen aus GA Anhang B; beides ist dort übernommen und im Anhang A.1 nur als Auszugsbefehl angegeben.

| Größe | HK(3,2,3), r = 15 | AG, m = 15, r = 151 |
|---|---|---|
| x | 3 | 395 |
| \|Ω\|, \|Y\| | 3, 12 | 52, 99 |
| g, d, d_Ω, d_Y | 0, 0, 0, 0 | 64, 32, 23, 9 |
| n, s, v, h*, 2e | 0, 0, 0, 3, 0 | 1, 0, 1, 0, 266 |
| τ, u, d_C, g_λ | 0, 0, 0, 0 | 1, 25, 9, 1 |
| dim H_λ, ε_λ, ν, ε_all | 0, 0, 0, 0 | 1, 1, 1, 3 |
| t_all, t_λ | 0, 0 | 1, 1 |

Die Zahlen stimmen mit GA §3.1 und mit der Rohausgabe von AG Skript 2 überein. In allen drei Saaten gleich:

| Zeile | HK | AG m = 15 |
|---|---|---|
| (9) `4t_λ ≤ 4d_Y + d + 3g` | erfüllt (0 ≤ 0) | erfüllt (4 ≤ 260) |
| (9′) | erfüllt | erfüllt |
| (4c), FP2, `τ ≤ g + d`, `ε ≤ d_Ω + t_λ` | erfüllt | erfüllt |
| (7a), (A1) | erfüllt | erfüllt |
| Familie A mit c = 1/2, β = 1 | erfüllt | erfüllt |
| `t_λ ≤ τ/4` | erfüllt (0 ≤ 0) | **verletzt** (1 > 1/4) |
| §2.2: vier Gleichungen der zweiten Fundamentalform, dim 𝒮₂ = ρ_J + d | erfüllt | erfüllt |
| §2.3: t_λ = rk(h ↦ P(c_λκ(h))); c_iJ, a_iZ, (a₁c₂ − a₂c₁)J ⊂ K″ | erfüllt | erfüllt |
| dim ker(P∘b₀\|K′) = g + d (GA §1.1) | erfüllt | erfüllt |
| §2.5 (T1), (T2) | erfüllt | erfüllt |

Am HK-Profil sind alle gerichteten Größen null; es testet nur die Buchhaltung. Am Beispiel m = 15 ist (9) wegen g = 64 weit entfernt von Gleichheit. Keines der beiden Beispiele liegt im reinen d-Stratum mit t_λ > 0.

### 4.2 Stichprobe echter kurzer Verfahren für m = 3

**hergeleitet (Prosa)** — Skript `flips.py`: ganzzahlige Flip-Wanderungen ab HK(3,2,3), nach 0 bis 4 Aufspaltungen eines Summanden (Längen 15 bis 19), 18 000 abgetastete Zustände, Rohausgabe im Anhang A.4. Aufeinanderfolgende Zustände einer Wanderung sind korreliert; bei Länge 15 gelingt kein Flip, dort ist es 3600-mal dasselbe Verfahren.

Ergebnis: In allen Zuständen ist n = 0 und dim H_λ = 0, also t_λ = 0, und (9) ist trivial erfüllt. Die Stichprobe erreicht das reine d-Stratum (g = 0, d_Y = 0, d = d_Ω bis 5 bei Länge 18), aber nie mit H_λ ≠ 0. Das deckt sich mit `versuche/V-M3` und `versuche/V-Q2`: Bekannte kurze Verfahren haben H = 0. Für generischen Rahmen verlangt H ≠ 0 ein f ∈ F^r mit A_i(z)f ∈ J_z für alle drei i, also eine schiefsymmetrische Schar von Syzygien; für r ≥ 5m ist das durch keine Dimensionszählung erzwungen.

**offen** — Ein echter Test von (9) braucht ein Verfahren mit H_λ ≠ 0 und kleinem g + d_Y. Ein solches kenne ich nicht.

## 5. Teil B — Charakteristik 2

### 5.1 Wo 2 ≠ 0 gebraucht wird

**übernommen (Quelle)** — Nach `claudecode-606-char2.md` §0–§3 wird 2 ≠ 0 in der Kette zu 606/125 an zwei Stellen gebraucht: bei der Injektivität des quadratischen Zeugen (Q17/Q18; Verlust δ_T) und bei L4 ⇒ Q19 (σ ≤ ε − ν). R8 nennt FP1 und FP3 ausdrücklich charakteristikfrei; FP6/FP7 benutzen L4.

**hergeleitet (Prosa)** — Die Aussage (9) enthält nur Größen, die in jeder Charakteristik gleich definiert sind. In §2 dieses Berichts wird 2 ≠ 0 nirgends gebraucht, wenn man (P1) über die Hasse-Ableitung zweiter Ordnung herleitet; mit der gewöhnlichen zweiten Ableitung bekäme man in Charakteristik 2 nur 0 = 0. Die zweite Fundamentalform (§2.2) und die Faktorisierung (P3) benutzen nur erste Ableitungen.

**offen** — Ob (9) bei 2 = 0 gilt, ist genauso offen wie bei 2 ≠ 0. Ein Hindernis, das nur Charakteristik 2 beträfe, sehe ich in den Definitionen nicht. Eine Herleitung über FP6/FP7 oder L4 wäre nicht übertragbar, eine über ∇^[k] wäre es.

### 5.2 Was die Bausteine im charakteristikfreien LP wert sind

**hergeleitet (Prosa)** — `lp_runs_b.py`, Rohausgabe im Anhang A.7 (Spalte „alle"):

| Zusatzannahmen | r/m |
|---|---|
| keine | 591/122 |
| σ ≤ ε − ν | 591/122 |
| δ_T ≤ N | 63/13 |
| δ_T = 0 | 606/125 |
| (9) | 165/34 |
| (9), σ ≤ ε − ν | 258/53 |
| (9), δ_T ≤ N | 2976/613 |
| (9), δ_T = 0 | 996/205 |
| (9), δ_T ≤ N, σ ≤ ε − ν | 711/146 |
| (9), δ_T = 0, σ ≤ ε − ν | 39/8 |

Sechs dieser Zeilen stehen schon in GA §5.1; neu sind die drei Zeilen mit σ ≤ ε − ν ohne δ_T = 0. Lesart: (9) allein liegt über jedem Körper bereits über 606/125 (165/34 ≈ 4,8529). Ohne (9) ist die Fehlerkopplung wertlos und die Diagonalkernkappe δ_T ≤ N bringt 63/13. Mit (9) ist es umgekehrt: Die Fehlerkopplung allein hebt auf 258/53 ≈ 4,8679, die volle Beseitigung des Diagonalverlusts allein nur auf 996/205 ≈ 4,8585.

### 5.3 Wie realistisch die beiden Bausteine sind

**hergeleitet (Prosa)** — *Fehlerkopplung σ ≤ ε − ν.* Für h = q_zξ ∈ H_λ mit ℓh = q_zη gibt die Taylor-Entwicklung von ℓ(z+ε)·h(z+ε) erster Ordnung q_zη′ − ℓq_zξ′ = u_λ(h). Ist u_λ(h) = 0, so liegt h′ := q_zξ′ wieder in H_λ, und die zweite Ordnung lautet charakteristikfrei

```text
u_λ(h′) = c_λ (π(h) + b₀h) + q_z η^[2] − ℓ q_z ξ^[2].
```

Modulo J + ℓJ liegt also c_λ(π(h) + b₀h) im Bild des ersten Fehlers. In Charakteristik 2 ist π(h) + b₀h = κ(h), und c_λκ(h) ist nach `chatgpt-gegenlesung-r43.md` (14) auf ker u_λ bis aufs Vorzeichen der zweite Fehler (wenn das dortige ψ mit κ übereinstimmt). Das hat die Gestalt von L4 ohne Division durch 2.

**offen** — Ob daraus σ ≤ ε − ν folgt, hängt an der genauen Definition von w_λ, σ und h′ in L4, die nicht auf meiner Leseliste stand. Bei 2 ≠ 0 passt meine Identität der Form nach nicht unmittelbar zu dem in R8 B.5 zitierten `2w_λ(h) = −u_λ(h′)`; die Ableitung der Eingabekoeffizienten ist dort wahrscheinlich anders normiert. Der Abgleich ist ein kleiner, klar umrissener Auftrag. Ich halte diesen Baustein für den erreichbareren der beiden.

**hergeleitet (Prosa)** — *Diagonalkernkappe δ_T ≤ N.* Für ein Diagonaltripel e₀ + a₁²e₁ + a₂²e₂ = 0 in Charakteristik 2 ist ∂(a_i²) = 0 und ∂^[2](a_i²) = c_i². Anwenden von ∇^[2] gibt

```text
c₁²e₁ + c₂²e₂ = −( ∇^[2]e₀ + a₁²∇^[2]e₁ + a₂²∇^[2]e₂ ) ∈ K′ + a₁²K′ + a₂²K′.
```

Der Zeuge vom Grad 2 aus GA §5.2 ist also das ∇^[2]-Bild der Diagonalrelation, und er stimmt mit der Abbildung e ↦ Σ b_i²e_i aus `versuche/V-Q1` überein (in Charakteristik 2 ist Σ c_i²e_i = Σ b_i²e_i für Diagonaltripel). Die Hasse-Ableitung liefert hier den bekannten Zeugen, nicht mehr.

**offen** — Das Hindernis aus V-Q1 (Tripel vom Rang zwei, A²f = B²g) bleibt. Bekannt sind δ_T ≤ 2N und δ_T ≤ 2N − 1. Für δ_T ≤ N sehe ich keinen Hebel; (T1) aus §2.5 ist von der dort verlangten Art (benutzt die Ω-Bedingung), reicht aber nicht an Rang-zwei-Tripel heran. Ich halte diesen Baustein für den weniger realistischen, und er ist nach §5.2 auch der weniger wertvolle.

### 5.4 Welcher Ansatz am ehesten trägt

**hergeleitet (Prosa)** — Hasse-Ableitungen auf dem skalierten Rahmen, also ∇^[k] = D⁻¹∂^[k]D. Gründe: K′ ist unter allen ∇^[k] stabil; die drei Brent-Familien sind die Bahn von S unter ∇^[0], ∇^[1], ∇^[2] (N3); (P1) und die Identität in §5.3 kommen ohne Division durch 2 aus; der Grad-2-Zeuge des Diagonalkerns ist ein ∇^[2]-Bild. Reihenfolge nach §5.2: zuerst (9) (charakteristikfrei formulierbar, allein schon 165/34), dann die Fehlerkopplung, zuletzt der Diagonalkern. Die Koszul-Schicht aus GA §5.2 liefert Dimensionsidentitäten, aber nach (T2) keine Zeile, solange die Kettenlänge nicht beschränkt ist.

## 6. Bilanz

**hergeleitet (Prosa)** — Erreicht:

- zweite Fundamentalform für t_all, t_λ, ε_all, ε_λ (§2.2), an zwei Beispielen nachgerechnet;
- (P1), (P2), (P3) charakteristikfrei (§2.3);
- Normalform (τ, φ, ψ, w) im ersten Test und die gleichwertige Proportionalitätsaussage (§2.4);
- (T1)–(T3) (§2.5);
- LP-Landkarte (§3, §5.2), darunter: Koeffizient 3/4 vor g ist für 39/8 nötig; `t_λ ≤ c·τ` scheidet aus; mit (9) ist die Fehlerkopplung mehr wert als der Diagonalkern;
- Gegenprobe (§4).

**offen** — Nicht erreicht:

- (9) selbst und jede lineare Form mit einem relativen Verlust, also jedes c < 1 in Familie A;
- der erste Test d = d_Ω = 1, g = d_Y = 0 für v + h* ≥ 1;
- die Verzahnung von FP3 mit κ_p und die beiden Fälle von FP5;
- ein echtes Verfahren mit H_λ ≠ 0 nahe der Grenze von (9).

**offen** — Kleinste nächste Aussagen, in dieser Reihenfolge:

1. Im ersten Test: φ(j*) = 0 für alle h ∈ H_λ, bei bekanntem ψ(j*) = 0 (§2.4).
2. Abgleich der Identität aus §5.3 mit der genauen Fassung von L4.
3. Eine Schranke für den Rang von T_λ∘C auf dem Kern von X_λ in S/J modulo Z, die die Grad-2-Relationen des Moduls benutzt (§2.3, Deutung). Ohne eine solche Eingabe sehe ich keinen Weg zu einem Faktor kleiner als eins.

Was eine Gegenlesung braucht: §2.2 und §2.3 Zeile für Zeile (insbesondere die Wohldefiniertheit von T_i und C und das Vorzeichen in (P1)), §2.4 (Symmetrie von q_ik·τ_l) und die Identität in §5.3.

## Anhang A. Skripte und Rohausgabe

Umgebung: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0. Alle Dateien liegen in einem Arbeitsverzeichnis; `Q` steht für `erkundung/steigung-150-31/quadratisch`.

### A.1 Übernommene Bausteine (Auszugsbefehle)

**übernommen (Quelle)** — Drei Module werden zeichengleich aus den Quellen ausgeschnitten und hier nicht wiederholt: das LP aus GA Anhang A, das Skript 2 aus AG und daraus die Hilfsfunktionen und `build_alg`.

```bash
sed -n '411,556p' Q/chatgpt-grenzanalyse-steigung.md > lp_anhang_a.py
sed -n '544,948p' Q/antigravity-rangschranke.md > ag_skript2.py
(echo "import random"; sed -n '44,88p' ag_skript2.py; sed -n '121,237p' ag_skript2.py) > ag_build.py
```

### A.2 `profil.py` und `hk.py`

**hergeleitet (Prosa)** — Eigene exakte Profilrechnung. Die Linearformen in `hk.py` stammen aus GA Anhang B; die Ausgabekoeffizienten werden über GF(2³¹ − 1) neu bestimmt.

```python
"""
profil.py -- exact profile of a bilinear algorithm for <3,2,m> in the generic moving frame.

All linear algebra is done over GF(P), P = 2^31 - 1.  The shear parameter z, the frame
G in GL_3 and the direction lambda = (1, T) are specialised to random elements of GF(P);
the reported numbers are generic ranks with overwhelming probability (repeat with other
seeds to confirm).  No floating point is used.

Conventions (as in the sources R8 / AG):
  alpha_t in F^{3x2} (columns A_t, B_t), beta_t in F^{2xm} (rows p_t, q_t), gamma_t in F^{3xm}
  Brent:  sum_t alpha_t[i][a] * beta_t[b][j] * gamma_t[i2][j2] = [a==b][i==i2][j==j2]
  A_i(z) = A_i + z B_i,  q_z = q - z p,  D = A_0(z),  C = ker W_out,  Q = sum_i A_i(z) C.
"""
import random
import numpy as np

P = 2147483647


def rref(M):
    M = np.array(M, dtype=np.int64) % P
    if M.ndim != 2 or M.size == 0:
        return M.reshape(0, M.shape[1] if M.ndim == 2 else 0), []
    nr, nc = M.shape
    r = 0
    piv = []
    for c in range(nc):
        if r == nr:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), P - 2, P)
        M[r] = (M[r] * inv) % P
        col = M[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            M[idx] = (M[idx] - (col[idx, None] * M[r][None, :]) % P) % P
        piv.append(c)
        r += 1
    return M[:r], piv


def mm(X, Y):
    """overflow-safe matrix product modulo P (entries < 2^31, at most 2^15 summands)"""
    X = np.array(X, dtype=np.int64) % P
    Y = np.array(Y, dtype=np.int64) % P
    lo = Y & 0xFFFF
    hi = Y >> 16
    return (((X @ hi) % P) * 65536 + (X @ lo)) % P


def rank(M):
    M = np.array(M, dtype=np.int64)
    if M.size == 0:
        return 0
    return len(rref(M)[1])


def nullspace(M):
    """rows x with M x = 0"""
    M = np.array(M, dtype=np.int64) % P
    nc = M.shape[1]
    R, piv = rref(M)
    ps = set(piv)
    free = [c for c in range(nc) if c not in ps]
    N = np.zeros((len(free), nc), dtype=np.int64)
    for k, fc in enumerate(free):
        N[k, fc] = 1
        for i, pc in enumerate(piv):
            N[k, pc] = (-R[i, fc]) % P
    return N


def solve(M, RHS):
    """one solution X (nc x nrhs) of M X = RHS, or None"""
    M = np.array(M, dtype=np.int64) % P
    RHS = np.array(RHS, dtype=np.int64) % P
    nc = M.shape[1]
    R, piv = rref(np.hstack([M, RHS]))
    if any(pc >= nc for pc in piv):
        return None
    X = np.zeros((nc, RHS.shape[1]), dtype=np.int64)
    for i, pc in enumerate(piv):
        X[pc] = R[i, nc:]
    return X


def inv_vec(v):
    return np.array([pow(int(x), P - 2, P) for x in v], dtype=np.int64)


def mul(*vs):
    out = np.array(vs[0], dtype=np.int64) % P
    for v in vs[1:]:
        out = (out * (np.array(v, dtype=np.int64) % P)) % P
    return out


def vstack(*Ms):
    Ms = [np.array(M, dtype=np.int64).reshape(-1, Ms[0].shape[1]) for M in Ms]
    return np.vstack(Ms)


def check_brent(m, al, be, ga):
    al = np.array(al, dtype=np.int64) % P
    be = np.array(be, dtype=np.int64) % P
    ga = np.array(ga, dtype=np.int64) % P
    r = al.shape[0]
    ab = (al.reshape(r, 6)[:, :, None] * be.reshape(r, 2 * m)[:, None, :]) % P  # r,6,2m
    ab = ab.reshape(r, 12 * m)
    gf = ga.reshape(r, 3 * m)
    T = np.zeros((12 * m, 3 * m), dtype=np.int64)
    for t in range(r):
        T = (T + (ab[t][:, None] * gf[t][None, :]) % P) % P
    ok = True
    for i in range(3):
        for a in range(2):
            for b in range(2):
                for j in range(m):
                    row = T[(i * 2 + a) * 2 * m + b * m + j]
                    want = np.zeros(3 * m, dtype=np.int64)
                    if a == b:
                        want[i * m + j] = 1
                    if not np.array_equal(row, want):
                        ok = False
    return ok


def profile(m, al, be, ga, seed=1, extra=True):
    rng = random.Random(seed)
    al = np.array(al, dtype=np.int64) % P
    be = np.array(be, dtype=np.int64) % P
    ga = np.array(ga, dtype=np.int64) % P
    r = al.shape[0]
    k = r - 3 * m
    # rank of alpha_t
    minors = [(al[:, i, 0] * al[:, j, 1] - al[:, j, 0] * al[:, i, 1]) % P for i, j in ((0, 1), (0, 2), (1, 2))]
    isOm = (minors[0] != 0) | (minors[1] != 0) | (minors[2] != 0)
    Om = np.nonzero(isOm)[0]
    Y = np.nonzero(~isOm)[0]
    while True:
        G = np.array([[rng.randrange(P) for _ in range(3)] for _ in range(3)], dtype=np.int64)
        Gi = solve(G, np.eye(3, dtype=np.int64))
        if Gi is None:
            continue
        z = rng.randrange(1, P)
        T = rng.randrange(1, P)
        tA = np.zeros_like(al)
        for i in range(3):
            for kk in range(3):
                tA[:, i, :] = (tA[:, i, :] + G[i, kk] * al[:, kk, :]) % P
        tG = np.zeros_like(ga)
        for i in range(3):
            for kk in range(3):
                tG[:, i, :] = (tG[:, i, :] + Gi[kk, i] * ga[:, kk, :]) % P
        A = [tA[:, i, 0] for i in range(3)]
        B = [tA[:, i, 1] for i in range(3)]
        Az = [(A[i] + z * B[i]) % P for i in range(3)]
        Alam = (A[1] + T * A[2]) % P
        Blam = (B[1] + T * B[2]) % P
        Lz = (Az[1] + T * Az[2]) % P
        Delta = (A[0] * Blam - Alam * B[0]) % P
        if np.all(Az[0] != 0) and np.all(Delta[Om] != 0):
            break
    D = Az[0]
    Di = inv_vec(D)
    p = be[:, 0, :]
    q = be[:, 1, :]
    qz = (q - z * p) % P                                   # r x m
    a = [mul(Az[i], Di) for i in range(3)]
    b = [mul(B[i], Di) for i in range(3)]
    ell = mul(Lz, Di)
    clam = mul(Delta, Di, Di)
    # FE: fibres on Omega
    fib = {}
    fe_ok = True
    for t in Om:
        key = (int(a[1][t]), int(a[2][t]))
        val = (int(b[0][t]), int(b[1][t]), int(b[2][t]))
        if fib.setdefault(key, val) != val:
            fe_ok = False
    keysY = {(int(a[1][t]), int(a[2][t])) for t in Y}
    if keysY & set(fib):
        fe_ok = False
    Wout = tG.reshape(r, 3 * m).T                          # 3m x r
    C = nullspace(Wout)                                    # k x r
    assert C.shape[0] == k, "W_out not surjective"
    # S (raw) = span A_i(z) q_z
    Ncols = np.hstack([(Az[i][:, None] * qz) % P for i in range(3)])      # r x 3m  (N(z))
    assert not np.any(mm(Wout, Ncols)), "Brent (A_i(z) q_z in C) fails"
    dimS = rank(Ncols.T)
    g = k - dimS
    rhoJ = 3 * m - dimS
    Qgen = np.vstack([(C * Az[i][None, :]) % P for i in range(3)])
    Q, _ = rref(Qgen)
    dimQ = Q.shape[0]
    d = dimQ - 3 * m - g
    dY = rank(Q[:, Y]) - rank(C[:, Y]) if len(Y) else 0
    dOm = d - dY
    IOm = np.zeros((len(Om), r), dtype=np.int64)
    for kk, t in enumerate(Om):
        IOm[kk, t] = 1
    tau = rank(vstack(Q, IOm)) - dimQ
    u = k - (rank(C[:, Y]) if len(Y) else 0)
    dOm_alt = len(Om) - tau - u - rhoJ
    # syzygies and Z~
    Syz = nullspace(Ncols)                                 # rho x 3m
    assert Syz.shape[0] == rhoJ
    Bq = np.hstack([(B[i][:, None] * qz) % P for i in range(3)])          # r x 3m
    Ztil = mm(Bq, Syz.T).T                              # rho x r
    assert not np.any(Ztil[:, Y]), "Z not supported on Omega"
    t_all = rank(vstack(Q, mul(Ztil, B[0][None, :]))) - dimQ
    # directed space H_lambda
    dom = np.hstack([(ell[:, None] * qz) % P, (-qz) % P])  # r x 2m
    Hl = nullspace(dom)                                    # (xi, eta)
    nlam = Hl.shape[0]
    xi = Hl[:, :m]
    eta = Hl[:, m:]
    hl = mm(qz, xi.T).T                                 # nlam x r   (h = q_z xi)
    f = mul(hl, Di[None, :])
    t_lam = rank(vstack(Q, mul(f, (B[0] * Delta % P)[None, :]))) - dimQ
    # first error u_lambda(h) = pi(l h) - l pi(h) + c_lam h  (scaled frame)
    ul = (mm(p, eta.T).T - mul(mm(p, xi.T).T, ell[None, :]) + mul(hl, clam[None, :])) % P
    eps = rank(ul)
    nu = rank(ul[:, Y]) if len(Y) and nlam else 0
    # check u_lambda(h) in K' = D^{-1} C  and scaled t_lambda
    Kp = mul(C, Di[None, :])
    assert rank(vstack(Kp, ul)) == k, "u_lambda not in K'"
    Kpp = mul(Q, (Di * Di % P)[None, :])
    t_lam_scaled = rank(vstack(Kpp, mul(ul, b[0][None, :]))) - dimQ
    # H, W
    Zr = np.zeros((r, m), dtype=np.int64)
    MH = np.vstack([np.hstack([(a[1][:, None] * qz) % P, (-qz) % P, Zr]),
                    np.hstack([(a[2][:, None] * qz) % P, Zr, (-qz) % P])])
    NH = nullspace(MH)
    n = NH.shape[0]
    Hxi = NH[:, :m]
    HV = mm(qz, Hxi.T)                                  # r x n
    if n:
        Zn = np.zeros((r, n), dtype=np.int64)
        MW = np.vstack([np.hstack([(a[1][:, None] * HV) % P, (-HV) % P, Zn]),
                        np.hstack([(a[2][:, None] * HV) % P, Zn, (-HV) % P])])
        s = nullspace(MW).shape[0]
    else:
        s = 0
    v = n - s
    hst = rhoJ - 3 * n + s
    x = 5 * r - 24 * m
    e2 = x - v - g - 2 * d - hst
    res = dict(m=m, r=r, x=x, Om=len(Om), Y=len(Y), fibres=len(fib), FE=fe_ok, k=k, dimS=dimS,
               rhoJ=rhoJ, dimQ=dimQ, g=g, d=d, dOm=dOm, dY=dY, dOm_alt=dOm_alt, tau=tau, u=u,
               n=n, s=s, v=v, hst=hst, e2=e2, nlam=nlam, eps=eps, nu=nu,
               t_all=t_all, t_lam=t_lam, t_lam_scaled=t_lam_scaled)
    res['DIM3'] = (5 * n == 3 * m - 3 * x + 5 * (g + d) + 5 * e2 // 2) if e2 % 2 == 0 else False
    if extra:
        # d_C, g_lambda
        UZ = vstack(nullspace_in(C, Y, r), Ztil)
        cJ = np.vstack([mul((qz.T), ((A[0] * B[i] - A[i] * B[0]) % P * Di % P)[None, :]) for i in (1, 2)])
        res['dC'] = rank(vstack(UZ, cJ)) - rank(UZ)
        # kappa(H_lam) modulo S:  kappa(h) = pi(h) - b_0 h
        Sraw, _ = rref(Ncols.T)
        Ssc = mul(Sraw, Di[None, :])
        kap = (mm(p, xi.T).T - mul(hl, b[0][None, :])) % P
        res['glam'] = rank(vstack(Ssc, kap)) - dimS
        # second-fundamental-form check (new reformulation):
        #   xi' mod Syz from N(z) xi' = -N'(z) xi ;  t_all = rk(xi -> xi' mod S_2),  S_2 = W_out(D^{-1} Q)
        Nprime = np.hstack([((B[i][:, None] * qz) - (Az[i][:, None] * p)) % P for i in range(3)])
        X1 = solve(Ncols, (-mm(Nprime, Syz.T)) % P)
        assert X1 is not None, "jet of syzygy does not lift"
        X1 = X1.T
        S2 = mm(Wout, mul(Q, Di[None, :]).T).T
        rS2 = rank(S2)
        assert rank(vstack(S2, Syz)) == rS2, "Syz not inside S_2"
        res['dimS2'] = rS2
        res['II_all_modS2'] = rank(vstack(S2, X1)) - rS2
        res['II_all_modSyz'] = rank(vstack(Syz, X1)) - rhoJ
        # all-syzygy first error rank, directly: u(j) = sum a_i pi(j_i) - Theta(j)
        pAll = np.hstack([(a[i][:, None] * p) % P for i in range(3)])
        bAll = np.hstack([(b[i][:, None] * qz) % P for i in range(3)])
        uall = mm(pAll - bAll, Syz.T).T
        res['eps_all'] = rank(uall)
        # directed syzygies (-eta, xi, T xi) and their jets
        if nlam:
            SyzL = np.hstack([(-eta) % P, xi, (T * xi) % P])
            assert not np.any(mm(Ncols, SyzL.T))
            X1L = solve(Ncols, (-mm(Nprime, SyzL.T)) % P).T
            res['II_lam_modS2'] = rank(vstack(S2, X1L)) - rS2
            res['II_lam_modSyz'] = rank(vstack(Syz, X1L)) - rhoJ
        else:
            res['II_lam_modS2'] = 0
            res['II_lam_modSyz'] = 0
        # --- further identities used in the report ---
        Jm = qz.T                                              # m x r, basis of J
        cs = [(b[i] - a[i] * b[0]) % P for i in range(3)]
        # c_i J in K'',  a_i Z in K''  (Z = D^{-1} Ztil)
        Zs = mul(Ztil, Di[None, :])
        incl = vstack(*[mul(Jm, cs[i][None, :]) for i in (1, 2)], *[mul(Zs, a[i][None, :]) for i in (1, 2)],
                      mul(Jm, ((a[1] * cs[2] - a[2] * cs[1]) % P)[None, :]))
        res['incl_ok'] = (rank(vstack(Kpp, incl)) == dimQ)
        # Z + K' direct, K' + Z inside K''
        res['Z_K1_direct'] = (rank(vstack(Kp, Zs)) == k + rhoJ) and (rank(vstack(Kpp, Zs)) == dimQ)
        # t_lambda = rk( h -> P(c_lam kappa(h)) ),  kappa(h) = pi(h) - b_0 h
        res['t_lam_kappa'] = rank(vstack(Kpp, mul(kap, clam[None, :]))) - dimQ if nlam else 0
        # kernel of P o b_0 on K'
        res['ker_Pb0'] = k - (rank(vstack(Kpp, mul(Kp, b[0][None, :]))) - dimQ)
        # no nonzero vector of J supported on a single a-fibre
        fibs = {}
        for t in range(r):
            fibs.setdefault((int(a[1][t]), int(a[2][t])), []).append(t)
        worst = 0
        for key, idx in fibs.items():
            rest = [t for t in range(r) if t not in set(idx)]
            worst = max(worst, m - rank(qz[rest, :]))
        res['max_dim_J_on_fibre'] = worst
        res['afibres'] = len(fibs)
    return res


def nullspace_in(C, Y, r):
    """basis of row-span(C) intersected with {vectors vanishing on Y}"""
    if len(Y) == 0:
        return C
    co = nullspace(C[:, Y].T)          # combos c with c @ C[:,Y] = 0
    return mm(co, C) if co.shape[0] else np.zeros((0, r), dtype=np.int64)


LINES = [
    ("(4c)  t_lam <= dC + glam",            lambda R: R['t_lam'] <= R['dC'] + R['glam']),
    ("(4c') t_lam <= dOm + g",              lambda R: R['t_lam'] <= R['dOm'] + R['g']),
    ("FP2   t_lam <= t_all <= tau",         lambda R: R['t_lam'] <= R['t_all'] <= R['tau']),
    ("A4    tau <= g + d",                  lambda R: R['tau'] <= R['g'] + R['d']),
    ("(9)   4 t_lam <= 4 dY + d + 3 g",     lambda R: 4 * R['t_lam'] <= 4 * R['dY'] + R['d'] + 3 * R['g']),
    ("eps <= dOm + t_lam",                  lambda R: R['eps'] <= R['dOm'] + R['t_lam']),
    ("II:  t_all = rk(Syz -> O/S_2)",       lambda R: R['t_all'] == R['II_all_modS2']),
    ("II:  t_lam = rk(Syz_lam -> O/S_2)",   lambda R: R['t_lam'] == R['II_lam_modS2']),
    ("II:  eps = rk(Syz_lam -> O/Syz)",     lambda R: R['eps'] == R['II_lam_modSyz']),
    ("II:  eps_all = rk(Syz -> O/Syz)",     lambda R: R['eps_all'] == R['II_all_modSyz']),
    ("dim S_2 = rhoJ + d",                  lambda R: R['dimS2'] == R['rhoJ'] + R['d']),
    ("dOm two ways",                        lambda R: R['dOm'] == R['dOm_alt']),
    ("c_iJ, a_iZ, (a_1c_2-a_2c_1)J in K''",  lambda R: R['incl_ok']),
    ("K' + Z direct and inside K''",        lambda R: R['Z_K1_direct']),
    ("t_lam = rk(h -> P(c_lam kappa(h)))",  lambda R: R['t_lam'] == R['t_lam_kappa']),
    ("dim ker(P b_0 | K') = g + d",         lambda R: R['ker_Pb0'] == R['g'] + R['d']),
    ("J has no vector on a single a-fibre", lambda R: R['max_dim_J_on_fibre'] == 0),
    ("n >= 1 implies v >= 1",               lambda R: R['n'] == 0 or R['v'] >= 1),
    ("(9')  12(t-dY) <= 3d+10g+15e+4h*+2nu", lambda R: 24 * (R['t_lam'] - R['dY']) <= 6 * R['d'] + 20 * R['g'] + 15 * R['e2'] + 8 * R['hst'] + 4 * R['nu']),
    ("(7a)  3m+10g+3d+15e+4h*+2nu <= 8x+12(t-dY)", lambda R: 2 * (3 * R['m'] + 10 * R['g'] + 3 * R['d'] + 4 * R['hst'] + 2 * R['nu']) + 15 * R['e2'] <= 2 * (8 * R['x'] + 12 * (R['t_lam'] - R['dY']))),
    ("(A1)  3m+2v+19dY+19e+6h*+2nu <= 10x+5dOm", lambda R: 2 * (3 * R['m'] + 2 * R['v'] + 19 * R['dY'] + 6 * R['hst'] + 2 * R['nu']) + 19 * R['e2'] <= 2 * (10 * R['x'] + 5 * R['dOm'])),
    ("family A (c=1/2, beta=1): t-dY <= d/2+g", lambda R: 2 * (R['t_lam'] - R['dY']) <= R['d'] + 2 * R['g']),
    ("t_lam <= tau/4",                      lambda R: 4 * R['t_lam'] <= R['tau']),
]


def report(name, R):
    keys = ['m', 'r', 'x', 'Om', 'Y', 'fibres', 'FE', 'k', 'dimS', 'rhoJ', 'g', 'd', 'dOm', 'dY', 'dC', 'glam',
            'tau', 'u', 'n', 's', 'v', 'hst', 'e2', 'nlam', 'eps', 'nu', 'eps_all', 't_all', 't_lam',
            't_lam_scaled', 't_lam_kappa', 'dimS2', 'II_all_modS2', 'II_lam_modS2', 'II_all_modSyz',
            'II_lam_modSyz', 'ker_Pb0', 'afibres', 'max_dim_J_on_fibre']
    print(name + ': ' + ', '.join(f"{k}={R[k]}" for k in keys if k in R))
    for nm, fn in LINES:
        print(f"    {'ok ' if fn(R) else 'VIOLATED'}  {nm}")
```

```python
"""HK(3,2,3) with 15 products: linear forms taken from Grenzanalyse Anhang B (there taken from AG);
output coefficients are re-solved over GF(P)."""
import numpy as np
from profil import P, solve, mm


def transform_pair(pair_prods, M_A, idx_i, idx_j):
    det = M_A[0][0] * M_A[1][1] - M_A[0][1] * M_A[1][0]
    M_B = [[M_A[1][1] * det, -M_A[0][1] * det], [-M_A[1][0] * det, M_A[0][0] * det]]
    res = []
    for u4, v4 in pair_prods:
        u6, v6 = [0] * 6, [0] * 6
        for loc, glob in [(0, idx_i), (1, idx_j)]:
            u6[glob] += u4[loc] * M_A[0][0] + u4[2 + loc] * M_A[0][1]
            u6[3 + glob] += u4[loc] * M_A[1][0] + u4[2 + loc] * M_A[1][1]
            v6[glob] += v4[loc] * M_B[0][0] + v4[2 + loc] * M_B[1][0]
            v6[3 + glob] += v4[loc] * M_B[0][1] + v4[2 + loc] * M_B[1][1]
        res.append((u6, v6))
    return res


extra01 = [([1, 0, 0, 1], [0, 1, 1, 0]), ([-1, 1, 0, 0], [1, 1, 0, 0]), ([0, 0, 1, -1], [0, 0, 1, 1])]
prods = [([1, 0, 0, 0, 0, 0], [1, 0, 0, -1, 0, 0]), ([1, 0, 0, 1, 0, 0], [0, 0, 0, 1, 0, 0]),
         ([0, 1, 0, 0, 1, 0], [0, 1, 0, 0, 0, 0]), ([0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 1, 0]),
         ([0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0]), ([0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 1])] \
    + transform_pair(extra01, [[1, 0], [0, 1]], 0, 1) + transform_pair(extra01, [[1, 0], [1, -1]], 0, 2) \
    + transform_pair(extra01, [[-1, 1], [0, 1]], 2, 1)


def hk323():
    m = 3
    r = len(prods)
    al = np.zeros((r, 3, 2), dtype=np.int64)
    be = np.zeros((r, 2, m), dtype=np.int64)
    for t, (u6, v6) in enumerate(prods):
        for a in range(2):
            for i in range(3):
                al[t, i, a] = u6[3 * a + i] % P
        for b in range(2):
            for j in range(m):
                be[t, b, j] = v6[3 * b + j] % P
    T = np.array([[(al[t, i, a] * be[t, b, j]) % P for t in range(r)]
                  for a in range(2) for i in range(3) for b in range(2) for j in range(m)], dtype=np.int64)
    Yt = np.array([[int(a == b and i == i2 and j == j2) for i2 in range(3) for j2 in range(m)]
                   for a in range(2) for i in range(3) for b in range(2) for j in range(m)], dtype=np.int64)
    G = solve(T, Yt)
    assert G is not None and not np.any((mm(T, G) - Yt) % P)
    ga = G.reshape(r, 3, m)
    return m, al, be, ga
```

### A.3 `block1.py` und Rohausgabe

```python
"""Gegenprobe: profile of the AG example (m = 15, r = 151) and of HK(3,2,3), three seeds each
(seed = random frame G, shear value z, direction lambda)."""
import time
import numpy as np
from profil import P, profile, check_brent, LINES
from hk import hk323
import ag_build

KEYS = ['m', 'r', 'x', 'Om', 'Y', 'fibres', 'afibres', 'FE', 'k', 'dimS', 'rhoJ', 'g', 'd', 'dOm', 'dY', 'dC',
        'glam', 'tau', 'u', 'n', 's', 'v', 'hst', 'e2', 'nlam', 'eps', 'nu', 'eps_all', 't_all', 't_lam',
        't_lam_scaled', 't_lam_kappa', 'dimS2', 'II_all_modS2', 'II_lam_modS2', 'II_all_modSyz',
        'II_lam_modSyz', 'ker_Pb0', 'max_dim_J_on_fibre']


def run(name, m, al, be, ga, seeds=(1, 2, 3)):
    print(f"{name}: Brent {check_brent(m, al, be, ga)}")
    Rs = [profile(m, al, be, ga, seed=s) for s in seeds]
    for s, R in zip(seeds, Rs):
        print(f"  seed {s}: " + ', '.join(f"{k}={R[k]}" for k in KEYS))
    for nm, fn in LINES:
        print("  " + ' '.join('ok ' if fn(R) else 'VIOLATED' for R in Rs) + "  " + nm)


t0 = time.time()
m, al, be, ga = hk323()
run("HK(3,2,3), r=15", m, al, be, ga)
m, al, be, ga = ag_build.build_alg(P, seed=1, s=37)
al = np.array(al, dtype=np.int64); be = np.array(be, dtype=np.int64); ga = np.array(ga, dtype=np.int64)
run("AG example m=15, r=151 (build_alg(p=2^31-1, seed=1, s=37))", m, al, be, ga)
print("seconds", round(time.time() - t0, 1))
```

Rohausgabe (`python3 block1.py`):

```text
HK(3,2,3), r=15: Brent True
  seed 1: m=3, r=15, x=3, Om=3, Y=12, fibres=3, afibres=9, FE=True, k=6, dimS=6, rhoJ=3, g=0, d=0, dOm=0, dY=0, dC=0, glam=0, tau=0, u=0, n=0, s=0, v=0, hst=3, e2=0, nlam=0, eps=0, nu=0, eps_all=0, t_all=0, t_lam=0, t_lam_scaled=0, t_lam_kappa=0, dimS2=3, II_all_modS2=0, II_lam_modS2=0, II_all_modSyz=0, II_lam_modSyz=0, ker_Pb0=0, max_dim_J_on_fibre=0
  seed 2: m=3, r=15, x=3, Om=3, Y=12, fibres=3, afibres=9, FE=True, k=6, dimS=6, rhoJ=3, g=0, d=0, dOm=0, dY=0, dC=0, glam=0, tau=0, u=0, n=0, s=0, v=0, hst=3, e2=0, nlam=0, eps=0, nu=0, eps_all=0, t_all=0, t_lam=0, t_lam_scaled=0, t_lam_kappa=0, dimS2=3, II_all_modS2=0, II_lam_modS2=0, II_all_modSyz=0, II_lam_modSyz=0, ker_Pb0=0, max_dim_J_on_fibre=0
  seed 3: m=3, r=15, x=3, Om=3, Y=12, fibres=3, afibres=9, FE=True, k=6, dimS=6, rhoJ=3, g=0, d=0, dOm=0, dY=0, dC=0, glam=0, tau=0, u=0, n=0, s=0, v=0, hst=3, e2=0, nlam=0, eps=0, nu=0, eps_all=0, t_all=0, t_lam=0, t_lam_scaled=0, t_lam_kappa=0, dimS2=3, II_all_modS2=0, II_lam_modS2=0, II_all_modSyz=0, II_lam_modSyz=0, ker_Pb0=0, max_dim_J_on_fibre=0
  ok  ok  ok   (4c)  t_lam <= dC + glam
  ok  ok  ok   (4c') t_lam <= dOm + g
  ok  ok  ok   FP2   t_lam <= t_all <= tau
  ok  ok  ok   A4    tau <= g + d
  ok  ok  ok   (9)   4 t_lam <= 4 dY + d + 3 g
  ok  ok  ok   eps <= dOm + t_lam
  ok  ok  ok   II:  t_all = rk(Syz -> O/S_2)
  ok  ok  ok   II:  t_lam = rk(Syz_lam -> O/S_2)
  ok  ok  ok   II:  eps = rk(Syz_lam -> O/Syz)
  ok  ok  ok   II:  eps_all = rk(Syz -> O/Syz)
  ok  ok  ok   dim S_2 = rhoJ + d
  ok  ok  ok   dOm two ways
  ok  ok  ok   c_iJ, a_iZ, (a_1c_2-a_2c_1)J in K''
  ok  ok  ok   K' + Z direct and inside K''
  ok  ok  ok   t_lam = rk(h -> P(c_lam kappa(h)))
  ok  ok  ok   dim ker(P b_0 | K') = g + d
  ok  ok  ok   J has no vector on a single a-fibre
  ok  ok  ok   n >= 1 implies v >= 1
  ok  ok  ok   (9')  12(t-dY) <= 3d+10g+15e+4h*+2nu
  ok  ok  ok   (7a)  3m+10g+3d+15e+4h*+2nu <= 8x+12(t-dY)
  ok  ok  ok   (A1)  3m+2v+19dY+19e+6h*+2nu <= 10x+5dOm
  ok  ok  ok   family A (c=1/2, beta=1): t-dY <= d/2+g
  ok  ok  ok   t_lam <= tau/4
AG example m=15, r=151 (build_alg(p=2^31-1, seed=1, s=37)): Brent True
  seed 1: m=15, r=151, x=395, Om=52, Y=99, fibres=52, afibres=100, FE=True, k=106, dimS=42, rhoJ=3, g=64, d=32, dOm=23, dY=9, dC=9, glam=1, tau=1, u=25, n=1, s=0, v=1, hst=0, e2=266, nlam=1, eps=1, nu=1, eps_all=3, t_all=1, t_lam=1, t_lam_scaled=1, t_lam_kappa=1, dimS2=35, II_all_modS2=1, II_lam_modS2=1, II_all_modSyz=3, II_lam_modSyz=1, ker_Pb0=96, max_dim_J_on_fibre=0
  seed 2: m=15, r=151, x=395, Om=52, Y=99, fibres=52, afibres=100, FE=True, k=106, dimS=42, rhoJ=3, g=64, d=32, dOm=23, dY=9, dC=9, glam=1, tau=1, u=25, n=1, s=0, v=1, hst=0, e2=266, nlam=1, eps=1, nu=1, eps_all=3, t_all=1, t_lam=1, t_lam_scaled=1, t_lam_kappa=1, dimS2=35, II_all_modS2=1, II_lam_modS2=1, II_all_modSyz=3, II_lam_modSyz=1, ker_Pb0=96, max_dim_J_on_fibre=0
  seed 3: m=15, r=151, x=395, Om=52, Y=99, fibres=52, afibres=100, FE=True, k=106, dimS=42, rhoJ=3, g=64, d=32, dOm=23, dY=9, dC=9, glam=1, tau=1, u=25, n=1, s=0, v=1, hst=0, e2=266, nlam=1, eps=1, nu=1, eps_all=3, t_all=1, t_lam=1, t_lam_scaled=1, t_lam_kappa=1, dimS2=35, II_all_modS2=1, II_lam_modS2=1, II_all_modSyz=3, II_lam_modSyz=1, ker_Pb0=96, max_dim_J_on_fibre=0
  ok  ok  ok   (4c)  t_lam <= dC + glam
  ok  ok  ok   (4c') t_lam <= dOm + g
  ok  ok  ok   FP2   t_lam <= t_all <= tau
  ok  ok  ok   A4    tau <= g + d
  ok  ok  ok   (9)   4 t_lam <= 4 dY + d + 3 g
  ok  ok  ok   eps <= dOm + t_lam
  ok  ok  ok   II:  t_all = rk(Syz -> O/S_2)
  ok  ok  ok   II:  t_lam = rk(Syz_lam -> O/S_2)
  ok  ok  ok   II:  eps = rk(Syz_lam -> O/Syz)
  ok  ok  ok   II:  eps_all = rk(Syz -> O/Syz)
  ok  ok  ok   dim S_2 = rhoJ + d
  ok  ok  ok   dOm two ways
  ok  ok  ok   c_iJ, a_iZ, (a_1c_2-a_2c_1)J in K''
  ok  ok  ok   K' + Z direct and inside K''
  ok  ok  ok   t_lam = rk(h -> P(c_lam kappa(h)))
  ok  ok  ok   dim ker(P b_0 | K') = g + d
  ok  ok  ok   J has no vector on a single a-fibre
  ok  ok  ok   n >= 1 implies v >= 1
  ok  ok  ok   (9')  12(t-dY) <= 3d+10g+15e+4h*+2nu
  ok  ok  ok   (7a)  3m+10g+3d+15e+4h*+2nu <= 8x+12(t-dY)
  ok  ok  ok   (A1)  3m+2v+19dY+19e+6h*+2nu <= 10x+5dOm
  ok  ok  ok   family A (c=1/2, beta=1): t-dY <= d/2+g
  VIOLATED VIOLATED VIOLATED  t_lam <= tau/4
seconds 0.5
```

### A.4 `flips.py` und Rohausgabe

```python
"""Flip-graph random walks on integer decompositions of <3,2,m>; profile of every sampled algorithm.
flip:  x(*)y_s(*)z_s + x(*)y_t(*)z_t  ->  x(*)(y_s + sg y_t)(*)z_s + x(*)y_t(*)(z_t - sg z_s)
plus:  a(*)b(*)c -> a(*)b'(*)c + a(*)(b - b')(*)c   (length + 1)
"""
import random, sys, time, collections
import numpy as np
from profil import P, profile, check_brent
from hk import hk323


def signed(x):
    x = int(x) % P
    return x if x <= P // 2 else x - P


def canon(v):
    for x in v:
        if x:
            return v if x > 0 else tuple(-y for y in v)
    return v


def to_arrays(m, S):
    r = len(S)
    al = np.zeros((r, 3, 2), dtype=np.int64)
    be = np.zeros((r, 2, m), dtype=np.int64)
    ga = np.zeros((r, 3, m), dtype=np.int64)
    for t, (a, b, c) in enumerate(S):
        al[t] = np.array(a).reshape(3, 2)
        be[t] = np.array(b).reshape(2, m)
        ga[t] = np.array(c).reshape(3, m)
    return al, be, ga


def start_hk():
    m, al, be, ga = hk323()
    S = []
    for t in range(al.shape[0]):
        S.append([tuple(signed(x) for x in al[t].reshape(-1)), tuple(signed(x) for x in be[t].reshape(-1)),
                  tuple(signed(x) for x in ga[t].reshape(-1))])
    return m, S


def flip(S, rng, bound):
    k = rng.randrange(3)
    groups = collections.defaultdict(list)
    for t, f in enumerate(S):
        groups[canon(f[k])].append(t)
    pairs = [(g[i], g[j]) for g in groups.values() if len(g) > 1 for i in range(len(g)) for j in range(len(g)) if i != j]
    if not pairs:
        return False
    s, t = rng.choice(pairs)
    y, z = [i for i in range(3) if i != k]
    if rng.random() < 0.5:
        y, z = z, y
    fs, ft = list(S[s]), list(S[t])
    if fs[k] != ft[k]:                       # fs[k] == -ft[k]: move the sign into slot y
        fs[k] = ft[k]
        fs[y] = tuple(-v for v in fs[y])
    sg = rng.choice((1, -1))
    ny = tuple(p + sg * q for p, q in zip(fs[y], ft[y]))
    nz = tuple(q - sg * p for p, q in zip(fs[z], ft[z]))
    if not any(ny) or not any(nz) or max(map(abs, ny)) > bound or max(map(abs, nz)) > bound:
        return False
    fs[y] = ny
    ft[z] = nz
    S[s], S[t] = fs, ft
    return True


def plus(S, rng, m):
    t = rng.randrange(len(S))
    k = rng.randrange(3)
    f = list(S[t])
    n = len(f[k])
    bp = tuple(rng.choice((-1, 0, 0, 1)) for _ in range(n))
    rest = tuple(p - q for p, q in zip(f[k], bp))
    if not any(bp) or not any(rest):
        return False
    f1, f2 = list(f), list(f)
    f1[k] = bp
    f2[k] = rest
    S[t] = f1
    S.append(f2)
    return True


KEYS = ['r', 'g', 'd', 'dOm', 'dY', 'v', 'hst', 'e2', 'n', 's', 'tau', 'nlam', 'eps', 'nu', 't_all', 't_lam']


def run(seed, steps, every, nplus, bound, limit_s):
    rng = random.Random(seed)
    m, S = start_hk()
    for _ in range(nplus):
        while not plus(S, rng, m):
            pass
    stats = collections.Counter()
    viol = []
    t0 = time.time()
    done = 0
    for it in range(steps):
        flip(S, rng, bound)
        if it % every == 0:
            al, be, ga = to_arrays(m, S)
            if it % (every * 50) == 0:
                assert check_brent(m, al, be, ga)
            R = profile(m, al, be, ga, seed=rng.randrange(10 ** 9), extra=False)
            key = tuple(R[k] for k in KEYS)
            stats[key] += 1
            done += 1
            if 4 * R['t_lam'] > 4 * R['dY'] + R['d'] + 3 * R['g']:
                viol.append((it, key, [list(map(list, f)) for f in S]))
        if time.time() - t0 > limit_s:
            break
    return stats, viol, done


if __name__ == '__main__':
    seed0, nseeds, steps, every, nplus, bound, limit_s = (int(x) for x in sys.argv[1:8])
    total = collections.Counter()
    allviol = []
    n_done = 0
    for seed in range(seed0, seed0 + nseeds):
        st, vi, dn = run(seed, steps, every, nplus, bound, limit_s)
        total.update(st)
        allviol += vi
        n_done += dn
    print(f"# seeds {seed0}..{seed0 + nseeds - 1}, steps {steps}, every {every}, plus {nplus}, bound {bound}: {n_done} profiles")
    print("# " + " ".join(KEYS) + " : count")
    for key, cnt in sorted(total.items()):
        mark = "  <-- (9) VIOLATED" if 4 * key[15] > 4 * key[4] + key[2] + 3 * key[1] else ""
        print(" ".join(str(x) for x in key), ":", cnt, mark)
    print("# violations of (9):", len(allviol))
    if allviol:
        import json
        json.dump(allviol[:5], open(f"viol_{seed0}_{nplus}.json", "w"))
```

Rohausgabe (`for k in 0 1 2 3 4; do python3 flips.py 1 6 6000 10 $k 3 200; done`; Spalten wie in der Kopfzeile, `e2` = 2e, `hst` = h*, `nlam` = dim H_λ):

```text
# seeds 1..6, steps 6000, every 10, plus 0, bound 3: 3600 profiles
# r g d dOm dY v hst e2 n s tau nlam eps nu t_all t_lam : count
15 0 0 0 0 0 3 0 0 0 0 0 0 0 0 0 : 3600 
# violations of (9): 0
# seeds 1..6, steps 6000, every 10, plus 1, bound 3: 3600 profiles
# r g d dOm dY v hst e2 n s tau nlam eps nu t_all t_lam : count
16 0 1 1 0 0 2 4 0 0 0 0 0 0 0 0 : 1244 
16 0 2 2 0 0 2 2 0 0 0 0 0 0 0 0 : 438 
16 0 2 2 0 0 2 2 0 0 1 0 0 0 0 0 : 87 
16 1 1 0 1 0 3 2 0 0 0 0 0 0 0 0 : 31 
16 1 2 0 2 0 3 0 0 0 0 0 0 0 0 0 : 1200 
16 1 2 0 2 0 3 0 0 0 1 0 0 0 0 0 : 600 
# violations of (9): 0
# seeds 1..6, steps 6000, every 10, plus 2, bound 3: 3600 profiles
# r g d dOm dY v hst e2 n s tau nlam eps nu t_all t_lam : count
17 0 2 2 0 0 1 8 0 0 0 0 0 0 0 0 : 73 
17 0 3 2 1 0 1 6 0 0 0 0 0 0 0 0 : 527 
17 0 3 3 0 0 1 6 0 0 0 0 0 0 0 0 : 424 
17 0 3 3 0 0 1 6 0 0 1 0 0 0 0 0 : 84 
17 1 2 0 2 0 2 6 0 0 1 0 0 0 0 0 : 8 
17 1 2 1 1 0 2 6 0 0 0 0 0 0 0 0 : 92 
17 1 3 0 3 0 2 4 0 0 1 0 0 0 0 0 : 19 
17 1 3 1 2 0 2 4 0 0 1 0 0 0 0 0 : 283 
17 1 3 1 2 0 2 4 0 0 2 0 0 0 0 0 : 18 
17 1 4 0 4 0 2 2 0 0 1 0 0 0 0 0 : 6 
17 1 4 1 3 0 2 2 0 0 1 0 0 0 0 0 : 124 
17 1 4 1 3 0 2 2 0 0 2 0 0 0 0 0 : 46 
17 1 4 2 2 0 2 2 0 0 0 0 0 0 0 0 : 153 
17 1 4 2 2 0 2 2 0 0 1 0 0 0 0 0 : 855 
17 1 4 2 2 0 2 2 0 0 2 0 0 0 0 0 : 234 
17 1 4 2 2 0 2 2 0 0 3 0 0 0 0 0 : 38 
17 2 3 0 3 0 3 2 0 0 1 0 0 0 0 0 : 16 
17 2 4 0 4 0 3 0 0 0 0 0 0 0 0 0 : 600 
# violations of (9): 0
# seeds 1..6, steps 6000, every 10, plus 3, bound 3: 3600 profiles
# r g d dOm dY v hst e2 n s tau nlam eps nu t_all t_lam : count
18 0 3 3 0 0 0 12 0 0 0 0 0 0 0 0 : 30 
18 0 4 3 1 0 0 10 0 0 0 0 0 0 0 0 : 529 
18 0 4 4 0 0 0 10 0 0 0 0 0 0 0 0 : 107 
18 0 5 5 0 0 0 8 0 0 0 0 0 0 0 0 : 10 
18 1 2 2 0 0 1 12 0 0 0 0 0 0 0 0 : 11 
18 1 3 1 2 0 1 10 0 0 1 0 0 0 0 0 : 3 
18 1 3 2 1 0 1 10 0 0 0 0 0 0 0 0 : 111 
18 1 3 3 0 0 1 10 0 0 0 0 0 0 0 0 : 225 
18 1 3 3 0 0 1 10 0 0 1 0 0 0 0 0 : 25 
18 1 4 1 3 0 1 8 0 0 1 0 0 0 0 0 : 116 
18 1 4 2 2 0 1 8 0 0 0 0 0 0 0 0 : 1 
18 1 4 2 2 0 1 8 0 0 1 0 0 0 0 0 : 180 
18 1 4 2 2 0 1 8 0 0 2 0 0 0 0 0 : 14 
18 1 4 3 1 0 1 8 0 0 0 0 0 0 0 0 : 7 
18 1 4 4 0 0 1 8 0 0 0 0 0 0 0 0 : 108 
18 1 4 4 0 0 1 8 0 0 1 0 0 0 0 0 : 14 
18 1 5 1 4 0 1 6 0 0 1 0 0 0 0 0 : 4 
18 1 5 2 3 0 1 6 0 0 1 0 0 0 0 0 : 218 
18 1 5 2 3 0 1 6 0 0 2 0 0 0 0 0 : 55 
18 1 5 3 2 0 1 6 0 0 0 0 0 0 0 0 : 239 
18 1 5 3 2 0 1 6 0 0 1 0 0 0 0 0 : 848 
18 1 5 3 2 0 1 6 0 0 2 0 0 0 0 0 : 74 
18 2 2 1 1 0 2 10 0 0 0 0 0 0 0 0 : 22 
18 2 4 1 3 0 2 6 0 0 1 0 0 0 0 0 : 47 
18 2 4 2 2 0 2 6 0 0 1 0 0 0 0 0 : 2 
18 2 5 1 4 0 2 4 0 0 0 0 0 0 0 0 : 600 
# violations of (9): 0
# seeds 1..6, steps 6000, every 10, plus 4, bound 3: 3600 profiles
# r g d dOm dY v hst e2 n s tau nlam eps nu t_all t_lam : count
19 1 3 3 0 0 0 16 0 0 0 0 0 0 0 0 : 10 
19 1 4 3 1 0 0 14 0 0 0 0 0 0 0 0 : 6 
19 1 4 4 0 0 0 14 0 0 0 0 0 0 0 0 : 229 
19 1 4 4 0 0 0 14 0 0 1 0 0 0 0 0 : 40 
19 1 5 3 2 0 0 12 0 0 1 0 0 0 0 0 : 51 
19 1 5 4 1 0 0 12 0 0 0 0 0 0 0 0 : 597 
19 1 5 4 1 0 0 12 0 0 1 0 0 0 0 0 : 26 
19 1 5 5 0 0 0 12 0 0 0 0 0 0 0 0 : 111 
19 1 5 5 0 0 0 12 0 0 1 0 0 0 0 0 : 86 
19 1 6 3 3 0 0 10 0 0 1 0 0 0 0 0 : 251 
19 1 6 4 2 0 0 10 0 0 0 0 0 0 0 0 : 1 
19 1 6 4 2 0 0 10 0 0 1 0 0 0 0 0 : 720 
19 1 6 4 2 0 0 10 0 0 2 0 0 0 0 0 : 156 
19 1 6 5 1 0 0 10 0 0 0 0 0 0 0 0 : 1 
19 1 7 4 3 0 0 8 0 0 1 0 0 0 0 0 : 4 
19 1 7 4 3 0 0 8 0 0 2 0 0 0 0 0 : 4 
19 1 7 5 2 0 0 8 0 0 0 0 0 0 0 0 : 1 
19 2 3 3 0 0 1 14 0 0 0 0 0 0 0 0 : 18 
19 2 4 3 1 0 1 12 0 0 0 0 0 0 0 0 : 2 
19 2 4 4 0 0 1 12 0 0 0 0 0 0 0 0 : 75 
19 2 5 2 3 0 1 10 0 0 1 0 0 0 0 0 : 11 
19 2 6 2 4 0 1 8 0 0 1 0 0 0 0 0 : 101 
19 2 6 3 3 0 1 8 0 0 0 0 0 0 0 0 : 600 
19 2 7 3 4 0 1 6 0 0 0 0 0 0 0 0 : 204 
19 2 7 3 4 0 1 6 0 0 1 0 0 0 0 0 : 295 
# violations of (9): 0
```

### A.5 `lp_runs.py`

```python
"""LP evaluation of candidate lines with the exact LP of Grenzanalyse Anhang A (module lp_anhang_a,
copied verbatim from that appendix).  Normalisation m = 1; the LP minimises x; r/m = (24 + x)/5."""
from sympy import Rational as Q
from lp_anhang_a import solve


def slope(char, extra):
    val, z = solve(char, extra, verbose=False)
    return val, (24 + val) / 5


def show(label, extra, chars=('odd', 'all', 'two')):
    out = []
    for ch in chars:
        val, sl = slope(ch, extra)
        out.append(f"{ch}: x/m={val}, r/m={sl}")
    print(f"{label:58s} " + " | ".join(out))


NINE = ('9', dict(tl=4, dO=4, d=-5, g=-3))
print("== reference ==")
show("no extra line", [])
show("(9)   4 t <= 4 dY + d + 3 g", [NINE])
show("(9')  12(t - dY) <= 3d + 10g + 15e + 4h* + 2nu", [("9'", dict(tl=12, dO=12, d=-15, g=-10, e=-15, h=-4, nu=-2))])
show("(9) + dT=0 + sig <= eps - nu", [NINE, ('cap', dict(dT=1)), ('L4', dict(sig=1, eps=-1, nu=1))], chars=('all',))
show("dT <= N", [('cap', dict(dT=1, n=-1, B=1))], chars=('all',))
print("== family A:  t - dY <= c d + beta g ==")
for beta in (Q(3, 4), Q(1)):
    for c in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8), Q(1, 2), Q(5, 8), Q(3, 4), Q(7, 8), Q(15, 16), Q(1)):
        show(f"c={c}, beta={beta}", [('A', dict(tl=1, dO=1, d=-(1 + c), g=-beta))], chars=('odd', 'all'))
print("== family B:  t <= c dOm + dY + g   (coefficient of dY and g equal to one) ==")
for c in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(7, 8), Q(1)):
    show(f"c={c}", [('B', dict(tl=1, dO=1 - c, d=-1, g=-1))], chars=('odd', 'all'))
print("== family C:  t <= c dOm + g   (no dY term) ==")
for c in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
    show(f"c={c}", [('C', dict(tl=1, dO=-c, g=-1))], chars=('odd', 'all'))
print("== family D:  4 t <= 4 dY + d + 3 g + theta * y   (slack in one further variable) ==")
for y in ('v', 'h', 'e', 'nu', 'n', 's', 'u', 'q', 'eps', 'sig'):
    for theta in (Q(1), Q(4), Q(16), Q(64)):
        kw = dict(tl=4, dO=4, d=-5, g=-3)
        kw[y] = kw.get(y, 0) - theta
        show(f"y={y}, theta={theta}", [('D', kw)], chars=('odd',))
print("== family E:  t <= c dOm + g + dY + (v + h*) ==")
for c in (Q(0), Q(1, 4), Q(1, 2)):
    show(f"c={c}", [('E', dict(tl=1, dO=1 - c, d=-1, g=-1, v=-1, h=-1))], chars=('odd', 'all'))
print("== family F:  t <= c * tau  (tau = q) and  t <= c * (dOm + tau)/2 ==")
for c in (Q(1, 4), Q(1, 2), Q(3, 4)):
    show(f"t <= {c} q", [('F', dict(tl=1, q=-c))], chars=('odd', 'all'))
    show(f"t <= {c} (dOm+q)/2 + g + dY", [('F', dict(tl=1, q=-c / 2, dO=1 - c / 2, d=-1, g=-1))], chars=('odd', 'all'))
```

### A.6 Rohausgabe von `lp_runs.py`

```text
== reference ==
no extra line                                              odd: x/m=6/25, r/m=606/125 | all: x/m=27/122, r/m=591/122 | two: x/m=27/122, r/m=591/122
(9)   4 t <= 4 dY + d + 3 g                                odd: x/m=3/8, r/m=39/8 | all: x/m=9/34, r/m=165/34 | two: x/m=9/34, r/m=165/34
(9')  12(t - dY) <= 3d + 10g + 15e + 4h* + 2nu             odd: x/m=3/8, r/m=39/8 | all: x/m=9/34, r/m=165/34 | two: x/m=9/34, r/m=165/34
(9) + dT=0 + sig <= eps - nu                               all: x/m=3/8, r/m=39/8
dT <= N                                                    all: x/m=3/13, r/m=63/13
== family A:  t - dY <= c d + beta g ==
c=0, beta=3/4                                              odd: x/m=13/33, r/m=161/33 | all: x/m=2/7, r/m=34/7
c=1/8, beta=3/4                                            odd: x/m=28/73, r/m=356/73 | all: x/m=36/131, r/m=636/131
c=1/4, beta=3/4                                            odd: x/m=3/8, r/m=39/8 | all: x/m=9/34, r/m=165/34
c=3/8, beta=3/4                                            odd: x/m=12/35, r/m=852/175 | all: x/m=12/47, r/m=228/47
c=1/2, beta=3/4                                            odd: x/m=6/19, r/m=462/95 | all: x/m=18/73, r/m=354/73
c=5/8, beta=3/4                                            odd: x/m=12/41, r/m=996/205 | all: x/m=36/151, r/m=732/151
c=3/4, beta=3/4                                            odd: x/m=3/11, r/m=267/55 | all: x/m=3/13, r/m=63/13
c=7/8, beta=3/4                                            odd: x/m=12/47, r/m=228/47 | all: x/m=531/2356, r/m=11415/2356
c=15/16, beta=3/4                                          odd: x/m=24/97, r/m=2352/485 | all: x/m=73/326, r/m=7897/1630
c=1, beta=3/4                                              odd: x/m=6/25, r/m=606/125 | all: x/m=282/1267, r/m=6138/1267
c=0, beta=1                                                odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=1/8, beta=1                                              odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=1/4, beta=1                                              odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=3/8, beta=1                                              odd: x/m=3/10, r/m=243/50 | all: x/m=12/47, r/m=228/47
c=1/2, beta=1                                              odd: x/m=3/10, r/m=243/50 | all: x/m=18/73, r/m=354/73
c=5/8, beta=1                                              odd: x/m=12/41, r/m=996/205 | all: x/m=36/151, r/m=732/151
c=3/4, beta=1                                              odd: x/m=3/11, r/m=267/55 | all: x/m=3/13, r/m=63/13
c=7/8, beta=1                                              odd: x/m=12/47, r/m=228/47 | all: x/m=399/1774, r/m=8595/1774
c=15/16, beta=1                                            odd: x/m=24/97, r/m=2352/485 | all: x/m=277/1242, r/m=6017/1242
c=1, beta=1                                                odd: x/m=6/25, r/m=606/125 | all: x/m=27/122, r/m=591/122
== family B:  t <= c dOm + dY + g   (coefficient of dY and g equal to one) ==
c=0                                                        odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=1/4                                                      odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=1/2                                                      odd: x/m=3/10, r/m=243/50 | all: x/m=18/73, r/m=354/73
c=3/4                                                      odd: x/m=3/11, r/m=267/55 | all: x/m=3/13, r/m=63/13
c=7/8                                                      odd: x/m=12/47, r/m=228/47 | all: x/m=399/1774, r/m=8595/1774
c=1                                                        odd: x/m=6/25, r/m=606/125 | all: x/m=27/122, r/m=591/122
== family C:  t <= c dOm + g   (no dY term) ==
c=0                                                        odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=1/4                                                      odd: x/m=3/10, r/m=243/50 | all: x/m=9/34, r/m=165/34
c=1/2                                                      odd: x/m=3/10, r/m=243/50 | all: x/m=18/73, r/m=354/73
c=3/4                                                      odd: x/m=3/11, r/m=267/55 | all: x/m=3/13, r/m=63/13
c=1                                                        odd: x/m=6/25, r/m=606/125 | all: x/m=27/122, r/m=591/122
== family D:  4 t <= 4 dY + d + 3 g + theta * y   (slack in one further variable) ==
y=v, theta=1                                               odd: x/m=15/49, r/m=1191/245
y=v, theta=4                                               odd: x/m=33/124, r/m=3009/620
y=v, theta=16                                              odd: x/m=105/424, r/m=10281/2120
y=v, theta=64                                              odd: x/m=393/1624, r/m=39369/8120
y=h, theta=1                                               odd: x/m=3/8, r/m=39/8
y=h, theta=4                                               odd: x/m=33/109, r/m=2649/545
y=h, theta=16                                              odd: x/m=105/409, r/m=9921/2045
y=h, theta=64                                              odd: x/m=393/1609, r/m=39009/8045
y=e, theta=1                                               odd: x/m=3/8, r/m=39/8
y=e, theta=4                                               odd: x/m=3/8, r/m=39/8
y=e, theta=16                                              odd: x/m=114/403, r/m=9786/2015
y=e, theta=64                                              odd: x/m=402/1603, r/m=38874/8015
y=nu, theta=1                                              odd: x/m=96/259, r/m=6312/1295
y=nu, theta=4                                              odd: x/m=24/85, r/m=2064/425
y=nu, theta=16                                             odd: x/m=96/385, r/m=9336/1925
y=nu, theta=64                                             odd: x/m=384/1585, r/m=38424/7925
y=n, theta=1                                               odd: x/m=6/25, r/m=606/125
y=n, theta=4                                               odd: x/m=6/25, r/m=606/125
y=n, theta=16                                              odd: x/m=6/25, r/m=606/125
y=n, theta=64                                              odd: x/m=6/25, r/m=606/125
y=s, theta=1                                               odd: x/m=6/25, r/m=606/125
y=s, theta=4                                               odd: x/m=6/25, r/m=606/125
y=s, theta=16                                              odd: x/m=6/25, r/m=606/125
y=s, theta=64                                              odd: x/m=6/25, r/m=606/125
y=u, theta=1                                               odd: x/m=9/35, r/m=849/175
y=u, theta=4                                               odd: x/m=6/25, r/m=606/125
y=u, theta=16                                              odd: x/m=6/25, r/m=606/125
y=u, theta=64                                              odd: x/m=6/25, r/m=606/125
y=q, theta=1                                               odd: x/m=3/10, r/m=243/50
y=q, theta=4                                               odd: x/m=6/25, r/m=606/125
y=q, theta=16                                              odd: x/m=6/25, r/m=606/125
y=q, theta=64                                              odd: x/m=6/25, r/m=606/125
y=eps, theta=1                                             odd: x/m=2/7, r/m=34/7
y=eps, theta=4                                             odd: x/m=6/25, r/m=606/125
y=eps, theta=16                                            odd: x/m=6/25, r/m=606/125
y=eps, theta=64                                            odd: x/m=6/25, r/m=606/125
y=sig, theta=1                                             odd: x/m=2/7, r/m=34/7
y=sig, theta=4                                             odd: x/m=6/25, r/m=606/125
y=sig, theta=16                                            odd: x/m=6/25, r/m=606/125
y=sig, theta=64                                            odd: x/m=6/25, r/m=606/125
== family E:  t <= c dOm + g + dY + (v + h*) ==
c=0                                                        odd: x/m=3/11, r/m=267/55 | all: x/m=39/154, r/m=747/154
c=1/4                                                      odd: x/m=33/124, r/m=3009/620 | all: x/m=18/73, r/m=354/73
c=1/2                                                      odd: x/m=15/58, r/m=1407/290 | all: x/m=11/46, r/m=223/46
== family F:  t <= c * tau  (tau = q) and  t <= c * (dOm + tau)/2 ==
t <= 1/4 q                                                 odd: x/m=3/8, r/m=39/8 | all: x/m=9/34, r/m=165/34
t <= 1/4 (dOm+q)/2 + g + dY                                odd: x/m=24/85, r/m=2064/425 | all: x/m=72/287, r/m=1392/287
t <= 1/2 q                                                 odd: x/m=6/19, r/m=462/95 | all: x/m=18/73, r/m=354/73
t <= 1/2 (dOm+q)/2 + g + dY                                odd: x/m=4/15, r/m=364/75 | all: x/m=36/151, r/m=732/151
t <= 3/4 q                                                 odd: x/m=3/11, r/m=267/55 | all: x/m=3/13, r/m=63/13
t <= 3/4 (dOm+q)/2 + g + dY                                odd: x/m=24/95, r/m=2304/475 | all: x/m=72/317, r/m=1536/317
```

### A.7 `lp_runs_b.py` und Rohausgabe

```python
"""Teil B: combinations of (9), the diagonal cap and the error coupling in the characteristic-free LP."""
from sympy import Rational as Q
from lp_anhang_a import solve

NINE = ('9', dict(tl=4, dO=4, d=-5, g=-3))
CAPN = ('dT<=N', dict(dT=1, n=-1, B=1))
CAP0 = ('dT=0', dict(dT=1))
L4 = ('sig<=eps-nu', dict(sig=1, eps=-1, nu=1))
HALF = ('A(c=1/2,beta=3/4)', dict(tl=1, dO=1, d=-Q(3, 2), g=-Q(3, 4)))
for extra in ([], [L4], [CAPN], [CAP0], [CAPN, L4], [CAP0, L4], [NINE], [NINE, L4], [NINE, CAPN], [NINE, CAP0],
              [NINE, CAPN, L4], [NINE, CAP0, L4], [HALF], [HALF, CAP0, L4]):
    val, z = solve('all', extra, verbose=False)
    print(f"all + {[n for n, _ in extra]!s:48s} x/m={val}, r/m={(24 + val) / 5}")
```

```text
all + []                                               x/m=27/122, r/m=591/122
all + ['sig<=eps-nu']                                  x/m=27/122, r/m=591/122
all + ['dT<=N']                                        x/m=3/13, r/m=63/13
all + ['dT=0']                                         x/m=6/25, r/m=606/125
all + ['dT<=N', 'sig<=eps-nu']                         x/m=3/13, r/m=63/13
all + ['dT=0', 'sig<=eps-nu']                          x/m=6/25, r/m=606/125
all + ['9']                                            x/m=9/34, r/m=165/34
all + ['9', 'sig<=eps-nu']                             x/m=18/53, r/m=258/53
all + ['9', 'dT<=N']                                   x/m=168/613, r/m=2976/613
all + ['9', 'dT=0']                                    x/m=12/41, r/m=996/205
all + ['9', 'dT<=N', 'sig<=eps-nu']                    x/m=51/146, r/m=711/146
all + ['9', 'dT=0', 'sig<=eps-nu']                     x/m=3/8, r/m=39/8
all + ['A(c=1/2,beta=3/4)']                            x/m=18/73, r/m=354/73
all + ['A(c=1/2,beta=3/4)', 'dT=0', 'sig<=eps-nu']     x/m=6/19, r/m=462/95
```
