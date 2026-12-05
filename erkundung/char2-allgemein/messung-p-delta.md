Außerhalb der Stufen, ungeprüft, kein Status.

# Messung von p_λ und δ_T an Zerlegungen ⟨3,2,m⟩ mit d ≥ 1

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-messung-p-delta.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten, ohne Fremdmodelle, ohne Lean-Lauf, ohne Änderung an Lean-Dateien. Definitionen nach `erkundung/char2-allgemein/chatgpt-kernungleichung.md` (dort (3)–(5), (8), (11)–(15), (18)–(20), (22), (24)) und den Lean-Definitionen in `erkundung/steigung-150-31/lean/` (Paket 1: `L0`, `HLambda`, `directionalU`, `directionalW`, `brentU`; Paket 3: `psi`, `HE`, `uOnHE`, `EE`, `qY`, `K2`, `rowError`, `GoodDirection`; dazu `lean/YangBounds/K327Defs.lean` für `FiberProp`, `Kpp`, Ω, Y und `R328Defs.lean` für `Usp`). Defekte v, g, d, e, h*, n, s wie in `bestandsaufnahme.md` und `erkundung/defektprofile/messlauf.py`.

**übernommen (Quelle)** — Lieferung: Skript `messung-p-delta.py` (Python 3, nur Standardbibliothek), Rohdaten `messung-p-delta.csv` (eine Zeile je Körper, Verfahren und Seed, mit allen Messgrößen und den Namen verletzter Prüfungen). Aufruf `python3 -I -B erkundung/char2-allgemein/messung-p-delta.py`, Laufzeit etwa 60 s, Exitcode 0, SHA-256 des Skripts `0e3201521a129f8740ab0b0833e0e6b1032b38942e9899f391283ca9e9567ee8`.

## Kurzfassung

**hergeleitet (Prosa)** — Skriptlauf: An allen 41 vorhandenen bzw. aus vorhandenen Konstruktionen abgeleiteten Zerlegungen mit d ≥ 1 (39 über GF(2¹⁶), 41 über 𝔽ₚ, x von 10 bis 68 bzw. 448) gilt p_λ = 0 und δ_T = 0. Ebenso p_Ω = 0, t = σ − (ε − ν) ≤ 0 und K_eff ≤ −36. Keine der 7398 Einzelprüfungen ist verletzt, auch nicht die Abgleiche mit `gegenprobe.py` und `messlauf.py`.

**hergeleitet (Prosa)** — Die Daten entscheiden die Frage des Auftrags trotzdem nicht. In allen Zerlegungen mit d ≥ 1 ist s ≤ 1 (über GF(2¹⁶) sogar s = 0), dim E = N ≤ 3 und der quadratische Kern K₂ = 0. δ_T ist dort deshalb zwangsläufig null. (19), (20) und (22) sind bei s = 0 trivial. Der Bereich, in dem p_λ oder δ_T groß werden könnten (d ≥ 1 und s in der Größenordnung von x, etwa das Restprofil (3,0,1,0,0,10,7) bei m = 20), kommt in den Werkzeugen nicht vor. Die Kontrollen zu (8), (9) und zur alten Kernschranke liefen leer, ebenso die Kontrolle aus Paket 11 bei d = 0.

**hergeleitet (Prosa)** — Skriptlauf: Ein nicht leerer Befund: In allen Datensätzen mit d ≥ 1 gilt U ⊆ L₀, darunter 69 (GF(2¹⁶)) bzw. 72 (𝔽ₚ) mit S ∩ U ≠ 0 (τ bis 6 bzw. 21). Damit ist P(b₀(S ∩ U)) = 0, also p_Ω = 0 und σ ≤ d. Das ist die Inklusion, die Paket 11 bei d = 0 aus FE gewinnt (`zero_d_S_inf_Usp`). An den Daten hält sie auch bei d ≥ 1, mit dim U bis 6 (GF(2¹⁶)) bzw. 58 (𝔽ₚ).

## 1. Datenquellen

**übernommen (Quelle)** — Vorhandene Zerlegungen in den Werkzeugen:

