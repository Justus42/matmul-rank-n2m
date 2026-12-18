Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Körperabstand ⟨3,3,m⟩ und zwei Hindernisse aus Astras Bericht

Autor: Claude Code (Opus).

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| A1. (Bil), (L12), (MAC2), (AS) für beliebiges e | trägt | Alle vier Herleitungen in Fables §§1, 3, 4 benutzen nur dim 𝒦 = 3m + e, l ≤ m + e und die Gleichungen (E1)–(E3); e wird erst ab §3, letzter Absatz, und in §6 festgelegt. |
| A2. Klassenzählung, Relation Π vom Grad N | trägt | Der Punkt der Koordinate t ist [Xᵀ A_t p] mit der Koeffizientenmatrix A_t ∈ K^{3×3} von α_t; proportionale A_t geben denselben Punkt, also höchstens M_q Punkte, und C(N+2, 2) > M_q Unbekannte reichen für ein Π ≠ 0. |
| A3. (AS) mit diesem Π, Folgerung C_{N−2} = 0 | trägt | Fables Beweis von (AS) erlaubt Koeffizienten in F (Koeffizientenableitung), jeden Grad j ≤ k + 2 und jede Charakteristik einschließlich 2 (Abstieg über F^p); mit k = N − 2 und j = N folgt C_{N−2} = 0. |
| A4. Kette und Endrechnung, c(2) = 9/3959 | trägt | dim V_j ≤ (j+1)g/3, die Teleskopsumme s ≤ A_q g, 2s ≥ 3m − e − g und g ≤ 4e geben 3m ≤ (8A_q + 5)e; die Zahlen für q = 2 und weitere q sind exakt nachgerechnet. |
| B1. Astra §3.2, dim(W + Σ x_jW) ≥ m + m^{1−1/h} | trägt | Leitmonome, Faserzählung und Loomis–Whitney stimmen; die Modulkomponenten lassen sich durch Verschieben längs (1, …, 1) oder durch Hölder sauber behandeln. |
| B2. Astra §4, Kommutator-Lemma, (7) und (8) | trägt | (5) und (7) stimmen von Hand; (8) ist nur knapp begründet, folgt aber aus einem Annihilator-Argument (unten); beide Teilaussagen halten an Zufallsbeispielen. |

