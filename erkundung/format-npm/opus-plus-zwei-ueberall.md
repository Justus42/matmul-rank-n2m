Außerhalb der Stufen, ungeprüft, kein Status.

# Plus zwei überall: Lückenkarte, Neuheitskarte, Schwellenrand

Auftrag: `erkundung/format-npm/auftrag-opus-plus-zwei-ueberall.md`. Autor: Opus (Claude Code, Sitzung vom 17.12.2026).

**Lesestand.** Der Auftrag kam mit Commit `4e9ed919540e966c75528d95c1322105febce76f` („Aufträge zu plus zwei, Delta positiv und A zehn; Ablage Delta zwei“) in das Repo und erreichte `main` mit dem Merge `d371877` (Pull Request #1471). Das ist der erste Commit auf `main`, der den Auftrag enthält, und zugleich der Stand, auf dem dieser Bericht beruht. (hergeleitet)

**Gelesen.** `CLAUDE.md`; `PROTOKOLL.md` §§ 1–5 und 11; `STATUS.md` (Eintrag B-044); der Auftrag; `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), `chatgpt-stapleton-plus-zwei.md` (S2), `antigravity-stapleton-potential.md`, `sol-drittlesung-stapleton-plus-zwei.md`, `opus-gegenlesung-stapleton-kdg.md`, dazu die Köpfe der übrigen Dateien zu plus zwei in `erkundung/format-npm/`; `versuche/V-NPM-kneser-rest-gross-j.md` und die übrigen Dateien in `versuche/` zu ⟨n,p,m⟩ mit p ≥ 3; `lit/WACHE.md`, Eintrag vom 17.12.2026. Von außen nur Mirandola–Zémor, arXiv:1501.06419v2 (PDF, SHA-256 `217fc7cb38604fc372ce96acf59101008c2eb7c8558e5e43a246e026fd437566`), um die Voraussetzungen ihres Vosper-Analogons nachzusehen. Ungeprüfte Dateien unter `erkundung/` habe ich als Werkzeugkasten benutzt, nicht als gegeben. (hergeleitet)

**Verbrauch.** Ein Rechenblock (12:34 bis 12:46 UTC). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. (hergeleitet)

**Schreibweise.** Ziel ist T(n,p,m) := (n+p)m + n ≤ R_K(⟨n,p,m⟩) über jedem Körper K, für alle 4 ≤ n ≤ m und p ≥ 3. „Bestand“ heißt: B-044 Satz 2 ((n+p)m + n − 1, im Repo geprüft), S2 §4, (KD) und (K-DG) aus `antigravity-stapleton-potential.md` §2.1 mit den Reparaturen aus `opus-gegenlesung-stapleton-kdg.md` und `sol-drittlesung-stapleton-plus-zwei.md`, sowie ⟨4,4,5⟩ ≥ 44. Außer B-044 ist der Bestand ungeprüft. Die Abdeckung unten sagt deshalb nur, welche Formate eine vorhandene Herleitung erreicht, nicht, dass diese stimmt. d = n − 1, a = p − 1. (hergeleitet)

## Ergebnis

1. Alle Lücken liegen in der Orientierung 3 ≤ p ≤ n ≤ m. Es sind fünf Bereiche: drei kleine Streifen (n = 4, 5, 6 mit p = 3 bzw. n = p = 4) und ein Schwellenrand n ≤ m < m₀(n,p) für 3 ≤ p ≤ ⌊(n−1)/2⌋ + 1, der bei p = 3 ab n = 7 und bei p ≥ 4 erst ab großem n nicht leer ist. (hergeleitet)
2. Über jedem Körper gibt die Literatur T nur im Bläser-Band und bei Peng–Wu. In den Bereichen des Bestands ist T meist neu; Ausnahmen sind das Bläser-Band (ab p = 8) und, nur in Charakteristik 0, die Landsberg-Familie. (hergeleitet, Rechnung)
3. Schritt 2: Ich habe den Schwellenrand gewählt. Er schließt sich mit den vorhandenen Werkzeugen nicht. Abbruch nach der Abbruchregel. Restprofil: (u, q, l, s) = (0, 0, d, 0), k = am, ρ = d, δ im Bereich unten; ab da versagt der quadratische Preis, weil er nur auf dem vollen Rückkehrkern (s > 0) wirkt. Ein Teillemma (Q-H) schließt mit Grenzen Teile des Rands für p ≥ 4, reicht aber nicht, siehe „Gescheiterter Ansatz“. (hergeleitet, offen)

## 1. Lückenkarte

**Umorientierung.** R ist unter Permutation der drei Dimensionen invariant. Ist p > n, so deckt B-044 das Format in einer anderen Orientierung. Bei n < p ≤ m liefert Satz 2 in der Orientierung (n', p', m') = (p, n, m) den Wert (p+n)m + p − 1 = T + (p − 1 − n) ≥ T. Bei p > m liefert er in der Orientierung (m, n, p) den Wert (m+n)p + m − 1 = T + n(p − m) + (m − n) − 1 ≥ T + m − 1 > T. Also liegen alle Lücken bei 3 ≤ p ≤ n ≤ m. Das Skript prüft dies bis 60 für alle p ≥ 3. (hergeleitet; B-044 übernommen aus `STATUS.md`)

**Lückentabelle.** m₀ wie in `antigravity-stapleton-potential.md` §2.1 (mit Reparatur nach `opus-gegenlesung-stapleton-kdg.md`):
m₀(n,3) = ⌊(d + (d−1)(⌊d/2⌋ − 1))/2⌋ + 1 und für p ≥ 4
m₀(n,p) = max(n, ⌊(d + (d−1)·max(0, ⌊d/a⌋ − a + 1))/a⌋ + 1).

| Lücke | Bereich (3 ≤ p ≤ n ≤ m) | Rand, der abgedeckt ist | Abdeckung am Rand (Quelle) |
|---|---|---|---|
| L1 | n = 4, p = 3, m ≥ 5 | m = 4 | Peng–Wu, R(⟨3,4,4⟩) ≥ 32 = T(4,3,4), jeder Körper (übernommen aus `lit/WACHE.md`, 17.12.) |
| L2 | n = p = 4, m ≥ 6 | m = 4, m = 5 | m = 4: Peng–Wu 37 ≥ 36; m = 5: ⟨4,4,5⟩ ≥ 44 (Bestand, `antigravity-stapleton-potential.md`, gegengelesen) |
| L3 | n = 5, p = 3, m ≥ 5 | p = 4, 5 | (KD) ab p ≥ ⌊(n−1)/2⌋ + 2 = 4 |
| L4 | n = 6, p = 3, m ≥ 6 | p ≥ 4 | (KD) ab p ≥ 4; (K-DG) erst ab n ≥ 7 für p = 3 |
| L5 | n ≥ 7, p = 3, n ≤ m < m₀(n,3) | m ≥ m₀(n,3); p ≥ ⌊(n−1)/2⌋ + 2 | (K-DG) p = 3; (KD) |
| L6 | n ≥ 7, 4 ≤ p ≤ ⌊(n−1)/2⌋ + 1, n ≤ m < m₀(n,p) | m ≥ m₀(n,p); p ≥ ⌊(n−1)/2⌋ + 2 | (K-DG) p ≥ 4; (KD) |

(hergeleitet; Abdeckung durch Bestand und Literatur übernommen aus den genannten Quellen)

**Größe von L5 und L6.** L5 ist für jedes n ≥ 7 nicht leer: m₀(n,3) = 9, 10, 15, 17, 24, 26, 34, 37, 47 für n = 7, …, 15; die Länge wächst etwa wie n²/8. L6 ist genau dann für ein (n,p) nicht leer, wenn m₀(n,p) > n. Das tritt zuerst ein bei p = 4 ab n = 16 (m₀ = 20, 21, 22, 29, 31, 33 für n = 16, …, 21), p = 5 ab n = 29, p = 6 ab n = 46, p = 7 ab n = 67, p = 8 ab n = 92. Für festes p ≥ 4 ist L6 also leer für 7 ≤ n < n_p und danach nicht leer. (hergeleitet, Rechnung)

**Was die Literatur in den Lücken nicht liefert.** Über jedem Körper erreicht die Literatur einschließlich Substitution T in der Orientierung p ≤ n ≤ m genau dann, wenn ⌈3p²/2 − 3p⌉ ≥ pm + n (Bläser 1999 quadratisch mit Substitution, das Band aus `lit/WACHE.md` Zeile „Bläser 1999 quadratisch + Substitution“) oder (n,p,m) ∈ {(4,3,4), (4,4,4)} (Peng–Wu). Das Band erfüllt m ≤ (3p − 6)/2 − n/p < 3p/2 und p ≥ 8 und liegt deshalb nie in L1 bis L6: dort ist p ≤ (n+1)/2 ≤ (m+1)/2. Die Substitution R(⟨u,v,w⟩) ≥ R(⟨u−1,v,w⟩) + max(v,w) (Tomar Lemma 3.3, Stapleton „ChainStep“, nach `lit/WACHE.md`) schließt aus Bestand und Literatur zusammen keine Lücke; sie erhält T nur bei Schritten in p-Richtung, und dort ist der Ausgangspunkt (p−1) selbst Lücke oder kleiner. Bläser 1999 rechteckig (Körperangabe in den Quellen uneinig) und Stapletons Theoreme A und B ändern nichts in p ≤ n. (hergeleitet, Rechnung; Formeln übernommen aus `lit/WACHE.md`)

**Grenzprüfung durch Skript.** Das Skript (Python, nur im Arbeitsverzeichnis der Sitzung, nicht abgelegt, weil der Auftrag nur diese Datei erlaubt) berechnet für jedes Tripel 4 ≤ n ≤ m, p ≥ 3 den besten Bestandswert über alle sechs Orientierungen und die Literaturhülle über jedem Körper (Abflachung, Bläser rechteckig, Bläser 2003, Yang Thm 1/2, Shitov, Bläser quadratisch, ⟨2,2,2⟩ = 7, Ivanov ⟨3,3,3⟩ ≥ 21, Peng–Wu; Substitution als Hülle) und vergleicht „nicht abgedeckt“ mit der Formel der Tabelle. Ergebnisse:

- Alle Dimensionen bis 40 und bis 60: 0 Abweichungen. Zahl der Lückentripel bis 60: L1 56, L2 55, L3 56, L4 55, L5 1144, L6 1238.
- Bestand plus Literatur plus Substitution als gemeinsame Hülle: schließt kein Lückentripel.
- Mit Stapletons Theoremen A und B in der Hülle und ohne Bläser rechteckig: dieselbe Lückenmenge.
- p ≤ n ≤ 60, m ≤ 600, Abdeckung durch Bestand, Bläser-Band oder Peng–Wu: 0 Abweichungen, kein Bandpunkt in einer Lücke.
- Bis 60: Literatur über jedem Körper ≥ T in p ≤ n ≤ m genau im Band oder bei (4,3,4), (4,4,4); 0 Abweichungen.

Kernfunktion der Lückenformel:

```python
def gap_formula(n, p, m):
    if p > n: return None
    if n == 4 and p == 3 and m >= 5: return "L1"
    if n == 4 and p == 4 and m >= 6: return "L2"
    if n == 5 and p == 3: return "L3"
    if n == 6 and p == 3: return "L4"
    if n >= 7 and p == 3 and m < m0(n, 3): return "L5"
    if n >= 7 and 4 <= p <= (n - 1) // 2 + 1 and m < m0(n, p): return "L6"
    return None
```

(hergeleitet, Rechnung)

## 2. Neuheitskarte

**Maßstab.** Für jedes Tripel im abgedeckten Bereich vergleiche ich T mit der besten Literaturschranke über jedem Körper (Hülle wie oben) und, getrennt, mit der Hülle, die Landsberg 2014 Thm 1.1 und Landsberg–Ottaviani hinzunimmt (über ℂ, also über Körpern der Charakteristik 0). Formeln und Lesestatus übernommen aus `lit/WACHE.md`, Eintrag 17.12.2026. Gezählt bis Dimension 60. (hergeleitet, Rechnung)

| Bereich (Quelle von T) | neu über jedem Körper | Literatur = T | Literatur > T | nur in Char. 0 ≥ T | Beispiele |
|---|---|---|---|---|---|
| ⟨4,4,5⟩ (Bestand) | 1 | 0 | 0 | 0 | 44; Literatur über jedem Körper 41, über 𝔽₂ 43 (Wu–Peng mit Substitution) |
| (KD), m ≥ n ≥ 5, ⌊(n−1)/2⌋ + 2 ≤ p ≤ n, soweit nicht S2 | 1218 | 0 | 0 | 378 | erstes Char.-0-Tripel (13,8,13) |
| (K-DG), p = 3, n ≥ 7, m ≥ m₀ | 341 | 0 | 0 | 0 | (7,3,9): T = 97, Literatur 94 |
| (K-DG), p ≥ 4, m ≥ m₀, soweit nicht (KD) | 9409 | 0 | 0 | 3591 | erstes Char.-0-Tripel (15,8,15) |
| S2 §4 (n ≥ 6, ⌊(n−1)/2⌋ + 3 ≤ p ≤ n; n = p = 5) | 7913 | 18 | 3078 | 5609 | gleich: (8,8,8) 136, (10,10,11) 230, (12,12,14) 348, (14,14,17) 490; Char. 0 zuerst (9,8,9), (9,9,10) |
| nur Literatur | – | 1 | 1 | – | (4,3,4): 32 = 32; (4,4,4): 37 > 36 (Peng–Wu) |
| p > n (B-044 umorientiert) | 1830 | 1188 | 58222 | 472 | Neuheit dort ist Sache von B-044, nicht dieser Linie |

(hergeleitet, Rechnung; Literaturwerte übernommen aus `lit/WACHE.md`)

**Lesart.** In den Zeilen „Literatur = T“ und „Literatur > T“ wäre ein Beweis von T über jedem Körper nicht neu; alle diese Tripel liegen im Bläser-Band (kleinste Dimension mindestens 8) oder sind die beiden Peng–Wu-Formate. In der Spalte „nur in Char. 0“ ist T über Körpern der Charakteristik 0 aus Landsberg 2014 bzw. Landsberg–Ottaviani bekannt, über Körpern positiver Charakteristik nach diesem Abgleich nicht. Überall sonst fand der Abgleich keine gleich starke Schranke; das ist nur so vollständig wie die Literaturliste der Wache. (hergeleitet; Literaturliste übernommen aus `lit/WACHE.md`)

## 3. Schritt 2: Schwellenrand

**Wahl.** Ich wähle den Schwellenrand L5/L6, weil dort die Profilaufzählung fast alles ausschließt und jedes verbleibende Profil dieselbe einfache Gestalt hat (u = q = 0, l = d, s = 0), sodass ein einziges zusätzliches Argument den ganzen Rand gleichmäßig schließen könnte. Die kleinen Streifen L1 bis L4 haben dagegen viele Restprofile verschiedener Gestalt (⟨4,4,6⟩ 18, ⟨6,3,6⟩ 4) und fallen außerhalb der Gültigkeit von (KD) und (K-P+). (hergeleitet)

**Profilaufzählung.** Ich habe die ganzzahligen Profile nach den Rohfiltern von `opus-gegenlesung-stapleton-kdg.md` §7 aufgezählt: (12)/(12+) mit h im Bereich [⌈(d−1)ρ + δ + (d−2)q/2⌉, min(dl, C(d,2)k, ⌊(ade + l)/a⌋)], (10), (Q-out), die Schur-Bedingung, der Bereich von w, (7), (DG) und (K-DG) mit σ_w. Ergebnisse (Profil als (u, q, l, k, s, δ, h, w, σ_w)):

- ⟨7,3,7⟩: genau eins, (0, 0, 6, 14, 0, 2, 32, −1, 3), j = 6.
- ⟨7,3,8⟩: genau eins, (0, 0, 6, 16, 0, 2, 32, −1, 3), j = 7.
- ⟨8,3,8⟩: genau eins, (0, 0, 7, 16, 0, 2, 44, −1, 4). ⟨8,3,9⟩: eins.
- ⟨9,3,9⟩: vier, δ ∈ {2, 3}. ⟨9,3,14⟩: eins, δ = 3.
- ⟨7,3,9⟩, ⟨8,3,10⟩, ⟨5,4,5⟩: keins (abgedeckt, zur Kontrolle).
- Zum Vergleich ⟨6,3,6⟩ (L4): vier Profile mit q = 5, l = 10, k ∈ {10, 11, 12}, δ = 2 bzw. q = 6, l = 11, k = 9, δ = 1, jeweils w = 5 = d, σ_w = 0, h = 30.

(hergeleitet, Rechnung; Filter übernommen aus S1, S2, `antigravity-stapleton-potential.md`, `opus-gegenlesung-stapleton-kdg.md`)

**Gestalt des Rands, analytisch.** Im Rand (n ≥ 7, p ≤ ⌊(n−1)/2⌋ + 1, m < m₀) gilt:

1. s > 0 ist durch (Q-out) und (10) ausgeschlossen, also s = 0 und k = am.
2. (K-P+) δ + (d − 2 − 1/a)u + ((d−4)/2 − 1/a)q ≤ d/a − a + 1 erzwingt u = 0 und q = 0: bei a = 2 bleibt q ≤ (d−6)/(d−5) < 1, bei a ≥ 3 bleibt q ≤ (2d − 30)/(3d − 14) < 1 (Wert bei a = 3, für größere a kleiner), und der u-Koeffizient ist größer als die rechte Seite. Dabei geht δ ≥ a ein, das aus (1) mit m ≥ d + 1 folgt. Also ρ = l = d.
3. Aus (1) k ≤ ρ + (d−1)δ folgt δ ≥ ⌈(am − d)/(d − 1)⌉; aus (K-P+) δ ≤ δ_max mit δ_max = ⌊d/a⌋ − a + 1 für a ≥ 3 und ⌊d/2⌋ − 1 für a = 2. m < m₀ ist genau die Bedingung, dass dieser Bereich nicht leer ist.
4. (K-DG) mit Δ ≥ 0 gibt σ_w ≥ d − l/a = d − d/a.

Das Skript bestätigt, dass die aufgezählten δ für (n,p) ∈ {(7,3), (9,3), (11,3), (16,4), (19,4)} und alle m im Rand im analytischen Bereich liegen. (hergeleitet; (K-P+), (K-DG) übernommen aus `antigravity-stapleton-potential.md` §2.1)

**Warum die Werkzeuge hier enden.** Im Restprofil ist dim P = k + s + l = am + d, und B·𝒜 ist ein kritisches Paar: dim 𝒜B = dim 𝒜 + dim B − 1 im Sinn von Mirandola–Zémor. Die Werkzeuge verhalten sich so:

- (Q-out), (Q-inner) und (HK+) brauchen s > 0 bzw. einen nichtleeren Rückkehrkern D_R, hier ist D_R = 0.
- (10) braucht s ≥ 2.
- (DG) und (K-DG) sind durch σ_w ≥ d − d/a erfüllt.
- (12+) ist bei u = q = 0 mit δ ≤ δ_max erfüllt.
- Das Vosper-Analogon (Mirandola–Zémor Thm 4.2), das kritische Paare beschreibt, setzt MDS-Codes voraus. Das habe ich im Original nachgesehen. Hier gibt es keine solche Annahme.

(hergeleitet; Mirandola–Zémor übernommen aus arXiv:1501.06419v2)

**Abbruch.** Der gewählte Schwellenrand schließt sich nicht. Nach der Abbruchregel beginne ich keine zweite Lücke. (hergeleitet)

**Restprofil.** (u, q, l, s) = (0, 0, d, 0), ρ = d, k = am, ⌈(am − d)/(d − 1)⌉ ≤ δ ≤ δ_max, σ_w ≥ d − d/a. Kleinste Beispiele: ⟨7,3,7⟩ und ⟨7,3,8⟩ mit (ρ, δ, q, k, h, w, σ_w) = (6, 2, 0, 14 bzw. 16, 32, −1, 3). (hergeleitet)

**Versagender Schritt.** Der quadratische Preis Q_n = C(d+2, 2) wirkt nur auf dem vollen Rückkehrkern D_R = {η : 𝒜B(η) ⊂ B}, und im Restprofil ist D_R = 0. Auf einem Teilkern N_H (Rückkehr nur für q_h, h ∈ H) bekomme ich den Preis nur für Sym²H, nicht für das Produkt X·H. Für die Kreuzterme fehlt die Injektivität, siehe unten. (offen)

## 4. Gescheiterter Ansatz: Preis auf einem Teilkern (Q-H)

Nach Regel 7 von `CLAUDE.md` gehört ein gescheiterter Ansatz nach `versuche/`. Der Auftrag erlaubt aber nur diese Datei, deshalb steht er hier. (hergeleitet)

**Lemma (Q-H).** Normalform S1, q_x = A_x/u_norm. Sei H ⊂ X ein F-Teilraum mit x₀ ∈ H, dim H = d' = d + 1 − c, und sei N_H := {η ∈ U' : q_h B(η) ∈ B für alle h ∈ H} ≠ 0. Dann gilt

  dim 𝒜_H² B(N_H) ≥ dim N_H − 1 + C(d'+1, 2), mit 𝒜_H = q_H,

und wegen 𝒜_H B(N_H) ⊂ B ist 𝒜_H² B(N_H) ⊂ 𝒜B = P, also k + s + l = dim P ≥ dim N_H − 1 + C(d+2−c, 2) (dim P = k + s + l wie in S2 bei (Q-out)). Für H = X ist N_X = D_R, und das Lemma ist (Q-sub)/(Q-out). (hergeleitet, Beweisskizze unten)

**Beweisskizze.** Für η ∈ N_H \ {0} definiert q_h B_η = B_{E_η h} eine lineare Abbildung E_η: H → U. Sie ist injektiv, wie die Rückkehrabbildung in S1. Die Ableitungsidentität aus S1 §5.1 (9), mit ∂/∂z_i und den Brent-Gleichungen W(A_x B_ζ) = 0, W(A_x D_y) = x ⊗ y, W(α(x e_iᵀ) B_ζ) = x ⊗ π_i ζ, lautet für x, x' ∈ H

  W((∂_i μ_η) A_x A_{x'}) = −x' ⊗ π_i E_η x − x ⊗ π_i E_η x'.   (9_H)

Der zusätzliche Term W(A_{∂x} B_{E_η x'}) ist null, weil er die Form W(A·B) hat; K-Rationalität von H wird nicht gebraucht. Aus (9_H) folgt wie in S1 die gewichtete Quadrikeninjektivität auf Sym²H. Charakteristik 2 wird wie in S1 behandelt, über die Symmetrisierung in x, x'. Dann folgt die Dimensionsformel mit dem Verkürzungsschritt aus S2 (Q-sub). (hergeleitet, ungeprüft)

**Anwendung auf den Rand.** Mit N = ker f₁ und H = span(x₀, x₁, x_j : j ∈ J), |J| = d − 1 − c, gilt dim N ≥ k − ρ, und jedes x_j kostet höchstens δ Bedingungen, weil f_j(N) ⊂ Σ_{i≥2} f_i(N). Also

  dim N_H ≥ g(c) := (am − d) − (d − 1 − c)δ.

Ein Widerspruch entsteht, wenn g(c) ≥ 1 und am + d < g(c) − 1 + C(d+2−c, 2), also C(d+2−c, 2) > 2d + 1 + (d−1−c)δ, für ein c ∈ [1, d−1]. (hergeleitet)

**Reichweite (Rechnung, konservativ über den ganzen analytischen δ-Bereich, n ≤ 120).**

- p = 4: schließt den Rand für n ∈ {16, 17, 18}; erstes überlebendes Tripel (19,4,19) mit δ = 4.
- p = 5: schließt n = 29 bis 40 und n = 42; erstes überlebendes Tripel (41,5,41) mit δ = 7.
- p = 6: schließt 33 Werte von n zwischen 46 und 80, mit Lücken.
- p = 7: schließt n = 67 bis 120 vollständig.
- p = 8: schließt n = 92 bis 120 vollständig.
- p = 3: schließt nur einzelne m: n = 8, m = 9; n = 9, m = 14; n = 10, m = 16; n = 11, m ∈ {22, 23}; n = 12, m ∈ {24, 25}; n = 13, m ∈ {32, 33}; n = 14, m = 32 bis 36. Offen bleiben unter anderem ⟨7,3,7⟩, ⟨7,3,8⟩, ⟨8,3,8⟩ und ⟨9,3,m⟩ mit 9 ≤ m ≤ 13.
- Überlebende (n, m, δ)-Fälle: p = 3: 1960711 von 2906670; p = 4: 290146 von 709065; p = 5: 46914 von 216102; p = 6: 3771 von 66278.

Bei ⟨7,3,8⟩ fehlt genau 1: bei c = 1 ist g = 2 und g − 1 + C(7,2) = 22 = am + d, also 𝒜_H²B(N_H) = P, kein Widerspruch. Das Lemma schließt den gewählten Rand also nur zum Teil. Es ist selbst ungeprüft. Den Teilerfolg werte ich nicht als Schließung. (hergeleitet, Rechnung)

**Woran es scheitert.** Mit dem Preis auf X·H statt Sym²H, also C(d+2, 2) − C(c+1, 2), wäre jedes Randprofil bis n = 120 ausgeschlossen. Die Rechnung findet für alle p ≤ 8 keinen überlebenden Fall. Dafür bräuchte man die Injektivität von X ⊗ H → 𝒜𝒜_H B(η). Für x ∉ H haben die Kreuzterme Γ_i(h, x) = W((α_t(h e_iᵀ)) ⊙ q_x B_η) aber keine Brent-Bedeutung, weil q_x B_η nicht in B liegt. Das Testen gegen D^∨ gibt nur Teilinformation. Diesen Schritt habe ich nicht herleiten können. (offen)

**Andere geprüfte Auswege.** Kneser-artige Stabilisatoren (Δ > 0) helfen im Rand nicht: (K-DG) ist schon mit Δ = 0 erfüllt. Das Vosper-Analogon braucht MDS. Substitution aus abgedeckten Nachbarn verliert in m- oder n-Richtung (Gewinn p bzw. n statt m) und reicht nicht. Das zeigt die Hülle oben. (hergeleitet)

## 5. Offenlegung

- Ich habe keine Datei außer dieser geändert, auch nicht `versuche/` (siehe § 4). (hergeleitet)
- Statuswörter: Alles hier ist ungeprüft. B-044 ist der einzige übernommene Satz mit Status geprüft. S2, (KD), (K-DG), ⟨4,4,5⟩ ≥ 44, die Abdeckung der Lückenkarte und (Q-H) haben keinen Status. (hergeleitet)
- Aus dem Projektgedächtnis wurde mir nichts zu Prüfurteilen oder Befunden eingeblendet. (hergeleitet)
- Die Skripte liegen nur im Arbeitsverzeichnis der Sitzung und sind nicht abgelegt. Die Kernformel steht in § 1. (hergeleitet)