- `erkundung/steigung-150-31/test/gegenprobe.py` (über `rangsatz.py`): die vier HK-Verfahren `verfahren/3x2x{5,6,7,8}-*-hk71.json`, HK-Split und HK-Redundanz (m = 5), die naiven Verfahren m = 3 bis 6, `Auswertung-quadratisch` (m = 18) und `Auswertung-Zweitfehler` (m = 9). Die beiden Auswertungsverfahren gibt es nur in Charakteristik ≠ 2: Die Konstruktion braucht 2⁻¹ (`quadratic_evaluation`) bzw. ihre Brent-Gleichungen werden in Charakteristik 2 inkonsistent (`messlauf.py`, Kopfzeile „Umfang 𝔽_(2^16)“).
- `erkundung/astra-lage-2/test/rangsatz.py`: fünf HK-Spaltensummen mit je einem Paar (α,β,γ), (α,β,−γ).
- `erkundung/defektprofile/messlauf.py`: dieselben Verfahren über GF(2¹⁶), mit den HK-Koeffizienten modulo 2 und dem Paar (α,β,γ), (α,β,γ).
- `erkundung/astra-lage-3/projektion.py`: zusätzlich `HK5-Omega-Split` (Teilung von Term 11 der 3×2×5-Datei, einem Term vom Rang zwei). Im Skript steht dafür die Variante `OmegaSplit1`, die den ersten Term vom Rang zwei teilt.
- `erkundung/defektklassifikation/` zählt nur Defekttupel; es enthält keine Zerlegungen. `versuche/s4-spurB-r4/daten/` enthält zwei weitere Verfahren minimaler Länge (3×2×5 über ℤ, 3×2×7 über ℚ); bei minimaler Länge ist d = 0 zu erwarten, sie wurden nicht aufgenommen.

**hergeleitet (Prosa)** — „Werkzeug“ in der Tabelle heißt: Verfahren wörtlich aus den Werkzeugen. „Variante“ heißt: dieselbe Konstruktion mit anderem Parameter, um eine Reihe in x zu erhalten. Das sind Split von zwei oder drei Termen (wie `hk_split`), Split von einem bis drei Termen vom Rang zwei (wie `HK5-Omega-Split`), ein bis sechs redundante Paare (wie `hk_redundant`) und HK-Spaltensummen mit null bis drei Paaren (wie in `rangsatz.py`). Jede Variante ist eine echte Zerlegung; die Tensoridentität wird vor und nach dem Rahmenwechsel vollständig geprüft. Neue Räume oder Ersatzmodelle kommen nicht vor.

**hergeleitet (Prosa)** — Skriptlauf: Zerlegungen mit d ≥ 1 (r und m sind in beiden Körpern gleich):

| Verfahren | Herkunft | m | r | x (GF(2¹⁶)) | d (GF(2¹⁶)) | x (𝔽ₚ) | d (𝔽ₚ) |
|---|---|---|---|---|---|---|---|
| 3x2x5-r25-hk71-Split | Werkzeug | 5 | 26 | 10 | 2 | 10 | 2 |
| 3x2x5-r25-hk71-Redundanz | Werkzeug | 5 | 31 | 35 | 9 | 35 | 9 |
| HK-Summe(5+5+5+5+5)-Paar-101 | Werkzeug | 25 | 127 | 35 | 3 | 35 | 3 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | Werkzeug | 30 | 152 | 40 | 3 | 40 | 3 |
| HK-Summe(5+5+5+5+7)-Paar-103 | Werkzeug | 27 | 137 | 37 | 3 | 37 | 3 |
| HK-Summe(5+5+5+5+8)-Paar-104 | Werkzeug | 28 | 142 | 38 | 3 | 38 | 3 |
| HK-Summe(5+5+5+7+8)-Paar-105 | Werkzeug | 30 | 152 | 40 | 3 | 40 | 3 |
| 3x2x5-hk71-Split2 | Variante | 5 | 27 | 15 | 2 | 15 | 2 |
| 3x2x5-hk71-Split3 | Variante | 5 | 28 | 20 | 3 | 20 | 3 |
| 3x2x5-hk71-OmegaSplit1 | Variante | 5 | 26 | 10 | 2 | 10 | 2 |
| 3x2x5-hk71-OmegaSplit2 | Variante | 5 | 27 | 15 | 3 | 15 | 3 |
| 3x2x5-hk71-OmegaSplit3 | Variante | 5 | 28 | 20 | 4 | 20 | 4 |
| 3x2x5-hk71-Redundanz1 | Variante | 5 | 27 | 15 | 3 | 15 | 3 |
| 3x2x5-hk71-Redundanz2 | Variante | 5 | 29 | 25 | 6 | 25 | 6 |
| 3x2x5-hk71-Redundanz4 | Variante | 5 | 33 | 45 | 12 | 45 | 12 |
| 3x2x5-hk71-Redundanz6 | Variante | 5 | 37 | 65 | 15 | 65 | 15 |
| 3x2x7-hk71-Split2 | Variante | 7 | 37 | 17 | 2 | 17 | 2 |
| 3x2x7-hk71-Split3 | Variante | 7 | 38 | 22 | 3 | 22 | 3 |
| 3x2x7-hk71-OmegaSplit1 | Variante | 7 | 36 | 12 | 2 | 12 | 2 |
| 3x2x7-hk71-OmegaSplit2 | Variante | 7 | 37 | 17 | 3 | 17 | 3 |
| 3x2x7-hk71-OmegaSplit3 | Variante | 7 | 38 | 22 | 4 | 22 | 4 |
| 3x2x7-hk71-Redundanz1 | Variante | 7 | 37 | 17 | 3 | 17 | 3 |
| 3x2x7-hk71-Redundanz2 | Variante | 7 | 39 | 27 | 6 | 27 | 6 |
| 3x2x7-hk71-Redundanz4 | Variante | 7 | 43 | 47 | 12 | 47 | 12 |
| 3x2x7-hk71-Redundanz6 | Variante | 7 | 47 | 67 | 18 | 67 | 18 |
| 3x2x8-hk71-Split2 | Variante | 8 | 42 | 18 | 1 | 18 | 1 |
| 3x2x8-hk71-Split3 | Variante | 8 | 43 | 23 | 2 | 23 | 2 |
| 3x2x8-hk71-OmegaSplit1 | Variante | 8 | 41 | 13 | 1 | 13 | 1 |
| 3x2x8-hk71-OmegaSplit2 | Variante | 8 | 42 | 18 | 2 | 18 | 2 |
| 3x2x8-hk71-OmegaSplit3 | Variante | 8 | 43 | 23 | 3 | 23 | 3 |
| 3x2x8-hk71-Redundanz1 | Variante | 8 | 42 | 18 | 3 | 18 | 3 |
| 3x2x8-hk71-Redundanz2 | Variante | 8 | 44 | 28 | 6 | 28 | 6 |
| 3x2x8-hk71-Redundanz4 | Variante | 8 | 48 | 48 | 12 | 48 | 12 |
| 3x2x8-hk71-Redundanz6 | Variante | 8 | 52 | 68 | 18 | 68 | 18 |
| HK-Summe(5+5+5)-Paare1 | Variante | 15 | 77 | 25 | 3 | 25 | 3 |
| HK-Summe(5+5+5+5+5)-Paare2 | Variante | 25 | 129 | 45 | 6 | 45 | 6 |
| HK-Summe(5+5+5+5+5)-Paare3 | Variante | 25 | 131 | 55 | 9 | 55 | 9 |
| HK-Summe(5+7+8)-Paare1 | Variante | 20 | 102 | 30 | 3 | 30 | 3 |
| HK-Summe(5+7+8)-Paare2 | Variante | 20 | 104 | 40 | 6 | 40 | 6 |
| Auswertung-quadratisch | Werkzeug | 18 | 176 | — | — | 448 | 46 |
| Auswertung-Zweitfehler | Werkzeug | 9 | 84 | — | — | 204 | 21 |

