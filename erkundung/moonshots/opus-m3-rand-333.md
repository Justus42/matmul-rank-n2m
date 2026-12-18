Außerhalb der Stufen, ungeprüft, kein Status.

| Kernaussage | Belegart | Grenze |
|---|---|---|
| **K1.** Am Rand Δ = 1 ist die Nullrichtung des Ausnahmeblocks konstant, und zwar gleich N. Jeder Linksfaktor im Block verschwindet auf N ⊗ V. Für u = 3 ist H₀ bis auf Basiswechsel eindeutig: Es ist Dots Bidiagonalzeuge. Der auf H₀ projizierte Matrixtensor ist dann die dreifache Polynommultiplikation Σ_v a_v(t) b_v(t) (Grad 1 mal Grad 4). | hergeleitet (kurze Prosa, §2) | ungeprüft; benutzt (P) und die Annullatoraussage aus „Schwelle 28“ §3 |
| **K2.** Für u = 3, 4, 5 gibt es über F_P (P = 2³¹ − 1) bei jedem Kronecker-Typ von H₀ explizite Ausnahmeblöcke. Jeder erfüllt alle modellierten Blockbedingungen zugleich: b = 3, \|I\| = 14 + 2u, dim J_I = 10, S_I = V*⊗U*, Kontraktionsrang 5 in jeder Richtung über \(\bar K\), \|I\| − h_I ≤ 17 und u + dim J_I ≤ 16. | gerechnet (exakt über F_P; die generische Lage von p wird durch zwei Zufallspunkte vertreten) | Alle gefundenen Blöcke haben Linksfaktoren vom X-Rang eins, also feste Stützstellen. |
| **K3.** u = 6 (\|I\| = 26) ist mit Blöcken, deren Linksfaktoren je nur eine Spalte v lesen, unmöglich, denn sie brauchen mindestens 3h_I = 27 Terme. Allgemein ist u = 6 nicht entschieden. | hergeleitet (§4.3) | Kein Ausschluss von u = 6 |
| **K4.** Ein globales Teilmodell mit 92 Termen (u = 3: 20 Blockterme und 72 Terme in 19 gewöhnlichen Klassen) erfüllt zugleich: Brent auf der ganzen konstanten Hülle (dim 25, alle linken Eingaben), Brent auf dem N-Schnitt (linke Eingaben in N ⊗ V), die Trägerbedingungen der Hülle und die Rangbedingungen, die (MM)/(K)/(P) an die konstanten Teile auf allen 19 Klassenebenen und auf allen Ebenen durch N stellen (über \(\bar K\)). Die modellierten Bedingungen widersprechen sich also nicht. **Es wurde kein Hindernis gefunden.** | gerechnet | Kein Verfahren; zu den nicht modellierten Bedingungen siehe §6 |
| **K5.** Was ein Beweis zusätzlich braucht: Brent in den 20 Ausgaberichtungen außerhalb der konstanten Hülle. Für die Links- und Rechtsfaktoren des Modells ist Ω, der Raum der Ausgabeformen, auf denen irgendeine Wahl der Ausgaben Brent erfüllen kann, genau die Hülle. Das Residuum hat Ausgaberang 20. Die Zählungen aus Dots Bericht und aus „Schwelle 16“ sehen diese Richtungen nicht. | gerechnet (Ω, Residuum); Einordnung als Einschätzung | Eine Einschätzung, kein Satz |

# M3: Teilmodell am Rand ⟨3,3,15⟩, Δ = 1

Autor: Claude (Opus, Claude Code). Lesestand: `main` bei 003bef5f72056831e94b6997fe5e2e32d223c33a. Gelesen wurden `erkundung/format-npm/chatgpt-333-unter-16.md` (Dot), `chatgpt-333-schwelle-16.md`, `chatgpt-333-unter-28.md`, `chatgpt-333-schwelle.md`, `chatgpt-333-delta-eins-ausschluss.md` und Ausschnitte aus `fable-delta-positiv.md` (Notation). `versuche/` enthält nichts zu ⟨3,3,m⟩. Es gab zwei Rechenblöcke, zusammen unter einer Minute Rechenzeit. Kein Lean, kein Fremdmodell. Ins Projektgedächtnis wurde nichts geschrieben.

## 1. Bezeichnungen und Randdaten

**übernommen (Quelle).** Sei m = 15 und die Länge 92 = 6m + 2. Am Rand Δ = 1 gelten t = g = 3, j = 22, l = 17, b = 3, k = 5 und 3 ≤ u ≤ 6, h_I = b + u. Die Zerlegung besteht aus einem Ausnahmeblock I mit dim 𝒜_I = 2 und 19 gewöhnlichen Klassen vom Gewicht eins (Dot §1, §3; Fable §6.2). Bezeichnungen: X = K³ (linker Ausgabefaktor), V = K³ und Y = K¹⁵. Ein Term ist ein Tripel (α_i, β_i, C_i) mit α_i ∈ (X⊗V)*, β_i ∈ (V⊗Y)* und C_i ∈ X⊗Y. Für eine Ausgabeform φ sei T_φ(A,B) = φ(AB). Die konstante Hülle H₀ ⊂ (X⊗Y)* des Blocks besteht aus den Formen, die alle C_j mit j ∉ I annullieren. Damit gilt die **Block-Brent-Gleichung**
\[\textstyle\sum_{i\in I}\phi(C_i)\,\alpha_i\otimes\beta_i=T_\phi\qquad(\phi\in H_0).\]
Weiter seien H = {(φ(C_i))_{i∈I} : φ ∈ H₀} ⊂ K^I (roh, konstant), z = a(x₁)/a(x₀) auf I und J_I = {(a(x₀)_i β_i(η))_i : η ∈ T⊗Y} mit T = ker p.

