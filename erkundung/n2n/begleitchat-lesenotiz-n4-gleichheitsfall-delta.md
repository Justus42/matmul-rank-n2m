Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Gleichheitsfall dim D = m − 5 bei δ ≥ 1 (ChatGPT) und Gegenlesung der Gleichheitsfamilie (Neon), 14.12.2026

Zu `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md` (Lesestand `35fe5c9`, Auftrag `auftrag-chatgpt-gleichheitsfall-delta.md`) und zu PR #1171 (`erkundung/n2n/antigravity-gegenlesung-gleichheitsfamilie.md`).

## Gegenlesung der Gleichheitsfamilie

**übernommen (Neon, laut PR #1171).** Alle drei Punkte „trägt“: (1) und (S) gelten für jedes m mit dim Q = m + 1 (Neon leitet (1) charakteristikfrei aus (Br) her); Kopplung, Vorzeichen, Rang von Γ und (Qshort); der Fall m = 8. Damit ist die Lücke aus der Gegenlesung der Zweikernbarriere geschlossen, dass (1) und (S) für allgemeines m nicht mitgelesen waren.

## Anspruch

**übernommen (ChatGPT, ungeprüft).** Für m ≥ 7 ist bei Länge 6m + 1 die Kombination dim D = m − 5, δ ≥ 1 ausgeschlossen. Neue Werkzeuge:

- (S_t): h ≥ 2ρ + δ + t, mit t dem Rang von (f̄₃, −f̄₂) modulo I = im f₁.
- 2q ≤ 3t mit q = l − ρ, aus (C) und (Gspan) über einen Relationenraum.
- Matrixbüschel: Weil f₁ + λf_i höchstens Rang ρ hat, verschwinden die Koeffizienten des Schur-Komplements: Z_i = 0, C_iB_i = 0, C_iA_iB_i = 0. Folge: N/D ⊆ M, also t ≤ ρ.
- Zusammen (SS): 2(ρ + δ − 3) ≤ t ≤ ρ. Es bleiben (ρ, δ) = (4, 1), fällt durch H-Kern und (Qshort), und (3, 1), fällt, weil das Büschel f₂(M) + f₃(M) ⊆ f₁(M) erzwingt und damit wieder U ⊆ M.

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).** Jeder Schritt nachgerechnet:

- dim N/D = 5 − ρ; δ ≥ 1 erzwingt ρ ≤ 4.
- (S_t): Das Sternbild hat Dimension 2ρ + δ (Kern der Projektion ist f₂(N/D) + f₃(N/D) = F₂(N) + F₃(N)); es liegt im Kern der Projektion modulo I.
- 2q ≤ 3t: dim ℛ = 2t − q, weil (v, w) ↦ c₃v − c₂w das Bild im c₂ + im c₃ hat; V = g₂(D) + g₃(D) ⊆ p₁(ℛ) + p₂(ℛ).
- Büschel: Rang ≤ ρ für alle λ ∈ F ergibt das Verschwinden der (ρ + 1)-Minoren als Polynome; Schur-Komplement über F(λ) identisch null; die Entwicklung gibt sogar C_i A_iᵏ B_i = 0 für alle k.
- (4, 1): t = 4, q = 6, l = 10, h = 13, also m ≥ 9, d ≥ s − 2 ≥ 2, Widerspruch m ≥ m + 2.
- (3, 1): (B₂, B₃): N/D → T ⊕ T injektiv, weil ∩ ker f_i = 0 auf U, also bijektiv; M = T ⊕ N/D; beide c_i haben Rang 2; ker C_i = T; aus C_iA_iB_i = 0 folgt A_i(T) ⊆ T, also f_i(M) ⊆ f₁(M) = T_I und f₁⁻¹(T_I) = M; mit (C) liegen alle G_i(D) in M, Widerspruch 5 > 3.

Keine Lücke gefunden. Bei δ = 0 ist der Gleichheitsfall genau die Gleichheitsfamilie ρ = 5 (ab m = 8; bei m = 7 lässt 3ρ ≤ m + 7 nur ρ ≤ 4 zu). Damit ist **der ganze Gleichheitsfall dim D = m − 5 für m ≥ 7 ausgeschlossen**.

## Stand nach diesem Schritt

**hergeleitet (Rechnung des Begleitchats).** Zahlenprofile (ρ, l, h, δ) bei Länge 6m + 1 nach (K5), Gleichheitsfall und der Übertragung von H-Kern und (Qshort) auf jeden Kern:

| m | Rest | Bemerkung |
|---|---|---|
| 6 | 5 | alle mit dim D = 1 (ρ = 3, δ = 1 bzw. 2) |
| 7 | 3 | alle mit dim D ≤ 1 |
| 8 | 6 | dim U = m − dim D ∈ {6, 7} |
| 10 | 18 | dim U ∈ {6, 7, 8} |
| 12 | 39 | dim U ∈ {6, …, 9}; überwiegend ρ = 3, δ = 2 und ρ = 4, δ = 1 |

**hergeleitet (Prosa).** Der Rest teilt sich in zwei Gruppen:

1. **Kleine Kerne bei m = 6 und 7** (dim D ≤ 1). Hier greift (P_s) nicht. Das ist das Gebiet der Sätze A, B und C der ⟨4,2,5⟩-Fassung.
2. **Fast-Gleichheitsfall ab m = 8.** dim U = 6, 7, …, am häufigsten 6. Bei dim U = 6 hat 𝒜 ⊙ b(D) in ℬ höchstens Kodimension 1. Das (C)-, Büschel- und Stern-Werkzeug hängt nur schwach an dim U = 5; (S_t), Büschel und t ≤ ρ gelten allgemein.

## Einschätzung

**hergeleitet (Prosa).** Der vierte tragende Schritt in Folge. Das Matrixbüschel ist ein neues, allgemeines Werkzeug: Es folgt allein aus der Maximalität von ρ und gilt für jede Kerngröße. Die Gegenlesung dieses Schritts durch ein Nicht-ChatGPT-Modell steht aus; Schwerpunkte wie in §6 der Datei.