**hergeleitet (Prosa)** — Skriptlauf: Mit d = 0 (beide Körper): die vier HK-Verfahren, Naiv-m3 bis Naiv-m6, HK-Summe(5+5+5)-Paare0. Alle 98 Paare aus Körper und Verfahren (48 über GF(2¹⁶), 50 über 𝔽ₚ) erfüllen FE.

## 2. Rahmen und Messgrößen

**übernommen (Quelle)** — Rahmen wie in `gegenprobe.py` und `messlauf.py`: zufälliger konstanter Basiswechsel in GL₃ × GL₂ mit (SC), dann Aᵢ(z) = Aᵢ + zBᵢ, q_z = q − zp, Division von α und Multiplikation von γ mit A₀(z), ausgewertet an einem zufälligen z des Körpers. Richtung λ = (1, T) mit zufälligem T.

**hergeleitet (Prosa)** — Gemessen wird an einem festen z, nicht über k(z). Die Ränge an einem zufälligen z stimmen mit hoher Wahrscheinlichkeit mit den generischen überein; der Auftrag zur Kernungleichung (§4) weist auf diesen Unterschied hin. Als Gegenprobe laufen drei Seeds (7, 31, 83) mit verschiedenen z, T und Basiswechseln. Über alle 98 Paare aus Körper und Verfahren weicht keine Messgröße zwischen den Seeds ab. FE wird nicht am Punkt z geprüft, sondern als Polynomidentität in z aus den konstanten Koeffizienten (Aᵢ, Bᵢ).

