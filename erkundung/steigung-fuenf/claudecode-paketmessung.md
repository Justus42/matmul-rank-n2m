Außerhalb der Stufen, ungeprüft, kein Status.

# Paketmessung zum Lift-Kernlemma

**gerechnet (Programm)** — Programm `claudecode-paketmessung.py` (Python 3.x, SymPy 1.14.0, exakt über Q, g = (1,2,4)). Es erweitert MI Anhang A. Jedes Verfahren wird zuerst über alle 6·2m·3m Brent-Gleichungen geprüft (exakt; für rationale Einträge mit Brüchen). Die Daten kommen aus `verfahren/3x2x5…8-r*-hk71.json`; HK3 sind die ersten 15 Terme und die ersten 3 Spalten von `3x2x6-r30-hk71.json`. Jede Größe wird für zwei verschiedene Paare (f₀,f₁) gerechnet: Paar 1 = ((0,1,0),(0,0,1)), Paar 2 = ((1,1,0),(0,1,3)); beide bilden mit g eine Basis von (F³)\*. Für den Lift wird f = f₀ + λ·f₁ mit dem ersten Wert λ aus (2,3,5,7,…) benutzt, bei dem alle Nenner f(c_ω^A) ≠ 0 sind. λ = 2 war in allen Fällen unzulässig (Nullnenner) und wurde verworfen; benutzt wurde λ = 3. Alle Größen waren für beide Paare gleich („pairs agree: True“ in jedem Fall). Alle internen Kontrollen (M1, M2, M4, M7, D, Rangbilanz M5, B_f·V ⊂ D, k_ω ∈ D, h₂ ≤ 𝔥₂, bei d = 0 h₂ = 𝔥₂) bestanden; `failed_checks=[]` in jeder Zeile.

Berechnung der neuen Größen: 𝔥₂ ist die Nullität des linearen Systems U·ρ_k = 0, k = 0…3, für ρ(t) = D(t)·v(t), v = v₀ + v₁t + v₂t², D(t) = diag((f₀+t·f₁)(c_ω^A)), U = Matrix der u_ω = (q_ω,p_ω). Basisrelationen von R sind die Zeilen der reduzierten Zeilenstufenform. Richtungen sind die projektiven Klassen von c_ω^A. k_ω = M_{n_ω}e_ω mit n_ω = c_ω^A × g (Linearform mit Kern F·c_ω^A, M_g = 0). τ_w-Injektivität: rang(𝓑·[e₀⊗w, e₁⊗w]) = 2. Die Nullität h von M(t) = M_{f₀} + t·M_{f₁} ist aus dem Maximalrang bei den vier Werten t ∈ {2, −3, 7, 11} bestimmt (nicht symbolisch über Q(t)); h = ℓ − Maximalrang. In allen Fällen ist h gleich dim R − rk 𝓛_f.

## Tabelle

Spalten wie MI; „Rel.“ = je Basisrelation (Träger, Zahl der Richtungen); rk k_ω = Rang der Vektoren k_ω; τ_w inj. nur für G_∞ ≠ 0.

| Verfahren | m | r | ℓ | u | d | η | dim R | rk 𝓛_f | h | dim G_∞ | h₂ | 𝔥₂ | rk B_f | Rel. | rk k_ω | τ_w inj. |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|--:|---|
| HK3 | 3 | 15 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – | 0 | – |
| HK5 | 5 | 25 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – | 0 | – |
| HK6 | 6 | 30 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – | 0 | – |
| HK7 | 7 | 35 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – | 0 | – |
| HK8 | 8 | 40 | 8 | 7 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | (8, 5) | 0 | – |
| HK8⊕HK8 | 16 | 80 | 16 | 14 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | (8, 5), (8, 5) | 0 | – |
| HK8-Mischung (MI) | 16 | 80 | 16 | 14 | 2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | (8, 5), (8, 5) | 0 | – |
| HK8⊕naiv1 | 9 | 46 | 8 | 7 | 3 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | (8, 5) | 0 | nein |
| Test η > 0: HK8⊕zeilenverdrehtes naiv1 | 9 | 46 | 8 | 7 | 1 | 2 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | (8, 5) | 0 | ja |
| Test B_f ≠ 0: HK8⊕naiv1 mit A-Basis (e₁,e₂,e₁+e₂+e₃) | 9 | 46 | 8 | 7 | 3 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 2 | (8, 5) | 0 | nein |

**gerechnet (Programm)** — Die HK8-Mischung ist die von MI (Terme 1 und 41 der direkten Summe HK8⊕HK8 vertauscht). Die r-Spalte ist die Termzahl des jeweiligen Verfahrens (15 für HK3).

**gerechnet (Programm)** — In allen zehn Fällen ist 𝔥₂ = 0, also nie 𝔥₂ > 0 bei h₂ = 0. h₂ ≤ 𝔥₂ gilt überall; bei d = 0 (HK3, HK5, HK6, HK7) gilt Gleichheit (0 = 0). Bei den Fällen mit d > 0 ist auch 𝔥₂ = 0 = h₂; dort ist Gleichheit nicht verlangt und trifft zufällig zu.

**gerechnet (Programm)** — Bei jeder Basisrelation von HK8 und seinen Summen hat der Träger 8 Elemente (alle ω) und 5 verschiedene Richtungen [c_ω^A]. Alle Vektoren k_ω sind in allen Fällen null (Rang 0), liegen also trivialerweise in D.

## Testfälle