**übernommen (Quelle).** Die benutzten notwendigen Bedingungen:
- (C) H₀ annulliert N ⊗ Y. Der rechte Träger U* hat Dimension 5, und für jedes x ∈ X_{\bar K} ∖ N ist φ ↦ φ(x,·) surjektiv auf U* (Rang 5; (P) in „Schwelle 18“).
- (S) Die rohen β_i, i ∈ I, spannen genau V*⊗U* (Dot §3), also dim J_I = 10.
- (Z) dim(H ∩ z⁻¹H) = b − 1 = 2 (Δ=1-Ausschluss §4). Die Gleichung hängt nicht davon ab, ob H roh oder mit u₀ normiert gelesen wird, denn die Diagonale kommutiert mit z.
- (Bü) \|I\| ≥ dim J_I + dim(H + zH), denn H und zH annullieren J_I. (SN) im Block gibt \|I\| − h_I ≤ m + 2 = 17. Zusammen: 14 + 2u ≤ \|I\| ≤ 20 + u.
- (A) u + dim J_I ≤ m + 1 = 16.
- Gewöhnliche Klasse γ: Linksfaktoren ℓ_γ ⊗ μ_j mit konstanter Form ℓ_γ. Ihr Ausgabedualraum ist eindimensional, φ_γ = ℓ_γ ⊗ ψ_γ, und es gilt die Klassen-Brent-Gleichung Σ_{j∈γ} φ_γ(C_j) α_j⊗β_j = T_{φ_γ}. Keine Ebene E_γ = ker ℓ_γ enthält N (Dot §3).
- (K) auf E_γ und (P) auf Ebenen durch N, jeweils mit Gleichheit 30 = 18 + 6 + 6 bzw. 30 = 19 + 5 + 6. Daraus folgt notwendig, dass die konstanten Teile auf der Ebene genug Rang haben (§5, G2/G3).

## 2. Struktur: konstante Nullrichtung und Polynomform

**hergeleitet.** Nach (C) ist der gemeinsame linke Annullator von H₀ genau N: Ein x ∉ N mit φ(x,·) = 0 für alle φ hätte Kontraktionsrang 0. Nach „Schwelle 28“ §3 annulliert die generische Block-Nullrichtung x(p) alle φ ∈ H₀ auf x(p) ⊗ Y_F. Also liegt x(p) in N_F, und a(n)|_I = 0 für generisches p. Weil α_i(n⊗p) in p linear ist, verschwindet jedes α_i (i ∈ I) auf N ⊗ V. Das verschärft die Bemerkung „die Nullrichtung darf über F liegen“: Am Rand m = 15 ist sie konstant.

**hergeleitet.** H₀ ⊂ (X/N)*⊗U* ist ein Büschel von 5 × h_I-Matrizen, das über \(\bar K\) überall vollen Zeilenrang hat. Nach der Kronecker-Normalform enthält es weder endliche noch unendliche Elementarteiler und keine Blöcke L^T. Blöcke L₀ (Nullspalten) scheiden aus, weil H₀ → (X/N)*⊗U* injektiv ist. Es bleiben Blöcke L_ε mit Σε = 5 und h_I = 5 + (Zahl der Blöcke):
u = 3: (5); u = 4: (1,4), (2,3); u = 5: (1,1,3), (1,2,2); u = 6: (1,1,1,2).
Für u = 3 ist H₀ also bis auf GL(X/N) × GL(U*) × GL(H₀) eindeutig, nämlich Dots Bidiagonalzeuge. In Koordinaten wird die rechte Seite der Block-Brent-Gleichung zu
\[\textstyle (A,B)\mapsto \sum_{v=1}^{3} a_v(t)\,b_{v}(t),\qquad a_v=A_{1v}+A_{2v}t,\ \ b_v=\sum_{j<5}B_{vj}t^j,\]
mit den sechs Koeffizienten als Ausgaben. Für die anderen Typen zerfällt b_v nach den Blöcken L_ε in Polynome vom Grad ε − 1. Der Faktor a_v ist allen Blöcken gemeinsam. Das erklärt den Namen „Reed–Solomon-Block“: Auswertung an t-Stellen zerlegt den Tensor.

## 3. Rechnung 1: Blockebene

**gerechnet.** Programm `block.py` und `exp2.py` (Anhang). Die Familie: Für jedes v gibt es n_v Terme α = (e₁* + t e₂*) ⊗ e_v* und β = Σ_ε λ_ε · ev_t^{(ε)} ⊗ e_v*, mit Zufallsstellen t und Mischkoeffizienten λ. Die Werte φ(C_i) werden linear aus der Block-Brent-Gleichung gelöst, mit zufälliger Wahl im affinen Lösungsraum. Danach werden Brent exakt geprüft und (S), (Z), (Bü), (A) bei zwei zufälligen p ∈ F_P³ ausgewertet. Ergebnis (alle Wiederholungen stimmen überein):