**hergeleitet (Prosa)** — Je Datensatz: H, V₀, K′, K″, S, J³₀, L₀ = K′ ∩ {w : b₀w ∈ K″}, U = K′ ∩ F^Ω, E = ker ψ, u₁, u₂ und EE auf E, H_λ, u_λ, w_λ. Daraus ε = rk u_λ, ν = rk(u_λ|_Y), W_λ = w_λ(ker u_λ), σ = dim W_λ, p_λ = dim(K″ + b₀W_λ) − dim K″, τ = dim(S ∩ U), p_Ω = dim P(b₀(S ∩ U)). D_* wird als gemeinsamer Kern der vier Bedingungen in (8) auf E³ berechnet, δ_T = dim D_*. Unabhängig davon: K₂ als Kern der quadratischen Auswertung auf E⁶, der Dreieckszeuge W_T aus (4) und der alte Zeuge (`symmSix`) als Matrizen auf K₂, ihre Nullitäten und der Kern von W_T. Dazu t = σ − (ε − ν) und K_eff = δ_T + 6t − 2ν − 12(g + 2d − ε) nach (24). Die Richtung wird nur genommen, wenn sie `GoodDirection` erfüllt (c_λ ≠ 0 auf Ω, r_E und der Y-Rang auf H nicht kleiner als bei den beiden Koordinatenrichtungen).

## 3. Positivkontrollen

**hergeleitet (Prosa)** — Skriptlauf: Alle Kontrollen laufen vor der Auswertung an jedem Datensatz; keine ist verletzt. Die Spalte „nicht leer“ zählt die Datensätze, in denen das geprüfte Objekt nicht null ist. Eine Kontrolle, die nur leer läuft, belegt die Implementierung an dieser Stelle nicht.

| Kontrolle | GF(2¹⁶): Datensätze / nicht leer | 𝔽ₚ: Datensätze / nicht leer | verletzt |
|---|---|---|---|
| Tensoridentität vor und nach dem Rahmenwechsel | 144 / 144 | 150 / 150 | 0 |
| Abgleich mit `messlauf.py` (n, s) bzw. `gegenprobe.py` (g, d, e, v, s, h*, n, ε, b_E, r_E, rk F_λ\|_H, σ, dim(S ∩ L₀)); bei 𝔽ₚ in allen 150 Datensätzen mit demselben T | 144 / 144 | 150 / 150 | 0 |
| DIM1, DIM3 | 144 / 144 | 150 / 150 | 0 |
| dim(S ∩ L₀) = d | 144 / 117 | 150 / 123 | 0 |
| (5) Kopplung Σ aᵢeᵢ = u(j) + Θ(j_A) auf Ω, an einer Basis von K₂ und an drei zufälligen Elementen von E⁶ | 144 / 78 (nur zufällige Elemente, K₂ = 0) | 150 / 78 (ebenso) | 0 |
| j, j_A ∈ J³₀ für x ∈ K₂ | 144 / 0 | 150 / 0 | 0 |
| (18) auf V₀ und auf H_λ ∩ ℓ⁻¹H_λ, dazu die Injektivität auf V₀ | 144 / 0 | 150 / 3 | 0 |
| (11) W_λ ⊆ S ∩ U; (15) σ = dim(W_λ ∩ L₀) + p_λ, dim(W_λ ∩ L₀) ≤ d | 144 / 24 | 150 / 27 | 0 |
| (12) rk(u_λ, w_λ) = ε + σ; (13) b_E + r_E = rk F_λ\|_H ≤ ε + σ | 144 / 30 | 150 / 36 | 0 |
| ε ≤ g + 2d, dim HP₂ ≤ n + 5v, dim EE ≤ 2r_E, q_Y ≤ 4ν + h* | 144 / — | 150 / — | 0 |
| (8) ker W_T = D_*, rein diagonal; (9) dim K₂ ≤ q_Y + 3 dim(EE\|_Ω) + δ_T (nur Charakteristik 2) | 144 / 0 | — | 0 |
| (10) δ_T ≤ dim ker D ≤ 2N, δ_T ≤ dim ker u₁\|_Ω + dim ker u₂\|_Ω | 144 / 0 | 150 / 0 | 0 |
| alte Kernschranke `quadratic_kernel_bound` und Injektivität des alten Zeugen (nur Charakteristik ≠ 2) | — | 150 / 0 | 0 |
| Paket 11: d = 0 und FE ⇒ σ = p_λ = 0 und S ∩ U = 0 | 27 / 0 | 27 / 0 | 0 |

**hergeleitet (Prosa)** — Die Kontrollen, die der Auftrag ausdrücklich nennt, laufen damit so: Kopplung (5) nicht leer, aber nur an Elementen von E⁶ außerhalb K₂ (dort gilt sie mit derselben Formel für u, weil jede Zeile in J liegt). Identität (18) nicht leer nur über 𝔽ₚ, an `Auswertung-quadratisch`; über GF(2¹⁶) sind V₀ und H_λ ∩ ℓ⁻¹H_λ in allen Daten null. Die alte Kernschranke und die Kontrolle aus Paket 11 laufen leer: K₂ = 0 überall, bei d = 0 sind U und ε überall null. Die Kontrollen sind nicht gescheitert, deshalb wurde weitergemessen. Belastbar geprüft sind die Raumkonstruktionen bis W_λ und der Abgleich mit den Werkzeugen. Nicht belastbar geprüft ist der Teil zu K₂, W_T und D_*.

