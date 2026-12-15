Außerhalb der Stufen, ungeprüft, kein Status.

# Kleinste Dimension 3: welche Werkzeuge aus ⟨n,2,m⟩ übergehen und wo die anderen brechen (Claude Fable, 15.12.2026)

Auftrag: `erkundung/auftrag-fable-innere-dimension-drei.md`. Der Bericht ist eine Karte der Bruchstellen und kein Rangsatz. Marken: **hergeleitet** (in dieser Sitzung, von niemandem gegengelesen), **übernommen** (Quelle genannt, nicht geprüft), **vermutet**, **offen**. Wo eine Zahl aus einer Rechnung an Beispielen stammt, steht das dabei; eine solche Rechnung ist kein Beweis.

## Kernaussagen

1. **hergeleitet** — Der Schnitt geht über. An die Stelle des Büschelparameters tritt ein Punkt p der Ebene der inneren Zeilen, an die Stelle von Y der Raum U = T ⊗ Y mit T = p^⊥ und dim U = 2m. Mit r = (n+3)m + e ist dim Q = m + e wie bei ⟨n,2,m⟩. (SN), die Sternabbildungen, der gemeinsame Kern, die Rückkehr, Yangs Lemma 12 und der höhere Abschluss (AS) gelten mit U statt Y wörtlich; (AS) braucht dabei beide Ableitungsrichtungen (§2.1, §2.2).
2. **hergeleitet** — Die Bruchstelle der unteren Seite ist eine einzige neue Zahl, der Zeilendefekt σ_R (§2.3). Yangs Gleichung (1) wird zu (n−1)e = h + m − σ_R + υ mit υ ≥ 0. Bei innerer Dimension 2 ist σ_R = m + l erzwungen. Bei innerer Dimension 3 gilt nur 0 ≤ σ_R ≤ m + l/2, und beide Enden kommen an Verfahren vor. Für n = 3 lautet die Kernbuchführung s + ϑ = 2σ + υ mit σ = 7m − r und ϑ = σ_R − m: zwei Kerndimensionen je gespartem Produkt statt drei, dazu der unkontrollierte Summand ϑ (§2.4).
3. **hergeleitet; die Zahlen sind nicht neu** — Aus σ_R ≤ m + l/2 allein folgt R(⟨3,3,m⟩) ≥ 6m + 1 (Charakteristik 0 oder groß) und R(⟨n,3,m⟩) ≥ (n+3)m + n − 2 für n ≥ 4 und 2m ≥ n − 1 (§2.5, §2.6). Genau diese Schranken nennt der Titel eines Zenodo-Eintrags vom 01.12.2026 (**übernommen**, `lit/WACHE.md` Z. 1439; dort „nicht weiter geprüft“; ich konnte den Eintrag nicht abrufen). Steigung 6 entsteht aus denselben drei Eingängen, die bei ⟨3,2,m⟩ die Steigung 24/5 geben; ein Gegenstück zum Weg von 24/5 nach 165/34 fehlt. Die Einschränkung auf Geraden ersetzt das fehlende Argument nicht: sie gibt R(⟨n,3,m⟩) ≥ R(⟨n,2,m⟩) + m, bei n = 3 also nur (165/34 + 1)m ≈ 5,853m (§3).
4. **hergeleitet (Rechnung an Beispielen, kein Beweis)** — In 38 Punktschnitten bekannter Verfahren gelten alle hergeleiteten Gleichungen und Ungleichungen. Das Katalogverfahren ⟨3,3,6⟩ der Länge 40 ist in der Buchführung gesättigt: υ = ϑ = λ = 0, s = 4 = 2σ, die Rückkehr ist frei und füllt U (3s = 2m). In allen 31 Schnitten mit n ≥ 3 gilt (n−1)e ≥ h, mit Gleichheit genau bei ⟨3,3,6⟩ Länge 40, ⟨3,3,12⟩ Länge 80 und ⟨4,3,6⟩ Länge 54. Das sind die Verfahren mit den besten Steigungen des Katalogs, 20/3 und 9. Bei n = 2 ist h = 0, die Ungleichung heißt dort r ≥ 5m, und die Pappus-Verfahren verletzen sie (§5, §6).
5. **offen** — Gilt (H): (n−1)e ≥ h für n ≥ 3? Für n = 3 heißt das r ≥ 7m − s/2, und zusammen mit freier Rückkehr gäbe es r ≥ 20m/3. Nicht untersucht sind: zweite Schnitte (bei innerer Dimension 3 ist der Parameterraum der ersten Familie die Fahnenvarietät, §4), quadratische Relationen, Zweikernaussagen, Polynommodell, Produktschranke über 𝔽_q und die Graph-Buchführung der oberen Seite.

## 0. Lesestand, Gelesenes, Rahmen

