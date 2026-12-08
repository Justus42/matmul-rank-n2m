Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-korang-vier.md` (A₉, u_Ω = 7, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` (kurz KV). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-korang-vier.md`. Weitere Kürzel wie in KV: PR = `claude/chatgpt-a9-profile.md`, OG = `claude/opus-gegenlesung-a9-profile.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`, SÄ = `claude/chatgpt-a9-saettigung.md`, F = `claude/fable-a9-interpolation.md`.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (KV2)–(KV5) | trägt | Keine Korrektur in der Sache. Die Rohpfadform steht in DQ (C2)/(C8), nicht in (C15)/(C21). Die Normierung a_{L,0} = 1 ist keine Wahl. Sie folgt aus z = a⊗q (C2) und q_t = π₀z_t (DQ §1, vor (C5)). Alle Vorzeichen stimmen mod 2 (Anhang). |
| 2. (KV6)/(KV7) | trägt | Keine Korrektur. (KV7) braucht kein c_i ≠ 0. Ergänzen: Die Kontrolle am Ende von §1.2 braucht neben U′ ⊆ Π_β auch D ⊆ E_β, also e_β = 1. Sie ist gleichwertig mit 𝒦_β ⊆ E_β, denn 𝒦_β = B⁻¹(ι_β(U′)). Eine unabhängige zweite Begründung ist sie nicht. |
| 3. (KV8)/(KV9) | trägt | Keine Korrektur. h liegt in genau einem Block X_{P_L}, auf jeder Geraden, Ausnahmegeraden eingeschlossen. ν_L ∈ im M_{P_L}(β) folgt aus der Blocktreue. (KV4) ist für den Schluss entbehrlich. |
| 4. (KV10), §2 | trägt | Keine Korrektur. Alle zehn Geraden werden gezählt, denn 𝒦_β enthält die Lifts aller zehn. Der Schluss benutzt ρ nirgends, also auch nicht die Eindeutigkeit der Nullstelle. Die Aufteilung nach ρ ist entbehrlich. ρ = 3 entfällt ohnehin, weil e_β = 1 eine Nullstelle von K₂ verlangt. |
| 5. Gegenprobe δ = 1 | trägt | Kein Eingang, der nur für δ = 1 belegt ist. Benutzt werden der Rahmen, (A2) und (F10) für beliebiges δ, die Blockzerlegung, (C2)/(C3)/(C8) und die kubische Unisolvenz. S1–S20, (P2), (F11) und T8/T9 kommen nur in Nebenbemerkungen vor. |

**hergeleitet (Prosa)** — Gesamturteil: Der neue Lokalisierungsschritt (KV5)–(KV9) und die Kapazitätsrechnung (KV10) tragen unter den übernommenen Eingängen. Ich habe keinen Rechen- oder Schlussfehler gefunden. Die Korrekturen betreffen Zitate und eine fehlende Teilbegründung, keine Aussage. Kern des Arguments ist allein die Inklusion 𝒦_β ⊆ E_β, die (A2) für (δ,m) = (4,12) liefert. Der Ausschluss reicht nur so weit wie die übernommenen SC/FE-Eingänge. Diese Gegenlesung prüft sie nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Gelesen auf `main` bei `24ee9c0232543999717041fbfffe88213bee515d`:

| Datei | Blob | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-korang-vier.md` | `fae4eaff` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` | `c0e690ef` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` | `eed492cf` | ganz |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md` | `902d275e` | ganz |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e` | §0–§6 (Zeilen 1–309) |
| `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` | `026c8970` | §0 |
| `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` | `b8ede3f5` | §4, §5 |