## 4. Messung

**hergeleitet (Prosa)** — Skriptlauf: Hauptfall GF(2¹⁶), alle Zerlegungen mit d ≥ 1 (Seed 7; die anderen Seeds geben dieselben Werte):

| Verfahren | m | r | x | v | g | d | e | h* | n | s | ε | ν | σ | p_λ | δ_T | K_eff | τ | p_Ω | N | dim K₂ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3x2x5-r25-hk71-Split | 5 | 26 | 10 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −60 | 0 | 0 | 1 | 0 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 35 | 0 | 3 | 9 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −252 | 3 | 0 | 0 | 0 |
| HK-Summe(5+5+5+5+5)-Paar-101 | 25 | 127 | 35 | 3 | 1 | 3 | 5 | 15 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | 30 | 152 | 40 | 4 | 1 | 3 | 6 | 17 | 4 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 3 | 0 |
| HK-Summe(5+5+5+5+7)-Paar-103 | 27 | 137 | 37 | 3 | 1 | 3 | 5 | 17 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 |
| HK-Summe(5+5+5+5+8)-Paar-104 | 28 | 142 | 38 | 3 | 1 | 3 | 5 | 18 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 |
| HK-Summe(5+5+5+7+8)-Paar-105 | 30 | 152 | 40 | 3 | 1 | 3 | 5 | 20 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 |
| 3x2x5-hk71-Split2 | 5 | 27 | 15 | 1 | 2 | 2 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −72 | 0 | 0 | 1 | 0 |
| 3x2x5-hk71-Split3 | 5 | 28 | 20 | 1 | 3 | 3 | 4 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −108 | 0 | 0 | 1 | 0 |
| 3x2x5-hk71-OmegaSplit1 | 5 | 26 | 10 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −60 | 0 | 0 | 1 | 0 |
| 3x2x5-hk71-OmegaSplit2 | 5 | 27 | 15 | 1 | 2 | 3 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −96 | 0 | 0 | 1 | 0 |
| 3x2x5-hk71-OmegaSplit3 | 5 | 28 | 20 | 1 | 3 | 4 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −132 | 0 | 0 | 1 | 0 |
| 3x2x5-hk71-Redundanz1 | 5 | 27 | 15 | 0 | 1 | 3 | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −84 | 1 | 0 | 0 | 0 |
| 3x2x5-hk71-Redundanz2 | 5 | 29 | 25 | 0 | 2 | 6 | 4 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −168 | 2 | 0 | 0 | 0 |
| 3x2x5-hk71-Redundanz4 | 5 | 33 | 45 | 0 | 4 | 12 | 8 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −336 | 4 | 0 | 0 | 0 |
| 3x2x5-hk71-Redundanz6 | 5 | 37 | 65 | 0 | 7 | 15 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −444 | 5 | 0 | 0 | 0 |
| 3x2x7-hk71-Split2 | 7 | 37 | 17 | 1 | 2 | 2 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −72 | 0 | 0 | 1 | 0 |
| 3x2x7-hk71-Split3 | 7 | 38 | 22 | 1 | 3 | 3 | 4 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −108 | 0 | 0 | 1 | 0 |
| 3x2x7-hk71-OmegaSplit1 | 7 | 36 | 12 | 1 | 1 | 2 | 1 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −60 | 0 | 0 | 1 | 0 |
| 3x2x7-hk71-OmegaSplit2 | 7 | 37 | 17 | 1 | 2 | 3 | 2 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −96 | 0 | 0 | 1 | 0 |
| 3x2x7-hk71-OmegaSplit3 | 7 | 38 | 22 | 1 | 3 | 4 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −132 | 0 | 0 | 1 | 0 |
| 3x2x7-hk71-Redundanz1 | 7 | 37 | 17 | 0 | 1 | 3 | 2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −84 | 1 | 0 | 0 | 0 |
| 3x2x7-hk71-Redundanz2 | 7 | 39 | 27 | 0 | 2 | 6 | 4 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −168 | 2 | 0 | 0 | 0 |
| 3x2x7-hk71-Redundanz4 | 7 | 43 | 47 | 0 | 4 | 12 | 8 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −336 | 4 | 0 | 0 | 0 |
| 3x2x7-hk71-Redundanz6 | 7 | 47 | 67 | 0 | 6 | 18 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −504 | 6 | 0 | 0 | 0 |
| 3x2x8-hk71-Split2 | 8 | 42 | 18 | 1 | 2 | 1 | 4 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −48 | 0 | 0 | 1 | 0 |
| 3x2x8-hk71-Split3 | 8 | 43 | 23 | 1 | 3 | 2 | 5 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −84 | 0 | 0 | 1 | 0 |
| 3x2x8-hk71-OmegaSplit1 | 8 | 41 | 13 | 1 | 1 | 1 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −36 | 0 | 0 | 1 | 0 |
| 3x2x8-hk71-OmegaSplit2 | 8 | 42 | 18 | 1 | 2 | 2 | 3 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −72 | 0 | 0 | 1 | 0 |
| 3x2x8-hk71-OmegaSplit3 | 8 | 43 | 23 | 1 | 3 | 3 | 4 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | −108 | 0 | 0 | 1 | 0 |
| 3x2x8-hk71-Redundanz1 | 8 | 42 | 18 | 0 | 1 | 3 | 2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −84 | 1 | 0 | 0 | 0 |
| 3x2x8-hk71-Redundanz2 | 8 | 44 | 28 | 0 | 2 | 6 | 4 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −168 | 2 | 0 | 0 | 0 |
| 3x2x8-hk71-Redundanz4 | 8 | 48 | 48 | 0 | 4 | 12 | 8 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −336 | 4 | 0 | 0 | 0 |
| 3x2x8-hk71-Redundanz6 | 8 | 52 | 68 | 0 | 6 | 18 | 12 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −504 | 6 | 0 | 0 | 0 |
| HK-Summe(5+5+5)-Paare1 | 15 | 77 | 25 | 1 | 1 | 3 | 3 | 11 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 0 | 0 |
| HK-Summe(5+5+5+5+5)-Paare2 | 25 | 129 | 45 | 1 | 2 | 6 | 5 | 20 | 1 | 0 | 2 | 0 | 1 | 0 | 0 | −150 | 2 | 0 | 0 | 0 |
| HK-Summe(5+5+5+5+5)-Paare3 | 25 | 131 | 55 | 0 | 3 | 9 | 6 | 22 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | −240 | 3 | 0 | 0 | 0 |
| HK-Summe(5+7+8)-Paare1 | 20 | 102 | 30 | 1 | 1 | 3 | 3 | 16 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | −72 | 1 | 0 | 0 | 0 |
| HK-Summe(5+7+8)-Paare2 | 20 | 104 | 40 | 0 | 2 | 6 | 4 | 18 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | −162 | 2 | 0 | 0 | 0 |

