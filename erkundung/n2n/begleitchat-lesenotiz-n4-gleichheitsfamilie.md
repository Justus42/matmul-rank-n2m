Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Gleichheitsfamilie ρ = 5, δ = 0 bei ⟨4,2,m⟩ (ChatGPT, 14.12.2026)

Zu `erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md` (Lesestand `fef2a9f`, Auftrag `auftrag-chatgpt-gleichheitsfamilie.md`).

## Anspruch

**übernommen (ChatGPT, ungeprüft).** Bei Länge 6m + 1 gibt es für kein m ≥ 8 ein Profil mit ρ = 5, δ = 0. Werkzeuge: die Kopplung (C) f_i G_j = f_j G_i im Quotienten U = Y/D (Kommutativität der Rückkehrprodukte), ein innerer Kern D₀ = {y ∈ D : E_y(X) ⊆ D} mit d = dim D₀ ≥ s − 3 (H-Kern-Lemma), die quadratische Verkürzung dim(𝒜² ⊙ b(D₀)) ≥ d + 9 (Qshort) und für m = 8 die Gleichheit in der Sternabschätzung.

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).** Jeder Schritt nachgerechnet:

- (G): Y = Σ_y E_y(X) = D + Σ_i E_D(x_i), also U = G₁(D) + G₂(D) + G₃(D).
- (C): f_i G_j(y) ist die Klasse von μ_y ⊙ a(x_i) ⊙ a(x_j) in Q; die liegt in ker W nach (8). Symmetrisch, keine Division.
- H-Kern-Lemma: H̃Γ = 0 komponentenweise mit den Vorzeichen der Augmentation geprüft. H faktorisiert durch π³, weil alle F_i auf D verschwinden; Rang unverändert. (B): 15 + l ≤ 2h ≤ 2l + 6 gibt l ≥ 9, h ≥ 12, also 15 − h ≤ 3.
- (Qshort): μ_y ⊙ a(x) ⊙ a(x′) = u ⊙ b(y) ⊙ (a(x) ⊘ u) ⊙ (a(x′) ⊘ u), also dim(𝒜² ⊙ b(y)) = 10 nach (QS); Verkürzung wie bei (P_s). Die Inklusion 𝒜² ⊙ b(D₀) ⊆ 𝒜 ⊙ b(D) = ℬ folgt aus 𝒜 ⊙ b(D₀) ⊆ b(D). Widerspruch m ≥ d + 9 ≥ m + 1 für s ≥ 4.
- Fall m = 8: l = 9, h = 12 erzwungen. Stern hat Dimension 10 (f₁ injektiv, weil δ = 0), daher t ≤ 2; aus dim((im L)/I) = 4 folgen rk f̄₂ = rk f̄₃ = 2 mit disjunkten Bildern und gemeinsamem Kern M der Dimension 3. Aus (C) modulo I folgt G_i(D) ⊆ M für i = 1, 2, 3, also U ⊆ M, Widerspruch 5 > 3.

Keine Lücke gefunden. Der Beweis stützt sich auf (1) und (S) für allgemeines m, die Neon in der Gegenlesung der Zweikernbarriere nicht mitgelesen hat.

## Übertragung auf andere Profile (Begleitchat)

**hergeleitet (Prosa, nicht gegengelesen).** H-Kern-Lemma und (Qshort) benutzen ρ = 5 nur über die Dimensionen. Allgemein, für jeden gemeinsamen Kern D der Dimension s: Mit dim U = m − s ist d ≥ 4s − 3m + h, und aus d ≥ 1 folgt d + 9 ≤ m.

**hergeleitet (Rechnung des Begleitchats).** Zahlenprofile bei Länge 6m + 1, nach (K5), der Gleichheitsfamilie und dieser Übertragung (bei δ ≥ 1 für jedes mögliche s zwischen m − ρ − 2δ und m − ρ):

| m | Rest | davon δ = 0 | davon nur mit s = m − 5 möglich |
|---|---|---|---|
| 6 | 5 | 0 | 4 (dort s = 1, also kein Gleichheitsfall) |
| 8 | 15 | 0 | 9 |
| 10 | 28 | 0 | 10 |
| 12 | 49 | 1 | 10 |

Der Zweig δ = 0 ist damit bis m = 10 leer, danach bleiben einzelne Profile mit ρ ≥ 6 (bei m = 12 nur (6, 12, 15, 0)). Im Zweig δ ≥ 1 ist ab m = 7 ein großer Teil der Restprofile ein Gleichheitsfall dim D = m − 5 ≥ 2 (bei m = 8 neun von fünfzehn), also 𝒜 ⊙ b(D) = ℬ und dim U = 5, wie in der Gleichheitsfamilie. Der Unterschied: Bei δ ≥ 1 ist D nicht der Kern von F₁, f₁ auf U also nicht injektiv. Gerade das benutzt der Fall m = 8.

## Einschätzung

**hergeleitet (Prosa).** Das ist der dritte tragende Schritt in Folge auf diesem Strang. Die Werkzeuge (C), H-Kern und (Qshort) sind kurz und allgemein. Offen sind:

1. **Gegenlesung durch ein Nicht-ChatGPT-Modell** (Schwerpunkte, wie ChatGPT selbst nennt: Vorzeichen und Rang von Γ; Anwendung von (QS) auf D₀; dazu (1) und (S) für allgemeines m).
2. **Gleichheitsfall bei δ ≥ 1:** dim D = m − 5 mit δ ≥ 1. Der nächste Auftrag.
3. Profile mit kleinem s (Sätze A, B und C der ⟨4,2,5⟩-Fassung) ab m = 6.