**hergeleitet (Prosa)** — Offenlegung: In DQ habe ich über (C12)–(C21) und §3–§6 hinaus auch §0–§2 gelesen. Dort stehen (C2), (C3), (C5) und (C8), auf die KV sich für die Rohpfadform, π_i = π₀A_i und die Normierung stützt. `chatgpt-a9-typ3.md` habe ich nicht geöffnet. Keine Datei `pruefung-*`, kein `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und keine Übergabe geöffnet. Sichtbar war die Betreffzeile des letzten Merge-Commits auf `main`. Ich habe sie nicht als Eingang benutzt. Kein Fremdmodell, kein Subagent. Ein Rechenblock: `python3 -I -B` mit sympy 1.14.0, für den Block installiert, Laufzeit unter einer Sekunde. Code und Rohausgabe im Anhang.

**übernommen (Quelle)** — Bezeichnungen wie KV §0: V = 𝒱 = ⊕_P X_P mit dim 17, X_P = P²⊗G_P, P₀ = 1, d_P = dim G_P ∈ {1,2}; B = (π₀, π₀T, π₀N), D = ker B = Fk; M(x) = x²I + xT + N, E_β = ker M(β), m_β = dim E_β; ι_β(q,p) = (q, βq+p, βp); Bv_L = (0,q_L,p_L), Bẑ_L = (q_L,p_L,0); 𝒦_β = ⟨βv_L + ẑ_L : L ∈ Ω⟩ + D.

## 1. Kontrollpunkt 1: (KV2)–(KV5)

**übernommen (Quelle)** — DQ (C2): Für jede Stelle gilt z = a⊗q, Tz = b⊗q − a⊗p, Nz = −b⊗p. DQ (C8) gibt im A₉-Rahmen für eine Ω-Stelle (z, l, n^row) = λ(a², a⊗b + b⊗a, b²)⊗n^[2]. DQ §1, vor (C5): q_t = π₀z_t für jede Stelle.

**hergeleitet (Prosa)** — Rohpfad: Mit q = λa⊗ν und p = λb⊗ν wird (C2) zu (KV2), denn b⊗q + a⊗p = λ(b⊗a + a⊗b)⊗ν. **Char 2:** Nur hier passen die Vorzeichen von (C2) zur symmetrischen Form (C8). In anderer Charakteristik wäre b⊗q − a⊗p mit diesem p antisymmetrisch, p müsste dort das Vorzeichen wechseln. KV verweist für (KV2) auf (C15)/(C21). Die Form selbst steht in (C2)/(C8). (C15) und (C21) sind Folgerungen für A_n des Pfades. Das Zitat ist zu berichtigen, die Aussage nicht.

**hergeleitet (Prosa)** — Normierung: Aus z = a⊗q folgt π₀z = a₀q. Mit q = π₀z und q ≠ 0 folgt a₀ = 1. Die Normierung a_{L,0} = 1 ist also durch den Rahmen erzwungen und keine zusätzliche Wahl. b_{L,0} bleibt frei, und KV führt es überall mit.

**hergeleitet (Prosa)** — (KV3): M(β)z = λ(β²a⊗a + β(a⊗b + b⊗a) + b⊗b)⊗ν = λR⊗R⊗ν mit R = βa + b. R ≠ 0, weil a, b unabhängig sind; ν ≠ 0 und λ ≠ 0. Also h ≠ 0. Nachgerechnet mod 2 (Anhang).

**hergeleitet (Prosa)** — Kontraktion: Nach DQ (C3) ist π_i = P_iπ₀ auf jedem Block, also π_i = π₀A_i auf ganz V, und A_i kommutiert mit T, N wegen der Blocktreue. Damit BA_iz = (π_iz, π_iTz, π_iNz). Kontraktion des ersten Faktors von (KV2) gibt Bz = (q, b₀q + p, b₀p) und BA_iz = (a_iq, b_iq + a_ip, b_ip). Differenz: B(A_i − a_iI)z = (0, (b_i + a_ib₀)q, (b_i + a_ib₀)p) = c_iBv_L. **Char 2:** c_i = b_i + a_ib₀ ist das c_i = b_i − a_ib₀ aus DQ (C4); die beiden a_ip heben sich in jeder Charakteristik auf, das dritte Vorzeichen −c_ip in (C4) wird zu +c_ip. (KV5) gilt. Komponentenweise nachgerechnet mod 2 (Anhang).

**Urteil: trägt.** Zitat (C15)/(C21) durch (C2)/(C8) ersetzen; Herkunft von a_{L,0} = 1 aus q_t = π₀z_t nennen.

## 2. Kontrollpunkt 2: (KV6)/(KV7)

**hergeleitet (Prosa)** — Lifts modulo D: Bz = Bẑ_L + b₀Bv_L, also z + b₀v_L + ẑ_L ∈ D. **Char 2:** sonst z − b₀v_L − ẑ_L. Aus (KV5): (A_i − a_iI)z + c_iv_L ∈ D. Addition von βv_L + ẑ_L ∈ 𝒦_β gibt z + (β+b₀)v_L ∈ 𝒦_β. **Char 2:** 2ẑ_L = 0. Direkt: B(z + (β+b₀)v_L) = ι_β(q,p) (Anhang).

**übernommen (Quelle)** — PR (A2) mit der Ergänzung OG §4: dim(𝒦_β ∩ E_β) = m_β − δ_β für jede Klasse. Für (4,12) ist das 8 = dim 𝒦_β, also 𝒦_β ⊆ E_β.

**hergeleitet (Prosa)** — (KV6): M(β)z = (β+b₀)M(β)v_L. Wäre β + b₀ = 0, so wäre h = 0 entgegen (KV3). Richtig.

**hergeleitet (Prosa)** — (KV7): u_i = (β+b₀)(A_i − a_iI)z + c_iz ist modulo D gleich c_i(z + (β+b₀)v_L). Das liegt in 𝒦_β, für c_i = 0 ist es null. Wegen D ⊆ 𝒦_β gilt u_i ∈ 𝒦_β ⊆ E_β. Es wird nirgends durch c_i geteilt. Mit [A_i, M(β)] = 0 folgt ((β+b₀)(A_i − a_iI) + c_iI)h = 0. Richtig, auch wenn ein c_i null ist. Für c_i = 0 sagt (KV7) A_ih = a_ih; das ist mit (KV8) verträglich. Der Satz „Mindestens eines der c_i ist ungleich null“ stimmt, wird aber nicht gebraucht.

**hergeleitet (Prosa)** — Kontrolle am Ende von §1.2: Bu_i = c_iι_β(q,p) stimmt (Anhang). Der Schluss „U′ ⊆ Π_β, daher B⁻¹(ι_β(U′)) ⊆ E_β“ ist so unvollständig. Aus U′ ⊆ Π_β folgt nur ι_β(U′) ⊆ B(E_β). Für das ganze Urbild braucht man zusätzlich ker B = D ⊆ E_β, also e_β = 1. Beides gilt hier nach (E2) und (A2). Mit dieser Ergänzung trägt die Kontrolle. Sie ist aber keine unabhängige Begründung: Wegen D ⊆ 𝒦_β und B(𝒦_β) = ι_β(U′) ist 𝒦_β = B⁻¹(ι_β(U′)), also sagt sie dasselbe wie 𝒦_β ⊆ E_β. Unabhängig ist sie nur von der Wahl der Lifts, und das sagt KV auch.

**Urteil: trägt.** Satz ergänzen: „und e_β = 1, also D ⊆ E_β“.

## 3. Kontrollpunkt 3: (KV8)/(KV9)

**hergeleitet (Prosa)** — Genau ein Block: Ist h_P = pr_Ph ≠ 0, so gibt (KV7) auf X_P den Skalar (β+b₀)(P_i − a_i) + c_i = 0, also (β+b₀)P_i = βa_i + b_i für i = 1, 2. Für i = 0 ist das wegen P₀ = a₀ = 1 die Identität β + b₀ = β + b₀. Mit (KV6) ist P = R/R₀ eindeutig. Also hat h höchstens eine nichtverschwindende Blockkomponente. Wegen h ≠ 0 hat es genau eine, und P_L = R/R₀ ist ein Y-Blockpunkt. Der Schluss benutzt weder Regularität noch Defekt noch die Zahl der Blöcke auf L. Er gilt also auch auf einer Ausnahmegeraden. Die Vorsicht in DQ nach (C15) betrifft den schwächeren Eingang K₂(β,1) = 0 allein. Hier kommt 𝒦_β ⊆ E_β hinzu. P_L ∈ L, weil R ∈ ⟨a,b⟩. (KV4) ist damit eine Folgerung und für den Schluss entbehrlich. Nachgerechnet: R_i − (β+b₀)a_i + c_i ≡ 0 mod 2 für i = 0, 1, 2 (Anhang).

**hergeleitet (Prosa)** — (KV9): h liegt in X_{P_L}. Wegen der Blocktreue ist h = pr_{P_L}h = M_{P_L}(β)pr_{P_L}z. Ferner R⊗R = R₀²P_L⊗P_L, also h = λR₀²P_L²⊗ν mit λR₀² ≠ 0. Unter X_P ≅ G_P heißt das ν_L ∈ im M_{P_L}(β). Richtig. **Char 2:** Verträglichkeitsprobe: ν_L ∈ G_{P_L} ⊆ (P_L^[2])^⊥ verlangt Σn_i²P_i² = (n·P)² = 0. Das gilt, weil P_L auf L liegt; in Charakteristik 2 ist die Quadratsumme das Quadrat der Summe (Anhang).

**Urteil: trägt.**

## 4. Kontrollpunkt 4: (KV10) und §2

**hergeleitet (Prosa)** — Alle zehn Geraden: 𝒦_β ist mit den Lifts aller zehn L gebildet. dim 𝒦_β = 8 bleibt richtig, weil B das Erzeugnis auf ι_β(U′) abbildet. Jeder Schritt in §1.2 benutzt für ein festes L nur (C2)/(C8), die beiden Lifts und 𝒦_β ⊆ E_β. Keiner unterscheidet defekte, reguläre oder Ausnahmegeraden. Also bekommt jede der zehn Geraden genau einen Punkt P_L, und Σ_P t_P = 10.

**hergeleitet (Prosa)** — Kapazität: (KV1) ist reine Rang-Nullität, Σ_P rk M_P(β) = rk M(β) = 17 − m_β = 5. Dafür braucht man weder die Produktbasis noch die Halbeinfachheit. Die Absätze über ℓ_s und die Injektivität von π₀ auf im M(β) stimmen, werden aber nicht gebraucht. r_P = 0: keine Bildrichtung. r_P = 1: Zwei Geraden am selben P hätten proportionale ν. **Char 2:** Der Frobenius ist injektiv, also wären die Normalen proportional und die Geraden gleich. r_P = 2: Alle t_P Geraden gehen durch P. Ihre Normalen liegen auf einer dualen Geraden, dort sind Kubiken binäre Kubiken mit Raum der Dimension 4. Also t_P ≤ 4 nach Unisolvenz. b₁ + 2b₂ = 5 gibt höchstens b₁ + 4b₂ = 5 + 2b₂ ≤ 9 < 10. Richtig (Anhang: Frobenius über GF(4), GF(8) und Kapazitätsmaximum).

**hergeleitet (Prosa)** — ρ = 1: Die Kette 𝒦_β ⊆ E_β ⇒ (KV5)–(KV10) benutzt ρ nicht. Weder die Eindeutigkeit der Nullstelle von K₂ noch die Faktorisierung K₂(x,1) = (x+β)(x+γ)k wird gebraucht. Der Schluss gilt bei ρ = 1 unverändert, auch wenn γ ebenfalls eine Klasse (4,12) trägt: Jede solche Klasse wird für sich ausgeschlossen. ρ = 3 ist ohnehin ausgeschlossen, weil e_β = 1 heißt K₂(β,1) = M(β)k = 0. Bei ρ = 3 hat K₂ keine Nullstelle, denn k, Tk, Nk sind unabhängig. Die Fallteilung nach ρ in KV ist also richtig, aber entbehrlich. Die Angaben in §2 zu γ, T8/T9 und DQ §5 sind Nebenbemerkungen.

**Urteil: trägt.**

## 5. Kontrollpunkt 5: Gegenprobe auf δ = 1

**hergeleitet (Prosa)** — Die tragenden Eingänge und ihre Reichweite:

| Eingang | wo benutzt | belegt für |
|---|---|---|
| Rahmen V, B, D, X_P = P²⊗G_P, Blocktreue | überall | allgemein (SÄ §0, PR §0) |
| (C2), (C3), (C8), q_t = π₀z_t | (KV2), (KV5) | jede Stelle (DQ §1–§2) |
| dim(𝒦_β ∩ E_β) = m_β − δ_β, also (A2) | 𝒦_β ⊆ E_β | jede Klasse; braucht Gleichheit in (F9) über (F10), OG §4 |
| (E2), e_β = 1 | Kontrolle §1.2 | jede Klasse (PR §1, OG §1) |
| kubische Unisolvenz, verschiedene Normalen | (KV10) | Rahmen (SÄ §0) |

**hergeleitet (Prosa)** — Nicht im tragenden Weg: S1–S20 aus SÄ, die nur Dreierklassen betreffen; (P1)/(P2); (F11); T8/T9; DQ §4/§5. T8 in der Bemerkung zu (KV9) folgt hier direkt: k ∈ E_β = ⊕_P ker M_P(β), also k_P ∈ ker M_P(β) für P ∈ K. Die Formel βq_s + p_s = P⊗T_Ph_s in §1.1 gilt für jede Y-Stelle, nicht nur bei δ = 1, und wird nicht gebraucht. Ich finde keinen stillschweigenden Eingang, der nur für δ = 1 belegt ist.

**hergeleitet (Prosa)** — Reichweite des Lemmas: Die Lokalisierung braucht genau 𝒦_β ⊆ E_β, also m_β − δ_β = 8. Nach (E1) und Σε = 1 ist das nur (δ,m) = (4,12). Für andere Klassen liefert KV nichts. Das entspricht der Abgrenzung in KV §3.

**offen** — Nicht nachgesehen: die Zahl 31 von 83. Der Auftrag nennt die Zählung bereits nachgesehen. Ebenso wenig sind die übernommenen Eingänge (A2), (F10), die kubische Unisolvenz und der SC/FE-Rahmen selbst nachgesehen. Der Ausschluss ist konditional auf sie.

**Urteil: trägt.**

## Anhang: Rechenblock

Aufruf: `python3 -I -B -u kontrolle_korang_vier.py` (sympy 1.14.0). Rechnung über ℤ[Symbole], reduziert mod 2. ν ist ein allgemeiner Vektor, nur in der Verträglichkeitsprobe gilt ν = n^[2] mit n = a × b.

```python
# Symbolic checks for chatgpt-a9-korang-vier.md (characteristic 2).
# Identities are computed over Z[symbols] and reduced mod 2.
from itertools import product
from sympy import symbols, Poly, expand