**gerechnet (Programm)** — Testfall η > 0 (HK8 ⊕ zeilenverdrehtes naiv1, m = 9, r = 46): η = 2, d = 1, u = 7, dim G_∞ = 1, τ_w injektiv, h = h₂ = 0, 𝔥₂ = 0; alle Erwartungen aus FB §2.5 Punkt 2 treffen zu, kein Befund. Die Konstruktion war Brent-gültig ohne Korrektur (Nenner der dualen Spalten sind rational, Brent wird daher mit Brüchen geprüft; Produkte: u = e_i·d_sᵀ, v = r_sᵀ, w = e_i mit Zeilenbasis r_s und dualen Spalten d_s je Zeile i).

**gerechnet (Programm)** — Testfall B_f ≠ 0 (HK8 ⊕ naiv1, für k = 1 die A-Basis (e₁,e₂,e₁+e₂+e₃)): η = 0, d = 3, h₂ = 0, 𝔥₂ = 0, rang B_f = 2 > 0; die Erwartung aus FB §2.5 Punkt 3 trifft zu, kein Befund. Konstruktion: u = d_s·e₁ᵀ, v = e₁ᵀ-Zeile von B, w = b_s mit Basisvektoren b_s = e₁, e₂, e₁+e₂+e₃ und dualen Zeilen d_s; Brent-gültig ohne Korrektur. „Zweiter innerer Index“ ist als k = 1 (0-basiert) gelesen.

**gerechnet (Programm)** — Der Fall HK8⊕naiv1 (Standardbasis) hat τ_w nicht injektiv, in Übereinstimmung mit FB (P2) und der dortigen Bemerkung (H_∞⊗w ⊂ D).

**offen** — Alle Fälle haben h₂ = 𝔥₂ = 0. Die Messung unterscheidet daher h₂ ≤ 𝔥₂ nicht von der Gleichheit bei d > 0, und sie prüft nur c < 1 an direkten Summen (FB §2.5 Schluss). Keine Folgerung über allgemeine Verfahren.

**offen** — h wurde aus vier t-Auswertungen bestimmt, nicht symbolisch. Der gleiche Wert folgt aber aus h = dim R − rk 𝓛_f (siehe Spalten).

## Unveränderte Rohausgabe

```text
mixed term indices (1-based): (1, 41)
HK3: full Brent OK
HK3 [pair 1]: m=3, ell=3, u=3, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK3 [pair 2]: m=3, ell=3, u=3, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK3: pairs agree: True  (0s)
HK5: full Brent OK
HK5 [pair 1]: m=5, ell=5, u=5, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK5 [pair 2]: m=5, ell=5, u=5, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK5: pairs agree: True  (0s)
HK6: full Brent OK
HK6 [pair 1]: m=6, ell=6, u=6, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK6 [pair 2]: m=6, ell=6, u=6, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK6: pairs agree: True  (1s)
HK7: full Brent OK
HK7 [pair 1]: m=7, ell=7, u=7, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=2, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK7 [pair 2]: m=7, ell=7, u=7, d=0, eta=0, R=0, rank_L=0, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[], rank_kw=0, tau_injective=None, shear=2, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK7: pairs agree: True  (1s)
HK8: full Brent OK
HK8 [pair 1]: m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8 [pair 2]: m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8: pairs agree: True  (1s)
HK8+HK8: full Brent OK
HK8+HK8 [pair 1]: m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5), (8, 5)], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8+HK8 [pair 2]: m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5), (8, 5)], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8+HK8: pairs agree: True  (9s)
HK8+HK8 mixed: full Brent OK
HK8+HK8 mixed [pair 1]: m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5), (8, 5)], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8+HK8 mixed [pair 2]: m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, h=0, G_infty=0, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5), (8, 5)], rank_kw=0, tau_injective=None, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8+HK8 mixed: pairs agree: True  (9s)
HK8+naive1: full Brent OK
HK8+naive1 [pair 1]: m=9, ell=8, u=7, d=3, eta=0, R=1, rank_L=1, h=0, G_infty=1, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=False, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8+naive1 [pair 2]: m=9, ell=8, u=7, d=3, eta=0, R=1, rank_L=1, h=0, G_infty=1, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=False, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
HK8+naive1: pairs agree: True  (2s)
TEST eta>0: HK8+rowtwisted naive1: full Brent OK
TEST eta>0: HK8+rowtwisted naive1 [pair 1]: m=9, ell=8, u=7, d=1, eta=2, R=1, rank_L=1, h=0, G_infty=1, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=True, shear=4, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
TEST eta>0: HK8+rowtwisted naive1 [pair 2]: m=9, ell=8, u=7, d=1, eta=2, R=1, rank_L=1, h=0, G_infty=1, h2=0, frak_h2=0, rank_Bf=0, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=True, shear=4, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
TEST eta>0: HK8+rowtwisted naive1: pairs agree: True  (2s)
TEST B_f!=0: HK8+naive1 with A-basis: full Brent OK
TEST B_f!=0: HK8+naive1 with A-basis [pair 1]: m=9, ell=8, u=7, d=3, eta=0, R=1, rank_L=1, h=0, G_infty=1, h2=0, frak_h2=0, rank_Bf=2, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=False, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
TEST B_f!=0: HK8+naive1 with A-basis [pair 2]: m=9, ell=8, u=7, d=3, eta=0, R=1, rank_L=1, h=0, G_infty=1, h2=0, frak_h2=0, rank_Bf=2, rel(support,dirs)=[(8, 5)], rank_kw=0, tau_injective=False, shear=3, f=f0+3*f1 (rejected lam: [2]), failed_checks=[]
TEST B_f!=0: HK8+naive1 with A-basis: pairs agree: True  (2s)
```