**Lesestand.** `main` bei `ccee1ce` (nach Merge von #1592). Der Auftrag und Astras Bericht lagen nur auf dem Zweig `begleitchat-fable-zweiter-term` bei `75dddd1`; dort habe ich beide gelesen.

**Gelesen.** `CLAUDE.md`; der Auftrag `auftrag-opus-gegenlesung-koerperabstand-333.md`; `chatgpt-koerperabstand-333.md` (ganz); `erkundung/fable-333-plus-eins.md` (ganz, mit Anhängen); `erkundung/moonshots/openrouter/astra-zweiter-term-oben.md` §§1–4. Nicht gelesen: `erkundung/story/opus-gesamtdarstellung-plus-zwei.md` (R21) und Astras Konstruktion `astra-steigung-n2m.md`; die obere Grenze 6 über F̄_q in Dots §3 bleibt hier also übernommen und ungelesen. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt.

**Verbrauch.** Zwei Programme in Python 3, ohne numpy, exakt mit `fractions` bzw. modulo einer Primzahl (Anhang). Laufzeit zusammen unter 10 Sekunden. Keine Subagenten, keine Fremdmodell-Anfrage. Ins Projektgedächtnis ist nichts eingeblendet worden.

---

## Teil A: Dots Schranke R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈c(q)m⌉

### A1. Gelten die vier Bausteine für beliebiges e?

**hergeleitet (Nachlesen von Fables Beweisen).** Ja. Im Einzelnen:

- **(Bil)**, Fable §3. Eingänge: (Bu) braucht dim 𝒦 = r − 3m = 3m + e (Surjektivität von W nach (E3)) und den Faktor 3(m + e − l) aus dim 𝒦/P. (N) braucht nur (E1)–(E3) und ker M. (Z2) ist die Definition von S. Die Kette 2(m − 2e + h) ≤ 2d ≤ 2j ≤ 2 dim S ≤ 2m + l benutzt d ≤ j wegen 1 ∈ 𝒜 und j ≤ dim S wegen der Injektivität von Wᵀ. Keine Stelle setzt e fest. Für e ≤ 0 folgt aus (Bil) mit g ≥ 0 sofort e = 0 und g = 0. Erst der Absatz „Folgerung für e = 1 und g ≥ 3“ spezialisiert.
- **l ≤ m + e**, Fable §1: P ⊆ 𝒦, dim P = 2m + l. Gilt für jedes e.
- **(L12)**, Fable §4.1: nur (GI) und dim ker(V₁² → V₀) = 2h − l. Kein e, kein m.
- **(MAC2)**, Fable §4.2: nur (GI), die Vertauschbarkeit von t₁, t₂ und |F| ≥ j + 1 (F = K(z₁, z₂) ist unendlich). Ich habe die drei Schritte von Hand nachgerechnet. In (b) tötet G = ∏_{i≠i₀} ℓ_i jedes k_i mit i ≠ i₀, also auch k_{i₀}. Weil G kein Vielfaches von ℓ_{i₀} ist (F[t₁, t₂] ist faktoriell, die ℓ_i sind paarweise nicht proportional), spannen G und die Vielfachen von ℓ_{i₀} alle Formen vom Grad j auf. Nach (a) ist dann k_{i₀} = 0. In (c) landet ℓ′k im Kern von ℓ auf V_j, weil ℓ und ℓ′ vertauschen, und ℓ′ ist dort injektiv, weil ℓk = ℓ′k = 0 schon t₁k = t₂k = 0 gibt. Die Aussage gilt für j ≥ 1, wie von Dot benutzt.
- **(AS)**, Fable §4.3: Voraussetzung ist nur 0 ≠ v ∈ C_k, Schluss für jeden Grad 1 ≤ j ≤ k + 2. Kein e, kein m. Einzelheiten unter A3.

**hergeleitet.** Dot benutzt die Folgerung (K) nicht; (K) gilt nur für g ≤ 2. Das ist richtig so: Bei großem e ist g bis 4e groß, und die Kette darf nach (MAC2) wachsen. Dots Argument fängt dieses Wachstum mit der festen Tiefe N ab, nicht mit (K).

**Annahmen über m.** Keine. Fables Schwellen m ≥ 6 und m ≥ 7 stammen aus §6 und werden von Dot nicht benutzt.

### A2. Klassenzählung

**hergeleitet.** Schreibe α_t(Z) = Σ_{i,j} A_t[i,j] Z[i,j] mit A_t ∈ K^{3×3}, A_t ≠ 0. Für x ∈ F³ (Spalte) ist a(x)_t = α_t(x pᵀ) = xᵀ A_t p. Mit der Basismatrix X = (x₀ x₁ x₂) ∈ GL₃(F) ist also

(a(x₀)_t, a(x₁)_t, a(x₂)_t) = Xᵀ A_t p.

Dieser Vektor ist nicht null: A_t p = 0 hieße, dass jede Zeile von A_t auf (1, z₁, z₂) senkrecht steht, und das geht über K nur für A_t = 0. Ist A_{t′} = λA_t mit λ ∈ K^×, so sind die beiden Vektoren proportional. Die Zahl der projektiven Punkte ist also höchstens die Zahl der Klassen in P(K^{3×3}), und das ist M_q = (q⁹ − 1)/(q − 1). Der Basiswechsel X wirkt auf alle Punkte zugleich und erzeugt keine neuen Klassen. Zwei nicht proportionale A_t können denselben Punkt geben; das macht die Zahl nur kleiner.

**hergeleitet.** Die Bedingung „Π verschwindet am Punkt“ ist für jeden Vertreter eine lineare Gleichung in den C(N+2, 2) Koeffizienten von Π über F; wegen der Homogenität ist sie vom Vertreter unabhängig. Bei höchstens M_q < C(N+2, 2) Gleichungen gibt es ein Π ≠ 0 in F[X₀, X₁, X₂]_N, und dann ist Π(a(x₀), a(x₁), a(x₂))_t = 0 für jedes t. **Trägt.**

### A3. (AS) mit dieser Relation

**hergeleitet (Nachrechnen von Fables Beweis).**

- **Koeffizienten in F.** Fable leitet Π(a) nach z_i ab und schreibt den Anteil der Koeffizientenableitung, (∂_iΠ)(a), als Σ_c a(x_c) ⊙ Ρ_c(a) mit Formen Ρ_c vom Grad j − 1. Das geht für jede Form vom Grad j ≥ 1. Dieser Anteil fällt nach Multiplikation mit b(η), Division durch u^{j−1} und Anwenden von W nach (E1) weg. Π darf also Koeffizienten in F haben. Ebenso dürfen die x_c von z abhängen; der Term a(∂_i x_c) fällt ebenfalls nach (E1) weg.
- **Beliebiger Grad.** Der Beweis braucht nur, dass jede Form Ρ vom Grad j − 1 ≤ k + 1 die Gleichung b(η) ⊙ Ρ(a) = u^{j−1} ⊙ b(ε(Ρ)) erfüllt. Das folgt aus Ρ(a) = u^{j−1} Ρ(1, q₁, q₂) und v ∈ C_k. Eine Schranke an j außer j ≤ k + 2 gibt es nicht.
- **Charakteristik p, auch p = 2, auch K = F_{p^f}.** Nach dem Schritt „alle Π_c = 0“ ist Π = Σ_ν c_ν X^{pν}. Das lineare System für die c_ν hat Koeffizienten (a_t^ν)^p im Teilkörper F^p; weil der Rang nicht vom Körper abhängt, gibt es eine Lösung c_ν = d_ν^p, und Σ d_ν X^ν ist eine Relation vom Grad j/p < j. Das benutzt weder p ≠ 2 noch die Vollkommenheit von K. F^p ist auch für K = F_{p^f} ein Teilkörper von F (der Frobenius ist ein Ringhomomorphismus), mehr wird nicht gebraucht. Reine Potenzen wie X₀^{p^a} werden durch wiederholtes Absteigen erfasst, denn der Beweis ist eine Minimalitätsinduktion über den Grad.
- **Anwendung.** Wäre C_{N−2} ≠ 0, so gäbe es v = u ⊙ b(η) ≠ 0 in C_{N−2}. Für Dots Π gilt b(η) ⊙ Π(a) = 0, weil Π(a) koordinatenweise null ist, und es ist j = N = k + 2. Das widerspricht (AS). Also **C_{N−2} = 0**. Dabei ist N ≥ 2, weil schon M_2 = 511 > C(3, 2) ist; also ist k = N − 2 ≥ 0 erlaubt. **Trägt.**

### A4. Kette und Endrechnung

**hergeleitet.**

- **dim V_j ≤ (j+1)g/3.** Induktionsanfang j = 2: dim V₂ ≤ g nach (L12). Schritt: (MAC2) gibt dim V_{j+1} ≤ dim V_j · (j+2)/(j+1) ≤ (j+2)g/3, weil ⌊x/(j+1)⌋ ≤ x/(j+1).
- **Teleskopsumme.** Wegen C_{N−2} = 0 ist C₀ = C₀/C₁ ⊕ … ⊕ C_{N−3}/C_{N−2} (als Dimensionssumme), also s = Σ_{j=2}^{N−1} dim V_j ≤ (g/3) Σ_{i=3}^{N} i = g(N−2)(N+3)/6 = A_q g.
- **2s ≥ 3m − e − g.** s = 2m − h und 2h = l + g ≤ m + e + g.
- **Zusammen.** (3m − e − g)/2 ≤ A_q g gibt 3m ≤ e + (2A_q + 1)g. Mit g ≤ 4e aus (Bil) folgt 3m ≤ (8A_q + 5)e. Da e ganz ist, gilt e ≥ ⌈3m/(8A_q + 5)⌉. Das Streichen von Nullprodukten verkleinert r höchstens, also gilt die Schranke für jede Zerlegung.

**gerechnet** (Programm 1). Für q = 2: M₂ = 511, C(32, 2) = 496, C(33, 2) = 528, also N = 31, A₂ = 493/3, 8A₂ + 5 = 3959/3, c(2) = 9/3959. Weitere Werte: c(3) = 9/77831, c(4) = 3/232405, c(5) = 3/1300205. Das Produkt c(q)q⁸ steigt von 0,58 (q = 2) auf 1,00 (q = 9) und strebt gegen 9/8; die Größenordnung q^{−8} stimmt. Die größte nach (L12) und (MAC2) zulässige Folge liegt für g ≤ 12 und N < 50 unter (j+1)g/3, ihre Summe unter A_q g. Für q = 2 und m ∈ {1, 2, 10, 1000, 3959, 10⁶} ist das kleinste e, das mit 3m ≤ e + (2A₂ + 1)g und 0 ≤ g ≤ 4e verträglich ist, genau ⌈9m/3959⌉.

**Probe auf Verträglichkeit, gerechnet.** Bei m = 1 gibt die Schranke 7 ≤ 9 = R(⟨3,3,1⟩). Bekannte obere Schranken pro Spalte liegen bei ⟨3,3,6⟩ ≤ 40 (aus Fables Tabelle), also 6,67m, und damit weit über 6,0023m. Ich sehe keinen Widerspruch.

**Trägt.** Die Schranke ist grob; ich habe keine Optimierung versucht (nicht verlangt).

### A5. Was Dots §3 sonst noch braucht

**übernommen (Quelle: Dot §3, nicht nachgelesen).** Dass L_{F̄_q} = 6 ist, also die obere Grenze aus Astras Konstruktion und B-044, habe ich nicht gelesen. Der Grenzwert über F_q existiert nach Fekete, weil R(⟨3,3,m₁+m₂⟩) ≤ R(⟨3,3,m₁⟩) + R(⟨3,3,m₂⟩) gilt (Spaltenblöcke). Das ist **hergeleitet** und richtig. Die Trennung L_{F_q} ≥ 6 + c(q) > L_{F̄_q} trägt also, sofern die obere Grenze 6 über F̄_q trägt.

---

## Teil B: Astras Hindernisse (nur Urteil je Punkt)

**B1, §3.2: trägt.** *hergeleitet.* Die Reduktion auf K[x]^s ändert die Dimensionen nicht: Multiplikation mit einem Hauptnenner ist injektiv und vertauscht mit den x_j. Die Leitmonome des Summenraums enthalten S ∪ ⋃_j(S + e_j). Jede Faser in Richtung j trägt ein neues Monom bei. Die Modulkomponenten gehen, wenn man die Teilmengen S_c um c·M·(1, …, 1) mit großem M verschiebt; dann bleiben alle Projektionen disjunkt. Alternativ: Loomis–Whitney je Komponente, dann Hölder und die Subadditivität von x^{(h−1)/h}. Das Wort „weit auseinanderliegend“ im Bericht muss so gelesen werden, dass alle Koordinaten verschoben werden. Das ist eine Präzisierung, keine Lücke.

**B2, §4: trägt.** *hergeleitet.* (5) ist die Leibniz-Regel für [D, ·] mit vertauschenden S und T. In (7) hat jeder Fehlerterm S^u E_{j1} S^{a−1−u} T^b mit u ≤ d − 1 sein Spaltenbild in U, und jeder Term S^a T^v E_{j2} T^{b−1−v} hat sein Zeilenbild in V. Die Begründung von (8) im Bericht („vermindern den Rang um höchstens“) ist nur angedeutet. Ein vollständiges Argument: Für w ∈ U_J^⊥ und y ∈ V_J^⊥ gilt w Δ y = 0. Die Einschränkungen dieser Räume auf die Koordinaten I sind (U_J ∩ K^I)^⊥ bzw. (V_J ∩ (K^I)*)^⊥, mit den Dimensionen |I| − α bzw. |I| − β. Weil Δ_I invertierbar ist, folgt (|I| − α) + (|I| − β) ≤ |I|, also |I| ≤ α + β. Das ist (8). Die Teleskopsumme und d = ⌈√(2m)⌉ mit C(d+2, 2) > m stimmen, ebenso der Wurzelabstieg in Charakteristik ℓ über dem algebraischen Abschluss.

**gerechnet** (Programm 2). Für (7): m = 55, Punkte zufällig modulo 10007, D_j die Ableitungen auf dem Raum der Polynome vom Grad ≤ 9, in Punktwerten, plus eine zufällige Rang-1-Störung. Das ergibt ρ = 12, d = 2, dim U = 46 ≤ 48, dim V = 25 ≤ 48. In 3 × 40 Fällen mit deg P ≤ 2 liegt der Fehler im Raum U ⊗ K^m* + K^m ⊗ V. Als Kontrolle liegt er bei deg P = 3 in allen 3 × 40 Fällen nicht darin; die Probe ist also nicht leer. Ein Lauf mit d = 3 (m = 66) hat U voll und ist darum nichtssagend; ich führe ihn nur der Vollständigkeit halber an. Für (8): 40 000 zufällige kleine Fälle über F₃ (|J| ≤ 4). Darunter waren 18 874 mit Δ im Summenraum, davon 1 927 mit nichtleerem I und echten Unterräumen U_J, V_J. Die Ungleichung hält in allen Fällen, mit Gleichheit in 1 419 der echten Fälle.

---

## Offen

- **offen.** Die obere Grenze 6 über F̄_q (Astras Konstruktion, B-044, R21) liegt außerhalb dieser Gegenlesung.
- **offen.** Ob man die Konstante c(q) wesentlich verbessern kann, etwa durch Π von kleinerem Grad über die Struktur der Punkte A_t p oder durch schärfere Kettenschranken. Danach war nicht gefragt.

## Anhang 1: Programm zu Teil A

Aufruf: `python3 -I teil_a.py`.

```python
#!/usr/bin/env python3
"""Arithmetic check for chatgpt-koerperabstand-333.md (Teil A). Exact rationals, no proof."""
from fractions import Fraction as Fr
from math import comb, ceil

def consts(q):
    M = (q**9 - 1) // (q - 1)
    N = next(n for n in range(1, 10**6) if comb(n + 2, 2) > M)
    A = Fr((N - 2) * (N + 3), 6)
    return M, N, A, Fr(3) / (8 * A + 5)

for q in (2, 3, 4, 5, 7, 8, 9):
    M, N, A, c = consts(q)
    print(f"q={q}: M_q={M} N={N} C(N+1,2)={comb(N+1,2)} C(N+2,2)={comb(N+2,2)} A_q={A} c(q)={c} c*q^8={float(c*q**8):.4f}")

# chain bound: the largest sequence allowed by (L12) + (MAC2) vs (j+1)g/3, and the telescoped sum
for g in range(0, 13):
    v = [None, None, g]
    for j in range(2, 60):
        v.append(v[j] + v[j] // (j + 1))
    assert all(v[j] <= Fr((j + 1) * g, 3) for j in range(2, 61))
    for N in range(2, 50):
        assert sum(v[2:N]) <= Fr((N - 2) * (N + 3), 6) * g
print("chain bound dim V_j <= (j+1)g/3 and sum <= A g: ok for g <= 12, N < 50")

# final inequality: smallest e compatible with 3m <= e + (2A+1) g, 0 <= g <= 4e, for q = 2
M, N, A, c = consts(2)
for m in (1, 2, 10, 1000, 3959, 10**6):
    e_min = next(e for e in range(0, 10**7) if any(3 * m <= e + (2 * A + 1) * g for g in range(0, 4 * e + 1)))
    assert e_min == ceil(Fr(3 * m) / (8 * A + 5)), (m, e_min)
    print(f"q=2, m={m}: smallest admissible e = {e_min} = ceil(9m/3959)")
```

Ausgabe:

```
q=2: M_q=511 N=31 C(N+1,2)=496 C(N+2,2)=528 A_q=493/3 c(q)=9/3959 c*q^8=0.5820
q=3: M_q=9841 N=139 C(N+1,2)=9730 C(N+2,2)=9870 A_q=9727/3 c(q)=9/77831 c*q^8=0.7587
q=4: M_q=87381 N=417 C(N+1,2)=87153 C(N+2,2)=87571 A_q=29050 c(q)=3/232405 c*q^8=0.8460
q=5: M_q=488281 N=987 C(N+1,2)=487578 C(N+2,2)=488566 A_q=162525 c(q)=3/1300205 c*q^8=0.9013
q=7: M_q=6725601 N=3667 C(N+1,2)=6725278 C(N+2,2)=6728946 A_q=6725275/3 c(q)=9/53802215 c*q^8=0.9643
q=8: M_q=19173961 N=6192 C(N+1,2)=19173528 C(N+2,2)=19179721 A_q=6391175 c(q)=1/17043135 c*q^8=0.9844
q=9: M_q=48427561 N=9841 C(N+1,2)=48427561 C(N+2,2)=48437403 A_q=48427558/3 c(q)=9/387420479 c*q^8=1.0000
chain bound dim V_j <= (j+1)g/3 and sum <= A g: ok for g <= 12, N < 50
q=2, m=1: smallest admissible e = 1 = ceil(9m/3959)
q=2, m=2: smallest admissible e = 1 = ceil(9m/3959)
q=2, m=10: smallest admissible e = 1 = ceil(9m/3959)
q=2, m=1000: smallest admissible e = 3 = ceil(9m/3959)
q=2, m=3959: smallest admissible e = 9 = ceil(9m/3959)
q=2, m=1000000: smallest admissible e = 2274 = ceil(9m/3959)
```

## Anhang 2: Programm zu Teil B

Aufruf: `python3 -I teil_b.py`.

```python
#!/usr/bin/env python3
"""Checks of (7) and (8) in astra-zweiter-term-oben.md section 4 on random examples. Modular arithmetic, no proof.

(7): S = diag(s), T = diag(t) at random points; D_1, D_2 = derivatives on an m-dimensional polynomial space,
     transported to point values, plus a random low-rank perturbation. For random P of degree <= d the matrix
     [D_j, P(S,T)] - (d_j P)(S,T) must satisfy w M y = 0 for all w in U^perp, y in V^perp
     (that is membership in U (x) K^m* + K^m (x) V). Control: degree d+1 must usually fail.
(8): small random instances over F_3: subspaces U_J of K^J, V_J of K^J*, a diagonal Delta with support I;
     whenever Delta lies in U_J (x) K^J* + K^J (x) V_J, check |I| <= dim(U_J cap K^I) + dim(V_J cap K^I*).
"""
import itertools
import random

def rank(rows, p):
    rows = [list(r) for r in rows]
    rk, ncol = 0, (len(rows[0]) if rows else 0)
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def nullspace(rows, n, p):
    """Basis of {x in K^n : rows x = 0}."""
    rows = [list(r) for r in rows]
    piv_cols, rk = [], 0
    for c in range(n):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        piv_cols.append(c); rk += 1
    free = [c for c in range(n) if c not in piv_cols]
    out = []
    for fc in free:
        x = [0] * n; x[fc] = 1
        for i, pc in enumerate(piv_cols):
            x[pc] = (-rows[i][fc]) % p
        out.append(x)
    return out

def mm(a, b, p):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c)) % p for c in bt] for r in a]

def sub(a, b, p):
    return [[(x - y) % p for x, y in zip(r, s)] for r, s in zip(a, b)]

def inv(a, p):
    n = len(a)
    aug = [list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        piv = next(i for i in range(c, n) if aug[i][c] % p)
        aug[c], aug[piv] = aug[piv], aug[c]
        iv = pow(aug[c][c], p - 2, p)
        aug[c] = [x * iv % p for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c]:
                f = aug[i][c]
                aug[i] = [(x - f * y) % p for x, y in zip(aug[i], aug[c])]
    return [r[n:] for r in aug]

def test7(seed, deg_space=9, d=2, trials=20, p=10007):
    rnd = random.Random(seed)
    mons = [(a, b) for tot in range(deg_space + 1) for a in range(tot + 1) for b in [tot - a]]
    m = len(mons)
    pts = [(rnd.randrange(p), rnd.randrange(p)) for _ in range(m)]
    ev = [[pow(s, a, p) * pow(t, b, p) % p for (a, b) in mons] for (s, t) in pts]
    evi = inv(ev, p)
    def deriv(j):
        dm = [[0] * m for _ in range(m)]
        for col, (a, b) in enumerate(mons):
            if j == 0 and a > 0:
                dm[mons.index((a - 1, b))][col] = a % p
            if j == 1 and b > 0:
                dm[mons.index((a, b - 1))][col] = b % p
        return mm(mm(ev, dm, p), evi, p)
    S = [[pts[i][0] if i == k else 0 for k in range(m)] for i in range(m)]
    T = [[pts[i][1] if i == k else 0 for k in range(m)] for i in range(m)]
    I = [[int(i == k) for k in range(m)] for i in range(m)]
    Ds = []
    for j in range(2):
        D = deriv(j)
        u = [rnd.randrange(p) for _ in range(m)]; v = [rnd.randrange(p) for _ in range(m)]
        D = [[(D[i][k] + u[i] * v[k]) % p for k in range(m)] for i in range(m)]  # rank-one perturbation
        Ds.append(D)
    comm = lambda A, B: sub(mm(A, B, p), mm(B, A, p), p)
    E = {}
    for j in range(2):
        E[(j, 0)] = sub(comm(Ds[j], S), I if j == 0 else [[0] * m for _ in range(m)], p)
        E[(j, 1)] = sub(comm(Ds[j], T), I if j == 1 else [[0] * m for _ in range(m)], p)
    rho = max(rank(E[k], p) for k in E)
    # U = sum_j sum_{u<d} S^u im E_{j1}: columns; V = sum_j sum_{v<d} row(E_{j2} T^v): rows
    Ucols, Vrows = [], []
    for j in range(2):
        A = E[(j, 0)]
        for u in range(d):
            Ucols += [list(c) for c in zip(*A)]
            A = mm(S, A, p)
        B = E[(j, 1)]
        for v in range(d):
            Vrows += [list(r) for r in B]
            B = mm(B, T, p)
    dimU, dimV = rank(Ucols, p), rank(Vrows, p)
    Uperp = nullspace(Ucols, m, p)          # row vectors w with w . col = 0
    Vperp = nullspace(Vrows, m, p)          # column vectors y with row . y = 0
    def member(M):
        MY = mm(M, [list(c) for c in zip(*Vperp)], p) if Vperp else []
        if not Uperp or not Vperp:
            return True
        return all(x == 0 for r in mm(Uperp, MY, p) for x in r)
    def poly_mat(coef, which):
        # coef: dict (a,b) -> c ; which: None for P, 0/1 for formal partial
        diag = []
        for (s, t) in pts:
            val = 0
            for (a, b), c in coef.items():
                if which is None:
                    val += c * pow(s, a, p) * pow(t, b, p)
                elif which == 0 and a:
                    val += c * a * pow(s, a - 1, p) * pow(t, b, p)
                elif which == 1 and b:
                    val += c * b * pow(s, a, p) * pow(t, b - 1, p)
            diag.append(val % p)
        return [[diag[i] if i == k else 0 for k in range(m)] for i in range(m)]
    ok7, fail_ctrl = 0, 0
    for _ in range(trials):
        for dd, tally in ((d, 'ok'), (d + 1, 'ctrl')):
            coef = {(a, b): rnd.randrange(p) for tot in range(dd + 1) for a in range(tot + 1) for b in [tot - a]}
            PM = poly_mat(coef, None)
            for j in range(2):
                M = sub(comm(Ds[j], PM), poly_mat(coef, j), p)
                if tally == 'ok':
                    ok7 += member(M)
                else:
                    fail_ctrl += not member(M)
    print(f"(7) seed={seed}: m={m} rho={rho} d={d} dimU={dimU} (<= {2*d*rho}) dimV={dimV} (<= {2*d*rho}); "
          f"deg<=d members: {ok7}/{2*trials}; control deg d+1 non-members: {fail_ctrl}/{2*trials}")
    return ok7 == 2 * trials and dimU <= 2 * d * rho and dimV <= 2 * d * rho

def subspace(rnd, n, k, p):
    return [[rnd.randrange(p) for _ in range(n)] for _ in range(k)]

def test8(seed, trials=20000, p=3):
    rnd = random.Random(seed)
    hits, ok = 0, True
    nontrivial = [0, 0]
    for _ in range(trials):
        n = rnd.randint(1, 4)
        Ug = subspace(rnd, n, rnd.randint(0, n), p)   # generators of U_J (columns)
        Vg = subspace(rnd, n, rnd.randint(0, n), p)   # generators of V_J (rows)
        delta = [rnd.randrange(p) for _ in range(n)]
        I = [i for i in range(n) if delta[i]]
        Uperp = nullspace(Ug, n, p) if Ug else [[int(i == k) for k in range(n)] for i in range(n)]
        Vperp = nullspace(Vg, n, p) if Vg else [[int(i == k) for k in range(n)] for i in range(n)]
        member = all(sum(w[i] * delta[i] * y[i] for i in range(n)) % p == 0 for w in Uperp for y in Vperp)
        if not member:
            continue
        hits += 1
        def cap_dim(gens):
            # dim(span(gens) cap K^I) = dim span - dim of projection to complement of I
            if not gens:
                return 0
            comp = [i for i in range(n) if i not in I]
            proj = [[g[i] for i in comp] for g in gens] if comp else []
            return rank(gens, p) - (rank(proj, p) if comp else 0)
        cu, cv = cap_dim(Ug), cap_dim(Vg)
        if I and Ug and Vg and rank(Ug, p) < n and rank(Vg, p) < n:
            nontrivial[0] += 1
            nontrivial[1] += len(I) == cu + cv
        if len(I) > cu + cv:
            ok = False
            print("counterexample", n, Ug, Vg, delta)
            break
    print(f"(8) seed={seed}: {hits} memberships among {trials} random instances over F_{p}; "
          f"{nontrivial[0]} of them with I nonempty and U_J, V_J both proper ({nontrivial[1]} with equality); "
          f"inequality {'holds in all' if ok else 'FAILS'}")
    return ok

if __name__ == '__main__':
    good = True
    for sd in (1, 2, 3):
        good &= test7(sd)
    good &= test7(4, deg_space=10, d=3, trials=10)
    for sd in (1, 2):
        good &= test8(sd)
    print('ALL OK' if good else 'SOME FAIL')
```

Ausgabe:

```
(7) seed=1: m=55 rho=12 d=2 dimU=46 (<= 48) dimV=25 (<= 48); deg<=d members: 40/40; control deg d+1 non-members: 40/40
(7) seed=2: m=55 rho=12 d=2 dimU=46 (<= 48) dimV=25 (<= 48); deg<=d members: 40/40; control deg d+1 non-members: 40/40
(7) seed=3: m=55 rho=12 d=2 dimU=46 (<= 48) dimV=25 (<= 48); deg<=d members: 40/40; control deg d+1 non-members: 40/40
(7) seed=4: m=66 rho=13 d=3 dimU=66 (<= 78) dimV=38 (<= 78); deg<=d members: 20/20; control deg d+1 non-members: 0/20
(8) seed=1: 9460 memberships among 20000 random instances over F_3; 969 of them with I nonempty and U_J, V_J both proper (724 with equality); inequality holds in all
(8) seed=2: 9414 memberships among 20000 random instances over F_3; 958 of them with I nonempty and U_J, V_J both proper (695 with equality); inequality holds in all
ALL OK
```