def mod2(e, gens):
    e = expand(e)
    if e == 0:
        return 0
    p = Poly(e, *gens)
    t = {m: c % 2 for m, c in p.terms() if c % 2}
    return Poly(t, *gens).as_expr() if t else 0

be, lam = symbols('beta lam')
a1, a2, b0, b1, b2, n0, n1, n2 = symbols('a1 a2 b0 b1 b2 n0 n1 n2')
G = (be, lam, a1, a2, b0, b1, b2, n0, n1, n2)
a = [1, a1, a2]                       # normalization a_0 = 1
b = [b0, b1, b2]
nu = [n0, n1, n2]                     # nu = n^[2] is only used as a vector here

def outer3(u, v, w):
    return {(i, j, k): u[i] * v[j] * w[k] for i, j, k in product(range(3), repeat=3)}

def add(*ts):
    return {key: sum(t[key] for t in ts) for key in ts[0]}

def scal(c, t):
    return {key: c * val for key, val in t.items()}

def iszero(t):
    return all(mod2(v, G) == 0 for v in (t.values() if isinstance(t, dict) else t))

def contract(i, t):                   # pi_i: contraction of the first factor with e_i
    return [t[(i, j, k)] for j, k in product(range(3), repeat=2)]

def vec(u, w):                        # u (x) w in W = F^3 (x) F^3, flattened
    return [u[j] * w[k] for j, k in product(range(3), repeat=2)]

