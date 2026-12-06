Außerhalb der Stufen, ungeprüft, kein Status.

# Abgleich Lean-Paket 18 — Paarraum und Steigung 1647/340

**hergeleitet (Prosa)** — Ergebnis: Die öffentliche Aussage, die neu eingeführten Räume und die drei im Auftrag genannten Ersatzschritte stimmen im erforderlichen Sinn mit der Prosa überein. Das Zertifikat (23) trägt mit den tatsächlichen Lean-Zeilen. Die Form `u_S + ν ≤ d + q` ist stärker als die entsprechende Zeile des ursprünglichen LP. Bei Ausnutzung genau dieser stärkeren Form ergibt sich sogar ein neuer rationaler Zusatzbefund: Die in `weighted_N2` bereits verwendeten Zeilen liefern ohne weitere geometrische oder quadratische Annahme

\[
 27m+50v+235e+95h^*+25R+20\nu\le122x,
 \qquad 591m\le122R_K(\langle3,2,m\rangle).
\]

**hergeleitet (Prosa)** — Dieser Zusatzbefund beruht auf einer exakt rationalen primalen und dualen Rechnung (Anhang A), nicht auf einer numerischen Näherung. Die Lean-Dateien von Paket 18 enthalten weiterhin die Aussage 1647/340, nicht 591/122. Der neue Koeffizientensatz ist ein Vorschlag für eine weitere formale Umsetzung; hier wurde kein Lean-Lauf ausgeführt und nichts im Repository verändert.