**hergeleitet (Prosa)** — Skriptlauf: Über 𝔽ₚ sind die Werte bei allen Verfahren mit d ≥ 1, die es in beiden Körpern gibt, gleich wie über GF(2¹⁶). Hinzu kommen die beiden Auswertungsverfahren:

| Verfahren | m | r | x | v | g | d | e | h* | n | s | ε | ν | σ | p_λ | δ_T | K_eff | τ | p_Ω | N | dim K₂ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Auswertung-quadratisch | 18 | 176 | 448 | 2 | 76 | 46 | 139 | 0 | 3 | 1 | 3 | 3 | 0 | 0 | 0 | −1986 | 0 | 0 | 1 | 0 |
| Auswertung-Zweitfehler | 9 | 84 | 204 | 2 | 36 | 21 | 62 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 0 | −924 | 21 | 0 | 0 | 0 |

**hergeleitet (Prosa)** — Skriptlauf: Die Prüfungen (19), (20) und (22) halten an jedem Datensatz. Bei s = 0 sind sie trivial; nicht trivial nur an `Auswertung-quadratisch` (𝔽ₚ): s = 1 ≤ 2(ε + σ) = 6 ≤ 2g + 6d + 2p_λ, und 5s = 5 ≤ 6(ε + σ) + 4ν + h* + δ_T = 30.

## 5. Auswertung

**hergeleitet (Prosa)** — Skriptlauf: Maxima je x, GF(2¹⁶), nur d ≥ 1 („Verfahren“ = Zahl der Verfahren mit diesem x):