def vadd(*vs):
    return [sum(c) for c in zip(*vs)]

def vscal(c, v):
    return [c * x for x in v]

# (KV2) raw path: z = lam a.a.nu, Tz = lam (a.b + b.a).nu, Nz = lam b.b.nu
z = scal(lam, outer3(a, a, nu))
Tz = scal(lam, add(outer3(a, b, nu), outer3(b, a, nu)))
Nz = scal(lam, outer3(b, b, nu))
q = vscal(lam, vec(a, nu))
p = vscal(lam, vec(b, nu))

print("== (KV2): z = a(x)q, Tz = b(x)q + a(x)p, Nz = b(x)p ==")
aq = {(i, j, k): a[i] * q[3 * j + k] for i, j, k in product(range(3), repeat=3)}
bq = {(i, j, k): b[i] * q[3 * j + k] for i, j, k in product(range(3), repeat=3)}
ap = {(i, j, k): a[i] * p[3 * j + k] for i, j, k in product(range(3), repeat=3)}
bp = {(i, j, k): b[i] * p[3 * j + k] for i, j, k in product(range(3), repeat=3)}
print("z - a(x)q          :", iszero(add(z, scal(-1, aq))))
print("Tz - b(x)q - a(x)p :", iszero(add(Tz, scal(-1, bq), scal(-1, ap))))
print("Nz - b(x)p         :", iszero(add(Nz, scal(-1, bp))))