Lesestand: `main` bei `2195f7f` (Merge von #1230; der Auftrag kam mit `7ad65da`).

Gelesen:

- `CLAUDE.md`; aus `PROTOKOLL.md` nur Abschnitt 11.3 (Lizenzregel).
- `erkundung/auftrag-fable-innere-dimension-drei.md`, `erkundung/LANDKARTE.md`, `erkundung/werkzeugregister.md`, `erkundung/fable-grundfragen.md`, jeweils ganz.
- `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, `erkundung/n2n/chatgpt-moonshot-4210.md`, `erkundung/n2n/chatgpt-moonshot-steigung-n4.md`, `erkundung/chatgpt-transfer-32m-auf-425.md`, jeweils ganz; `erkundung/n2n/opus-gegenlesung-ds.md` §§0 bis 3.2.
- `erkundung/fable-musteranalyse.md` §0 bis §1.2.
- `versuche/README.md` und die Köpfe aller Dateien in `versuche/`. Dort liegt kein Ansatz zur inneren Dimension 3.
- `verfahren/README.md` (Format), `erkundung/grundfragen-programme/kernel_ledger.py`.
- Fundstellen per Suche in `lit/WACHE.md` (Z. 98, 110 bis 114, 1439 bis 1441, 1741), `lit/WACHE-2026-11-26-S5.md` (Z. 135), `lit/QUELLEN.md` (Z. 11 bis 20), `erkundung/s7-05-literatur.md` (Z. 23 bis 26), `erkundung/literatur/chatgpt-wache-spektralschranke.md` (Z. 23 bis 65).
- Katalog https://fmm.univ-lille.fr (Abruf 15.12.2026): Übersichtsseite und 13 Verfahrensdateien.

Nicht gelesen: `STATUS.md`, `LOG.md`, `PROTOKOLL.md` außer 11.3, Yangs Arbeit, die Beweisfassung zu ⟨3,2,m⟩, die Pappus-Texte, der Zenodo-Eintrag 24732045 (Abruf mit 403 abgewiesen, kein zweiter Versuch), Bläsers Arbeiten. Yangs Lemmata kenne ich nur in der Form, in der die genannten Projektdateien sie wiedergeben.

Rahmen: kein Lean, keine Arbeit an ⟨4,2,5⟩, ⟨4,2,10⟩ oder A₁₀, keine Suche nach Verfahren, kein Kontakt, keine Einreichung. Zwei Rechenblöcke von zusammen etwa fünf Minuten, der dritte ist nicht gebraucht (§9).

## 1. Tabelle für Abschnitt B des Werkzeugregisters

Das Register selbst ist nicht geändert. „Quelle“ verweist auf Abschnitte dieses Berichts. „nur Prosa“ heißt: in dieser Sitzung hergeleitet, nicht gegengelesen. k ist die innere Dimension.

| Werkzeug | Herkunft | Gegenstück bei kleinster Dimension 3 | Bruchstelle | Marke | Quelle |
|---|---|---|---|---|---|
| Generischer Schnitt, (SN) | ⟨n,2,m⟩ | Punktschnitt an p ∈ P², U = T ⊗ Y mit dim U = 2m, dim Q = m + e bei r = (n+3)m + e; (SN) wörtlich | keine; zwei Ableitungen ∂₁, ∂₂ statt einer | nur Prosa; Gleichungen an 38 Schnitten gerechnet | §2.1, §2.2 |
| Sternabbildungen F_x, ρ, l, h, δ; Yangs Lemma 11, 13, 14 | ⟨n,2,m⟩ | wörtlich mit U statt Y; ρ ≥ n − 1, wenn 2m ≥ n − 1 | keine (lineare Algebra) | nur Prosa; Formel (4) übernommen | §2.2, §2.6 |
| Yangs Gleichung (1) | ⟨n,2,m⟩ | (n−1)e = h + m − σ_R + υ, υ ≥ 0 | σ_R ist bei k = 2 gleich m + l, bei k = 3 nur durch 0 ≤ σ_R ≤ m + l/2 gebunden | nur Prosa; an 38 Schnitten gerechnet | §2.3 |
| Dualspalt: (N), Koszul-Budgets, Δ ≤ υ | ⟨4,2,m⟩ | wörtlich mit σ_R an der Stelle von m + l; (N) folgt ohne Ableitung aus drei Gleichungen | wie die Zeile darüber | nur Prosa; an 38 Schnitten gerechnet | §2.3 |
| Gemeinsamer Kern D, Rückkehr E, Kette D_j, Yangs Lemma 12 | ⟨3,2,m⟩, ⟨n,2,m⟩ | wörtlich in U; bei n = 3: h = 2m − s und dim D₁ ≥ s − (2h − l) | keine | nur Prosa | §2.2 |
| Kernbuchführung s = 3σ + λ + υ | ⟨3,2,m⟩ | s + ϑ = 2σ + υ mit σ = 7m − r, ϑ = σ_R − m | ϑ liegt zwischen −m und l/2 und ist sonst frei; ein Kern ist ohne Zusatz erst unter e = 3m/5 erzwungen | nur Prosa; an 12 Schnitten gerechnet | §2.4 |
| Höherer Abschluss (AS), (R_k), (QS) | ⟨4,2,m⟩ | wörtlich: 0 ≠ η ∈ D_j ⟹ C(n+j, n−1) ≤ 2m | braucht beide Ableitungsrichtungen; Charakteristik 0 oder groß; Frobenius-Abstieg nicht übertragen | nur Prosa | §2.2 |
| Kette über den gemeinsamen Kern (Yang + 1) | ⟨n,2,m⟩ | n = 3: e = 0 fällt, also 6m + 1; n ≥ 4: (n+3)m + n − 2 schon aus Stern und Gleichung (1) | mehr als eine Konstante habe ich aus der Kette nicht gezogen | nur Prosa; dieselben Zahlen im Titel von Zenodo 24732045 (nicht geprüft) | §2.5, §2.6 |
| Schwellen kernfrei, freie Rückkehr, kettenfrei | ⟨3,2,m⟩ | freie Rückkehr verlangt 3s ≤ 2m; daraus r ≥ 19m/3, mit (H) r ≥ 20m/3 | bedingt; (H) offen, Freiheit der Rückkehr nicht erzwungen | nur Prosa | §2.5 |
| Ungleichung (H): (n−1)e ≥ h | neu, hier | in 31 Schnitten mit n ≥ 3 erfüllt, dreimal mit Gleichheit | bei n = 2 falsch (Pappus-Verfahren); für n ≥ 3 weder hergeleitet noch verletzt | offen | §5, §6 |
| Zweikernaussagen (I1), (P7) | ⟨4,2,m⟩ | nicht übertragen; Paarsummen in den Beispielen stets 2n | — | offen | §6 |
| Quadratische Relationen, Relationsrang, quadratische Rückkehr | ⟨3,2,m⟩ | nicht untersucht | — | offen | — |
| Zweitschnitt (ZS), Zweitschnitt-Bewegung (ZW) | ⟨4,2,m⟩ | erste Familie lebt auf der Fahnenvarietät {(p, v) : pv = 0}; es gibt zwei Arten zweiter Schnitte | zwei Punktschnitte teilen genau b(v₀ ⊗ Y); nicht ausgearbeitet | offen | §4 |
| Einschränkung auf Geraden, Substitution | allgemein | R(⟨n,3,m⟩) ≥ R(⟨n,2,m⟩) + m bei gleichem Überschuss e | reine Einschränkung hat Überschuss e + m, die Ungleichungen aus ⟨n,2,m⟩ werden leer; Substitution gibt bei n = 3 nur 5,853m | nur Prosa | §3 |
| Büschel-Lesart (ein Parameter, Kronecker-Form) | ⟨n,2,m⟩ | Netz in zwei Parametern; jede Gerade in T gibt ein Büschel zurück | für Netze kenne ich keine Normalform dieser Art | nur Prosa | §4 |
| Polynommodell, lokales Auswertungsmodell | ⟨4,2,m⟩ | nicht untersucht | — | offen | — |
| Produkt- und Spektralschranke über 𝔽_q | ⟨n,2,m⟩ | nicht untersucht; Literatur: R_𝔽₂(⟨3,3,m⟩) ≥ ⌈91m/16⌉ (übernommen) | — | offen | §7 |
| Frobenius-Abstieg, Defektträger | ⟨4,2,m⟩, A₁₀ | nicht untersucht | — | offen | — |
| Pappus-Verfahren | ⟨3,2,m⟩ | in der Lage ⟨2,3,m⟩ sind sie Punktschnitte mit e = −σ, λ = υ = 0 und dim D₁ = 2σ; für n ≥ 3 ist kein Gegenstück bekannt | „Pappus-artig“ lässt sich als (n−1)e < h fassen; kein gerechnetes Verfahren mit n ≥ 3 hat das | nur Prosa; an drei Verfahren gerechnet | §5 |
| Graph-Buchführung m = 7V − E, gemeinsame Umleitungen | ⟨3,2,m⟩ | nicht untersucht | die Katalogsteigung 20/3 stammt aus einem einzigen Verfahren, ⟨3,3,6⟩ Länge 40 | offen | §5 |

## 2. Der Punktschnitt

### 2.1 Aufbau

K ist ein Körper, k ≥ 2 die innere Dimension. Eine Zerlegung von ⟨n,k,m⟩ der Länge r besteht aus Linearformen α_t auf K^{n×k}, β_t auf K^{k×m} und Matrizen C_t ∈ K^{n×m} mit AB = Σ_t α_t(A) β_t(B) C_t. Kein α_t und kein β_t sei null.

Setze F = K(z₁, …, z_{k−1}), X = Fⁿ, Y = Fᵐ, V = F^k (Spalten), p = (1, z₁, …, z_{k−1}) (Zeile), T = {v ∈ V : pv = 0} mit der Basis τ_j = e_{j+1} − z_j e₁ für j = 1, …, k−1, und U = T ⊗ Y. Für η = Σ_j τ_j ⊗ y_j schreibe π_j(η) = y_j. Auf F^r ist ⊙ das koordinatenweise Produkt und W(c) = Σ_t c_t C_t ∈ X ⊗ Y. Definiere

- a(x)_t = α_t(xp), b(η)_t = β_t(Σ_j τ_j y_jᵀ),
- aⁱ(x)_t = α_t(x e_{i+1}ᵀ) für i = 1, …, k−1, ḃ(y)_t = β_t(e₁ yᵀ).

Einsetzen in die Zerlegung gibt, weil pτ_j = 0, e_{i+1}ᵀτ_j = δ_ij und pe₁ = 1:

- (E1) W(a(x) ⊙ b(η)) = 0,
- (E2) W(aⁱ(x) ⊙ b(η)) = x ⊗ π_i(η),
- (E3) W(a(x) ⊙ ḃ(y)) = x ⊗ y.

Die Ableitungen ∂_i = ∂/∂z_i wirken koordinatenweise, und es gilt ∂_i(a(x)) = a(∂_i x) + aⁱ(x) und ∂_i(b(η)) = b(∂_i η) − ḃ(π_i η), wobei ∂_i η die Koordinaten y_j ableitet.

Wähle eine Basis x₀, …, x_{n−1} von X mit u = a(x₀) ohne Nullkoordinate. Setze 𝒦 = ker W, J = u ⊙ b(U), P = Σ_x a(x) ⊙ b(U), Q = 𝒦/J und F_x(η) = [a(x) ⊙ b(η)] ∈ Q. W ist surjektiv, also dim 𝒦 = r − nm. Nach (E2) ist b auf U injektiv, also dim J = (k−1)m. Mit

**r = (n + k)m + e**

ist dim Q = m + e. Für k = 2 ist das die Zählung der Grundfragen §2.1. Weiter wie dort: ρ = max rk F_x, l = dim P/J, λ = m + e − l ≥ 0, H die Koszul-Abbildung ⊕_{1≤i<j≤n−1} U → (P/J)^{n−1}, die ζ an der Stelle (i, j) auf F_{x_j}ζ in der Komponente i und −F_{x_i}ζ in der Komponente j schickt, h = rk H, D = ⋂_x ker F_x, s = dim D.

Für k = 3 ist U = T ⊗ Y mit dim T = 2. Neu gegenüber k = 2 ist nur das Paar (E2): Es gibt zwei Ableitungsrichtungen, und die Richtung i sieht von η nur die Komponente π_i(η).

### 2.2 Was wörtlich übergeht

**hergeleitet. (SN).** Aus a(x) ⊙ b(η) = 0 mit x ∈ X, η ∈ U folgt x = 0 oder η = 0. Herleitung: In jeder Koordinate ist a(x)_t = 0 oder b(η)_t = 0, also auch a(x) ⊙ ∂_i(b(η)) = 0. Das ist a(x) ⊙ b(∂_i η) − a(x) ⊙ ḃ(π_i η) = 0. Anwenden von W gibt mit (E1) und (E3) x ⊗ π_i(η) = 0 für jedes i.

**hergeleitet. Rückkehr.** Für η ∈ D ist a(x) ⊙ b(η) = u ⊙ b(E_η x) mit einer linearen Abbildung E_η : X → U und E_η x₀ = η. Nach (SN) ist E_η für η ≠ 0 injektiv. Die Abbildungen E_x : η ↦ E_η x vertauschen, wo sie hintereinander definiert sind. Die Kette ist D₀ = D, D_{j+1} = {η ∈ D_j : E_η(X) ⊆ D_j}.

**hergeleitet. Lemma 12 für n = 3.** Bei n = 3 ist H(ζ) = (F₂ζ, −F₁ζ) bis auf Vorzeichen, also h = (k−1)m − s. Für η ∈ D sei η_i = E_η x_i. Dann ist F₁η₂ = F₂η₁, also liegt (η₂, −η₁) im Kern von L(y₁, y₂) = F₁y₁ + F₂y₂. Dieser Kern enthält D × D und hat Dimension 2(k−1)m − l. Die Abbildung D → ker L/(D × D) hat den Kern D₁. Also

dim D₁ ≥ s − (2(k−1)m − l − 2s) = s − (2h − l).

Das ist die Zeile (B2) der Grundfragen §2.2 mit h = (k−1)m − s statt h = m − s.

**hergeleitet. (AS).** Für η ∈ D_{j−1} gibt es wie in den Grundfragen §3.3 die symmetrische Abbildung ε_j : Sym^j X → U mit u^j ⊙ b(ε_j(q)) = b(η) ⊙ q(a). Mit ν = b(η) ⊘ u^j gibt dieselbe Rechnung wie dort, jetzt für jede Richtung i,

W(∂_i ν ⊙ c(a)) = −Σ_c e_c ⊗ π_i ε_j(∂_c c) für c ∈ Sym^{j+1} X.

Ist ν ⊙ c(a) = 0, so verschwindet die linke Seite für i = 1 und i = 2. Erst beide Richtungen zusammen geben ε_j(∂_c c) = 0. Der Rest ist wörtlich: In Charakteristik 0 oder größer als j + 1 ist c ↦ b(η) ⊙ c(a) auf Sym^{j+1} X injektiv, und

0 ≠ η ∈ D_j ⟹ C(n + j, n − 1) ≤ (k−1)m.

**übernommen** (`erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md` §1.2, §1.3; dort hergeleitet, von mir nur gelesen). Die Sternformel und Yangs Lemma 11 sind lineare Algebra über die Familie F_x : U → Q und benutzen dim U nicht. Sie geben

h ≥ ((n−1)/2)ρ + ((n−3)/2) l + δ. (4)

Die Kontrolle von ρ ≥ n − 1 dort braucht (SN) und dim J ≥ n − 1, hier also (k−1)m ≥ n − 1.

### 2.3 Gleichung (1) mit dem Zeilendefekt σ_R

Sei M : X ⊗ U → F^r, x ⊗ η ↦ a(x) ⊙ b(η). Dann ist im M = P, rk M = (k−1)m + l, und ℒ = ker M hat Dimension (n−1)(k−1)m − l. Die Projektionen π_i : X ⊗ T ⊗ Y → X ⊗ Y lesen die τ_i-Komponente.

**Definition.** σ_R = nm − dim Σ_i π_i(ℒ). Gleichwertig: σ_R ist die Dimension des Raums der φ ∈ (X ⊗ Y)* mit φ ⊗ T* ⊆ R, wobei R ⊆ (X ⊗ T ⊗ Y)* der Zeilenraum von M ist.

**hergeleitet. (N).** Für ζ = Σ_c x_c ⊗ η_c ∈ ℒ und i ≤ k−1 setze gⁱ_ζ = Σ_c a(x_c) ⊙ ḃ(π_i η_c). Nach (E3) ist W(gⁱ_ζ) = π_i(ζ). Für jedes x′ ∈ X ist

a(x′) ⊙ gⁱ_ζ = Σ_c a(x_c) ⊙ κ_c mit κ_c = a(x′) ⊙ ḃ(π_i η_c) − aⁱ(x′) ⊙ b(η_c).

Denn die Summe der zweiten Terme ist aⁱ(x′) ⊙ M(ζ) = 0. Nach (E2) und (E3) ist W(κ_c) = 0. Mit A𝒦 = Σ_x a(x) ⊙ 𝒦 und G = span{gⁱ_ζ} folgt u ⊙ (𝒦 + G) ⊆ A𝒦, und wegen W(G) = Σ_i π_i(ℒ) ist

dim A𝒦 ≥ r − σ_R, also Δ := σ_R − (r − dim A𝒦) ≥ 0.

Die Herleitung benutzt keine Ableitung und gilt für jeden Punkt p mit p₁ ≠ 0, für den ein x₀ mit a(x₀) ohne Nullkoordinate existiert.

**hergeleitet. Budget.** Es ist A𝒦 ⊇ AP ⊇ u ⊙ P mit AP = Σ_x a(x) ⊙ P. Die Abbildung (P/J)^{n−1} → AP/(u ⊙ P), (q_c) ↦ Σ_{c≥1} a(x_c) ⊙ q_c ist wohldefiniert und surjektiv und verschwindet auf im H. Die Abbildung (𝒦/P)ⁿ → A𝒦/AP, (κ_c) ↦ Σ_c a(x_c) ⊙ κ_c ist surjektiv. Also

dim A𝒦 = (k−1)m + l + ((n−1)l − h − η₁) + (nλ − η₂) = (k−1)m + n(m + e) − h − η₁ − η₂

mit η₁, η₂ ≥ 0.

**hergeleitet. Gleichung (1).** Beides zusammen:

**(n − 1)e = h + m − σ_R + υ, υ = Δ + η₁ + η₂ ≥ 0.** (1′)

**hergeleitet. Schranke für σ_R.** Der Raum {φ : φ ⊗ T* ⊆ R} ⊗ T* liegt in R, also (k−1)σ_R ≤ rk M und

0 ≤ σ_R ≤ m + l/(k−1).

Für k = 2 ist T* eindimensional, der Raum ist R selbst, und σ_R = m + l. Dann ist (1′) Yangs Gleichung (1) in der Form υ = (n−1)e − (h − l) der Grundfragen, und Δ ≤ υ ist der Dualspalt (DS).

Das ist die Bruchstelle. Bei k = 2 gibt jede Relation ζ ∈ ℒ genau ein neues Element g_ζ außerhalb von 𝒦, und die g_ζ sind unabhängig. Bei k = 3 gibt jede Relation zwei Elemente, aber ihre Bilder unter W liegen in demselben Raum X ⊗ Y der Dimension nm. Wie weit die beiden Projektionen von ℒ diesen Raum füllen, ist durch l nicht mehr bestimmt. Für die untere Seite ist kleines σ_R günstig und großes ungünstig.

Beide Enden kommen vor (Rechnung an Beispielen): σ_R = 0 bei ⟨3,3,2⟩ Länge 15 und bei ⟨12,3,3⟩ Länge 80 (§6); σ_R = m + l/2 bei den trivialen Zerlegungen, gerechnet für ⟨3,3,m⟩ mit m = 1 bis 4 (l = 4m, σ_R = 3m), für ⟨4,3,3⟩ und für ⟨2,3,3⟩.

### 2.4 Die Kernbuchführung bei n = 3 und k = 3

**hergeleitet.** Mit h = 2m − s, σ = 7m − r = m − e und ϑ = σ_R − m wird (1′) zu

**s + ϑ = 2σ + υ.** (B1₃)

Zum Vergleich bei ⟨3,2,m⟩: s = 3σ + λ + υ mit σ = 5m − r (Grundfragen (B1)). Setzt man in (1′) die Werte für k = 2 ein, also h = m − s, σ_R = m + l und l = m + e − λ, so entsteht genau diese Zeile. Die Stelle, an der dort der Schlupf λ ≥ 0 steht, nimmt hier −ϑ ein, und ϑ hat kein festes Vorzeichen.

Die Grenzen −m ≤ ϑ ≤ l/2 ≤ (m + e)/2 geben

s ≥ 2σ + υ − ϑ ≥ (5σ − 2m)/2 = (3m − 5e)/2.

Ein Kern ist ohne weitere Kenntnis von ϑ also erst für e < 3m/5 erzwungen, das heißt unter 6,6m. Wäre ϑ ≤ υ, so wäre er für jedes σ > 0 erzwungen, also unter 7m, und er kostete zwei Dimensionen je gespartem Produkt.

Mit Lemma 12 und l = m + e − λ:

dim D₁ ≥ 3s − 4m + l = 5σ + 3υ − 3ϑ − λ − 2m, und ohne Kenntnis von ϑ: dim D₁ ≥ (3m − 13e)/2.

### 2.5 Was ohne Kenntnis von σ_R folgt (n = 3)

**hergeleitet.** Wegen rk F_i ≤ 2m − s = h ist l ≤ 2h. Mit σ_R ≤ m + l/2 gibt (1′)

2e ≥ h − l/2 ≥ 0,

also R(⟨3,3,m⟩) ≥ 6m.

**hergeleitet. e = 0 fällt (Charakteristik 0 oder größer als J + 1, J minimal mit C(J+3, 2) > 2m).** Bei e = 0 ist l = 2h und l ≤ m, also s = 2m − l/2 ≥ 3m/2 > 0. Lemma 12 gibt dim D₁ ≥ s, also D₁ = D und damit D_j = D für jedes j. Nach (AS) wäre C(j+3, 2) ≤ 2m für jedes j. Also e ≥ 1 und

R(⟨3,3,m⟩) ≥ 6m + 1.

In Charakteristik 0 geht es auch ohne (AS): Die E_x vertauschen auf D und haben über dem algebraischen Abschluss einen gemeinsamen Eigenvektor η, dann ist a(x − λ(x)x₀) ⊙ b(η) = 0, gegen (SN). (SN) über einer algebraischen Erweiterung brauche ich dafür mit fortgesetzten Ableitungen; das habe ich nur für Charakteristik 0 bedacht.

Die Schranke 6m benutzt drei Eingänge: Gleichung (1′), die Zählung l ≤ m + e und l ≤ 2h. Dieselben drei Eingänge geben bei ⟨3,2,m⟩ die Steigung 24/5: Dort ist 2e ≥ h − l ≥ −h = s − m, und mit s ≥ −3e aus (B1) folgt e ≥ −m/5. Ob Yang so vorgeht, habe ich nicht nachgelesen. In diesem Sinn ist 6 das Gegenstück zu 24/5. Was bei ⟨3,2,m⟩ von 24/5 zu 165/34 führt, ist die feinere Untersuchung des Kerns und der Rückkehr. Ihr Gegenstück habe ich nicht untersucht.

**hergeleitet. Freie Rückkehr.** Heißt die Rückkehr frei, wenn D + E_{x₁}D + E_{x₂}D die Dimension 3s hat, so verlangt das 3s ≤ 2m. Mit s ≥ (3m − 5e)/2 folgt dann e ≥ m/3, also r ≥ 19m/3. Mit der offenen Ungleichung (H) aus §5, also s ≥ 2σ, folgt σ ≤ m/3, also r ≥ 20m/3. Das ist die Steigung des Katalogverfahrens ⟨3,3,6⟩ Länge 40, und dieses Verfahren erfüllt alle beteiligten Ungleichungen mit Gleichheit (§6). Weder (H) noch die Freiheit der Rückkehr ist hergeleitet.

### 2.6 n ≥ 4 und n = 2

**hergeleitet (mit der übernommenen Formel (4)).** Für n ≥ 4, k ≥ 3 und (k−1)m ≥ n − 1:

(n−1)e ≥ h − l/(k−1) ≥ ((n−1)/2)ρ + ((n−3)/2 − 1/(k−1)) l + δ ≥ (n − 2 − 1/(k−1))ρ ≥ (n − 2 − 1/(k−1))(n − 1).

Dabei ist der Koeffizient von l nicht negativ und l ≥ ρ ≥ n − 1 benutzt. Also e > n − 3 und, weil e ganz ist,

R(⟨n,k,m⟩) ≥ (n + k)m + n − 2.

Für n = 3 ist der Koeffizient von l negativ; deshalb braucht n = 3 den eigenen Weg aus §2.5. Das ist dieselbe Lage wie bei ⟨n,2,m⟩, nur um eins verschoben: Dort greift die allgemeine Kette ab n = 5, und n = 4 braucht eine eigene (Werkzeugregister, Abschnitt A, zweite Zeile).

**hergeleitet.** Der Kern ist für n ≥ 4 nur schwach erzwungen: s ≥ 2m − (n−1)ρ und ρ ≤ 2(n−1)e/(2n−5) geben für k = 3 die Schwelle e < (2n−5)m/(n−1)². Bei n = 4 ist das e < m/3, also r < 7m + m/3. Die Katalogverfahren zu ⟨4,3,m⟩ liegen bei 9m und darüber und haben s = 0 (§6). Das entspricht der Lage bei ⟨4,2,m⟩ (Grundfragen §2.5).

**hergeleitet. n = 2.** Das Format ⟨2,3,m⟩ hat denselben Rang wie ⟨3,2,m⟩. Hier ist h = 0, s = 2m − l = m + σ + λ mit σ = 5m − r, und (1′) lautet σ_R = m + σ + υ. Die Schranke σ_R ≤ m + l/2 gibt nur e ≥ −m/3, also r ≥ 14m/3. Für ⟨3,2,m⟩ ist dieser Schnitt damit schwächer als der bekannte. Für die laufenden Fronten folgt daraus nichts.

## 3. Einschränkung auf Geraden

**hergeleitet.** Sei v₀ ≠ 0 ein Vektor in K³. Die A mit Av₀ = 0 bilden einen Raum, der zu K^{n×2} isomorph ist, und für sie hängt AB nur von B modulo v₀ ⊗ Kᵐ ab. Jedes Komplement S von v₀ ⊗ Kᵐ in K^{3×m} gibt also eine Zerlegung von ⟨n,2,m⟩ mit denselben C_t und derselben Länge r = (n+2)m + (e + m). Ihr Überschuss ist e + m. Ihr Schnitt an einem Punkt p der Geraden pv₀ = 0 ist ein Teil des Punktschnitts von ⟨n,3,m⟩ an demselben p: U₂ = S ∩ U ist ein m-dimensionaler Teilraum von U, komplementär zu v₀ ⊗ Y, mit J₂ ⊆ J und demselben 𝒦. Die Ungleichungen aus ⟨n,2,m⟩ gelten für ihn, sind aber wegen des Überschusses e + m leer. Für den Kern gilt D₂ ⊆ D ∩ U₂.

**hergeleitet (Standardschluss der Substitution).** Die Formen β_t spannen auf v₀ ⊗ Y den ganzen Dualraum auf. Wähle m von ihnen als Basis und S als ihren gemeinsamen Nullraum. Dann fallen m Produkte weg, und es bleibt eine Zerlegung von ⟨n,2,m⟩ der Länge r − m = (n+2)m + e mit demselben Überschuss e. Also

R(⟨n,3,m⟩) ≥ R(⟨n,2,m⟩) + m.

Jede untere Schranke für den Überschuss bei ⟨n,2,m⟩ gilt damit unverändert für ⟨n,3,m⟩:

- n = 3: mit 165/34 (**übernommen**, Landkarte Z. 180) folgt e ≥ −9m/34, also 5,853m. Das ist schwächer als 6m + 1.
- n ≥ 5: mit R(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für m ≥ n (**übernommen**, Landkarte Strang 5; dort nicht durchgehend mit der Marke geprüft) folgt (n+3)m + n − 2. Das ist dieselbe Zahl wie in §2.6.

Die Gerade ersetzt das fehlende Argument also nicht. Nach der Substitution ist die Kernstruktur der weggefallenen m Koordinaten verloren, und ohne Substitution ist der Überschuss um m zu groß. Was die Geraden im Punktschnitt leisten, ist etwas anderes: Jedes τ ∈ T gibt die Einschränkung von F_x auf τ ⊗ Y, und σ_R misst, wie die beiden Komponenten der Relationen ineinandergreifen. Das Programm gibt für ein zufälliges τ die Zahlen dim{y : τ ⊗ y ∈ D} und dim D₂ zu U₂ = τ ⊗ Y aus (§6).

## 4. Zweite Schnitte: Fahnen statt Punkte

**hergeleitet.** Die Zerlegungsgleichung ist gleichwertig zu

W(α(xp) ⊙ β(vyᵀ)) = (pv) · x ⊗ y für alle x, p, v, y.

Die erste Familie ist der Teil mit pv = 0. Bei k = 2 bestimmt p den Vektor v bis auf Skalar, der Parameterraum ist eine Gerade. Bei k = 3 ist er die Fahnenvarietät {(p, v) : pv = 0} in P² × P², von Dimension 3. Der Punktschnitt hält p fest und lässt v die Gerade P(T) durchlaufen. Hält man v fest und lässt p laufen, so erhält man den Punktschnitt der transponierten Lage ⟨m,3,n⟩. Bei k = 2 fallen beide zusammen.

Zwei Punktschnitte an p und p′ teilen genau die Richtung v₀ mit pv₀ = p′v₀ = 0, also den m-dimensionalen Raum b(v₀ ⊗ Y). Bei k = 2 teilen zwei Schnitte nichts. Ein Gegenstück zu (ZS) und (ZW) müsste hier ansetzen. **offen**: Ich habe es nicht ausgearbeitet.

Die Büschel-Lesart bricht an derselben Stelle. Der generische Schnitt hängt von zwei Parametern ab, die Familie F_x über T ist ein Netz. Jede Gerade in T gibt ein Büschel zurück, aber eine Normalform für das Ganze, wie sie Kronecker für Büschel liefert, kenne ich für Netze nicht.

## 5. Obere Seite

Ich habe nach keinem Verfahren gesucht. Die folgenden Aussagen lesen bekannte Verfahren in der Buchführung aus §2.

**übernommen (Katalog fmm.univ-lille.fr, Abruf 15.12.2026).** Der Katalog führt für ⟨3,3,m⟩, m = 3, …, 12, die Längen 23, 29, 36, 40, 49, 55, 63, 69, 76, 80 und für ⟨3,4,m⟩, m = 4, …, 12, die Längen 38, 47, 54, 63, 73, 83, 92, 101, 108. Die beste Steigung für ⟨3,3,m⟩ ist 20/3 (Länge 40 bei m = 6), für ⟨3,4,m⟩ ist sie 9 (Länge 54 bei m = 6). Für 13 geladene Dateien habe ich die Zerlegungsgleichung modulo 2³¹ − 1 nachgerechnet (§9).

**hergeleitet (Rechnung an Beispielen).** Das Verfahren ⟨3,3,6⟩ Länge 40 erfüllt jede Ungleichung der Kette aus §2 mit Gleichheit: Δ = η₁ = η₂ = 0, λ = 0, ϑ = 0, s = 4 = 2σ, p_* = 8 = 2s, 3s = 2m, D₁ = 0. Sein Kern liegt in T ⊗ Y′ mit dim Y′ = 3, und für ein zufälliges τ ist D ∩ (τ ⊗ Y) eindimensional. D ist also der Annullator eines Büschels von 2×3-Matrizen. **offen**: ob dieses Büschel den generischen Typ hat (dann wäre D bis auf Basiswechsel in T und Y′ gleich Sym³T in T ⊗ Sym²T), habe ich nicht gerechnet.

**hergeleitet (Rechnung an Beispielen).** Schreibe (H) für die Ungleichung (n−1)e ≥ h. Nach (1′) ist sie gleichwertig zu ϑ ≤ υ und zu dim A𝒦 + η₁ + η₂ ≥ r − m. Für n = 3 heißt sie s ≥ 2σ, also r ≥ 7m − s/2. Allgemein gibt sie r ≥ (n+3)m + h/(n−1), und bei vollem Rang von H wäre das (2n+1)m.

- In allen 31 gerechneten Schnitten mit n ≥ 3 gilt (H).
- Gleichheit tritt genau dreimal auf: ⟨3,3,6⟩ Länge 40, ⟨3,3,12⟩ Länge 80, ⟨4,3,6⟩ Länge 54. Bei ⟨4,3,6⟩ hat H vollen Rang 36, und die Länge ist genau (2n+1)m = 9m.
- Bei n = 2 ist h = 0, und (H) heißt r ≥ 5m. Die Verfahren von Hopcroft und Kerr erfüllen sie mit Gleichheit. Die Pappus-Verfahren (m = 13, 16, 25 mit Längen 64, 79, 123) verletzen sie.

**offen.** (H) ist für n ≥ 3 weder hergeleitet noch verletzt. Weil sie bei n = 2 genau an den Pappus-Verfahren scheitert, ist „es gibt ein Verfahren mit (n−1)e < h“ eine brauchbare Fassung von „Pappus-artig“ für n ≥ 3. Ob es so etwas gibt, weiß ich nicht.

**hergeleitet (Rechnung an drei Verfahren).** In der Lage ⟨2,3,m⟩ haben die Pappus-Verfahren λ = υ = 0, also nach §2.6 s = m + σ und σ_R = m + σ, und dim D₁ = 2σ, D₂ = 0 (σ = 1, 1, 2). Bei den Verfahren von Hopcroft und Kerr ist D₁ = 0. Die Ersparnis ist in dieser Lage also an einer nichttrivialen Rückkehrkette sichtbar. Die Graph-Buchführung der Musteranalyse (m = 7V − E) habe ich damit nicht abgeglichen.

## 6. Was die Verfahren zeigen

Alle Zahlen aus `schnitt.py` und `summe.py`, modulo 2³¹ − 1, zwei Zufallskeime mit gleichem Ergebnis. In allen Zeilen ist δ = 0. Die Pappus-Verfahren sind in den Fassungen über ℚ gerechnet (Dateinamen in `LIESMICH.md`).

**Lage ⟨3,3,m⟩.** In allen Zeilen ist λ = 0. Die letzte Spalte prüft (B1₃) und (H).

| m | Länge | Herkunft | e | σ | ρ | l | h | s | p_* | σ_R | ϑ | Δ | η₁ | η₂ | υ | 2e − h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 15 | Katalog 2x3x3 | 3 | −1 | 4 | 5 | 4 | 0 | 0 | 0 | −2 | 0 | 0 | 0 | 0 | 2 |
| 3 | 23 | Katalog | 5 | −2 | 6 | 8 | 6 | 0 | 0 | 3 | 0 | 0 | 4 | 0 | 4 | 4 |
| 3 | 24 | ⟨2,3,3⟩ Länge 15 plus Zeile | 6 | −3 | 6 | 9 | 6 | 0 | 0 | 6 | 3 | 0 | 9 | 0 | 9 | 6 |
| 4 | 29 | Katalog | 5 | −1 | 7 | 9 | 7 | 1 | 2 | 4 | 0 | 0 | 3 | 0 | 3 | 3 |
| 5 | 36 | Katalog | 6 | −1 | 10 | 11 | 10 | 0 | 0 | 7 | 2 | 0 | 4 | 0 | 4 | 2 |
| 5 | 40 | ⟨2,3,5⟩ Länge 25 plus Zeile | 10 | −5 | 10 | 15 | 10 | 0 | 0 | 10 | 5 | 0 | 15 | 0 | 15 | 10 |
| 6 | 40 | Katalog | 4 | 2 | 8 | 10 | 8 | 4 | 8 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 49 | Katalog | 7 | 0 | 10 | 14 | 10 | 4 | 8 | 9 | 2 | 0 | 6 | 0 | 6 | 4 |
| 8 | 55 | Katalog | 7 | 1 | 12 | 15 | 12 | 4 | 8 | 6 | −2 | 0 | 0 | 0 | 0 | 2 |
| 9 | 63 | Katalog | 9 | 0 | 14 | 18 | 14 | 4 | 8 | 9 | 0 | 0 | 4 | 0 | 4 | 4 |
| 12 | 80 | Katalog | 8 | 4 | 16 | 20 | 16 | 8 | 16 | 12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 103 | Pappus ⟨2,3,13⟩ Länge 64 plus Zeile | 25 | −12 | 26 | 38 | 26 | 0 | 0 | 27 | 14 | 0 | 38 | 0 | 38 | 24 |

Lesehilfen:

- In jeder Zeile gilt s + ϑ = 2σ + υ.
- Wo s > 0 ist, ist D₁ = 0 und p_* = 2s. Die Summe E_η(X) + E_η′(X) hat für zufällige η, η′ ∈ D stets Dimension 6 = 2n.
- Bei m = 7, 8, 9 ist der Kern derselbe wie bei m = 6 (s = 4, dim Y′ = 3). Das passt zu den Längen 49 = 9 + 40, 55 = 40 + 15 und 63 = 23 + 40; dass die Katalogverfahren solche Summen sind, habe ich nicht geprüft.
- Für ein zufälliges τ ist dim{y : τ ⊗ y ∈ D} = dim D₂ = 1 bei m = 6 bis 9 und 2 bei m = 12, sonst 0. Bei m = 4 ist D eine einzelne Richtung τ₀ ⊗ y₀.
- ϑ kann groß werden: Die Summe aus einem Pappus-Verfahren und einer trivialen Zeile hat ϑ = 14 = m + 1. Dort ist aber auch υ groß.

**Lagen ⟨n,3,m⟩ mit n ≥ 4.** Überall ist s = 0, außer s = 1 bei ⟨6,3,3⟩.

| n | m | Länge | e | ρ | l | h | λ | σ_R | Δ | η₁ | η₂ | υ | (n−1)e − h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 29 | 8 | 6 | 11 | 18 | 0 | 1 | 0 | 4 | 0 | 4 | 6 |
| 4 | 4 | 38 | 10 | 8 | 14 | 24 | 0 | 4 | 0 | 6 | 0 | 6 | 6 |
| 4 | 5 | 47 | 12 | 10 | 17 | 30 | 0 | 6 | 1 | 6 | 0 | 7 | 6 |
| 4 | 6 | 54 | 12 | 12 | 18 | 36 | 0 | 9 | 0 | 3 | 0 | 3 | 0 |
| 5 | 3 | 36 | 12 | 6 | 15 | 36 | 0 | 3 | 0 | 12 | 0 | 12 | 12 |
| 5 | 4 | 47 | 15 | 8 | 19 | 47 | 0 | 3 | 0 | 12 | 0 | 12 | 13 |
| 5 | 5 | 58 | 18 | 10 | 23 | 60 | 0 | 6 | 1 | 12 | 0 | 13 | 12 |
| 6 | 3 | 40 | 13 | 5 | 15 | 40 | 1 | 0 | 0 | 16 | 6 | 22 | 25 |
| 6 | 4 | 54 | 18 | 8 | 22 | 77 | 0 | 0 | 0 | 9 | 0 | 9 | 13 |
| 7 | 3 | 49 | 19 | 6 | 21 | 70 | 1 | 3 | 0 | 37 | 7 | 44 | 44 |
| 8 | 3 | 55 | 22 | 6 | 24 | 106 | 1 | 3 | 0 | 40 | 8 | 48 | 48 |
| 9 | 3 | 63 | 27 | 6 | 29 | 148 | 1 | 3 | 0 | 59 | 9 | 68 | 68 |
| 12 | 3 | 80 | 35 | 6 | 36 | 270 | 2 | 0 | 0 | 88 | 24 | 112 | 115 |

Dazu sechs Schnitte von Formaten mit kleinster Dimension 2 an der inneren Dimension 3 (⟨5,3,2⟩, ⟨6,3,2⟩, ⟨8,3,2⟩ aus Hopcroft und Kerr, ⟨13,3,2⟩, ⟨16,3,2⟩, ⟨25,3,2⟩ aus den Pappus-Verfahren): s = 0, (n−1)e − h = 12, 21, 42, 132, 207, 544, und Δ = 0, 0, 0, 6, 7, 12.

**Lage ⟨2,3,m⟩** (h = 0, λ = 0 überall):

| m | Länge | Herkunft | e | l | s | p_* | dim D₁ | σ_R | υ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 15 | Katalog | 0 | 3 | 3 | 3 | 0 | 3 | 0 |
| 5 | 25 | Hopcroft–Kerr | 0 | 5 | 5 | 5 | 0 | 5 | 0 |
| 6 | 30 | Hopcroft–Kerr | 0 | 6 | 6 | 6 | 0 | 6 | 0 |
| 8 | 40 | Hopcroft–Kerr | 0 | 8 | 8 | 8 | 0 | 9 | 1 |
| 13 | 64 | Pappus | −1 | 12 | 14 | 12 | 2 | 14 | 0 |
| 16 | 79 | Pappus | −1 | 15 | 17 | 15 | 2 | 17 | 0 |
| 25 | 123 | Pappus | −2 | 23 | 27 | 23 | 4 | 27 | 0 |

**Gegenprobe bei innerer Dimension 2** (`--inner 2`): ⟨3,2,5⟩ Länge 25, ⟨4,2,4⟩ Länge 26 und ⟨3,2,16⟩ Länge 79 geben ρ, l, h, s, p_* wie `kernel_ledger.py` (Grundfragen §2.3), und in allen fünf Lagen ist σ_R = m + l.

## 7. Einordnung in die Literatur

Alles in diesem Abschnitt ist **übernommen** und von mir nicht geprüft. Die Fundstelle im Repo steht dabei.

Untere Schranken:

- Bläser 1999: R(⟨k,l,m⟩) ≥ kl + lm + k − l + m − 3 (`lit/WACHE.md` Z. 98, dort nach Yang zitiert). Eigene Einsetzung für ⟨3,m,3⟩: 5m + 3. Die Voraussetzungen der Formel habe ich nicht nachgelesen.
- Stapleton, Zenodo 24732045 (01.12.2026): Titel „Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds: R_K(<3,3,m>) >= 6m + 1 and R_K(<n,l,m>) >= (n+l)m + n - 2“, Satz B „for all n >= 4, l >= 3, n-1 <= (l-1)m“ (`lit/WACHE.md` Z. 1439). Das sind die Zahlen und die Nebenbedingung aus §2.5 und §2.6. Ich vermute deshalb denselben Schnitt dahinter, kann es aber nicht belegen. Der Eintrag beansprucht jeden Körper; meine Herleitung für n = 3 deckt nur Charakteristik 0 oder groß.
- Peng und Wu, Zenodo 24979807 (08.12.2026): R(⟨3,3,4⟩) ≥ 26, R(⟨3,4,4⟩) ≥ 32, R(⟨4,4,4⟩) ≥ 37 über jedem Körper (`lit/WACHE.md` Z. 1741). Für m = 4 liegt das über 6m + 1 = 25 und über (n+3)m + n − 2 = 30.
- ⟨3,3,3⟩: R_K ≥ 21 über jedem Körper (Ivanov, Palomar-Eintrag, `lit/WACHE-2026-11-26-S5.md` Z. 135); über 𝔽₂ ≥ 21 (Wang, arXiv:2609.06725; Qiushi, arXiv:2609.18722), ≥ 22 (Rudich und Rousseau, arXiv:2610.01639, in Lean), = 23 (Tomar, arXiv:2610.11823) (`lit/WACHE.md` Z. 112 bis 114, `erkundung/s7-05-literatur.md` Z. 23). 6m + 1 gibt hier nur 19.
- Über 𝔽₂: R(⟨3,3,m⟩) ≥ ⌈91m/16⌉ (Wang, nach `erkundung/literatur/chatgpt-wache-spektralschranke.md` Z. 65). Das liegt unter 6m.

Für kleine m sind die spezialisierten Methoden dem Schnitt also voraus. Eine Steigung über 6 für ⟨3,3,m⟩ habe ich in den durchsuchten Dateien nicht gefunden. Eine eigene Literatursuche habe ich nicht gemacht.

Obere Schranken: Katalogwerte wie in §5. Der Katalog führt für 2x3xm nur 5m; die Obergrenzen des Projekts für ⟨3,2,m⟩ (Landkarte Z. 180) stehen dort nicht.

## 8. Behauptungen zum gezielten Prüfen

Jede Zeile ist so gefasst, dass ein Gegenleser sie einzeln bestätigen oder widerlegen kann.

1. (E1) bis (E3) und dim Q = m + e bei r = (n+k)m + e (§2.1).
2. (SN) mit der Ein-Zeilen-Herleitung aus (E1), (E3) und einer Ableitung (§2.2).
3. Die Identität a(x′) ⊙ gⁱ_ζ = Σ_c a(x_c) ⊙ κ_c mit κ_c ∈ 𝒦, und daraus dim A𝒦 ≥ r − σ_R (§2.3).
4. dim A𝒦 = (k−1)m + n(m+e) − h − η₁ − η₂ mit η₁, η₂ ≥ 0 (§2.3).
5. 0 ≤ σ_R ≤ m + l/(k−1), mit Gleichheit σ_R = m + l bei k = 2 (§2.3).
6. Lemma 12 für n = 3 in der Form dim D₁ ≥ s − (2h − l) mit h = (k−1)m − s (§2.2).
7. (AS) mit U statt Y; der Schritt, der beide Ableitungsrichtungen braucht (§2.2).
8. n = 3, k = 3: e ≥ 0 ohne Voraussetzung an den Körper, e ≥ 1 in Charakteristik 0 oder groß (§2.5).
9. n ≥ 4, k ≥ 3, (k−1)m ≥ n − 1: e ≥ n − 2, gegeben die Formel (4) und ρ ≥ n − 1 (§2.6).
10. R(⟨n,3,m⟩) ≥ R(⟨n,2,m⟩) + m bei gleichem Überschuss (§3).
11. Die Rechnungen: 38 Schnitte bei innerer Dimension 3, 5 bei innerer Dimension 2, mit den Zahlen aus §6.

Am ehesten falsch sein kann nach meiner Einschätzung Punkt 4 (die Wohldefiniertheit der beiden Surjektionen bei u ≠ 1) und Punkt 8 (der Übergang von D₁ = D zu einem Widerspruch in kleiner Charakteristik, den ich nicht behaupte). Die Punkte 3 bis 5 sind an allen 43 Schnitten numerisch erfüllt, Punkt 3 mehrfach mit Gleichheit.

## 9. Rechnungen

Programme: `erkundung/innere-dimension-drei-programme/schnitt.py` und `summe.py`, Aufrufe und Eingaben in `LIESMICH.md` dort. Python 3.13.18, numpy 2.5.3, ein Kern.

- Block 1: erste Fassung von `schnitt.py` auf allen Eingaben, etwa zwei Minuten.
- Block 2: dieselben Eingaben mit der Zusatzspalte `yD`, etwa zwei Minuten; dazu `summe.py` auf drei Verfahren und auf sechs triviale Zerlegungen, zusammen wenige Sekunden. Die Zahlen in §6 stammen aus Block 2 und stimmen mit Block 1 überein.
- Block 3: nicht gebraucht.

Das Programm prüft für jede Lage die Zerlegungsgleichung, die Surjektivität von W, (E1) bis (E3) an einem zufälligen Punkt, Δ ≥ 0, η₁ ≥ 0, η₂ ≥ 0, λ ≥ 0, σ_R ≤ m + l/(k−1) und υ = Δ + η₁ + η₂. Alle 43 Zeilen enden mit `ok`, ebenso die sechs Zeilen der trivialen Zerlegungen; auch diese erfüllen (H). In den Katalogdateien kommt außer rationalen Zahlen nur das Symbol `l` vor; es ist mit 3 belegt.

Die Katalogdateien liegen nicht im Repo, weil ich keine Lizenzangabe des Katalogs gelesen habe (Protokoll 11.3). Die Abrufadressen stehen in `LIESMICH.md`.

## 10. Grenzen und Offenlegung

- Eine Sitzung, keine Subagenten, kein Fremdmodell, keine Gegenlesung. Nichts hiervon ist geprüft.
- Yangs Arbeit und die Beweisfassung habe ich nicht gelesen. „Yangs Gleichung (1)“, „Lemma 11 bis 14“ und „(AS)“ meinen die Fassungen der in §0 genannten Projektdateien.
- Die Herleitungen in §2 habe ich je einmal ausgeschrieben und an den Beispielen numerisch gegengeprüft. Eine numerische Prüfung an Verfahren zeigt nur, dass die Aussagen dort nicht verletzt sind.
- Den Zenodo-Eintrag 24732045 konnte ich nicht lesen. Ob er (1′), σ_R oder (H) enthält, weiß ich nicht.
- Die Zuordnung der Katalogverfahren zu Autoren habe ich nicht in den Bericht übernommen, weil ich sie nicht geprüft habe.
- Kleine Charakteristik, Frobenius-Abstieg, Zweikernaussagen, quadratische Relationen, die Prüfsteine aus Abschnitt C des Registers, Produktschranken und zweite Schnitte sind nicht untersucht.
- In das Projektgedächtnis habe ich nichts geschrieben. Eingeblendet war mir daraus nichts.
- Geändert sind nur diese Datei und der Ordner `erkundung/innere-dimension-drei-programme/`.

## 11. Empfehlung

Ein eigener Strang lohnt, aber nur ein kleiner und mit harter Abbruchregel.

Dafür spricht: Der Schnitt geht ohne Verlust über, die Bruchstelle ist eine einzige Zahl, und die Buchführung trifft die beiden besten Katalogsteigungen genau (20/3 und 9), wenn man (H) hinzunimmt. Dagegen spricht: Die Schranken, die ohne (H) folgen, stehen schon im Titel eines fremden Eintrags, und zwischen 6m + 1 und 20m/3 liegt eine Lücke von zehn Prozent, viel mehr als bei ⟨3,2,m⟩. Für die laufenden Fronten bringt der Strang nichts.

**Vorab, billig:** Die Literaturwache liest Zenodo 24732045 und stellt fest, ob dort (1′), σ_R oder eine Ungleichung wie (H) steht. Steht (H) dort schon, entfällt der Strang.

**Erste Frage:** Gilt für jede Zerlegung von ⟨3,3,m⟩ der Länge 6m + e am generischen Punktschnitt 2e ≥ 2m − s? Gleichwertig: σ_R − m ≤ Δ + η₁ + η₂, oder dim A𝒦 + η₁ + η₂ ≥ r − m. Die Frage hat zwei mögliche Antworten, und beide sind verwertbar: eine Herleitung, oder ein Modell, das (E1) bis (E3), (SN), (N) und (AS) erfüllt und (H) verletzt. Bei n = 2 ist ein solches Modell sogar eine echte Zerlegung, nämlich jedes Pappus-Verfahren. Deshalb halte ich (H) für n = 3 nicht für sicher.

**An wen:** zuerst Opus mit der Gegenlesung der Punkte 3 bis 6 aus §8 (kurz, reine lineare Algebra). Danach ChatGPT mit der ersten Frage, im Stil der Moonshots: Herleitung versuchen, bei Scheitern das kleinste verletzende Modell angeben. Kein Lean.

**Abbruchregel:** Ein Lauf Gegenlesung, ein Lauf zur ersten Frage. Fällt in der Gegenlesung einer der Punkte 3 bis 5, endet der Strang mit einer Zeile im Register. Liefert der zweite Lauf weder eine Herleitung noch ein Modell, bleibt (H) als offene Zeile im Register stehen und der Strang endet. Liefert er ein Modell, ist die Bruchstelle belegt und der Strang endet ebenfalls. Nur bei einer Herleitung von (H) lohnt der nächste Schritt: die Frage, was die Rückkehr bei 3s > 2m erzwingt, also das Gegenstück zu dem Weg von 24/5 zu 165/34.