| x | Verfahren | max p_λ | max δ_T | max K_eff | max σ | max s | max N | max dim K₂ | max τ |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 2 | 0 | 0 | −60 | 0 | 0 | 1 | 0 | 0 |
| 12 | 1 | 0 | 0 | −60 | 0 | 0 | 1 | 0 | 0 |
| 13 | 1 | 0 | 0 | −36 | 0 | 0 | 1 | 0 | 0 |
| 15 | 3 | 0 | 0 | −72 | 0 | 0 | 1 | 0 | 1 |
| 17 | 3 | 0 | 0 | −72 | 0 | 0 | 1 | 0 | 1 |
| 18 | 3 | 0 | 0 | −48 | 0 | 0 | 1 | 0 | 1 |
| 20 | 2 | 0 | 0 | −108 | 0 | 0 | 1 | 0 | 0 |
| 22 | 2 | 0 | 0 | −108 | 0 | 0 | 1 | 0 | 0 |
| 23 | 2 | 0 | 0 | −84 | 0 | 0 | 1 | 0 | 0 |
| 25 | 2 | 0 | 0 | −72 | 1 | 0 | 0 | 0 | 2 |
| 27 | 1 | 0 | 0 | −168 | 0 | 0 | 0 | 0 | 2 |
| 28 | 1 | 0 | 0 | −168 | 0 | 0 | 0 | 0 | 2 |
| 30 | 1 | 0 | 0 | −72 | 1 | 0 | 0 | 0 | 1 |
| 35 | 2 | 0 | 0 | −72 | 1 | 0 | 2 | 0 | 3 |
| 37 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 | 1 |
| 38 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 | 1 |
| 40 | 3 | 0 | 0 | −72 | 1 | 0 | 3 | 0 | 2 |
| 45 | 2 | 0 | 0 | −150 | 1 | 0 | 0 | 0 | 4 |
| 47 | 1 | 0 | 0 | −336 | 0 | 0 | 0 | 0 | 4 |
| 48 | 1 | 0 | 0 | −336 | 0 | 0 | 0 | 0 | 4 |
| 55 | 1 | 0 | 0 | −240 | 0 | 0 | 0 | 0 | 3 |
| 65 | 1 | 0 | 0 | −444 | 0 | 0 | 0 | 0 | 5 |
| 67 | 1 | 0 | 0 | −504 | 0 | 0 | 0 | 0 | 6 |
| 68 | 1 | 0 | 0 | −504 | 0 | 0 | 0 | 0 | 6 |

**hergeleitet (Prosa)** — Skriptlauf: Maxima je x, 𝔽ₚ, nur d ≥ 1:

| x | Verfahren | max p_λ | max δ_T | max K_eff | max σ | max s | max N | max dim K₂ | max τ |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 2 | 0 | 0 | −60 | 0 | 0 | 1 | 0 | 0 |
| 12 | 1 | 0 | 0 | −60 | 0 | 0 | 1 | 0 | 0 |
| 13 | 1 | 0 | 0 | −36 | 0 | 0 | 1 | 0 | 0 |
| 15 | 3 | 0 | 0 | −72 | 0 | 0 | 1 | 0 | 1 |
| 17 | 3 | 0 | 0 | −72 | 0 | 0 | 1 | 0 | 1 |
| 18 | 3 | 0 | 0 | −48 | 0 | 0 | 1 | 0 | 1 |
| 20 | 2 | 0 | 0 | −108 | 0 | 0 | 1 | 0 | 0 |
| 22 | 2 | 0 | 0 | −108 | 0 | 0 | 1 | 0 | 0 |
| 23 | 2 | 0 | 0 | −84 | 0 | 0 | 1 | 0 | 0 |
| 25 | 2 | 0 | 0 | −72 | 1 | 0 | 0 | 0 | 2 |
| 27 | 1 | 0 | 0 | −168 | 0 | 0 | 0 | 0 | 2 |
| 28 | 1 | 0 | 0 | −168 | 0 | 0 | 0 | 0 | 2 |
| 30 | 1 | 0 | 0 | −72 | 1 | 0 | 0 | 0 | 1 |
| 35 | 2 | 0 | 0 | −72 | 1 | 0 | 2 | 0 | 3 |
| 37 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 | 1 |
| 38 | 1 | 0 | 0 | −72 | 1 | 0 | 2 | 0 | 1 |
| 40 | 3 | 0 | 0 | −72 | 1 | 0 | 3 | 0 | 2 |
| 45 | 2 | 0 | 0 | −150 | 1 | 0 | 0 | 0 | 4 |
| 47 | 1 | 0 | 0 | −336 | 0 | 0 | 0 | 0 | 4 |
| 48 | 1 | 0 | 0 | −336 | 0 | 0 | 0 | 0 | 4 |
| 55 | 1 | 0 | 0 | −240 | 0 | 0 | 0 | 0 | 3 |
| 65 | 1 | 0 | 0 | −444 | 0 | 0 | 0 | 0 | 5 |
| 67 | 1 | 0 | 0 | −504 | 0 | 0 | 0 | 0 | 6 |
| 68 | 1 | 0 | 0 | −504 | 0 | 0 | 0 | 0 | 6 |
| 204 | 1 | 0 | 0 | −924 | 1 | 0 | 0 | 0 | 21 |
| 448 | 1 | 0 | 0 | −1986 | 0 | 1 | 1 | 0 | 0 |

**hergeleitet (Prosa)** — An den Daten sind p_λ ≤ C·x + B (sogar mit C = B = 0) und δ_T ≤ 3 erfüllt, K_eff ≤ 3 ebenfalls, mit großem Abstand. Auch die stärkere T-18-Form σ ≤ ε − ν (also t ≤ 0) gilt an allen Daten. Kein Datensatz widerlegt also den Weg über (20) oder über (22).