print("== (KV3): h = M(beta) z = lam R(x)R(x)nu, R = beta a + b ==")
R = [be * a[i] + b[i] for i in range(3)]
h = add(scal(be**2, z), scal(be, Tz), Nz)
print("h - lam R.R.nu = 0 mod 2:", iszero(add(h, scal(-lam, outer3(R, R, nu)))))

Bz = (contract(0, z), contract(0, Tz), contract(0, Nz))
print("== B z = (q, b0 q + p, b0 p) ==")
print("components:", iszero(vadd(Bz[0], vscal(-1, q))),
      iszero(vadd(Bz[1], vscal(-b0, q), vscal(-1, p))),
      iszero(vadd(Bz[2], vscal(-b0, p))))

print("== (KV5): B(A_i - a_i)z = c_i (0, q, p), c_i = b_i + a_i b0 ==")
for i in (1, 2):
    BAz = (contract(i, z), contract(i, Tz), contract(i, Nz))   # pi_0 A_i = pi_i
    ci = b[i] + a[i] * b0
    lhs = [vadd(BAz[r], vscal(-a[i], Bz[r])) for r in range(3)]
    rhs = ([0] * 9, vscal(ci, q), vscal(ci, p))
    print(f"  i={i}:", all(iszero(vadd(lhs[r], vscal(-1, rhs[r]))) for r in range(3)))