## 0. Lesestand und Grenzen

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, festgelegter Commit [`bc768b781ce5fceb73e7323e5d5e54d26a5a273e`](https://github.com/Justus42/matmul-rank-n2m/commit/bc768b781ce5fceb73e7323e5d5e54d26a5a273e), 06.12.2026. Abkürzungen: P18 = `erkundung/steigung-150-31/lean/paket-18/`; PPS = `P18/SlopePairSpace.lean`; EV = `quadratisch/chatgpt-ecke-deltaA-vier.md`; D17 = `quadratisch/chatgpt-definitionen-402-83.md`, jeweils unter `erkundung/steigung-150-31/`. Satzzeilen sind die Zeilen der Originaldateien, nicht die beim historischen Build erzeugten Kopien. Das Verzeichnis P18 enthält genau die vier im Auftrag bezeichneten Dateien.

**übernommen (Quelle)** — Leseliste mit Git-Blob-SHAs (keine SHA-256-Werte):

| Datei | Blob-SHA |
|---|---|
| `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-18.md` | `8f4a4e18e021b1619061b0f91fb03689094d74f9` |
| `P18/SlopePairSpace.lean` | `866747bc98ca8dfd0c836682c99bf315d259fe48` |
| `P18/ChallengeSlope1647340.lean` | `57865b1929215906077896110484593d4675474a` |
| `P18/SolutionSlope1647340.lean` | `4ec244572252a174e0c70b4129bf512f358c76e7` |
| `P18/bericht-18.md` | `da170aa829a5e9c686738600bfbf4681c0cd9de2` |
| EV, §§1, 5 und Anhang A | `f92d914d7d2d170a8b269fb5bd724aad08f8aeca` |
| D17 | `5e664fccf83602f6c29739fb4f3a7e857df8b5a4` |
| `lean/MatMulRank/Definitions.lean` | `4d6e3167f22264304f87d393e94587b2b7cbeca2` |
| `erkundung/steigung-150-31/lean/paket-17/SlopeKappa.lean` (Satzköpfe) | `7ace5421532e1e5f1aae4259e7bc167eeb6d784f` |
| `erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean` (Satzköpfe) | `46980d75d79357f0ff0634b1126dc262906c29b6` |
| `erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean` (Satzköpfe) | `3f9e721a77b2e6ad43a1bbbf5ada276b982f003c` |

**offen** — Keine gesperrte Datei geöffnet, insbesondere keine im Bericht erwähnte `pruefung-*.md`. Die älteren Moduldefinitionen, die nicht Teil der unmittelbar freigegebenen Dateien sind, werden aus dem ausdrücklich genannten D17 zitiert und als Eingänge verwendet; kein neuer transitive Axiomen-, Kernel- oder Comparator-Lauf. Die historischen Build- und Probedaten sind Quellenangaben. Die SHA-256-Werte der drei neuen Lean-Dateien und der Definitionsblock wurden dagegen unabhängig aus den aktuell gelesenen UTF-8-Quelltexten verglichen. Das Rechenskript für das Zertifikat lief tatsächlich (Anhang A).

## 1. Kontrollpunkt 1 — Hauptaussage und Definitionsblock

**übernommen (Quelle)** — `ChallengeSlope1647340.lean:50–52`:

```lean
theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m := by
  sorry
```

**übernommen (Quelle)** — `SolutionSlope1647340.lean:15–18`:

```lean
theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_1647_340 K m
```

**hergeleitet (Prosa)** — Beide stehen im Namespace `MatMulRank`, mit `universe u`. Der wörtliche Satzkopf ist identisch. Insbesondere gibt es weder `2 ≠ 0` noch `Infinite K` noch `m ≥ 3`, weder ein eingeschränktes Profil noch ein SC/FE-Prädikat im öffentlichen Satz. Die natürlichen Zahlen im Ziel sind keine Körperelemente; auch in Charakteristik 2 ist der Faktor 340 eine natürliche Zahl. Der Fall m=0 ist eingeschlossen. `Solution` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.SlopePairSpace` (Z. 3–5).

**übernommen (Quelle)** — Der gemeinsame Definitionsblock der Challenge steht in Z. 12–44; in `lean/MatMulRank/Definitions.lean` in Z. 26–58. Die Deklarationen sind dort bzw. in der Challenge Z. 41–46, 53–54 bzw. 27–32, 39–40:

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

**hergeleitet (Prosa)** — Unabhängiger Textvergleich: Der Block einschließlich beider Marker und ohne abschließenden Zeilenumbruch ist in Challenge und Definitions zeichen-/bytegleich; die vier öffentlichen Mathlib-Importzeilen und `@[expose] public section` stimmen ebenfalls überein. Beide Block-SHA-256 sind `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`. Damit ist die beabsichtigte Definitionsidentität nicht nur aus dem Bericht übernommen. Die Nichtleerheit der Längenmenge und die Gleichheit des öffentlichen mit dem internen Rang sind die in D17 §5 kontrollierte Rangbrücke, nicht eine neue Annahme an K.

**hergeleitet (Prosa)** — **Urteil 1: stimmt überein.** Identischer Satzkopf und Definitionsblock, jeder Körper und jedes natürliche m.

## 2. Kontrollpunkt 2 — Ersatzschritte, Rangkosten und Zertifikat

### 2.1 Die Kappen ohne d_Ω und ℓ₀

**übernommen (Quelle)** — EV §1, (1), und §5.1, (6)–(8): V=F^r, S=JP₁⊆K′, C=K′P₁, P:V→V/C, U=K′∩F^Ω, U_S=S∩U. Im bewegten Rahmen ist der globale erste Brent-Fehler S-wertig. Der Paarraum lautet

\[
 \mathscr D_S=\{(f,w)\in S\times K':(b_0f-w)|_Y=0\},
 \qquad \delta(f,w)=b_0f-w,
 \quad \mathcal M=\delta(\mathscr D_S).
\]

**übernommen (Quelle)** — PPS:264, 300, 363–364:

```lean
theorem dS_le (hs : Scaled M) : (dS M : ℤ) ≤ uU M + d M + qOm M := by

theorem uU_le (hs : Scaled M) : (uU M : ℤ) ≤ uS M + g M := by

theorem le_dS (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    uU M + uS M + nu M l ≤ dS M := by
```

**hergeleitet (Prosa)** — Erste Kappe. Betrachte Pδ auf 𝒟_S. Sein Bild liegt in P(F^Ω), also hat es Rang höchstens q. Auf dem Kern K_1 von Pδ ist b₀f−w∈C, w∈K′⊆C, somit b₀f∈C. Gleichzeitig ist f∈S⊆K′; folglich liegt die erste Komponente in S∩L₀, mit L₀={f∈K′:b₀f∈C}. Der vorhandene Eingang `finrank_S_inf_L0` gibt Dimension d (PPS:294–295). Der Kern der ersten Projektion auf K_1 ist in 0×U enthalten, denn f=0 erzwingt w|Y=0. Zweimal Rang-Nullität gibt D_S≤q+d+u. Es ist nicht erforderlich, d_Ω zu konstruieren. Genau diese drei Räume werden in PPS:265–297 abgeschätzt. Das obere Budget gilt bereits unter SC.

**hergeleitet (Prosa)** — Zweite Kappe. S+U⊆K′, daher dim(S+U)=dim S+u−u_S≤dim K′. Also u≤u_S+g. PPS:301–308 benutzt genau diesen Grassmann-Schritt. Kein Faser- oder Bewegungsargument erforderlich.

**hergeleitet (Prosa)** — Untere Kappe. Für die Projektion p₁:𝒟_S→S gilt ker p₁=0×U: jedes (0,w) mit w∈U ist tatsächlich ein Paar und umgekehrt. Setze I=p₁(𝒟_S). Der Kern der Y-Einschränkung auf I ist exakt U_S, denn I⊆S, und jedes f∈U_S hat mit w=0 einen zulässigen Paarlift. Somit gilt sogar die Identität

\[
 D_S=u+u_S+\dim(I|_Y).
\]

**hergeleitet (Prosa)** — Für jedes h∈H_λ liegt das gerichtete Paar F_λ(h)=(u_λ(h),w_λ(h)) in 𝒟_S, da der erste Fehler im bewegten Rahmen S-wertig ist. Also ist u_λ(H_λ)|Y⊆I|Y und ν≤dim(I|Y). Daraus folgt `le_dS` mit ν auf dem großen Raum H_λ, nicht nur auf H. PPS:380–384 benutzt ausdrücklich `directionalU M l` und `directionalF M l` auf H_λ. Die formale Fassung nimmt lediglich die beiden Kerninklusionen, was für die Ungleichung genügt.

**hergeleitet (Prosa)** — Aus u+u_S+ν≤D_S≤u+d+q folgt u_S+ν≤d+q. Zusammen mit u≤u_S+g ergibt sich u+ν≤g+d+q. Für diese beiden Folgerungen braucht man keine gute Richtung; jede Richtung im bewegten Rahmen genügt. Die Köpfe sind PPS:623–624, 631–632, 638, 642:

```lean
theorem uU_add_nu_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (uU M : ℤ) + nu M l ≤ g M + d M + qOm M := by

theorem uS_add_nu_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (uS M : ℤ) + nu M l ≤ d M + qOm M := by

theorem uS_le_uU : uS M ≤ uU M :=

theorem qOm_le (hs : Scaled M) : (qOm M : ℤ) ≤ g M + d M := by
```

**hergeleitet (Prosa)** — Gegenüber EV (8) ist die zusammengesetzte obere Schranke D_S≤g+u_S+d+q schwächer um die mögliche Differenz d−d_Ω. Gegenüber ν≤ℓ₀=g+d_Ω+q−u verliert u+ν≤g+d+q dieselbe Differenz. Nicht verloren geht die lokale Information des kleineren Paarraums: `le_dS` kontrolliert dessen eigene Y-Projektion. Vor allem ist `uS_add_nu_le` stärker als die bloße Prosa-LP-Zeile u_S≤d+q, weil ν≥0. Man darf deshalb die vollständigen LPs nicht einfach als identisch bezeichnen. Die verlorenen genauen Identitäten für |Ω|, Δ_A und ℓ₀, die Y-Summenzerlegung sowie die Information, wann d_Ω=d bzw. ℓ₀=0 ist, werden für die folgende Steigungsrechnung nicht benötigt; für andere Profilschichten können sie wichtig sein.

### 2.2 Gemischte Identität und Hebekosten

**übernommen (Quelle)** — PPS:123–125, 135–140:

```lean
theorem brentU_mix_eq (hs : Scaled M) (l : Fin 2 → K) (hl : l 0 = 1) (h : H M) :
    brentU M (mixSyz M h) =
      lVec M l * uOnH M (direction 1) h - aVec M 2 * uOnH M l h := by

theorem mixed_identity (hs : Scaled M) (l : Fin 2 → K) (hl : l 0 = 1) (h : H M) :
    cVec M 2 * uOnH M l h =
      cLam M l * uOnH M (direction 1) h +
        Gmap M (brentU M (mixSyz M h), brentQ M (mixSyz M h)) -
        bVec M 0 * brentU M (mixSyz M h) - aVec M 2 * wOnH M l h +
        lVec M l * wOnH M (direction 1) h := by
```

**hergeleitet (Prosa)** — Schreibe λ=(1,t₀), a_λ=a₁+t₀a₂, c_λ=c₁+t₀c₂. Die zweite Richtung ist die feste Koordinatenrichtung 2, nicht eine separat generisch gewählte Richtung. Wegen hl ist der Richtungswechsel invertierbar. Der gemischte Syzygievektor j=(0,a₂h,−a₁h) ist derselbe wie bei Koordinaten λ und 2, da die Koeffizienten von t₀ sich aufheben. `mixSyz` PPS:86–94 stellt die Mitgliedschaft in J³₀ über h∈H und den verschwindenden Skalarproduktterm ausdrücklich her. Bezeichne m_j=u_B(j), w_j=w_B(j); m_j=a_λu₂−a₂u_λ. Aus der Identität für δ folgt

\[
 \delta(m_j,w_j)=c_2u_\lambda-c_\lambda u_2-(a_2c_\lambda-a_\lambda c_2)\psi(h).
\]

**hergeleitet (Prosa)** — Setze c_iψ=b₀u_i−w_i ein. Dann ist der letzte Term b₀m_j+a₂w_λ−a_λw₂. Auflösen nach c₂u_λ liefert die wörtliche Lean-Gleichung mit den Minuszeichen vor b₀m_j und a₂w_λ. Weder Division durch c_λ noch eine Charakteristikannahme tritt in dieser Identität auf. Erst später wird die punktweise Nichtnullheit von c_λ für Injektivität gebraucht. Der ψ-Definitionsbereich H genügt: In der gemischten Rechnung wird ψ(h) verwendet, nicht ψ(a_i h) für h außerhalb W.

**übernommen (Quelle)** — PPS:242, 346, 410–413:

```lean
theorem finrank_Mcal_add_aS (hs : Scaled M) : finrank K (Mcal M) + aS M = dS M := by

theorem rE_le_aS (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) : rE M l ≤ aS M := by

theorem c2_mem_Xcal (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (h : H M) (hw : wOnH M l h = 0) (hYl : onSet (Yset M) (uOnH M l h) = 0)
    (hY2 : onSet (Yset M) (uOnH M (direction 1) h) = 0) :
    cVec M 2 * uOnH M l h ∈ Xcal M l := by
```

**hergeleitet (Prosa)** — `finrank_Mcal_add_aS` folgt aus dem Graphen des Produkts b₀ auf der Menge der f∈S mit b₀f∈K′; f↦(f,b₀f) ist injektiv und genau der δ-Kern auf 𝒟_S. Auf E gilt ψ=0 und daher b₀u_λ=w_λ∈K′, also u_λ(E) in diesem Definitionsraum; R≤a″_S. Diese Aussagen entsprechen EV (7). Unter den drei Kernbedingungen in `c2_mem_Xcal` ist f=u_λ(h)∈U_S, g_f=u₂(h)∈U_S, w₂(h)∈U sowie m_j=a_λg_f−a₂f∈U_S. Da (m_j,0),(0,w₂(h))∈𝒟_S, liegen b₀m_j und w₂(h) in 𝓜, ebenso δ(m_j,w_j). Damit c₂f∈𝓜+a_λ𝓜+c_λU_S. Das ist EV (14)–(15) mit der zweiten Richtung 2. Die S-Wertigkeit des gemischten Fehlers wird in PPS:415–416 per `moving_brent_range` und die Zugehörigkeit des ganzen Paares per `brent_pair_mem` in Z. 417 hergestellt, nicht zusätzlich vorausgesetzt.

**hergeleitet (Prosa)** — Hebekosten: F_λ(H) hat Rang B+R und liegt in 𝒟_S, der Raum U_S×0 ebenfalls. Ihr Schnitt hat Dimension mindestens u_S+B+R−D_S=u_S−ζ. Sein erster Projektionsraum ist exakt u_λ(H₁) mit H₁=ker w_λ ∩ ker(Y∘u_λ) in H. PPS:479–495 verwendet die nötige Inklusionsrichtung (Gleichheit wäre ebenfalls zulässig). Setze H₂=H₁∩ker(Y∘u₂). Die gute Richtung liefert Rang(Y∘u₂ auf H)≤Rang(Y∘u_λ auf H)≤ν; daher codim(H₂,H₁)≤ν. Für jede lineare Abbildung L gilt dim L(H₁)−dim L(H₂)≤codim(H₂,H₁), also dim u_λ(H₂)≥u_S−ζ−ν. Das ist exakt die Kostenform von EV (13). Im Quelltext wird dies mit Rang-Nullität auf H₁ und H₂ und monotonen Kernen in PPS:497–508 umgesetzt. Ein expliziter Lift h_f ist nicht nötig. Insbesondere wird nicht erst für ker(Y∘u_λ) eine weitere ν-Gebühr erhoben: die Y-Nullheit ist schon im Grassmann-Schnitt mit U_S×0 enthalten. Der Quotient modulo X in PPS:510–529 realisiert dann dim(X+c₂U_S)≤dim X+ζ+ν, mit dim X≤2(D_S−a″_S)+u_S (Z. 530–541).

### 2.3 Ersatz von V₃: W' und der Lift

**übernommen (Quelle)** — PPS:394–397:

```lean
theorem lift_mem (hm : Moves alg M) (hs : Scaled M) (l ν : Fin 2 → F) (h : H M)
    (hv : (h : V) ∈ V0 M) (hY : onSet (Yset M) (uOnH M l h) = 0) :
    cLam M ν * (cLam M l * (h : V)) - cLam M ν * uOnH M l h ∈
      Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft F (lVec M l)) := by
```

**hergeleitet (Prosa)** — Das Symbol ν im Satzkopf `lift_mem` bezeichnet eine **Richtung** (hier besser μ), nicht den numerischen Y-Rang ν. Auf W liegen h,a_λh in H. Die bereits in Paket 14 vorhandene Liftidentität lautet ψ(a_λh)=a_λψ(h)+u_λ(h)|Ω−c_λh. Für h∈W' mit u_λ(h)|Y=0 ist der Ω-Anteil von u_λ der ganze Vektor. Nach Multiplikation mit c_μ liegt c_μc_λh−c_μu_λ(h) in 𝓜+a_λ𝓜, da beide c_μψ-Bilder in 𝓜 liegen (PPS:340–343). Dies ist genau EV (17) auf der Teilmenge, auf der keine Ω-Ergänzung nötig ist.

**hergeleitet (Prosa)** — Setze W'=W∩ker(Y∘u_λ). Wegen des Rangbounds auf H gilt dim W'≥s−ν. Für jedes h∈W' ist u_λ(h)∈U_S. Der Raum c_λ²W'+c_λc₂W' liegt nach `lift_mem` in X+c₂U_S. Er hat Dimension 2 dim W': Aus c_λ(c_λh+c₂k)=0 folgt c_λh+c₂k=0, da c_λ auf Ω punktweise nichtnull ist und beide c-Multiplikate auf Y null sind. Wegen λ₁=1 ist dies c₁h+c₂(t₀h+k)=0; h,t₀h+k∈H, daher h=k=0 durch die kombinierte c-Injektivität. Das ist PPS:543–575. PPS:576–605 stellt die Bildinklusion und den Rang des Produktraums explizit her. Es folgt

\[
 2(s-\nu)\le 2\dim W'\le\dim(X+c_2U_S)
 \le 2(D_S-a''_S)+u_S+\zeta+\nu.
\]

**hergeleitet (Prosa)** — Addiere 2ν: Das ist genau EV (19), mit Kosten ζ+3ν. Die Lean-Fassung kostet nicht mehr als die ursprüngliche W²-Rechnung mit den zwei multiplizierten Ω-Ergänzungsbildern von V₃. Sie verzichtet auf die stärkere räumliche Aussage (18) über ganz W und auf die explizite Ergänzung V₃, behält aber die gesamte für N0 relevante Dimensionsinformation. Diese Methode bleibt auch bei s<ν korrekt; dann ist die erste untere Schranke bloß negativ und damit schwach.

**übernommen (Quelle)** — PPS:451–453, 612–614:

```lean
theorem N0_moving (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    2 * finrank F (V0 M) + bE M + rE M l + 2 * aS M ≤ 3 * dS M + uS M + 3 * nu M l := by

theorem N1_moving (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    2 * s M + bE M + 3 * rE M l ≤ 3 * g M + 4 * uS M + 3 * d M + 3 * qOm M + 3 * nu M l := by
```

**hergeleitet (Prosa)** — Mit ζ=D_S−B−R ergibt sich N0 unverändert. Setze a″_S≥R, D_S≤u+d+q und u≤u_S+g ein. Es resultiert N1 mit d statt d_Ω. Das ist genau PPS:615–620. Die Ersatzschritte sind also eigenständig gültig, nicht bloß eine schwächere Zielannahme im Lean-Satz. Gegenüber EV (20) geht nur der feinere Koeffizient 3d_Ω verloren; im N0 selbst gibt es keinen Verlust.

### 2.4 Exaktes Zertifikat (23), mit den Lean-Zeilen

**übernommen (Quelle)** — PPS:647–649:

```lean
theorem weighted_N2 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    15 * (m : ℤ) + 28 * v M + 131 * e M + 53 * hStar M + 13 * rE M l ≤ 68 * x M := by
```

**hergeleitet (Prosa)** — Die Beweiszeilen 650–662 benutzen genau N1, die vier neuen q/u-Zeilen und die sechs alten Zeilen bzw. Gleichungen (siehe Tabelle in §4). Zum Vergleich mit EV (23) schreibe DIM1 = x−v−g−2d−2e−h*=0 und DIM2 = 5s+8x−10g−15d−15e−5h*=3m. Die drei alten Gleichungsgewichte 106 DIM1 + 10 DIM3 + 50(v−n+s) lassen sich exakt ersetzen durch 56 DIM1 + 10 DIM2, denn DIM3+5(v−n+s) hat auf beiden Seiten dieselben Koeffizienten wie DIM2−5 DIM1. Die alte Zeile d_Ω−d≤0 fällt bei der Substitution d_Ω:=d aus der Rechnung. Dies ist eine formale Substitution im Zertifikat, keine Behauptung, dass im tatsächlichen geometrischen Rahmen d_Ω=d gilt.

**hergeleitet (Prosa)** — Subtrahiere die folgenden LHS-Zeilen (alle ≤0) mit den angegebenen Gewichten. Die letzte Spalte ist zugleich ein neues, schärferes Dualzertifikat (§2.5), nicht Teil des bisherigen Lean-Statements.

| Zeile (LHS) | Gewicht zu (23) | Gewicht neu |
|---|---:|---:|
| s−t−B | 30 | 50 |
| EE−2R | 18 | 30 |
| s−t−3κ−4ν | 6 | 10 |
| κ+2t−B−EE | 18 | 30 |
| B+R−2g−4d+ν | 41 | 65 |
| q−g−d | 49 | 105 |
| u+ν−g−d−q | 4 | 0 |
| u_S−u | 4 | 0 |
| u_S+ν−d−q | 24 | 60 |
| 2s+B+3R−3g−4u_S−3d−3q−3ν | 7 | 15 |

**hergeleitet (Prosa)** — Für die erste Gewichtsspalte ergibt die exakte Summe der Gleichungen abzüglich der gewichteten Ungleichungen:

\[
 136x-56v-262e-106h^*-26R-24\nu\ge30m.
\]

**hergeleitet (Prosa)** — Die 24ν zusätzlich gegenüber (23) entstehen gerade durch die stärkere Zeile u_S+ν≤d+q. Division der Dimensionsungleichung durch zwei (in ℚ bzw. nach Multiplikation als ganzzahlige Ungleichung) liefert sogar 68x≥15m+28v+131e+53h*+13R+12ν. Weglassen des nichtnegativen ν-Terms ergibt wörtlich `weighted_N2`. Kein LPQ, keine Kappe an δ_T, keine Felddivision durch zwei. Mit x=5r−24m und Nichtnegativität der Restterme erhält man 340r≥1647m.

**hergeleitet (Prosa)** — Anhang A prüft diese Kombination mit `Fraction`, ohne Gleitkommazahlen und ohne die alten Variablen n,d_Ω,ℓ₀,ε,σ. Die in Lean tatsächlich eingesetzten Zeilen reichen also aus. Die ursprüngliche Richtung der Ungleichungen und alle Zahlenkoeffizienten sind kontrolliert.

### 2.5 Zusatzbefund: stärkere Steigung allein aus den Lean-Zeilen

**hergeleitet (Prosa)** — Die Aufgabe verlangte nur die Nachrechnung von (23). Bei derselben Rechnung habe ich zusätzlich die zehn Ungleichungen der Tabelle und DIM1/DIM2 als eigenständige rationale Relaxation optimiert, m=1, alle Dimensions- und Defektvariablen nichtnegativ. SymPys rationale Simplexrechnung liefert x/m=27/122. Die primale und die duale Seite werden im Anhang exakt auf Zulässigkeit und gleiche Zielfunktionswerte geprüft. Hieraus folgt kein tatsächliches Extremalverfahren.

**hergeleitet (Prosa)** — Ein ganzzahliges Zertifikat, das ohne Optimierungssoftware nachkontrolliert werden kann: Nehme 100 DIM1 + 18 DIM2 und subtrahiere die Gewichte der zweiten Tabellenspalte „Gewicht neu“. Dann ist die linke Seite exakt

\[
 244x-100v-470e-190h^*-50R-40\nu\ge54m.
\]

**hergeleitet (Prosa)** — Damit folgt 122x≥27m+50v+235e+95h*+25R+20ν. Unter denselben Rahmenbedingungen gilt nach Einsetzen von x=5r−24m und Nichtnegativität:

\[
 610r\ge(2928+27)m=2955m,
 \qquad \boxed{122r\ge591m}.
\]

**hergeleitet (Prosa)** — Über die unveränderte Rangbrücke von §4 folgt für jeden Körper K die entsprechende Schranke an den Tensorrang. Der Unterschied zu 1647/340 beträgt exakt 3/20740. Es ist eine kleine, aber strikte Verbesserung der einheitlichen Steigung. Interessant: Beide u-Zeilen `uU_add_nu_le` und `uS_le_uU` haben im neuen Zertifikat Gewicht null. `uS_add_nu_le` ist dagegen wesentlich in dieser Kombination. Damit kann eine zukünftige Lean-Fassung die neue Abrechnung mit denselben bereits bereitgestellten Hilfssätzen formulieren.

**hergeleitet (Prosa)** — Exakte Primaldaten der *Relaxation* bei m=122: x=27, g=3, d=12, s=72, t=18, B=54, κ=18, u=u_S=27, q=15, alle anderen Variablen null. DIM1: 27=3+24. DIM2: 360=366−216+30+180. Die Zeilen R43, Q19, q≤g+d, u_S+ν≤d+q und N1 sind jeweils mit Gleichheit erfüllt. Das zugehörige r wäre 591. Insbesondere ist ν=0, anders als beim alten rationalen Extremalpunkt EV §5.5 mit ν=3/340. Jener alte Punkt scheitert an u_S+ν≤d+q (bei m=340: 78>75). Das erklärt, warum die neue Zeile tatsächlich den LP-Wert verändert. Es bleibt ein künstliches Dimensionsprofil; kein Existenzzeugnis für eine Brent-Zerlegung. Die Optimierung umfasst nur die zehn in `weighted_N2` herangezogenen Zeilen plus Nichtnegativität und die zwei Dimensionsidentitäten, nicht sämtliche weiteren mathematischen Restriktionen. Keine Aussage über die Optimalität der Steigung unter allen bekannten Sätzen.

**offen** — Der Zusatzsatz 591/122 wurde nicht in Lean eingetragen oder übersetzt. Ein Vorschlag ist, einen `weighted_N2` analogen Satz mit der natürlichen ganzzahligen Kombination aus diesem Abschnitt und anschließend dieselbe Rangbrücke zu verwenden. Die formale Prüfung und Gegenlesung dieses Zusatzbefunds stehen separat aus.

**hergeleitet (Prosa)** — **Urteil 2: stimmt mit Abweichung überein.** Die d-Kappen sind schwächer als die feineren geometrischen d_Ω-Kappen, die W'-Konstruktion ersetzt eine räumliche Inklusion ohne Verlust im Dimensionsbudget. Alle drei Ersatzrechnungen sind gültig. Das exakte Zertifikat (23) funktioniert; die zusätzliche ν-Zeile bietet sogar eine weitere rationale Verschärfung.

## 3. Kontrollpunkt 3 — Definitionsbereiche und Vorzeichen

**übernommen (Quelle)** — PPS:160–187, wörtliche Definitionen:

```lean
def DS : Submodule K (V × V) := Dsp M ⊓ (subP1 M (S4BedingterAusschluss.Jspace M)).prod ⊤

def dS : ℕ := finrank K (DS M)

def Mcal : Submodule K V := (DS M).map (Gmap M)

def aS : ℕ := finrank K ↥(subP1 M (S4BedingterAusschluss.Jspace M) ⊓
  (Kprime M).comap (LinearMap.mulLeft K (bVec M 0)))

def USp : Submodule K V := subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M

def uS : ℕ := finrank K (USp M)

def uU : ℕ := finrank K (Usp M)

def qOm : ℕ := finrank K ((KOn (Om M)).map (P M))

abbrev Xcal (l : Fin 2 → K) : Submodule K V :=
  Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft K (lVec M l)) ⊔
    (USp M).map (LinearMap.mulLeft K (cLam M l))
```

**übernommen (Quelle)** — PPS:189–195, wörtliche Mitgliedschaftstests:

```lean
theorem mem_DS {p : V × V} :
    p ∈ DS M ↔ p ∈ Dsp M ∧ p.1 ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by

theorem mem_Dsp' {p : V × V} :
    p ∈ Dsp M ↔ (p.1 ∈ Kprime M ∧ p.2 ∈ Kprime M) ∧
      onSet (Yset M) (bVec M 0 * p.1 - p.2) = 0 := Iff.rfl
```

**hergeleitet (Prosa)** — `DS` ist damit exakt der Paarraum 𝒟_S, nicht sein δ-Bild und nicht sein Kern. Das `⊤` in der zweiten Produktkomponente erweitert diese nicht über K′ hinaus, weil `Dsp` bereits beide Komponenten in K′ verlangt. `dS` ist D_S, eine natürliche Dimensionszahl. `Gmap` ist δ(f,w)=b₀f−w, wie in PPS:285–288, 400–403 und 429–442 benutzt. `Mcal` ist also genau 𝓜, ein Unterraum von F^Ω (nicht notwendigerweise von K′ oder S). `aS` ist exakt a″_S; `comap` ist ein Urbild, keine Division durch b₀. Insbesondere ist es nicht a_U, nicht a_b und nicht dim𝓜. Die Graphenidentität in PPS:212–239 liefert die korrekte Kernzuordnung.

**hergeleitet (Prosa)** — `Usp` ist K′∩KOn Ω; `USp` ist S∩Usp. Diese beiden Räume werden nicht gleichgesetzt. `uU` und `uS` sind ihre Dimensionen. `qOm` ist die Dimension des Bilds des gesamten Ω-getragenen Koordinatenraums unter P, nicht die Dimension der Ω-Menge, nicht der Rang von ψ und nicht ein Y-Fehler. Dass P der Quotient modulo C=Kpp ist, wird in PPS:276 über `Submodule.Quotient.mk_eq_zero (Kpp M)` verwendet. Der damit definierte q entspricht EV §1. `Xcal` ist genau X=𝓜+a_λ𝓜+c_λU_S. Die Produktsummen sind Bilder von Unterräumen unter linearen Multiplikationsabbildungen; Invarianz unter a_λ oder c_λ wird nicht behauptet.

**übernommen (Quelle)** — PPS:44–45, 86–87, 248–249, 324–325:

```lean
def wOnH (l : Fin 2 → K) : H M →ₗ[K] V :=
  (directionalW M l).comp (Submodule.inclusion (f0N_le_HLambda M l))

def mixSyz (h : H M) : J30 M :=
  ⟨![0, aVec M 2 * (h : V), -(aVec M 1 * (h : V))], (mem_J30 M).2 ⟨by

theorem Gmap_pair (hs : Scaled M) (l : Fin 2 → K) (h : H M) :
    Gmap M (uOnH M l h, wOnH M l h) = cLam M l * psi M h := by

theorem directionalU_mem_S (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (h : HLambda M l) : directionalU M l h ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
```

**hergeleitet (Prosa)** — Nach D17 §§2 und 4 ist H=`S8.f0N`, W=`V0` bzw. `V0H` als Unterraum von H, E=`HE`=ker(ψ|H), T=`Tsp`=W∩E. Die Paarabbildung auf H_λ ist `directionalF`, auf H `directionalOnH`; `wOnH` schränkt den zweiten Fehler korrekt auf H ein. In PPS:73–80 werden die Formeln für die ersten und zweiten Fehler ausdrücklich kontrolliert: u_λ=π(a_λh)−a_λπ(h)+c_λh und w_λ=b₀π(a_λh)−(a_λb₀+c_λ)π(h). Die Relation δ=c_λψ hat deshalb das Pluszeichen ψ=π(h)+b₀h, wobei `onSet (Om M)` den Ω-Anteil nullfortsetzt. `brentQ` bezeichnet den zweiten globalen Fehler w_B und nicht den Eingaberaum J bzw. die q-Koeffizienten; `brentU` ist der erste globale Fehler auf J³₀, wie in PPS:106–120. Aus den dortigen Formeln folgt die gemischte Identität in §2.2 mit exakt denselben Vorzeichen wie in EV.

**hergeleitet (Prosa)** — Wichtig ist die Asymmetrie der Richtungsränge: B=dim ψ(H), R=dim u_λ(E), ν=Rang(Y∘u_λ auf H_λ). Die Definition von `nu` wird in D17 §4.1 wörtlich zitiert. `GoodDirection` in D17 §4.2 vergleicht den Y-Rang der beiden Koordinatenrichtungen auf H, nicht auf den je unterschiedlichen H_i. PPS:456–461 leitet aus H⊆H_λ den erforderlichen oberen Rang ν ab; `le_dS` benutzt dagegen den ganzen Raum H_λ, wie für das stärkere Budget nötig. Damit ist insbesondere keine Rangdominanz auf einem beweglichen Definitionsbereich stillschweigend unterstellt. `direction 1` ist (0,1), also Index 2 in der Prosa. Der andere Richtungsparameter l wird durch l 0=1 zu (1,t₀). `W'` PPS:545 ist ein Unterraum von H, dessen erste Kernbedingung genau Mitgliedschaft in W verlangt; in `lift_mem` wird dieselbe Bedingung per `hv` verlangt. Eine Anwendung der Liftidentität auf ganz H wäre nicht zulässig und findet hier nicht statt.

**hergeleitet (Prosa)** — **Urteil 3: stimmt überein.** Die neuen Räume und Dimensionszahlen sind definitionsgleich nach Übersetzung der Nullfortsetzung. Die bereits in D17 dokumentierte kleinere Domäne von ψ (nur H) und die minimale Form von GoodDirection reichen hier aus. Die neue Rechnung verwendet die richtigen Definitionsbereiche und die zweite feste Koordinatenrichtung; keine irrtümliche Identifikation der numerischen Größe ν mit dem Richtungssymbol im lokalen Satz `lift_mem`.

## 4. Kontrollpunkt 4 — Satzkette und Herstellung der Annahmen

**übernommen (Quelle)** — Unmittelbare Modulfolge aus den geöffneten Importköpfen: `SlopePairSpace.lean:3` importiert `YangBounds.SlopeKappa`; `paket-17/SlopeKappa.lean:3` importiert `YangBounds.SlopeTwentyOne`; `paket-14/SlopeTwentyOne.lean:3–4` importiert `SlopeRestProfiles` und `SlopeQuadraticBound`; `paket-14/SlopeRestProfiles.lean:3–4` importiert `SlopeOmega` und `SlopeFiberK52`. Die Zuordnung der beim historischen Build kopierten Module zu den älteren Quellen ist in Bericht 18 Z. 139–141 und D17 §0 angegeben. Die Zwischenmodule, die nicht zum Lesebereich dieses Auftrags gehören, werden nicht erneut geöffnet.

**übernommen (Quelle)** — Die unmittelbaren lokalen Schritte in PPS (jeweils Originalzeilen):

| Schritt | Benutzte Satznamen bzw. Herstellung |
|---|---|
| 44–83 | `wOnH`, `mem_H_parts`, `piA1`, `piA2`, `piNl_eq`, `uOnH_eq`, `wOnH_eq` |
| 86–145 | `mixSyz`, `piSyzygy_mix`, `brentU_mix`, `brentQ_mix`, `brentU_mix_eq`, `mixed_identity` |
| 189–245 | `mem_DS`, `mem_Dsp'`, `DS_inf_ker_eq`, `finrank_DS_inf_ker`, `finrank_Mcal_add_aS` |
| 248–308 | `Gmap_pair`, `pair_mem_DS`, `dS_le`, `uU_le`; `syzygy_dimension` liefert S⊆K′; `finrank_S_inf_L0` liefert d |
| 324–343 | `directionalU_mem_S` aus `directional_factor` und `moving_brent_range`; dann `uOnH_mem_S`, `uOnH_mem_USp`, `cLam_psi_mem` |
| 346–391 | `rE_le_aS`, `le_dS` mit Paar-/Y-Kernen |
| 394–446 | `lift_mem`, `c2_mem_Xcal`; `psi_liftH_eq`, `brent_pair_mem`, S-Wertigkeit |
| 451–608 | `N0_moving`: `rank_directional_H_eq` (464), `finrank_le_inf_ker_add` (502,543), `c_comb_injective` (572), `finrank_V0H` (544); Rang-Nullität und Grassmann |
| 612–645 | `N1_moving`, `uU_add_nu_le`, `uS_add_nu_le`, `uS_le_uU`, `qOm_le` (aus `omega_projection_bound`, 644) |
| 647–662 | `weighted_N2` aus N1 und allen zehn Ungleichungen plus DIM1/DIM2 |
| 665–672 | `slope_1647_340_moving` mit intern erzeugter guter Richtung und Defektnichtnegativität |
| 685–703 | `slope_1647_340_algorithm_length`, `lower_bound_slope_1647_340` |
| Solution:15–18 | `tensorRank_eq_yangBounds`, dann interner Hauptsatz |

**übernommen (Quelle)** — Für die sechs unmittelbar in `weighted_N2` zusätzlich zu den neuen Zeilen aufgerufenen Bestandssätze gelten die folgenden Köpfe. Die ersten drei stammen direkt aus den zugelassenen Paketdateien, die weiteren älteren Köpfe bzw. Zeilen aus D17. `paket-14/SlopeRestProfiles.lean:53`:

```lean
theorem finrank_V0_le_T_add_bE : finrank K (V0 M) ≤ finrank K (Tsp M) + bE M := by
```

**übernommen (Quelle)** — `paket-17/SlopeKappa.lean:65–66,116–117,301–303`:

```lean
theorem kappa_add_two_T_le (hs : Scaled M) :
    kappa M + 2 * finrank K (Tsp M) ≤ bE M + finrank K (EE M) := by

theorem s_le_R43 (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (V0 M) ≤ finrank K (Tsp M) + 3 * kappa M + 4 * nu M l := by

theorem bE_add_rE_le_nu (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (bE M : ℤ) + rE M l ≤ 2 * g M + 4 * d M - nu M l := by
```

**übernommen (Quelle)** — `SlopeQuadratic.lean:587–588`, `SlopeDimensionsIntegrated.lean:56–58`, Wortlaut nach D17 §§3.2, 4.2:

```lean
theorem rank_EE_le (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (EE M) ≤ 2 * rE M l := by

theorem slope_dimension_identities (hs : Scaled M) :
    x M = v M + g M + 2 * d M + 2 * e M + hStar M ∧
      5 * s M = 3 * (m : ℤ) - 8 * x M + 10 * g M + 15 * d M + 15 * e M + 5 * hStar M := by
```

**hergeleitet (Prosa)** — Die Zuordnung zu den Zertifikatszeilen ist exakt: PPS:655 R43; 656 κ+2t≤B+EE; 657 s≤t+B; 658 EE≤2R; 659 Q19; 660 DIM1 und DIM2. Die Aufrufe in Z. 650–654 sind N1, u+ν≤g+d+q, u_S+ν≤d+q, u_S≤u und q≤g+d. Damit fehlt keine Zeile aus dem nachgerechneten Zertifikat. `unfold s at *` in Z. 661 setzt die natürliche Dimension von V₀ mit der ganzzahligen s-Definition in Beziehung. Sämtliche Gleichungen gelten auf demselben M, mit demselben λ. Es wird nicht zwischen Körpern oder Rahmen über Dimensionsgleichheiten argumentiert. Der Hilfssatz `omega_projection_bound` ist in Paket 13 beheimatet (Bericht 18, Z. 46); die nötige Anwendung ist PPS:642–644, inklusive der Installation der Unendlichkeitsinstanz. Er wird hier nicht neu transitive geprüft.

**übernommen (Quelle)** — Für die Lift-/Dimensionskosten sind zusätzlich direkt gelesen: `paket-14/SlopeTwentyOne.lean:117–119`, `paket-14/SlopeRestProfiles.lean:49–50` und `paket-17/SlopeKappa.lean:32–35`:

```lean
theorem psi_liftH_eq (hs : Scaled M) (l : Fin 2 → K) (h : H M) (hv : (h : V) ∈ V0 M) :
    psi M (liftH M l h hv) =
      lVec M l * psi M h + onSet (Om M) (uOnH M l h) - cLam M l * (h : V) := by

theorem finrank_V0H : finrank K (V0H M) = finrank K (V0 M) :=
  (Submodule.comapSubtypeEquivOfLe (famV0_V0_le_f0N M)).finrank_eq

theorem finrank_le_inf_ker_add {K : Type*} [Field K] {A P : Type*} [AddCommGroup A] [Module K A]
    [FiniteDimensional K A] [AddCommGroup P] [Module K P] [FiniteDimensional K P]
    (S : Submodule K A) (f : A →ₗ[K] P) :
    finrank K S ≤ finrank K ↥(S ⊓ LinearMap.ker f) + finrank K (LinearMap.range f) := by
```

**hergeleitet (Prosa)** — Die Mitgliedschaft in W wird durch die erste Komponente der W'-Subtypbedingung geliefert, die Y-Nullheit durch die zweite (PPS:579–583). `rank_directional_H_eq` wird mit `hgood.1` angewendet (464); kein unbegründeter Paar-Rang B+R. `c_comb_injective` wird auf h und t₀h+k in H angewandt (572–575); die hgood-Nichtnullheit wird im vorigen Schritt geliefert. Damit sind gerade die nichttrivialen Nebenbedingungen des neuen Dimensionsarguments hergestellt. Der ältere Bestandssatz selbst ist ein Eingang, kein Gegenstand einer erneuten Prüfung seiner vollständigen Implementierung.

**übernommen (Quelle)** — PPS:665–672:

```lean
theorem slope_1647_340_moving (hm : Moves alg M) (hs : Scaled M) :
    1647 * (m : ℤ) ≤ 340 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have hN2 := weighted_N2 hm hs _ (by simp) hgood
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  omega
```

**übernommen (Quelle)** — Die hier gebrauchten älteren Köpfe nach D17 §§3.3, 4.3 (`SlopeQuadratic.lean:867–868`, `SlopeDimensionsIntegrated.lean:65–66`):

```lean
theorem exists_good_direction {k : Type u} [Field k] [Infinite k] [Algebra k K] (hs : Scaled M) :
    ∃ t : k, GoodDirection M ![1, algebraMap k K t] := by

theorem koszul_defects_nonneg (hs : Scaled M) :
    0 ≤ v M ∧ 0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧ 0 ≤ hStar M := by
```

**hergeleitet (Prosa)** — Der Rahmenkörper F=RatFunc k ist intern unendlich. `exists_good_direction M (k := F)` darf daher verwendet werden, auch wenn der ursprüngliche Körper endlich ist; die Richtungsvariable t darf eine rationale Funktion sein. `by simp` stellt die Normierung l 0=1 der erhaltenen Richtung her. R und ν sind natürliche Dimensionszahlen, während die fünf übrigen Defekte in ℤ durch `koszul_defects_nonneg` nichtnegativ werden. Kein Merkmal der Charakteristik wird aus dem Nenner einer reellen Steigung gefolgert. Die Schlusseliminierung ist reine ganze Arithmetik.

**übernommen (Quelle)** — PPS:685–703:

```lean
theorem slope_1647_340_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 1647 * m ≤ 340 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_1647_340_moving hMoves hsM
  omega

-- (Kommentar der Originaldatei zwischen den beiden Sätzen hier ausgelassen.)
theorem lower_bound_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_1647_340_algorithm_length K alg
```

**übernommen (Quelle)** — Die älteren Brückenköpfe aus D17 §§1.2, 5.2 (`FamFrame.lean:55–58`, `SlopeFrame.lean:142–143`, `lean/YangBounds/Basic.lean:111–113`, `lean/MatMulRank/Solution.lean:63–64`):

```lean
theorem frame_gen [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' := by

theorem exists_moving_frame (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) :
    ∃ M : BilinearAlgorithm F 3 2 m r, Scaled M ∧ Moves alg M := by

theorem tensorRank_attained :
    Nonempty (BilinearAlgorithm K n l m (tensorRank K n l m)) := by

theorem tensorRank_eq_yangBounds (K : Type u) [Field K] (n l m : ℕ) :
    tensorRank K n l m = YangBounds.tensorRank K n l m := by
```

**hergeleitet (Prosa)** — Aus einem beliebigen K-Verfahren der Länge r wird zunächst ein Verfahren über RatFunc K derselben Länge erzeugt. Nach Entfernen der Null-α-Summanden liegt ein Verfahren der Länge r'≤r vor, bei dem alle α nichtnull sind. Das erlaubt `frame_gen`; SC ist das erhaltene Zeugnis hs. Die dort mitgelieferten SN2- und FiberProp-Aussagen werden ausdrücklich verworfen; sie sind keine versteckte Voraussetzung des Steigungssatzes. `exists_moving_frame` erzeugt dann den endgültigen gemeinsamen Rahmen über RatFunc (RatFunc K) mit SC und Moves, weiterhin Länge r'. Der Satz im bewegten Rahmen gilt für dieses Verfahren, und aus r'≤r folgt die gewünschte Schranke für den Ausgangsalgorithmus. Für das Minimum wird ein Verfahren der minimalen Länge über dem ursprünglichen K durch `tensorRank_attained` erhalten. Schließlich identifiziert der öffentliche Solution-Satz mittels `tensorRank_eq_yangBounds` die beiden Rangdefinitionen über *demselben* K. Man braucht weder Gleichheit des Rangs bei Körpererweiterung noch irgendeine Minimalitätsannahme an einen Zwischenrahmen. Kein m>0 wird für die Transportargumente als zusätzliche Voraussetzung eingeführt.

**offen** — Die Kette ist auf Ebene der gelesenen neuen Sätze, ihrer Aufrufe und der freigegebenen Satzköpfe lückenlos. Die älteren importierten Sätze werden gemäß Auftrag und D17 als Eingänge behandelt; eine transitive Quellrevision aller Bestandssätze und eine erneute Typprüfung wurden nicht vorgenommen. Insbesondere wird die historische Axiom-Ausgabe nicht als selbst erzeugte Ausgabe ausgegeben.

**hergeleitet (Prosa)** — **Urteil 4: stimmt überein.** Alle erforderlichen Hypothesen des kritischen Pfads werden hergestellt oder stammen aus dem zulässigen Algorithmustyp. Es bleibt keine zusätzliche Charakteristik-, Profil-, Generizitäts- oder Faserprämisse im Hauptsatz.

## 5. Kontrollpunkt 5 — Bericht, Satzzeilen, Prüfsummen und cmp

**hergeleitet (Prosa)** — Der Abgleich der Tabelle in Bericht 18 Z. 55–78 mit PPS liefert die folgenden bestätigten Startzeilen (die Bezeichner `wOnH` und `mixSyz` sind Definitionen):

| Name | Bericht | Quelle |
|---|---:|---:|
| wOnH | 44 | 44 |
| mixSyz | 86 | 86 |
| brentU_mix_eq | 123 | 123 |
| mixed_identity | 135 | 135 |
| DS, dS, Mcal, aS, USp, uS, uU, qOm, Xcal | 160–185 | 160,163,166,169,173,176,179,182,185 |
| finrank_Mcal_add_aS | 242 | 242 |
| dS_le | 264 | 264 |
| uU_le | 300 | 300 |
| rE_le_aS | 346 | 346 |
| le_dS | 363 | 363 |
| lift_mem | 394 | 394 |
| c2_mem_Xcal | 410 | 410 |
| N0_moving | 451 | 451 |
| N1_moving | 612 | 612 |
| uU_add_nu_le | 623 | 623 |
| uS_add_nu_le | 631 | 631 |
| uS_le_uU | 638 | 638 |
| qOm_le | 642 | 642 |
| weighted_N2 | 647 | 647 |
| slope_1647_340_moving | 665 | 665 |
| slope_1647_340_algorithm_length | 685 | 685 |
| lower_bound_slope_1647_340 | 700 | 700 |

**hergeleitet (Prosa)** — Die Angabe „732 Zeilen“ trifft zu. Die beiden letzten Sätze stehen in `YangBounds`, die davor gelisteten in `YangBounds.Slope.Brent`. Die 14 `#print axioms`-Anweisungen stehen in den vom Bericht genannten Zeilen 708,710,712,714,716,718,720,722,724,726,728,730,731,732. `#check` und `#print axioms` stehen in der Solution Z. 22–23; Challenge Z. 56–57. Ein unabhängiger textueller Suchtest nach den im Bericht angegebenen Mustern fand genau `sorry` in Challenge Z. 52 und keinen Treffer in PPS oder Solution. Keine Abweichung bei den Satzpositionen.

**hergeleitet (Prosa)** — Zwei kleine sprachliche Präzisierungen zum Bericht, ohne Einfluss auf einen Satz: Z. 80 ist die Wendung, die Sätze ab 324 setzten alle Moves und Scaled voraus, nicht wörtlich für jeden einzelnen Kopf richtig. `uS_le_uU` in Z. 638 benötigt weder Moves noch Scaled; `qOm_le` in Z. 642 nur Scaled (Unendlichkeit intern), und die öffentlichen Schluss-Sätze erzeugen den bewegten Rahmen intern. Der Abschnitt „Moving“ beschreibt den Kontext, keine zusätzliche allgemeine Hypothese. Z. 109 beschreibt die Hebekosten etwas pauschal als je höchstens ν. Tatsächlich wird H₁ aus dem Grassmann-Schnitt mit U_S×0 gewonnen, erst der Übergang H₁→H₂ kostet dort ν zusätzlich; die verbleibenden 2ν entstehen bei W'. Der Quelltext und die Endabrechnung N0 sind richtig, wie in §2.2–2.3 kontrolliert.

**hergeleitet (Prosa)** — Die in Bericht 18 Z. 123–132 genannten Abweichungen sind vorhanden und korrekt beschrieben. Die Kappen mit d statt d_Ω und ohne explizites ℓ₀ schwächen die feineren Aussagen ab, aber `uS_add_nu_le` ist stärker als die ursprüngliche LP-Zeile. Die Aussage über das ungeprüfte SciPy-LP in Z. 134 kann präzisiert werden: Schon ausschließlich die Zeilen aus `weighted_N2` liefern exakt x/m=27/122, r/m=591/122 (Anhang A). Der Wert ist tatsächlich größer als 1647/340, und zwar ohne weitere Zeilen und ohne LPQ. Dies ist eine unabhängige rationale Rechnung, kein Nachvollzug der nicht vorliegenden historischen SciPy-Datei. Der Berichtsteil über ein LP ohne ν-Ersparnis wird nicht als eigene Messung übernommen.

**hergeleitet (Prosa)** — Die SHA-256-Werte aus dem Bericht, Z. 208–210, habe ich über die UTF-8-Quelltexte am fixierten Commit neu ermittelt. Alle drei stimmen überein:

```text
79aaab311bce87a38a9b3bb7dd8839b259042d3ac0ebd1af03c97270d8db0e1f  ChallengeSlope1647340.lean
89713093adb88702b7cb0c36ced81cfa87a1b78655feac4df3b9172bf7cbb00d  SolutionSlope1647340.lean
e5c637f5b255fdfac4da793fa62b169a0f0c67ac23d8c8c2589c8313cbc148c4  SlopePairSpace.lean
```

**hergeleitet (Prosa)** — Der eigene Zeichenvergleich ergab `sameHead=true`, `sameBlock=true`, `sameImports=true`; die SHA-256-Selbstkontrolle am ASCII-String `abc` ergab `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`. Der gemeinsame Block-Hash steht in §1. Dies bestätigt die wesentlichen quellenbezogenen Aussagen des `cmp`-Abschnitts. Der Vergleich der beiden anderen, im Bericht zusätzlich erwähnten Challenge-Dateien (Paket 17 und allgemeine Challenge) wurde nicht wiederholt, weil sie nicht zur Leseliste gehören. Der tatsächliche `cmp` der historischen Lean-Ausgaben (Bericht Z. 184–191) wird ebenfalls nicht als hier ausgeführter Lauf bezeichnet; der wörtliche Kopf und der im Bericht abgedruckte #check-Typ stimmen miteinander überein.

**übernommen (Quelle)** — Der Bericht meldet erfolgreiche Builds, den Standardaxiomensatz `[propext, Classical.choice, Quot.sound]`, eine beabsichtigte `sorryAx`-Abhängigkeit allein der Challenge, und erfolgreiche Beispiele für ZMod 2 und ZMod 3. Der berichtete interne Hauptsatzname `lower_bound_slope_1647_340` stimmt mit PPS:700–703 überein. Die Probedatei wurde laut Bericht gelöscht; kein eigenständiges Wiederholen der Probe und keine Prüfung ihres Hashes. Kein Zugriff auf weitere Logs oder Statusdateien.

**hergeleitet (Prosa)** — **Urteil 5: stimmt mit Abweichung überein.** Satzzeilen, die drei Datei-Hashes, Block-Hash, Kopf und die mathematischen Abweichungsbeschreibungen stimmen. Zwei kleine sprachliche Präzisierungen betreffen die Hypothesenangabe und die Zählung der Hebekosten. Historische Build-, Axiom-, Probedaten und `cmp`-Ausgaben sind konsistente Angaben des Berichts, keine hier neu gewonnenen Laufresultate.

## 6. Bilanz

| Kontrollpunkt | Urteil | Befund |
|---|---|---|
| 1 Hauptaussage | stimmt überein | identischer Satzkopf; [Field K], jedes m; Definitionsblock exakt gleich |
| 2 Abweichungen | stimmt mit Abweichung überein | feinere d_Ω-/ℓ₀-Information entfällt; W' statt V₃ ohne Dimensionsverlust; (23) exakt; stärkere u_S-Zeile nutzbar |
| 3 Definitionen | stimmt überein | Räume, Rangdomänen, Richtungen und Vorzeichen stimmen |
| 4 Kette | stimmt überein | sämtliche Annahmen auf dem kritischen Pfad hergestellt; Bestandsmodule als Eingänge |
| 5 Bericht | stimmt mit Abweichung überein | Quelltext, Zeilen, Hashes stimmen; zwei sprachliche Präzisierungen; historische Laufmeldungen nicht neu erzeugt |

**hergeleitet (Prosa)** — Für die Abnahme von Paket 18 sehe ich im geforderten Lesebereich keine mathematisch störende Abweichung. Insbesondere bleibt 1647/340 unter der tatsächlichen Lean-Kette erhalten. Der Zusatzbefund 591/122 ist separat zur Prüfung und gegebenenfalls Formalisierung vorzulegen. Er benötigt keine neue Paarraum-, Spektral-, Wachstums- oder Charakteristikaussage, sondern nur eine andere positive Gewichtung der in Paket 18 bereits aufgerufenen Ungleichungen. Keine Aussage über den Abschluss der einzelnen m-Restfälle oder die absolute Optimalität der einheitlichen Steigung.

**offen** — Kein Statuswechsel, kein Lean-Lauf, keine Änderung an den Projektdaten. Die verwendeten älteren Eingänge bleiben im Rahmen dieses Auftrags übernommen. Der neue Dualsatz ist rechnerisch und in Prosa kontrolliert; eine eigene formale Umsetzung fehlt.

## Anhang A — Vollständiges ausgeführtes Skript und Rohausgabe

**hergeleitet (Prosa)** — Das Skript benutzt für (23) ausschließlich Standardbibliothek und `Fraction`; der zusätzliche LP-Lauf und seine Dualrechnung verwenden SymPy mit exakter rationaler Arithmetik. Die primalen und dualen Lösungen werden unabhängig durch Matrixprodukte und Vorzeichenbedingungen geprüft. Die Gleichungen stehen in der Form LHS=rhs·m, die Ungleichungen in der Form LHS≤0. EE bezeichnet dim EE und t=dim T. Die Ausgabe des unverändert ausgeführten Skripts folgt. Die beiden LP-Aufgaben benutzen nicht die alten EV-Zusatzvariablen und keine LPQ-Zeile.

```python
from fractions import Fraction as Q
from collections import Counter

# Every row is LHS <= 0, or LHS = rhs*m in E.
V = 'x v g d e h s t B R EE kap nu u us q'.split()
def row(**kw):
    assert set(kw) <= set(V)
    return [Q(kw.get(k, 0)) for k in V]
E = {
    'DIM1': (row(x=1,v=-1,g=-1,d=-2,e=-2,h=-1),Q(0)),
    'DIM2': (row(s=5,x=8,g=-10,d=-15,e=-15,h=-5),Q(3)),
}
A = {
    's<=t+B': row(s=1,t=-1,B=-1),
    'EE<=2R': row(EE=1,R=-2),
    'R43': row(s=1,t=-1,kap=-3,nu=-4),
    'kap+2t<=B+EE': row(kap=1,t=2,B=-1,EE=-1),
    'Q19': row(B=1,R=1,g=-2,d=-4,nu=1),
    'qOm_le': row(q=1,g=-1,d=-1),
    'uU_add_nu_le': row(u=1,nu=1,g=-1,d=-1,q=-1),
    'uS_le_uU': row(us=1,u=-1),
    'uS_add_nu_le': row(us=1,nu=1,d=-1,q=-1),
    'N1_moving': row(s=2,B=1,R=3,g=-3,us=-4,d=-3,q=-3,nu=-3),
}
def check(name, lam, y, target, rhs):
    assert all(Q(w)>=0 for w in y.values())
    out = [sum(Q(lam.get(k,0))*v[0][i] for k,v in E.items())
           -sum(Q(y.get(k,0))*v[i] for k,v in A.items())
           for i in range(len(V))]
    const = sum(Q(lam.get(k,0))*v[1] for k,v in E.items())
    assert out == target and const == rhs
    print(name)
    print('  Gleichungen:', {k:str(Q(w)) for k,w in lam.items()})
    print('  Ungleichungen (subtrahiert):', {k:str(Q(w)) for k,w in y.items()})
    print('  LHS:', {k:str(w) for k,w in zip(V,out) if w})
    print('  RHS/m:',const)

lam = {'DIM1':56, 'DIM2':10}
y = dict(zip(A,[30,18,6,18,41,49,4,4,24,7]))
check('Zertifikat (23) mit der staerkeren Lean-Zeile',lam,y,
      row(x=136,v=-56,e=-262,h=-106,R=-26,nu=-24),30)
print('  x/m >=',Q(30,136),'r/m >=',(24+Q(30,136))/5)

# Optional exact optimization of just the rows used by weighted_N2.
# All variables nonnegative at the final slope step. m=1.
from sympy import Matrix, Rational
from sympy.solvers.simplex import linprog
G=Matrix([v[0] for v in E.values()]); H=Matrix([v[1] for v in E.values()])
M=Matrix(list(A.values())); b=Matrix([0]*len(A)); c=Matrix(row(x=1))
val,z=linprog(list(c),M,b,G,H)
z=Matrix(z)
assert all(t>=0 for t in z) and all(t>=0 for t in b-M*z) and G*z==H and (c.T*z)[0]==val
# Find exact dual via an LP: split free equality multipliers in two.
# columns G.T,-G.T,-M.T,Id; require weighted sum = c.
D=Matrix.hstack(G.T,-G.T,-M.T,Matrix.eye(len(V)))
obj=list(-H)+list(H)+[0]*(len(A)+len(V))
dval,dz=linprog(obj,Matrix.zeros(1,D.cols),Matrix([0]),D,c)
dz=Matrix(dz)
assert all(t>=0 for t in dz) and D*dz==c and dval==-val
L=dz[:len(E),0]-dz[len(E):2*len(E),0]
Y=dz[2*len(E):2*len(E)+len(A),0]
rest=dz[2*len(E)+len(A):,0]
assert G.T*L-M.T*Y+rest==c and (H.T*L)[0]==val
print('Exaktes LP nur der in weighted_N2 benutzten Zeilen:')
print('  x/m =',val,'r/m =',(24+val)/5)
print('  Primal:',{k:str(t) for k,t in zip(V,z) if t})
print('  Dual Gleichungen:',{k:str(t) for k,t in zip(E,L) if t})
print('  Dual Ungleichungen:',{k:str(t) for k,t in zip(A,Y) if t})
print('  Rest:',{k:str(t) for k,t in zip(V,rest) if t})

```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
Zertifikat (23) mit der staerkeren Lean-Zeile
  Gleichungen: {'DIM1': '56', 'DIM2': '10'}
  Ungleichungen (subtrahiert): {'s<=t+B': '30', 'EE<=2R': '18', 'R43': '6', 'kap+2t<=B+EE': '18', 'Q19': '41', 'qOm_le': '49', 'uU_add_nu_le': '4', 'uS_le_uU': '4', 'uS_add_nu_le': '24', 'N1_moving': '7'}
  LHS: {'x': '136', 'v': '-56', 'e': '-262', 'h': '-106', 'R': '-26', 'nu': '-24'}
  RHS/m: 30
  x/m >= 15/68 r/m >= 1647/340
Exaktes LP nur der in weighted_N2 benutzten Zeilen:
  x/m = 27/122 r/m = 591/122
  Primal: {'x': '27/122', 'g': '3/122', 'd': '6/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'kap': '9/61', 'u': '27/122', 'us': '27/122', 'q': '15/122'}
  Dual Gleichungen: {'DIM1': '25/61', 'DIM2': '9/122'}
  Dual Ungleichungen: {'s<=t+B': '25/122', 'EE<=2R': '15/122', 'R43': '5/122', 'kap+2t<=B+EE': '15/122', 'Q19': '65/244', 'qOm_le': '105/244', 'uS_add_nu_le': '15/61', 'N1_moving': '15/244'}
  Rest: {'v': '25/61', 'e': '235/122', 'h': '95/122', 'R': '25/122', 'nu': '10/61'}
```