**hergeleitet (Prosa)** — Stützen können die Daten den Weg aber kaum, aus drei Gründen:

1. Die Zerlegungen mit d ≥ 1 entstehen (außer den Auswertungsverfahren) aus Verfahren minimaler Länge durch Spaltensummen, Teilung von Termen oder Paare, die sich aufheben. Das erhöht g, d und e, aber nicht s: s = 0 über GF(2¹⁶), über 𝔽ₚ s ≤ 1 (s = 1 nur bei `Auswertung-quadratisch`). Damit ist V₀ fast überall null, und die Schranken (19), (20), (22) sagen nichts.
2. E ist höchstens dreidimensional und K₂ = 0 in jedem Datensatz. Für δ_T gilt (10): δ_T ≤ dim ker D. Bei K₂ = 0 ist auch ker D = 0, also ist δ_T = 0 hier keine Messung des Diagonalverlusts, sondern eine Folge der kleinen Räume.
3. σ ≤ 1 überall. Ob p_λ mit x wächst, kann sich nur zeigen, wo W_λ ⊄ L₀ möglich ist. In den Daten gilt aber sogar U ⊆ L₀ (siehe Kurzfassung), also W_λ ⊆ S ∩ U ⊆ L₀ und p_λ = 0 aus strukturellem Grund. Das ist die einzige Beobachtung mit Gewicht. Sie betrifft aber nur die Klasse „minimales Verfahren plus Teilung oder Paare“; für diese Klasse lässt sich U ⊆ L₀ vermutlich direkt begründen, das ist hier nicht versucht.

**offen** — Einschätzung: An den vorhandenen Daten spricht nichts gegen p_λ ≤ C·x + B und δ_T ≤ 3. Für die Entscheidung des Auftrags (lohnt der Weg in Charakteristik 2) reicht das nicht, weil der kritische Bereich, d ≥ 1 mit s ≥ 2 und K₂ ≠ 0, in keinem Werkzeug vorkommt. Ein konstantes oder linear beschränktes p_λ ist damit weder gestützt noch widerlegt.

## 6. Fehlende Daten

**hergeleitet (Prosa)** — Für eine aussagekräftige Messung fehlen Zerlegungen über GF(2^k) mit:

- d ≥ 1 und s ≥ 2, also V₀ ≠ 0. Das Restprofil (v,g,d,e,h*,n,s) = (3,0,1,0,0,10,7) bei m = 20, r = 97 aus `bestandsaufnahme.md` §4.2 wäre der Zielfall. Eine Zerlegung dieser Art ist nicht bekannt; das in `chatgpt-kernungleichung.md` §4 skizzierte Suchverfahren ist nicht implementiert.
- dim E ≥ 2 mit nichttrivialem quadratischem Kern K₂, damit (8), (9) und δ_T überhaupt etwas messen.
- S ∩ U ⊄ L₀, damit p_λ > 0 möglich ist.
- FE, damit die Messung zum Satz passt.

**hergeleitet (Prosa)** — Das einzige vorhandene Verfahren mit s > 0 und d ≥ 1 ist `Auswertung-quadratisch` aus `gegenprobe.py` (s = 1). Es gibt es, wie `Auswertung-Zweitfehler`, nur in Charakteristik ≠ 2, und auch dort ist K₂ = 0. Eine Fassung von `Auswertung-quadratisch` ohne 2⁻¹ wäre der naheliegende nächste Schritt. Das wäre eine neue Konstruktion; der Auftrag schließt sie aus, deshalb ist sie hier nicht gebaut.

## 7. Lauf und Grenzen

**übernommen (Quelle)** — Ein Rechenblock, Laufzeit des Skripts etwa 60 s (Grenze im Skript: 30 Minuten über `signal.alarm`). Körper: GF(2¹⁶) über x¹⁶ + x⁵ + x³ + x² + 1 (aus `messlauf.py`) und 𝔽ₚ mit p = 1 000 000 007 (aus `gegenprobe.py`). Exakte Arithmetik, keine Gleitkommazahlen. 98 Paare aus Körper und Verfahren, je drei Seeds, zusammen 294 Datensätze und 7398 Einzelprüfungen.

**offen** — Keine Rechnung über k(z), keine Prüfung nach Abschnitt 5 des Protokolls. Die Varianten „RedundanzN“ verwenden in beiden Körpern zufällige Paare mit dem Seed `1000·m + N`, nicht die Seeds aus den Werkzeugen; `3x2x5-r25-hk71-Redundanz` selbst ist wörtlich übernommen. Die Prüfspalte `verletzt` in der CSV ist bei allen Zeilen leer.

**übernommen (Quelle)** — Verbrauch: eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfrage. Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