print("== z + b0 v + zhat in D:  B z + b0 B v + B zhat = 0 mod 2 ==")
Bv = ([0] * 9, q, p)
Bzh = (q, p, [0] * 9)
print("  ", all(iszero(vadd(Bz[r], vscal(b0, Bv[r]), Bzh[r])) for r in range(3)))

print("== z + (beta+b0) v in K_beta:  B(...) = iota_beta(q,p) mod 2 ==")
iota = (q, vadd(vscal(be, q), p), vscal(be, p))
print("  ", all(iszero(vadd(Bz[r], vscal(be + b0, Bv[r]), vscal(-1, iota[r]))) for r in range(3)))

print("== u_i = (beta+b0)(A_i - a_i)z + c_i z;  B u_i = c_i iota_beta(q,p) mod 2 ==")
for i in (1, 2):
    BAz = (contract(i, z), contract(i, Tz), contract(i, Nz))
    ci = b[i] + a[i] * b0
    Bu = [vadd(vscal(be + b0, vadd(BAz[r], vscal(-a[i], Bz[r]))), vscal(ci, Bz[r])) for r in range(3)]
    print(f"  i={i}:", all(iszero(vadd(Bu[r], vscal(-ci, iota[r]))) for r in range(3)))

print("== (KV7)->(KV8): (beta+b0)(P_i - a_i) + c_i = 0 at P = R/R_0, i.e. R_i - (beta+b0)a_i + c_i ==")
for i in (0, 1, 2):
    ci = b[i] + a[i] * b0
    print(f"  i={i}:", mod2(R[i] - (be + b0) * a[i] + ci, G), " (R_0 = beta + b0:", mod2(R[0] - be - b0, G) == 0, ")")

print("== (KV9) consistency: nu = n^[2] with n = a x b is orthogonal to R^[2] in char 2 ==")
n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
print("  n.R =", mod2(sum(n[i] * R[i] for i in range(3)), G),
      "; n^[2].R^[2] =", mod2(sum(n[i]**2 * R[i]**2 for i in range(3)), G))

print("== Frobenius: over GF(4), GF(8) squares of non-proportional vectors are non-proportional ==")
def gf(k, mod):
    def mul(x, y):
        r = 0
        while y:
            if y & 1:
                r ^= x
            y >>= 1
            x <<= 1
            if x >> k:
                x ^= mod
        return r
    return mul