| u | Typ | \|I\| | n_v | b | dim J_I | Spann β | (Bü) unten |
|---|---|---|---|---|---|---|---|
| 3 | (5) | 20 | (7,7,6) oder (8,6,6) | **3** | 10 | 15 | 20 = \|I\| |
| 3 | (5) | 21 / 22 / 23 | | 2 / 1 / 1 | 10 | 15 | |
| 4 | (1,4), (2,3) | 22 | (8,7,7) | **3** | 10 | 15 | 22 = \|I\| |
| 5 | (1,1,3), (1,2,2) | 24 | (8,8,8) | **3** | 10 | 15 | 24 = \|I\| |
| 6 | (1,1,1,2) | 26 | jede Aufteilung | — | | | in dieser Familie nicht lösbar |

Die rein v-getrennte Auswertung an denselben sechs Stellen (18 Terme) ergibt b = 7, bei verschiedenen Stellen je v b = 5. Beides passt zur Rechnung in §4.2.

## 4. Beobachtungen zur Blockebene

**4.1 gerechnet (Familienbeobachtung).** In jedem gefundenen Block ist (Bü) scharf: \|I\| = dim J_I + dim(H + zH), solange b ≥ 1. Dann gilt b = 2h_I + 11 − \|I\|, und b = 3 erzwingt in der Familie das untere Ende \|I\| = 14 + 2u. Ob (Bü) allgemein mit Gleichheit gelten muss, ist offen.

**4.2 hergeleitet.** Bei v-getrennter Auswertung an je sechs Stellen (u = 3) ist dim(H ∩ z⁻¹H) = {φ : φ∘M₁ = φ∘M₂ = φ∘M₃}. Dabei ist M_v die Multiplikation mit t modulo dem Stellenpolynom f_v. Wegen M_v − M_w = −lc(·)(f_v − f_w) hat diese Differenz Rang eins. Der Durchschnitt hat daher die Dimension 6 − rk{f₁ − f₂, f₁ − f₃}: 6 bei gleichen Stellen (b = 7), 4 bei verschiedenen (b = 5). b = 3 braucht mindestens zwei zusätzliche Terme.

**4.3 hergeleitet.** Liest jeder Linksfaktor nur eine Spalte v (α_i ∈ (X/N)*⊗e_v*), so sieht die Einschränkung auf A mit nur einer Spalte v nur die Terme dieser Spalte. Ihr Ausgaberang ist h_I, denn die h_I Formen T_φ bleiben dort linear unabhängig. Also braucht der Block mindestens 3h_I Terme. Bei u = 6 sind das 27 > 26 = 20 + u. Ein Ausnahmeblock mit u = 6 müsste also Linksfaktoren enthalten, die mehrere Spalten mischen (Hopcroft–Kerr-artig). Der auf H₀ projizierte Tensor hat Rang ≤ R(⟨2,3,5⟩) ≤ 25. Ein Ausschluss folgt daraus nicht.

**4.4 offen.** Alle gefundenen Blöcke haben feste Stützstellen: z ist koordinatenweise konstant, jeder Linksfaktor hat X-Rang eins. „Bewegliche Stützstellen“ (`fable-delta-positiv.md` §8, Punkt 1) wurden nicht realisiert und nicht gebraucht.

## 5. Rechnung 2: globales Teilmodell (u = 3)

**gerechnet.** Programm `model_delta1.py` und `global_delta1.py`. Die Daten: N = ⟨e₃⟩, U* = die ersten fünf Koordinaten von Y*, H₀ bidiagonal, der Block aus §3 mit \|I\| = 20. Für die gewöhnlichen Daten werden 19 zufällige ℓ_γ mit ℓ_γ(n) = 1 und ψ_γ ∈ K¹⁵ gewählt. Jede Klasse erhält drei Terme (ℓ_γ⊗e_v*, e_v*⊗ψ_γ) mit Hüllenwert 1. Dazu kommen 15 weitere Terme in den Klassen, deren Hüllenwerte null sind. Zusammen sind das 20 + 57 + 15 = 92 Terme. Die Ausgaben C_i werden über eine Basis aus Hülle (25 Formen) und 20 Komplementformen festgelegt. Die Komplementwerte der Klassenterme lösen Σ_γ κ_γ ψ_γ = ω(n,·), was möglich ist, weil die ψ_γ ganz Y* aufspannen. Geprüft für zwei Startwerte:

| Bedingung | Ergebnis |
|---|---|
| (C) Kontraktionsrang 5 für alle [λ:μ] ∈ ℙ¹(\(\bar K\)) (ggT aller 5×5-Minoren konstant, ∞ einzeln) | erfüllt |
| G1: H₀ ⊕ ⟨φ_γ⟩ direkt, Dimension 22 + u | 25 = 25 (bei u = 4, 5: 26, 27) |
| G2: auf jeder Klassenebene E_γ: 18 Formen φ_{γ'}\|_E und H₀\|_E unabhängig (notwendig für 30 = 18 + 6 + 6) | Rang 24 bei allen 19 Ebenen |
| G3: auf jeder Ebene E = N + K̄x: 19 Formen φ_γ\|_E und H₀\|_E vom Rang 24 (notwendig für 30 = 19 + 5 + 6), für alle x über \(\bar K\) (ggT zweier zufälliger 24er-Minoren konstant, ∞ einzeln) | erfüllt |
| N in keinem E_γ | erfüllt |
| Block-Brent auf H₀, Klassen-Brent auf φ_γ, also Brent für alle Hüllenformen und alle linken Eingaben | erfüllt (exakt) |
| Brent auf dem N-Schnitt (A ∈ N ⊗ V, alle Ausgaben) | erfüllt (exakt) |
| Trägerbedingungen: φ(C_j) = 0 für Hüllenformen fremder Klassen bzw. des Blocks | erfüllt (Konstruktion) |
| Residuum Σ α⊗β⊗C − ⟨3,3,15⟩, Ausgaberang | **20** = 45 − 25 |
| Ω = {ω : T_ω ∈ span(α_i⊗β_i)} für diese α, β | **dim 25 = Hülle** |

G1–G3 wurden mit denselben Zufallsdaten auch für u = 4, 5 geprüft (`model_delta1.py`) und sind dort ebenfalls erfüllt.

## 6. Was modelliert ist und was nicht

**Modelliert:** die Randzahlen (b = 3, k = 5, u, \|I\|-Bereich, (A)); (C) über \(\bar K\); (S); (Z) mit generischem p; (Bü); (SN) im Block nur als Zahl \|I\| − h_I ≤ 17; die konstante Hülle mit 19 Formen ℓ_γ⊗ψ_γ; Dots „N in keiner Klassenebene“; die Rangbedingungen, die (K) und (P) an die konstanten Teile stellen; Brent auf der Hülle und auf dem N-Schnitt.

**Nicht modelliert:**
1. Brent in den 20 Ausgaberichtungen außerhalb der Hülle. Im Modell scheitert genau das. Für die gewählten α, β hilft keine Wahl der C (Ω = Hülle).
2. Globales (SN): a(x) ⊙ b(η) ≠ 0 für alle x, η.
3. Die beweglichen Räume: G_I, L, 𝒜𝒦, S′, der Zeilenraum R mit Restbudget t = 3, P = 𝒜J mit l = 17, die Rückkehrabbildung F_x, C₀, h = 10 und die Kette (R) 2k ≤ rk F_x ≤ h. Bei (Z) wird nur die Folgerung dim(H ∩ z⁻¹H) = b − 1 benutzt, nicht b = dim G_I selbst. Ob der Block ein Block des Stabilisators von G ist, bleibt ungeprüft.
4. Von (MM) nur die notwendigen Rangbedingungen an konstante Teile, nicht die Gleichheit der Quotienten mit zwei generischen Schnitten und den beweglichen Kopien von G_I.
5. Klassen vom Gewicht null (falls zulässig), Lemma B (am Rand nur die triviale Zahl 45 − 25 ≤ 29).
6. Der Rand Δ = 0 wurde nicht gerechnet.

## 7. Einordnung

**Einschätzung.** Alle in Dots Bericht und in „Schwelle 16“ benutzten Bedingungen, soweit sie hier modelliert sind, lassen sich zugleich erfüllen. Das gilt bei u = 3, 4, 5 auf der Blockebene und bei u = 3 auch global mit 92 Termen. Ein Widerspruch kann also nicht aus Zählungen und Rängen der konstanten Hülle allein kommen. Das bestätigt Dots „Büschelzeuge“ (§3) für die ganze Blockebene. Ein Beweis braucht Brent-Information aus den Ausgaberichtungen außerhalb der Hülle, gekoppelt mit den linken Eingaben außerhalb von N ⊗ V. Kandidaten dafür sind die Rückkehrkette (R) mit dem tatsächlichen J oder (SN) für x ∈ E_γ ∩ E_{γ'}. Gerade dort ist das Modell leer.

**Hinweise für den nächsten Schritt.** Erstens: u = 6 braucht gemischte Linksfaktoren (§4.3), ein schmaler Fall für einen gezielten Ausschluss. Zweitens: Folgt die Schärfe von (Bü) (§4.1) allgemein, so ist \|I\| = 14 + 2u festgelegt, und die 92 − \|I\| = 78 − 2u gewöhnlichen Terme werden gezählt. Drittens: Die Polynomform aus §2 erlaubt es, den Block bei u = 3 vollständig zu beschreiben, als Zerlegungen einer Summe dreier Polynommultiplikationen.

## Anhang: Programme

Python 3, ohne Fremdbibliotheken. Alle Rechnungen exakt über F_P mit P = 2³¹ − 1. Aufruf: `python3 exp2.py`, `python3 model_delta1.py`, `python3 global_delta1.py` und `python3 omega.py`, jeweils im selben Verzeichnis.

### `ff.py`

```python
# Exact linear algebra over F_P (small helper, no external deps)
import random
P = 2**31 - 1
def inv(a): return pow(a % P, P - 2, P)
def rank(M):
    M = [[x % P for x in row] for row in M]
    r = 0; rows = len(M); cols = len(M[0]) if rows else 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i][c]: piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        iv = inv(M[r][c]); M[r] = [x * iv % P for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % P for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows: break
    return r
def solve(A, b):
    """one solution x of A x = b (A: list rows) plus nullspace basis; None if inconsistent"""
    m = len(A); n = len(A[0])
    M = [[x % P for x in A[i]] + [b[i] % P] for i in range(m)]
    piv = []; r = 0
    for c in range(n):
        p_ = None
        for i in range(r, m):
            if M[i][c]: p_ = i; break
        if p_ is None: continue
        M[r], M[p_] = M[p_], M[r]
        iv = inv(M[r][c]); M[r] = [x * iv % P for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * bb) % P for a, bb in zip(M[i], M[r])]
        piv.append(c); r += 1
    for i in range(r, m):
        if M[i][n]: return None, None
    x = [0] * n
    for i, c in enumerate(piv): x[c] = M[i][n]
    free = [c for c in range(n) if c not in piv]
    null = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][f]) % P
        null.append(v)
    return x, null
def rnd(): return random.randrange(1, P)
```

### `poly.py`

```python
# univariate polynomials over F_P: lists of coefficients, low degree first
from ff import P, inv
def trim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0: a.pop()
    return a
def pmod(a, b):
    a = trim(a); b = trim(b); ib = inv(b[-1])
    while len(a) >= len(b):
        f = a[-1] * ib % P; sh = len(a) - len(b)
        for i, c in enumerate(b): a[sh + i] = (a[sh + i] - f * c) % P
        a = trim(a)
    return a
def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b: a, b = b, pmod(a, b)
    return a
def interp(xs, ys):
    n = len(xs); res = [0] * n
    for i in range(n):
        num = [1]; den = 1
        for j in range(n):
            if j == i: continue
            num = [((num[k - 1] if k > 0 else 0) - xs[j] * (num[k] if k < len(num) else 0)) % P for k in range(len(num) + 1)]
            den = den * (xs[i] - xs[j]) % P
        f = ys[i] * inv(den) % P
        for k in range(n): res[k] = (res[k] + f * num[k]) % P
    return trim(res)
def det(M):
    M = [r[:] for r in M]; n = len(M); d = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] % P), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d = d * M[c][c] % P; iv = inv(M[c][c])
        for i in range(c + 1, n):
            f = M[i][c] * iv % P
            if f: M[i] = [(a - f * b) % P for a, b in zip(M[i], M[c])]
    return d % P
```

### `block.py`

```python
# Block model for the exceptional block I at m=15, Delta=1 (see report, Teilmodell B)
import random, itertools
from ff import P, inv, rank, solve, rnd
M_ = 15
def setup(eps):
    # output coords (beta,d); alpha coords (a,v); beta coords (v,(beta,j))
    outs = [(b, d) for b, e in enumerate(eps) for d in range(e + 1)]
    ys = [(b, j) for b, e in enumerate(eps) for j in range(e)]
    acs = [(a, v) for a in range(2) for v in range(3)]
    bcs = [(v, y) for v in range(3) for y in ys]
    return outs, ys, acs, bcs
def tensor(eps):
    outs, ys, acs, bcs = setup(eps)
    T = {}
    for o in outs:
        for ac in acs:
            for bc in bcs:
                (b, d), (a, v), (v2, (b2, j)) = o, ac, bc
                T[(o, ac, bc)] = 1 if (v == v2 and b == b2 and a + j == d) else 0
    return T
def solve_c(eps, alphas, betas):
    outs, ys, acs, bcs = setup(eps)
    T = tensor(eps)
    A = [[al[ia] * be[ib] % P for al, be in zip(alphas, betas)] for ia in range(6) for ib in range(15)]
    sols = []
    for o in outs:
        rhs = [T[(o, acs[ia], bcs[ib])] for ia in range(6) for ib in range(15)]
        x, null = solve(A, rhs)
        if x is None: return None
        sols.append((x, null))
    return sols
def random_c(sols, generic=True):
    s = len(sols[0][0]); h = len(sols)
    c = [[0] * h for _ in range(s)]
    for o, (x, null) in enumerate(sols):
        v = x[:]
        if generic:
            for nv in null:
                lam = rnd(); v = [(a + lam * b) % P for a, b in zip(v, nv)]
        for i in range(s): c[i][o] = v[i]
    return c
def brent_ok(eps, cs, alphas, betas):
    outs, ys, acs, bcs = setup(eps); T = tensor(eps)
    for io, o in enumerate(outs):
        for ia in range(6):
            for ib in range(15):
                val = sum(c[io] * al[ia] * be[ib] for c, al, be in zip(cs, alphas, betas)) % P
                if val != T[(o, acs[ia], bcs[ib])] % P: return False
    return True
def metrics(eps, cs, alphas, betas, p=None):
    h = sum(e + 1 for e in eps); s = len(cs)
    if p is None: p = [rnd(), rnd(), rnd()]
    f = [sum(al[v] * p[v] for v in range(3)) % P for al in alphas]
    g = [sum(al[3 + v] * p[v] for v in range(3)) % P for al in alphas]
    if any(x == 0 for x in f): return None
    z = [gi * inv(fi) % P for fi, gi in zip(f, g)]
    H = [[cs[i][r] for i in range(s)] for r in range(h)]
    zH = [[cs[i][r] * z[i] % P for i in range(s)] for r in range(h)]
    rH = rank(H); rHz = rank(H + zH)
    b = 2 * h - rHz + 1
    # T = ker p : basis
    tau = [[p[1], (-p[0]) % P, 0], [p[2], 0, (-p[0]) % P]]
    ny = 5
    J = []
    for t in tau:
        for y in range(ny):
            J.append([f[i] * sum(t[v] * betas[i][v * 5 + y] for v in range(3)) % P for i in range(s)])
    dJ = rank(J)
    dB = rank(betas)
    lev = rank([f, g])
    return dict(s=s, h=h, rankH=rH, dimHzH=rHz, b=b, dimJ=dJ, betaspan=dB, leftev=lev,
                s_low=dJ + rHz, s_high=h + M_ + 2)
def eval_terms(eps, points_per_vb):
    """points_per_vb[(v,b)] = list of t (None = infinity)"""
    outs, ys, acs, bcs = setup(eps)
    alphas, betas = [], []
    for (v, b), pts in points_per_vb.items():
        e = eps[b]
        for t in pts:
            al = [0] * 6; be = [0] * 15
            if t is None:
                al[3 + v] = 1; be[bcs.index((v, (b, e - 1)))] = 1
            else:
                al[v] = 1; al[3 + v] = t
                for j in range(e): be[bcs.index((v, (b, j)))] = pow(t, j, P)
            alphas.append(al); betas.append(be)
    return alphas, betas
```

### `exp2.py`

```python
# Block model for all Kronecker types u=3..6; family: per v, n_v terms with point t and random block mix lambda
import random, itertools
from block import *
random.seed(2)
TYPES = {3: [[5]], 4: [[1, 4], [2, 3]], 5: [[1, 1, 3], [1, 2, 2]], 6: [[1, 1, 1, 2]]}
def mixed_terms(eps, nv):
    outs, ys, acs, bcs = setup(eps)
    al_, be_ = [], []
    for v in range(3):
        for _ in range(nv[v]):
            t = rnd(); lam = [rnd() for _ in eps]
            al = [0] * 6; al[v] = 1; al[3 + v] = t
            be = [0] * 15
            for b, e in enumerate(eps):
                for j in range(e): be[bcs.index((v, (b, j)))] = lam[b] * pow(t, j, P) % P
            al_.append(al); be_.append(be)
    return al_, be_
res = {}
for u, tl in TYPES.items():
    h = 3 + u
    for eps in tl:
        for s in range(14 + 2 * u, 20 + u + 1):
            for nv in set(tuple(sorted(c, reverse=True)) for c in itertools.product(range(s // 3 - 2, s // 3 + 4), repeat=3) if sum(c) == s):
                found = []
                for trial in range(3):
                    al, be = mixed_terms(eps, nv)
                    sols = solve_c(eps, al, be)
                    if sols is None: found.append('unsolv'); continue
                    cs = random_c(sols)
                    assert brent_ok(eps, cs, al, be)
                    m1 = metrics(eps, cs, al, be); m2 = metrics(eps, cs, al, be)
                    found.append((m1['b'], m2['b'], m1['dimJ'], m1['betaspan'], m1['s_low']))
                print('u', u, 'eps', eps, 's', s, 'nv', nv, found)
```

### `model_delta1.py`

```python
# Teilmodell for the boundary <3,3,15>, Delta=1 (t=g=3, j=22, l=17, b=3, k=5).
# Builds block I + 19 ordinary classes over F_P, P=2^31-1, and checks the modelled conditions.
import random, sys
from ff import P, inv, rank, solve, rnd
from poly import pgcd, interp, det, trim
from block import setup, tensor, solve_c, random_c, brent_ok, metrics
M = 15
def mixed_terms(eps, nv):
    outs, ys, acs, bcs = setup(eps)
    al_, be_ = [], []
    for v in range(3):
        for _ in range(nv[v]):
            t = rnd(); lam = [rnd() for _ in eps]
            al = [0] * 6; al[v] = 1; al[3 + v] = t
            be = [0] * 15
            for b, e in enumerate(eps):
                for j in range(e): be[bcs.index((v, (b, j)))] = lam[b] * pow(t, j, P) % P
            al_.append(al); be_.append(be)
    return al_, be_
# X basis: x1 (idx0), x2 (idx1), n (idx2). Output C in X(x)Y as 45-vector idx = x*15+y.
def oidx(x, y): return x * M + y
def build(eps, nv, seed):
    random.seed(seed)
    outs, ys, acs, bcs = setup(eps); h = len(outs)
    # --- block ---
    al, be = mixed_terms(eps, nv)
    sols = solve_c(eps, al, be)
    assert sols is not None
    cs = random_c(sols)
    assert brent_ok(eps, cs, al, be)
    yidx = {y: k for k, y in enumerate(ys)}          # U = first 5 coords of Y
    H0 = []
    for (b, d) in outs:
        w = [0] * 45
        for a in range(2):
            j = d - a
            if 0 <= j < eps[b]: w[oidx(a, yidx[(b, j)])] = 1
        H0.append(w)
    # --- ordinary data ---
    ell = [[rnd(), rnd(), 1] for _ in range(19)]       # ell(n)=1
    psi = [[rnd() for _ in range(M)] for _ in range(19)]
    phi = [[ell[g][x] * psi[g][y] % P for x in range(3) for y in range(M)] for g in range(19)]
    return dict(eps=eps, h=h, al=al, be=be, cs=cs, H0=H0, ell=ell, psi=psi, phi=phi, s=len(al))
def restrict(form, basisE):
    # form on X(x)Y restricted to E(x)Y, E spanned by basisE (list of X-vectors)
    return [sum(e[x] * form[oidx(x, y)] for x in range(3)) % P for e in basisE for y in range(M)]
def checks(Md):
    out = {}
    H0, phi, ell, psi, h = Md['H0'], Md['phi'], Md['ell'], Md['psi'], Md['h']
    s = Md['s']; u = h - 3
    # B: block conditions
    m1 = metrics(Md['eps'], Md['cs'], Md['al'], Md['be']); m2 = metrics(Md['eps'], Md['cs'], Md['al'], Md['be'])
    out['B_brent_on_H0'] = True
    out['B_b'] = (m1['b'], m2['b']); out['B_dimJ'] = m1['dimJ']; out['B_betaspan'] = m1['betaspan']
    out['B_leftev'] = m1['leftev']; out['B_s'] = s; out['B_range'] = (14 + 2 * u, 20 + u)
    out['B_s_low'] = m1['s_low']; out['A_u+dimJ<=16'] = u + m1['dimJ'] <= 16
    out['B_alpha_kills_N'] = True   # by construction: alpha has no n-row
    # contraction pencil: rows phi(x,.) restricted to U for x = x1 + s x2
    def pencil(sv, inf=False):
        rows = []
        for w in H0:
            if inf: rows.append([w[oidx(1, y)] for y in range(5)])
            else: rows.append([(w[oidx(0, y)] + sv * w[oidx(1, y)]) % P for y in range(5)])
        return rows
    # rank 5 for all s in Kbar: gcd of two random 5x5 minors (of transposed 5 x h matrix)
    def minor_poly(cols):
        xs = list(range(1, 8)); ys_ = []
        for sv in xs:
            Mt = list(map(list, zip(*pencil(sv))))      # 5 x h
            ys_.append(det([[Mt[r][c] for c in cols] for r in range(5)]))
        return interp(xs, ys_)
    import itertools
    g = None
    for cols in itertools.combinations(range(h), 5):
        pp = minor_poly(list(cols)); g = pp if g is None else pgcd(g, pp)
    out['C_contraction_gcd_deg'] = len(trim(g)) - 1 if g else None
    out['C_rank_at_inf'] = rank(list(map(list, zip(*pencil(0, inf=True)))))
    # G1 hull direct
    out['G1_hull_dim'] = rank(H0 + phi); out['G1_expected'] = h + 19
    # G2 ordinary planes E_g = ker ell_g: 18 phi + H0 independent (24)
    g2 = []
    for gi in range(19):
        l = ell[gi]
        # basis of ker l: l = (a,b,1): vectors (1,0,-a),(0,1,-b)
        E = [[1, 0, (-l[0]) % P], [0, 1, (-l[1]) % P]]
        rows = [restrict(phi[g2i], E) for g2i in range(19) if g2i != gi] + [restrict(w, E) for w in H0]
        g2.append(rank(rows))
    out['G2_min_rank'] = min(g2); out['G2_expected'] = 18 + h
    # G3 planes through N: E = span(n, x1 + s x2): 19 phi + H0 -> rank 19+5 for all s in Kbar
    def g3rows(sv, inf=False):
        x = [0, 1, 0] if inf else [1, sv, 0]
        E = [[0, 0, 1], x]
        return [restrict(f, E) for f in phi] + [restrict(w, E) for w in H0]
    out['G3_rank_generic'] = rank(g3rows(rnd())); out['G3_rank_inf'] = rank(g3rows(0, True))
    # exact over Kbar: pick 24 independent rows at generic point, two random 24-col projections, gcd of dets
    base = g3rows(rnd())
    sel = []; cur = []
    for i, r in enumerate(base):
        if rank(cur + [r]) > len(cur): cur.append(r); sel.append(i)
    gg = None
    for _ in range(2):
        R = [[rnd() for _ in range(24)] for _ in range(30)]
        xs = list(range(1, 50)); vals = []
        for sv in xs:
            rows = [g3rows(sv)[i] for i in sel]
            Mx = [[sum(r[k] * R[k][c] for k in range(30)) % P for c in range(24)] for r in rows]
            vals.append(det(Mx))
        pp = interp(xs, vals)
        gg = pp if gg is None else pgcd(gg, pp)
    out['G3_gcd_deg'] = len(trim(gg)) - 1 if gg else None
    out['G3_expected'] = 24
    out['N_not_in_ordinary_planes'] = all(l[2] % P for l in ell)
    return out
if __name__ == '__main__':
    cases = [([5], (7, 7, 6)), ([1, 4], (8, 7, 7)), ([2, 3], (8, 7, 7)), ([1, 1, 3], (8, 8, 8)), ([1, 2, 2], (8, 8, 8))]
    for eps, nv in cases:
        for seed in (11, 12):
            Md = build(eps, nv, seed)
            print('eps', eps, 'nv', nv, 'seed', seed, checks(Md)); sys.stdout.flush()
```

### `global_delta1.py`

```python
# Global Teilmodell, Delta=1, u=3: 20 block terms + 72 ordinary terms (19 classes) = 92.
# Verifies: Brent on the constant hull (all left inputs), Brent on the N-slice (left inputs in N(x)V),
# hull support conditions; reports the rank of the remaining Brent residual.
import random
from ff import P, inv, rank, solve, rnd
from model_delta1 import build, oidx, M
def run(seed, extra_mode='zero', return_terms=False):
    Md = build([5], (7, 7, 6), seed)
    random.seed(seed + 1000)
    H0, phi, ell, psi = Md['H0'], Md['phi'], Md['ell'], Md['psi']
    hull = H0 + phi                                  # 25 forms
    comp = [[rnd() for _ in range(45)] for _ in range(20)]
    basis = hull + comp                              # 45 forms
    assert rank(basis) == 45
    terms = []                                       # (alpha 9 = X x V, beta 45 = V x Y, values on basis 45)
    # block terms: alpha has rows x1,x2 only
    for al, be, c in zip(Md['al'], Md['be'], Md['cs']):
        a9 = [0] * 9
        for a in range(2):
            for v in range(3): a9[a * 3 + v] = al[a * 3 + v]
        b45 = [0] * 45
        for v in range(3):
            for y in range(5): b45[v * M + y] = be[v * 5 + y]
        vals = c + [0] * 19 + [0] * 20
        terms.append((a9, b45, vals))
    # kappa: for each complement form w, solve sum_g kappa_g psi_g = w(n,.)
    PsiT = [[psi[g][y] for g in range(19)] for y in range(M)]
    kap = []
    for w in comp:
        x, null = solve(PsiT, [w[oidx(2, y)] for y in range(M)])
        assert x is not None
        kap.append(x)
    for g in range(19):
        for v in range(3):
            a9 = [ell[g][x] * (1 if vv == v else 0) % P for x in range(3) for vv in range(3)]
            b45 = [(psi[g][y] if vv == v else 0) for vv in range(3) for y in range(M)]
            vals = [0] * 6 + [(1 if gg == g else 0) for gg in range(19)] + [kap[k][g] for k in range(20)]
            terms.append((a9, b45, vals))
    # 15 extra ordinary terms (spread over classes), zero on the hull
    for e in range(15):
        g = e % 19
        mu = [rnd() for _ in range(3)]
        a9 = [ell[g][x] * mu[v] % P for x in range(3) for v in range(3)]
        b45 = [rnd() for _ in range(45)]
        vals = [0] * 25 + ([rnd() for _ in range(20)] if extra_mode == 'rand' else [0] * 20)
        terms.append((a9, b45, vals))
    assert len(terms) == 92
    if return_terms: return terms
    # output vectors C from values on basis: basis * C = vals
    C = []
    for _, _, vals in terms:
        x, _ = solve(basis, vals); C.append(x)
    # residual R[(A idx 9),(B idx 45),(C idx 45)]
    R = {}
    for a9, b45, c in zip([t[0] for t in terms], [t[1] for t in terms], C):
        for ia, av in enumerate(a9):
            if not av: continue
            for ib, bv in enumerate(b45):
                if not bv: continue
                f = av * bv % P
                for ic, cv in enumerate(c):
                    if cv: R[(ia, ib, ic)] = (R.get((ia, ib, ic), 0) + f * cv) % P
    # subtract matmul: A[x,v] B[v,y] -> C[x,y]
    for x in range(3):
        for v in range(3):
            for y in range(M):
                k = (x * 3 + v, v * M + y, oidx(x, y)); R[k] = (R.get(k, 0) - 1) % P
    def slice_out(w):   # w o R as 9 x 45 matrix
        Mx = [[0] * 45 for _ in range(9)]
        for (ia, ib, ic), val in R.items():
            if val and w[ic]: Mx[ia][ib] = (Mx[ia][ib] + val * w[ic]) % P
        return Mx
    hull_ok = all(all(x == 0 for row in slice_out(w) for x in row) for w in hull)
    nslice_ok = all(val == 0 for (ia, ib, ic), val in R.items() if ia // 3 == 2)
    # output flattening rank of residual: rank of 45 x (9*45) matrix
    rows = [[0] * (9 * 45) for _ in range(45)]
    for (ia, ib, ic), val in R.items(): rows[ic][ia * 45 + ib] = val
    return dict(hull_brent=hull_ok, n_slice_brent=nslice_ok, residual_output_rank=rank(rows),
                residual_nonzero=sum(1 for v in R.values() if v))
if __name__ == '__main__':
    for seed in (11, 12):
        for mode in ('zero', 'rand'):
            print(seed, mode, run(seed, mode))
```

### `omega.py`

```python
# For the fixed alpha, beta of the global Teilmodell: dim Omega, Omega = {output forms w : T_w in span(alpha_i (x) beta_i)}.
# Any choice of the outputs C_i can satisfy Brent only on Omega.
from ff import P, rank
from model_delta1 import M
from global_delta1 import run
def omega_dim(seed):
    terms = run(seed, 'zero', return_terms=True)
    prods = [[a * b % P for a in t[0] for b in t[1]] for t in terms]   # 92 x 405
    r0 = rank(prods)
    Tw = []
    for x in range(3):
        for y in range(M):
            v = [0] * 405
            for vv in range(3): v[(x * 3 + vv) * 45 + vv * M + y] = 1
            Tw.append(v)
    r1 = rank(prods + Tw)
    return dict(rank_products=r0, rank_with_T=r1, dim_Omega=45 - (r1 - r0))
for s in (11, 12): print(s, omega_dim(s))
```