for k, mod in ((2, 0b111), (3, 0b1011)):
    mul = gf(k, mod)
    els = range(1 << k)
    pts = set()
    for v in product(els, repeat=3):
        if any(v):
            # projective normalization: first nonzero coordinate = 1
            j = next(i for i in range(3) if v[i])
            inv = next(c for c in els if mul(c, v[j]) == 1)
            pts.add(tuple(mul(inv, x) for x in v))
    sq = {}
    for v in pts:
        s = tuple(mul(x, x) for x in v)
        sq.setdefault(s, []).append(v)
    print(f"  GF({1 << k}): {len(pts)} projective points, {len(sq)} distinct squared points,",
          "injective" if len(pts) == len(sq) else "NOT injective")

print("== five concurrent lines: cubic evaluations at five normals on a dual line ==")
t, u0, u1, u2, w0, w1, w2 = symbols('t u0 u1 u2 w0 w1 w2')
mons = [(i, j, 3 - i - j) for i in range(4) for j in range(4 - i)]
nn = [u0 + t * w0, u1 + t * w1, u2 + t * w2]       # normals of lines through a fixed point
degs = [Poly(expand(nn[0]**e0 * nn[1]**e1 * nn[2]**e2), t).degree() for e0, e1, e2 in mons]
print("  max degree in t of the ten cubic monomials along the pencil:", max(degs),
      "-> column space inside span(1,t,t^2,t^3), rank of any 5 rows <= 4")

print("== (KV10): capacity over all r-distributions with sum r_P = 5 ==")
best = max(b1_ + 4 * b2_ for b2_ in range(3) for b1_ in range(6) if b1_ + 2 * b2_ == 5)
print("  max capacity =", best, "< 10:", best < 10)
```

Rohausgabe:

```
== (KV2): z = a(x)q, Tz = b(x)q + a(x)p, Nz = b(x)p ==
z - a(x)q          : True
Tz - b(x)q - a(x)p : True
Nz - b(x)p         : True
== (KV3): h = M(beta) z = lam R(x)R(x)nu, R = beta a + b ==
h - lam R.R.nu = 0 mod 2: True
== B z = (q, b0 q + p, b0 p) ==
components: True True True
== (KV5): B(A_i - a_i)z = c_i (0, q, p), c_i = b_i + a_i b0 ==
  i=1: True
  i=2: True
== z + b0 v + zhat in D:  B z + b0 B v + B zhat = 0 mod 2 ==
   True
== z + (beta+b0) v in K_beta:  B(...) = iota_beta(q,p) mod 2 ==
   True
== u_i = (beta+b0)(A_i - a_i)z + c_i z;  B u_i = c_i iota_beta(q,p) mod 2 ==
  i=1: True
  i=2: True
== (KV7)->(KV8): (beta+b0)(P_i - a_i) + c_i = 0 at P = R/R_0, i.e. R_i - (beta+b0)a_i + c_i ==
  i=0: 0  (R_0 = beta + b0: True )
  i=1: 0  (R_0 = beta + b0: True )
  i=2: 0  (R_0 = beta + b0: True )
== (KV9) consistency: nu = n^[2] with n = a x b is orthogonal to R^[2] in char 2 ==
  n.R = 0 ; n^[2].R^[2] = 0
== Frobenius: over GF(4), GF(8) squares of non-proportional vectors are non-proportional ==
  GF(4): 21 projective points, 21 distinct squared points, injective
  GF(8): 73 projective points, 73 distinct squared points, injective
== five concurrent lines: cubic evaluations at five normals on a dual line ==
  max degree in t of the ten cubic monomials along the pencil: 3 -> column space inside span(1,t,t^2,t^3), rank of any 5 rows <= 4
== (KV10): capacity over all r-distributions with sum r_P = 5 ==
  max capacity = 9 < 10: True
```

**hergeleitet (Prosa)** — Lesehinweis: Der Block prüft die Identitäten des Rohpfades und der B-Bilder, nicht den Rahmen. Die Inklusion 𝒦_β ⊆ E_β ist Eingang und wird nicht nachgerechnet. Die Frobenius- und Kubikproben sind Stichproben bzw. eine Gradzählung, keine Herleitung.
