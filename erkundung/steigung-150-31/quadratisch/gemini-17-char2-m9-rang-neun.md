Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Charakteristik 2 für ⟨3,2,9⟩, Fall A, Zweig (V1), Rang neun: Schritt 1, Teilschritt 2a und zwei abgebrochene Anläufe zu Schritt 2 bzw. 2b (nur Denkzusammenfassungen und Code), von Justus übermittelt und unverändert eingefügt. Gemini hatte keinen Zugriff auf das Repo. Lesung des Chats: `pruefung-char2-m9-rang-neun.md`.

## Schritt 1

```python
# Pruefung in GF(64) = GF(2)[t]/(t^6 + t + 1), nur Standardbibliothek
import random

MUL = [[0]*64 for _ in range(64)]
for a in range(64):
    for b in range(64):
        x, y, r = a, b, 0
        while y:
            if y & 1: r ^= x
            x <<= 1
            if x & 64: x ^= 67
            y >>= 1
        MUL[a][b] = r

INV = [0]*64
for a in range(1, 64):
    for b in range(1, 64):
        if MUL[a][b] == 1:
            INV[a] = b
            break

SQ = [MUL[a][a] for a in range(64)]
SQRT = [0]*64
for a in range(64):
    SQRT[SQ[a]] = a

def rank_gf64(M):
    rows = [r[:] for r in M]
    m, n = len(rows), len(rows[0])
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = INV[rows[r][c]]
        rr = [MUL[x][inv_p] for x in rows[r]]
        rows[r] = rr
        for i in range(r + 1, m):
            fac = rows[i][c]
            if fac:
                for j in range(c, n):
                    rows[i][j] ^= MUL[fac][rr[j]]
        r += 1
    return r

def sym3_row(n0, n1, n2):
    return [
        MUL[MUL[n0][n0]][n0], MUL[MUL[n0][n0]][n1], MUL[MUL[n0][n1]][n1], MUL[MUL[n1][n1]][n1],
        MUL[MUL[n0][n0]][n2], MUL[MUL[n0][n1]][n2], MUL[MUL[n1][n1]][n2],
        MUL[MUL[n0][n2]][n2], MUL[MUL[n1][n2]][n2], MUL[MUL[n2][n2]][n2]
    ]

# 1. Identitaetstest: M(w*)_w = lam*(n^T E a)^2 und N(w*)_w = lam*(n^T E b)^2
random.seed(1)
ok_MN = True
for _ in range(50):
    C = [[random.randint(0, 63) for _ in range(3)] for _ in range(3)]
    E = [[SQRT[C[i][j]] for j in range(3)] for i in range(3)]
    a = [1, random.randint(0, 63), random.randint(0, 63)]
    b0 = random.randint(0, 63)
    c1, c2 = random.randint(1, 63), random.randint(1, 63)
    b = [b0, MUL[a[1]][b0] ^ c1, MUL[a[2]][b0] ^ c2]
    D = MUL[a[1]][c2] ^ MUL[a[2]][c1]
    n = [D, c2, c1]
    lam = random.randint(1, 63)
    h = [MUL[lam][SQ[n[i]]] for i in range(3)]
    # Direkte Auswertung von M(w*) und N(w*)
    m_dir, n_dir = 0, 0
    for i in range(3):
        for j in range(3):
            m_dir ^= MUL[MUL[C[i][j]][SQ[a[j]]]][h[i]]
            n_dir ^= MUL[MUL[C[i][j]][SQ[b[j]]]][h[i]]
    # Bilinearform n^T E a und n^T E b
    ba, bb = 0, 0
    for i in range(3):
        for j in range(3):
            ba ^= MUL[MUL[n[i]][E[i][j]]][a[j]]
            bb ^= MUL[MUL[n[i]][E[i][j]]][b[j]]
    if m_dir != MUL[lam][SQ[ba]] or n_dir != MUL[lam][SQ[bb]]:
        ok_MN = False
print("Identitaet M(w*)=lam*(n^T E a)^2 und N(w*)=lam*(n^T E b)^2 (50 Stichproben):", ok_MN)

# 2. Gegenprobe: Ohne N(w*)=0 erzwingt M(w*)=0 allein KEINEN Linkseigenvektor:
# Zu beliebigem nicht-skalaren E und 10 allgemeinen n(w) mit rk Sym^3 = 10 existiert a(w) auf L_w mit n^T E a = 0!
E_test = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] # nicht-skalar
pts_n = []
while len(pts_n) < 10:
    n = [random.randint(1, 63), random.randint(1, 63), random.randint(1, 63)]
    # u = n^T E
    u = [0, 0, 0]
    for j in range(3):
        for i in range(3):
            u[j] ^= MUL[n[i]][E_test[i][j]]
    # Kreuzprodukt a_hom = n x u; brauche a_hom[0] != 0
    a_hom = [MUL[n[1]][u[2]] ^ MUL[n[2]][u[1]],
             MUL[n[2]][u[0]] ^ MUL[n[0]][u[2]],
             MUL[n[0]][u[1]] ^ MUL[n[1]][u[0]]]
    if a_hom[0] != 0:
        inv0 = INV[a_hom[0]]
        a = [1, MUL[a_hom[1]][inv0], MUL[a_hom[2]][inv0]]
        # Pruefe n^T a = 0 und n^T E a = 0
        s1 = MUL[n[0]][a[0]] ^ MUL[n[1]][a[1]] ^ MUL[n[2]][a[2]]
        s2 = MUL[u[0]][a[0]] ^ MUL[u[1]][a[1]] ^ MUL[u[2]][a[2]]
        assert s1 == 0 and s2 == 0
        pts_n.append(n)
rk_s3 = rank_gf64([sym3_row(*n) for n in pts_n])
print("Nur M(w*)=0 (ohne N(w*)=0) mit nicht-skalarem E -> rk Sym^3(n):", rk_s3)

# 3. Pruefung: 5 Punkte auf einer Geraden n0 + n1 + n2 = 0 + 5 allgemeine Punkte -> rk Sym^3 <= 9
pts_5col = []
for _ in range(5):
    x = random.randint(1, 63)
    y = random.randint(1, 63)
    pts_5col.append([x ^ y, x, y])
for _ in range(5):
    pts_5col.append([random.randint(1, 63), random.randint(1, 63), random.randint(1, 63)])
print("5 kollineare Normalen + 5 allgemeine -> rk Sym^3(n):", rank_gf64([sym3_row(*n) for n in pts_5col]))


```

```text
Identitaet M(w*)=lam*(n^T E a)^2 und N(w*)=lam*(n^T E b)^2 (50 Stichproben): True
Nur M(w*)=0 (ohne N(w*)=0) mit nicht-skalarem E -> rk Sym^3(n): 10
5 kollineare Normalen + 5 allgemeine -> rk Sym^3(n): 9


```

**Schritt 1 – Kritische Prüfung von Astras Herleitung (`W_P ∩ W_even = 0` und `rk M = 9`), Ergebnis:** **Ja, die Herleitung hält vollständig — Hergeleitet**, unter der einen explizit zu kontrollierenden Bedingung, dass beim Schritt zu den Linkseigenvektoren von `E` neben `M(w*)_ω = 0` auch `N(w*)_ω = 0` (über `S₀(W_P) ⊆ W_P` und die vierte Brent-Gleichung `b_i π(j) ∈ K′`, die in Fall A vorliegt) genutzt wird. *(Transparenzhinweis: Auf die GitHub-Dateien `erkundung/astra-lage-4/schluss.md` und `geruest.md` habe ich keinen direkten Lesezugriff; die Prüfung rekonstruiert und kontrolliert daher die im „Stand“ skizzierte Argumentationskette vollständig aus dem Fall-A-Rahmen.)* Auch die im „Stand“ genannten Begleitaussagen zu `χ`, zur Schranke von höchstens vier Normalen je Faser und zum Verschwinden von `χ` bei genau `d_P` aktiven Zeilen sind **Hergeleitet**.

---

### 1. Rekonstruktion und Prüfung der fünf Glieder von `W_P ∩ W_even = 0`

Sei `F := K(z)` (`char F = 2`), `F_bar` sein algebraischer Abschluss, `P = (p₁, p₂) ∈ P_Y` eine beliebige `a`-Faser von `Y` und `p := (1, p₁, p₂)ᵀ`. Angenommen, es gibt `0 ≠ w* ∈ W_P ∩ W_even`.

* **Glied 1 — Darstellung von `w*` und Frobenius-Quadratwurzel `E` (Hergeleitet):**
Der 8-dimensionale Unterraum `W_even = H_Y + A₁² H_Y + A₂² H_Y` ist das Bild von `H ⊗ ⟨1, X², Y²⟩` unter `ev₂_Y : H ⊗ P₂ → W`. Mit `(h_0, h_1, h_2) := (h₀, h₁₁, h₂₂)` und `(m_0, m_1, m_2) := (1, X², Y²)` hat jedes `w* ∈ W_even` eine Darstellung
`w* = Σ_{i,j=0}^2 c_{ij} · m_j(A) · h_{i,Y}`   mit `C = (c_{ij}) ∈ M₃(F)`.
Da der 1-dimensionale Kern `K₂(H)` von `h₀ · 1 + h₁₁ · X² + h₂₂ · Y² = 0` aufgespannt wird, entspricht er exakt der Einheitsmatrix `I₃`; somit ist `C` eindeutig modulo `F · I₃`, und `w* ≠ 0 ⇔ C ∉ F · I₃`.
In `F_bar` (char 2) besitzt jedes Element eine eindeutige Quadratwurzel `e_{ij} := √c_{ij}`; setze `E := (e_{ij}) ∈ M₃(F_bar)`. Wäre `E = μ I₃` für ein `μ ∈ F_bar`, so folgte `c_{ij} = μ² δ_{ij}` mit `μ² = c_{00} ∈ F`, also `C = c_{00} I₃ ∈ F · I₃` — Widerspruch zu `w* ≠ 0`. Folglich gilt **`E ∉ F_bar · I₃`**.
* **Glied 2 — Auswertung von `M(w*)` und `N(w*)` auf `Ω` (Hergeleitet):**
An jeder Stelle `ω ∈ Ω` sei `a(ω) := (1, a₁(ω), a₂(ω))ᵀ`, `b(ω) := (b₀(ω), b₁(ω), b₂(ω))ᵀ` und `n(ω) := (n₀(ω), n₁(ω), n₂(ω))ᵀ := (Δ(ω), c₂(ω), c₁(ω))ᵀ`. Dann gilt `h_i(ω) = λ(ω) n_i(ω)²` mit `λ(ω) ≠ 0`, und in char 2:
* `n(ω)ᵀ a(ω) = Δ + c₂ a₁ + c₁ a₂ = 0`,
* `n(ω)ᵀ b(ω) = Δ b₀ + c₂(a₁ b₀ + c₁) + c₁(a₂ b₀ + c₂) = 0`,
* da `ω ∈ Ω` eine Rang-zwei-Stelle ist (`(c₁(ω), c₂(ω)) ≠ (0, 0)`), sind `a(ω)` und `b(ω)` linear unabhängig (weil `b(ω) = b₀(ω) a(ω) + (0, c₁(ω), c₂(ω))ᵀ` und `a₀ = 1`), also gilt **`span(a(ω), b(ω)) = n(ω)^⊥`**.
In char 2 folgt aus `(Σ x_k)² = Σ x_k²` sofort:
`M(w*)_ω = Σ_{i,j} e_{ij}² a_j(ω)² · λ(ω) n_i(ω)² = λ(ω) · (n(ω)ᵀ E a(ω))²`.
Entsprechend liefert `N := M ∘ S₀` aus der vierten Brent-Gleichung (`b₀ π(h), b₁ π(a₁ h), b₂ π(a₂ h) ∈ K′` ergeben `M(S₀(h_Y)) = (b₀^Ω)² h_Ω` und `M(S₀(A_i² h_Y)) = (b_i^Ω)² h_Ω` wegen `(b_i π(a_i h))_Y = A_i² S₀(h_Y)` und `(b_i π(a_i h))_Ω = (b_i^Ω)² h_Ω`):
`N(w*)_ω = Σ_{i,j} e_{ij}² b_j(ω)² · λ(ω) n_i(ω)² = λ(ω) · (n(ω)ᵀ E b(ω))²`.


* **Glied 3 — Linkseigenvektoren von `E` über `(V1)` und `S₀(W_P) ⊆ W_P` (Hergeleitet):**
Nach dem in `gemini-15` Schritt 3 hergeleiteten Faserzerlegungssatz (`D = 0 ⇒ K(z)^{Y_P} = W_P ⊕ b₀|_{Y_P} W_P`, `b₀|_{Y_P}² w = S₀(w) + b₀|_{Y_P} T(w)`) ist `S₀` blockdiagonal: **`S₀(W_P) ⊆ W_P`**. Aus `w* ∈ W_P` folgt also auch `S₀(w*) ∈ W_P`.
Für jedes `ω ∈ Ω` mit `P ∉ L_ω` liefert `(V1)` (`m_ω(W_P) = 0`) daher **beide** Gleichungen:
* `M(w*)_ω = m_ω(w*) = 0`, wegen `λ(ω) ≠ 0` also `n(ω)ᵀ E a(ω) = 0`,
* `N(w*)_ω = m_ω(S₀(w*)) = 0`, wegen `λ(ω) ≠ 0` also `n(ω)ᵀ E b(ω) = 0`.
Da `a(ω)` und `b(ω)` den 2-dimensionalen Raum `n(ω)^⊥` aufspannen, verschwindet die Linearform `n(ω)ᵀ E` auf ganz `n(ω)^⊥` und ist daher ein skalares Vielfaches von `n(ω)ᵀ`. Für jedes `ω ∈ Ω` mit `P ∉ L_ω` ist `n(ω)` somit ein **Linkseigenvektor von `E**` (`n(ω)ᵀ E = μ_ω n(ω)ᵀ`).


*Kritischer Prüfhinweis (Hergeleitet):* Der Einsatz von `N(w*)_ω = 0` (also `b_i π(j) ∈ K′` und `S₀(W_P) ⊆ W_P`) ist an dieser Stelle **unverzichtbar**: Aus `M(w*)_ω = 0` allein folgt nur `n(ω)ᵀ E a(ω) = 0`, was für beliebiges nicht-skalares `E` und zehn allgemeine Normalen `n(ω)` mit `rk Sym³(n) = 10` noch lösbar ist (durch Wahl von `[a(ω)] = [n(ω) × (Eᵀ n(ω))] ∈ L_ω`; siehe Gegenprobe in Python unten). Falls `schluss.md` `N(w*)_ω = 0` (oder ein äquivalentes zweites Verschwinden wie die Büschelidentität `(M + μL + μ²N)(w*)_ω = 0`) verwendet, ist der Schluss lückenlos.
* **Glied 4 — Vollständige Jordan-Prüfung von `E ∉ F_bar · I₃` und Kubik aus Geraden (Hergeleitet):**
Die projektive Menge `Eig_L(E) := { [n] ∈ P²(F_bar) : ∃ μ ∈ F_bar, nᵀ E = μ nᵀ }` der Linkseigenvektoren von `E` (d. h. der Rechtseigenvektoren von `Eᵀ`) hat je nach Jordan-Normalform von `Eᵀ` über `F_bar` genau einen der folgenden fünf Typen (der sechste Typ `E = μ I₃` ist durch `E ∉ F_bar · I₃` ausgeschlossen):
1. Drei verschiedene Eigenwerte `μ₁, μ₂, μ₃`: 3 Punkte `{v₁, v₂, v₃}` — überdeckt durch 2 Geraden (eine durch `v₁, v₂`, eine durch `v₃`).
2. Zwei Eigenwerte, diagonalisierbar (Blöcke `1, 1` und `1`): 1 Gerade `L₁` und 1 Punkt `{v₂}` — überdeckt durch 2 Geraden (`L₁` und eine Gerade durch `v₂`).
3. Zwei Eigenwerte, nicht diagonalisierbar (Blöcke `2` und `1`): 2 Punkte `{v₁, v₂}` — überdeckt durch 1 Gerade.
4. Ein Eigenwert, Blöcke `2, 1` (`rk(E − μ I₃) = 1`): 1 Gerade `L₁` — überdeckt durch 1 Gerade.
5. Ein Eigenwert, Block `3` (`rk(E − μ I₃) = 2`): 1 Punkt `{v₁}` — überdeckt durch 1 Gerade.


In allen fünf Fällen liegt `Eig_L(E)` in einer Vereinigung `L′ ∪ L″` von höchstens zwei Geraden in `P²(F_bar)`. Die übrigen Stellen `ω ∈ Ω` mit `P ∈ L_ω` erfüllen `n(ω)ᵀ p = 0`, liegen also auf der einzigen dualen Geraden `P^* ⊆ P²(F_bar)`. Alle 10 Punkte `[n(ω)]` (`ω ∈ Ω`) liegen daher auf der Vereinigung der drei Geraden `P^* ∪ L′ ∪ L″`, also auf der nicht identisch verschwindenden homogenen Kubik `C(n) := ℓ₁(n) ℓ₂(n) ℓ₃(n) ∈ Sym³(F_bar³)` (Produkt der drei Linearformen, ungleich `0` wegen Nullteilerfreiheit von `F_bar[n₀, n₁, n₂]`). Da der Rang der `10 × 10`-Matrix von `Sym³(n)` unter der Körpererweiterung `F ↪ F_bar` erhalten bleibt, ergibt sich `rk Sym³(n) ≤ 9` — Widerspruch zu `rk Sym³(n) = 10`.
Folglich gilt **`W_P ∩ W_even = 0` für jede Faser `P ∈ P_Y**`.
* **Glied 5 — Invertierbarkeit von `T` und `rk M = 9` (Hergeleitet):**
Nach `(V2)` (`T(W_P) ⊆ W_P` für alle `P`, bedingungslos in Fall A) zerfällt der Kern von `T` faserweise: `ker(T) = ⊕_P (ker(T) ∩ W_P)`. Wegen `L = M ∘ T` gilt `ker(T) ⊆ ker(L)`. Weil `L(W_even) = 0`, `dim W_even = 8` und `rk(L) = 9` (also `dim ker(L) = 17 − 9 = 8`) gelten, ist exakt `ker(L) = W_even`. Damit folgt
`ker(T) ∩ W_P ⊆ ker(L) ∩ W_P = W_even ∩ W_P = 0`   für alle `P ∈ P_Y`,
also `ker(T) = 0`. Als Endomorphismus des endlichdimensionalen Raums `W` ist **`T` invertierbar**, und aus `L = M ∘ T` folgt `im(M) = im(L)` sowie **`rk(M) = rk(M ∘ T) = rk(L) = 9`**. Der Unterfall `rk(M) = 10` entfällt im Zweig `(V1)` vollständig.

---

### 2. Mitprüfung der offenen `χ`-Umformulierung und Begleitaussagen — **Hergeleitet**

* **Äquivalenz `rk M = 9 ⇔ ∀P: Σ_{ω: P ∈ L_ω} χ_ω · m_{ω,P} = 0` (Hergeleitet):**
In der Basis `λ · n₀ⁱ n₁ʲ n₂ᵏ` (`i + j + k = 3`) von `F^Ω` ist `im(L) = λ · span(Sym³(n) \ {n₀ n₁ n₂})` exakt gleich `ker(χ)`. Da `im(L) ⊆ im(M)` stets gilt (wegen `L = M ∘ T`), gilt `rk M = 9 ⇔ im(M) = ker(χ) ⇔ χ ∘ M = 0` auf `W`. Wegen `W = ⊕_P W_P` und `(V1)` (`m_ω|_{W_P} = 0` für `P ∉ L_ω`) ist `(χ ∘ M)|_{W_P} = Σ_{ω: P ∈ L_ω} χ_ω · m_{ω,P} ∈ W_P^*`. Die Äquivalenz ist exakt.
* **Höchstens vier Normalen je Faser (`|Ω_P| ≤ 4`, Hergeleitet):**
Lägen `≥ 5` Normalen `[n(ω)]` auf der dualen Geraden `P^*` (`nᵀ p = 0`), so ließe sich durch die übrigen `≤ 5` Punkte in `P²(F)` stets eine nichttriviale Quadrik `Q(n) = 0` legen (da `dim Sym²(F³) = 6 > 5`). Die nichttriviale Kubik `C(n) := (nᵀ p) · Q(n)` verschwände dann auf allen 10 Normalen — Widerspruch zu `rk Sym³(n) = 10`.
* **Verschwinden von `χ` bei genau `d_P` aktiven Zeilen (Hergeleitet):**
Da `M|_{W_P}` injektiv ist (`gemini-16` Schritt 3 §2), spannen die aktiven Zeilen `{ m_{ω,P} : ω ∈ Ω_P, m_{ω,P} ≠ 0 }` den gesamten `d_P`-dimensionalen Dualraum `W_P^*` auf. Gibt es genau `d_P` aktive Zeilen auf `W_P`, so bilden sie notwendig eine Basis von `W_P^*`, sind also linear unabhängig; aus `Σ_{ω ∈ Ω_P} χ_ω · m_{ω,P} = 0` folgt dann `χ_ω = 0` für jede aktive Zeile `ω` auf `W_P`.

---

### 3. Zahlenprüfung in Python (nur Standardbibliothek, `GF(64)`)

```text
Identitaet M(w*)=lam*(n^T E a)^2 und N(w*)=lam*(n^T E b)^2 (50 Stichproben): True
Nur M(w*)=0 (ohne N(w*)=0) mit nicht-skalarem E -> rk Sym^3(n): 10
5 kollineare Normalen + 5 allgemeine -> rk Sym^3(n): 9

```

* *Was diese Ausgaben zeigen (Hergeleitet für die Stichproben):* Test 1 bestätigt rechnerisch die exakte char-2-Identität für `M(w*)` und `N(w*)` an 50 Zufallsdaten in `GF(64)`. Test 2 belegt konkret, dass `M(w*)_ω = 0` allein (ohne `N(w*)_ω = 0`) für ein nicht-skalares `E` durchaus mit `rk Sym³(n) = 10` verträglich ist — `N(w*)_ω = 0` (bzw. ein äquivalenter zweiter Baustein) ist also strukturell notwendig. Test 3 illustriert den Rangabfall auf `9` bei 5 kollinearen Normalen.
* *Was sie NICHT zeigen:* Keine der Ausgaben ersetzt die oben geführten allgemeinen Herleitungen über beliebigem Körper `F` der Charakteristik 2, und sie liefern keine Aussage über die Lösbarkeit der `χ`-Gleichungen in Schritt 2.

---

### Statusübersicht nach Schritt 1

* **Hergeleitet:** Vollständige Rekonstruktion und Verifikation von `W_P ∩ W_even = 0` (über Frobenius-Quadratwurzel `E`, `M(w*)_ω = N(w*)_ω = 0`, Linkseigenvektoren von `E`, alle fünf nicht-skalaren Jordan-Typen und Kubik aus drei Geraden gegen `rk Sym³ = 10`), daraus Invertierbarkeit von `T` und `rk M = 9`; ferner die `χ`-Umformulierung, `|Ω_P| ≤ 4` und `χ_ω = 0` bei genau `d_P` aktiven Zeilen.
* **Skizze:** Keine.
* **Offen:** Nur die textliche Gegenprüfung in `erkundung/astra-lage-4/schluss.md` selbst (mangels Dateizugriff), ob dort tatsächlich `N(w*)_ω = 0` (oder ein äquivalentes Argument) für den Schritt `n(ω)ᵀ E b(ω) = 0` verwendet wurde; inhaltlich steht der Schritt im Fall-A-Rahmen vollständig. Weiterhin offen ist Schritt 2 (Ausschluss von `rk M = 9` über `χ`).

Stopp nach Schritt 1 — ich warte auf dein **OK** für Schritt 2.

## Erster Anlauf zu Schritt 2 (abgebrochen, Denkzusammenfassung)

```text
Analyzed step requirements
Reviewed the specific constraints for the second phase, noting the required classification terms and the restriction on programming libraries to ensure proper procedural adherence.

Derived weighted sum identity
Proved analytically without computational tools that the linear functional is non-zero across the ten domain points, ensuring the weighted sum does not vanish entirely on the specified fiber.

Evaluated characteristic two cubic identities
Proved that the mixed monomial product n zero n one n two vanishes identically in characteristic two because the coefficient six reduces to zero, placing all cubic forms without this mixed term into the nine-dimensional subspace.

Evaluated functional composition and lower bounds
Proved analytically that composing the linear functional with the operators yields zero across the entire domain, and established a lower bound on the non-zero support set by evaluating polynomial evaluations on fiber points.

Analyzed point configurations and geometric intersections
Proved through case-by-case combinatorial analysis of support set sizes up to six that no configuration can simultaneously avoid the point omega zero while satisfying the vanishing polynomial conditions across the projective plane.

Proved subspace invariance
Demonstrated analytically that the nine-dimensional polynomial subspace spanned by linear forms times squared linear forms is strictly invariant under the general linear group in characteristic two because substitution preserves the absence of mixed cubic terms.

Analyzed Vandermonde matrix and conic configurations
Proved that three collinear points force the corresponding weights to vanish through an invertible Vandermonde determinant, and demonstrated that six points on a smooth conic produce a cubic form outside the nine-dimensional subspace, leading to a contradiction.

Analyzed incidence matrices and active fiber pairs
Proved that each index corresponds to at least three active fibers where the linear functional does not vanish, establishing a lower bound of thirty active pairs to evaluate fiber contributions.

Analyzed fiber operator roots
Proved that the evaluation operator matrix combined with linear and quadratic shift operators evaluated at reciprocal values of the base function roots vanishes identically across each fiber domain.

Derived determinant identities
Proved that the characteristic polynomial of the block multiplication matrix equals the product of linear factors over the fiber domain, linking the determinant of the operator pencil directly to the values of the base function.

Derived square root vanishing equations
Proved analytically in characteristic two that the summation over all domain points using square roots of the linear functional and base weights vanishes identically for all mixed products of the vector components.

Analyzed individual fiber dimensions
Proved that restricting the linear and quadratic shift operators to individual fibers yields dimension constraints where operator images remain supported on small subsets of at most four indices.

Analyzed cubic subspace intersections
Proved that the intersection of the vanishing ideal for points outside the support and the nine-dimensional subspace has dimension equal to the support size minus one, linking the operator image directly to codimension constraints.

Analyzed linear functional parameterizations
Proved that evaluating the linear functional combination across line coordinates yields scalar multiples of polynomial evaluations at specific projective intersection points, establishing direct vanishing conditions at target roots.

Analyzed ideal subspace dimensions
Proved that the product of the ideal vanishing at point P and the polynomial space has dimension fifteen, matching the direct sum of remaining fiber spaces when the fiber dimension is two.

Analyzed linear functional determinants
Proved that the determinant of the linear operator combination vanishes on active fibers by connecting scalar parameter ratios directly to the roots of base functions across distinct projective points.

Analyzed fiber operator dimensions
Proved that restricting the linear functional to one-dimensional fibers yields a distinct sixteenth element in the direct sum decomposition, linking the vanishing conditions directly to specific coefficient evaluations.

Analyzed fiber operator identities
Proved analytically that the combined linear, quadratic, and shift operators evaluated across 2-dimensional fiber domains equal scalar multiples of squared vector components for every domain point.

Evaluated support set cardinality
Proved through algebraic evaluation of linear and quadratic forms that the support set cardinality must be at least six, eliminating all smaller configurations.

Evaluated support set cardinality
Proved through combinatorial case analysis and conic intersections that the support set cardinality must be at least six, establishing that six points in general position on a smooth conic produce a cubic form outside the nine-dimensional subspace.

Analyzed nucleus conic configurations
Proved that five points on a smooth conic plus its nucleus form a hyperoval configuration in characteristic two, producing a non-zero evaluation at the nucleus that contradicts the vanishing ideal conditions across the support set.

Analyzed hyperoval support configurations
Proved that six points formed by a five point hyperoval on a smooth conic plus its nucleus in characteristic two yield a non zero mixed monomial product, confirming that support cardinality six is achievable.

Analyzed linear vector spaces
Proved that the three row vectors spanning the operator space are strictly linear independent across each coordinate line by computing a non-zero determinant from the basis evaluations.

Analyzed three-dimensional fiber spans
Proved that three two-dimensional fibers on a line yield independent linear functionals that span the three-dimensional space, expressing base polynomials through Vandermonde coefficients to derive exact scalar multiples on fiber subsets.

Analyzed mixed fiber operator proportions
Proved that evaluating linear and quadratic operator combinations across mixed one-dimensional and two-dimensional fibers forces scalar proportionality constraints on the base function components for specific fiber configurations.

Analyzed linear line configurations
Proved that restricting the rank nine operator across one-dimensional fibers on a line yields consistent matrix spans, and evaluated kernel dimensions to resolve vector space constraints.

Analyzed operator pencil rank
Proved that the operator pencil maintains constant rank and kernel for generic parameters, and expanded the matrix identity into sixteen linear equations for the ten component weights.

Analyzed matrix rank dependencies
Proved through matrix identity checks that linear and quadratic operator equations do not automatically reduce to zero when the base matrix relation holds, confirming that rank deficiency conditions require specific fiber evaluations across all ten domain points.

Analyzed fiber vanishing relations
Proved analytically that combining evaluation operators across distinct fiber points forces polynomial combinations to vanish on shared subdomains, establishing precise scalar constraints on active fiber weights.

Analyzed Vandermonde operator proportions
Proved that evaluating polynomial operator relations across three active fiber points yields invertible Vandermonde matrices that explicitly determine component proportions independently of the base function.

Analyzed vector component proportions
Proved that evaluating operator ratios across distinct fiber points yields exact quadratic vector component identities matching scaled root sums in characteristic two.

Analyzed even subspace mappings
Proved analytically that mapping the even subspace through the linear shift operator yields zero only when specific vector components satisfy strict orthogonality constraints across all domain points.

Analyzed dual kernel intersections
Proved that the intersection of the even subspace kernel and operator kernels forces specific matrix weights to vanish, deriving a contradiction against non-zero component constraints through dual formulations and matrix rank conditions.

Derived cubic relation identities
Proved analytically in characteristic two that combining the nine quadratic shift identities with the base relation forces the cubic cross-product terms to match specific linear combinations across active domain points.

Analyzed parameter scaling constraints
Proved that scaling the ten normal vectors changes the quadratic functional identities by a reciprocal scalar factor, establishing that the resulting vanishing equations are strictly dependent on the fixed homogeneous scaling of the underlying domain components.

Analyzed scaling parameters
Proved that scaling the ten normal vectors modifies the quadratic functional identities by reciprocal scalar factors, establishing that the resulting vanishing equations depend strictly on the homogeneous domain scaling constraints.

Analyzed algebraic fiber constraints
Proved through incidence combinatorics that point configurations alone cannot force a contradiction, requiring an algebraic mechanism where the invertibility and rank properties of the fiber operators restrict the even subspace intersections.

Analyzed operator image rank conditions
Proved that scaling the ten normal vectors modifies the quadratic functional image space by reciprocal scalar factors, establishing that the resulting subspace inclusion equations depend directly on the homogeneous scaling constraints and component distributions.

Analyzed parameter counting equations
Proved by counting nine scaling parameters, ten line point positions, and ten vector parameters that twenty-nine free parameters meet thirty-four matrix and fiber operator equations.

Analyzed fiber operator eigenvectors
Proved that two-dimensional fiber operators possess at most two common left eigenvectors, forcing linear independence across distinct domain points and restricting scalar matrix configurations to specific square root values.

Analyzed fiber operator dimensions and sum constraints
Proved that restricting the operator image to fiber intersections with the kernel hyperplane limits 2-dimensional fiber dimensions strictly to four elements, constraining total active indices across the nine domain points.

Analyzed fiber alignment limits
Proved that combining incidence upper bounds with the one-dimensional fiber alignment condition restricts each one-dimensional fiber to at most one aligned line, forcing strict uniqueness constraints on projective point coordinates.

Analyzed active fiber counts
Proved that evaluating line configurations and fiber dimensions under a one-dimensional and eight two-dimensional fiber distribution yields exactly twenty-nine active incidences, confirming consistent combinatorial bounds.

Analyzed fiber operator scalars
Proved that fiber operators on two-dimensional domains with at least three active points act as scalar matrices, forcing linear functional combinations to align with specific parameter roots and incidence bounds.

Evaluated fiber sum non-vanishing
Proved through fiber decomposition and projective line evaluations that the weighted operator sum does not vanish identically on the specified domain points, yielding a strict matrix rank contradiction.

Analyzed degenerate operator pencils
Proved that parameterizing the operator pencil at fiber root inverses forces the evaluated composite matrix to vanish on the fiber domain spaces, establishing precise scalar kernel identities across the projective coordinates.

Analyzed fiber sum identities
Proved that combining linear and quadratic operator restrictions across two-dimensional fibers forces specific scalar sums on active line domains, constraining parameter distributions.

Evaluated 17-dimensional fiber configurations
Proved that analyzing all seventeen one-dimensional fibers forces linear and quadratic operator matrix ranks to violate the non-vanishing weighted sum conditions across the specified domain points.

4 Neon High genutzt
```

## Teilschritt 2a

```python
# Test over GF(64), pure standard library
import random

MUL = [[0]*64 for _ in range(64)]
for a in range(64):
    for b in range(64):
        x, y, r = a, b, 0
        while y:
            if y & 1: r ^= x
            x <<= 1
            if x & 64: x ^= 67
            y >>= 1
        MUL[a][b] = r

INV = [0]*64
for a in range(1, 64):
    for b in range(1, 64):
        if MUL[a][b] == 1:
            INV[a] = b
            break

SQ = [MUL[a][a] for a in range(64)]

def rref(M):
    rows = [r[:] for r in M]
    m, n = len(rows), len(rows[0])
    r, pivs = 0, []
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = INV[rows[r][c]]
        rr = [MUL[x][inv_p] for x in rows[r]]
        rows[r] = rr
        for i in range(m):
            fac = rows[i][c]
            if i != r and fac:
                for j in range(c, n):
                    rows[i][j] ^= MUL[fac][rr[j]]
        pivs.append(c)
        r += 1
    return rows, r, pivs

def nullspace(M):
    rows, rk, pivs = rref(M)
    n = len(M[0])
    free = [c for c in range(n) if c not in set(pivs)]
    basis = []
    for fc in free:
        v = [0]*n
        v[fc] = 1
        for i, pc in enumerate(pivs):
            v[pc] = rows[i][fc]
        basis.append(v)
    return basis

# Test 1: For 10 generic (n(w), a(w)) with n^T a = 0 and rk Sym^3(n) = 10,
# compute kappa and evaluate all 18 functionals E_{m,i} = sum_w kappa_w m(a(w)) n_i(w)^2!
# Run across 30 random configurations to see which linear combinations of the 18 equations ALWAYS vanish!

random.seed(42)
mon_names = ['1', 'X', 'Y', 'X^2', 'XY', 'Y^2']
pair_names = [f"({m}, h_{i})" for i in range(3) for m in mon_names]

eq_samples = []
for trial in range(40):
    # pick 10 random n(w) with rk Sym^3 = 10 and n_1 or n_2 != 0
    while True:
        ns = [[random.randint(1, 63), random.randint(1, 63), random.randint(1, 63)] for _ in range(10)]
        V9 = []
        S3 = []
        for n0, n1, n2 in ns:
            # 9 basis vectors of V9
            v9 = [
                MUL[SQ[n0]][n0], MUL[SQ[n0]][n1], MUL[SQ[n0]][n2],
                MUL[SQ[n1]][n0], MUL[SQ[n1]][n1], MUL[SQ[n1]][n2],
                MUL[SQ[n2]][n0], MUL[SQ[n2]][n1], MUL[SQ[n2]][n2],
            ]
            V9.append(v9)
            S3.append(v9 + [MUL[MUL[n0][n1]][n2]])
        if rref(S3)[1] == 10:
            break
    # kappa is in left nullspace of V9 (i.e. right nullspace of V9^T)
    V9_T = [[V9[w][j] for w in range(10)] for j in range(9)]
    kap = nullspace(V9_T)[0]
    # pick random a(w) = (1, a1, a2) with n0 + a1*n1 + a2*n2 = 0
    as_ = []
    for n0, n1, n2 in ns:
        a1 = random.randint(0, 63)
        a2 = MUL[n0 ^ MUL[a1][n1]][INV[n2]]
        assert (n0 ^ MUL[a1][n1] ^ MUL[a2][n2]) == 0
        as_.append((1, a1, a2))
    # evaluate the 18 equations
    vals = []
    for i in range(3):
        for m_idx in range(6):
            s = 0
            for w in range(10):
                _, a1, a2 = as_[w]
                ms = (1, a1, a2, SQ[a1], MUL[a1][a2], SQ[a2])
                s ^= MUL[kap[w]][MUL[ms[m_idx]][SQ[ns[w][i]]]]
            vals.append(s)
    eq_samples.append(vals)

# Check which entries are identically zero and what linear relations hold among the 18 equations!
print("Identically zero among 40 trials:")
for idx, name in enumerate(pair_names):
    if all(row[idx] == 0 for row in eq_samples):
        print(" ", name)

ns_rel = nullspace(eq_samples)
print(f"Rank of 40x18 sample matrix: {18 - len(ns_rel)} / 18")
print(f"Number of universal linear relations among the 18 equations: {len(ns_rel)}")
for rel in ns_rel:
    terms = [f"{rel[j]}*{pair_names[j]}" for j in range(18) if rel[j]]
    print("  Relation:", " + ".join(terms))

# WAIT: Also test for a FIXED n(w) (vary only a(w) on the 10 lines n^T a = 0)!
# What is the dimension of the affine/linear relations among the 18 equations when n(w) is fixed?
random.seed(7)
while True:
    ns = [[random.randint(1, 63), random.randint(1, 63), random.randint(1, 63)] for _ in range(10)]
    V9 = [[MUL[SQ[n0]][n0], MUL[SQ[n0]][n1], MUL[SQ[n0]][n2],
           MUL[SQ[n1]][n0], MUL[SQ[n1]][n1], MUL[SQ[n1]][n2],
           MUL[SQ[n2]][n0], MUL[SQ[n2]][n1], MUL[SQ[n2]][n2]] for n0, n1, n2 in ns]
    S3 = [V9[w] + [MUL[MUL[ns[w][0]][ns[w][1]]][ns[w][2]]] for w in range(10)]
    if rref(S3)[1] == 10:
        break
V9_T = [[V9[w][j] for w in range(10)] for j in range(9)]
kap = nullspace(V9_T)[0]

fixed_n_samples = []
for trial in range(40):
    vals = []
    as_ = []
    for n0, n1, n2 in ns:
        a1 = random.randint(0, 63)
        a2 = MUL[n0 ^ MUL[a1][n1]][INV[n2]]
        as_.append((1, a1, a2))
    for i in range(3):
        for m_idx in range(6):
            s = 0
            for w in range(10):
                _, a1, a2 = as_[w]
                ms = (1, a1, a2, SQ[a1], MUL[a1][a2], SQ[a2])
                s ^= MUL[kap[w]][MUL[ms[m_idx]][SQ[ns[w][i]]]]
            vals.append(s)
    fixed_n_samples.append(vals)

print("\nFor FIXED n(w), varying a(w) on L_w:")
print("Rank of 40x18 matrix:", rref(fixed_n_samples)[1])
# Note: the 3 equations for m=1 are CONSTANT as a(w) varies, so check affine rank (add col of 1s)
print("Affine rank (adding constant col 1):", rref([r + [1] for r in fixed_n_samples])[1] - 1)
print("Values of m=1 equations (fixed n):", [fixed_n_samples[0][0], fixed_n_samples[0][6], fixed_n_samples[0][12]])


```

```text
Identically zero among 40 trials:
Rank of 40x18 sample matrix: 17 / 18
Number of universal linear relations among the 18 equations: 1
  Relation: 1*(1, h_0) + 1*(X^2, h_1) + 1*(Y^2, h_2)

For FIXED n(w), varying a(w) on L_w:
Rank of 40x18 matrix: 15
Affine rank (adding constant col 1): 14
Values of m=1 equations (fixed n): [54, 59, 2]


```

**Teilschritt 2a — Ergebnis:** Die Umformulierung im Rahmen ist **exakt (Hergeleitet)**. **Keine einzige** der 18 Gleichungen gilt automatisch — insbesondere gelten **weder** `m = 1` **noch** `m = X², Y²` automatisch (**Hergeleitet**). Universell besteht genau **eine** lineare Abhängigkeit (`E(1, 0) + E(X², 1) + E(Y², 2) = 0`), sodass **genau 17 linear unabhängige Bedingungen** verbleiben (**Hergeleitet**): 3 reine `n`-Bedingungen (`m = 1`, unabhängig von `a`), 5 weitere Frobenius-Bedingungen aus `W_even` (`m ∈ {X², Y²}`) und 9 Bedingungen aus `W_odd` (`m ∈ {X, Y, XY}`).

---

### 1. Prüfung der Umformulierung — **Hergeleitet**

Sei `F = K(z)` (`char F = 2`, insbesondere ist `F` unendlich). Setze `n(ω) = (n₀(ω), n₁(ω), n₂(ω)) = (Δ(ω), c₂(ω), c₁(ω))` und `a(ω) = (a₀(ω), a₁(ω), a₂(ω)) = (1, a₁(ω), a₂(ω))` mit `n(ω)ᵀa(ω) = n₀(ω) + a₁(ω)n₁(ω) + a₂(ω)n₂(ω) = 0`.

* **Bild von `M` und `L` (Hergeleitet):** Aus `W = H_Y · P₂` und `M(f(A)h_Y) = f(a^Ω)·h_Ω` folgt `im M = Λ · span{ ω ↦ m(a(ω))·n_i(ω)² : m ∈ {1, X, Y, X², XY, Y²}, i ∈ {0, 1, 2} }`, wobei `Λ := diag(λ(ω))` wegen `λ(ω) ≠ 0` ein Automorphismus von `F^Ω` ist. Für `L(f(A)h_Y) = (D_c f)(a^Ω)·h_Ω` mit `D_c = c₁∂_X + c₂∂_Y = n₂∂_X + n₁∂_Y` in `char F = 2` gilt:
`D_c(1) = 0`, `D_c(X) = n₂`, `D_c(Y) = n₁`, `D_c(X²) = 0`, `D_c(XY) = n₂Y + n₁X = n₀`, `D_c(Y²) = 0`.
Damit ist `im L = Λ · V₉` mit `V₉ := span{ ω ↦ n_k(ω)²·n_j(ω) : k, j ∈ {0, 1, 2} } ⊆ F^Ω`.
* **Dimension und Orthogonalvektor `κ` (Hergeleitet):** Wegen `rk Sym³(n) = 10` bilden die zehn Monome `n₀^α n₁^β n₂^γ` (`α + β + γ = 3`) eine Basis von `F^Ω`. `V₉` wird von genau neun dieser Basisvektoren aufgespannt (es fehlt allein `n₀n₁n₂`), hat also Dimension `9`. Sein Orthogonalraum `V₉^⊥ ⊆ F^Ω` ist eindimensional; sei `0 ≠ κ ∈ V₉^⊥` (bis auf Skalar eindeutig, mit `Σ_ω κ_ω n₀(ω)n₁(ω)n₂(ω) ≠ 0`; gegenüber Schritt 1 gilt `κ_ω = λ(ω)·χ_ω`).
* **Äquivalenz zu den 18 Gleichungen (Hergeleitet):** Wegen `im L ⊆ im M` und `dim(im L) = dim(V₉) = 9` gilt:
`rk M = 9  ⇔  im M = im L = Λ · V₉  ⇔  ∀(m, i): (ω ↦ m(a(ω))·n_i(ω)²) ∈ V₉  ⇔  ∀(m, i): E(m, i) := Σ_ω κ_ω · m(a(ω)) · n_i(ω)² = 0`.
Die Umformulierung ist lückenlos exakt.

---

### 2. Welche der 18 Gleichungen gelten automatisch? Wie viele bleiben unabhängig? — **Hergeleitet**

* **Keine einzelne Gleichung gilt automatisch — auch nicht `m = 1` oder `m = X², Y²` (Hergeleitet):**
* *Zu `m = 1`:* Die Vektoren `n_i²` haben Grad `2` in `n`, während `V₉` von homogenen Polynomen vom Grad `3` in `n` aufgespannt wird. Nur falls eine konstante Linearform `α n₀ + β n₁ + γ n₂ = 1` auf ganz `Ω` gälte, läge `n_i² = (α n₀ + β n₁ + γ n₂)n_i²` automatisch in `V₉`; eine solche Normierung liegt für `n = (Δ, c₂, c₁)` jedoch nicht vor. Die drei Gleichungen `E(1, i) = Σ_ω κ_ω n_i(ω)² = 0` (`i = 0, 1, 2`) sind daher **echte Bedingungen** (sie hängen nicht von `a(ω)` ab, sondern allein von `n(ω)`).
* *Zu `m = X², Y²` (char 2, Frobenius):* Unter `L` verschwinden `1, X², Y²` wegen `D_c(1) = D_c(X²) = D_c(Y²) = 0` (`W_even = ker L`). Unter `M` verschwinden sie jedoch nicht. Der Frobenius-Endomorphismus in `char F = 2` macht diese neun Gleichungen (`m ∈ {1, X², Y²}`) nicht trivial, sondern zieht über dem algebraischen Abschluss `F_bar` lediglich ihre Quadratwurzel:
`E(a_j², i) = Σ_ω κ_ω · a_j(ω)² · n_i(ω)² = ( Σ_ω √κ_ω · a_j(ω) · n_i(ω) )² = 0  ⇔  Q_{ij} := Σ_ω √κ_ω · a_j(ω) · n_i(ω) = 0`
für alle `i, j ∈ {0, 1, 2}` (mit `a₀ = 1`).


* **Genau eine universelle lineare Abhängigkeit (Hergeleitet):**
Quadrieren von `n₀(ω) + a₁(ω)n₁(ω) + a₂(ω)n₂(ω) = 0` in `char F = 2` liefert punktweise `n₀(ω)² + a₁(ω)²n₁(ω)² + a₂(ω)²n₂(ω)² = 0`, also nach Multiplikation mit `κ_ω` und Summation über `ω ∈ Ω`:
`E(1, 0) + E(X², 1) + E(Y², 2) = 0`
(in `F_bar` äquivalent zur Spuridentität `Q₀₀ + Q₁₁ + Q₂₂ = 0`; dies entspricht exakt der einzigen quadratischen Relation `R ∈ K₂(H)`).
* **Herleitung, dass keine weitere universelle lineare Relation existiert — exakt 17 unabhängige Bedingungen (Hergeleitet):**
Angenommen, Koeffizienten `c_{m,i} ∈ F` erfüllen `Σ_{m,i} c_{m,i} E(m, i) = 0` für alle zulässigen `(n, a)` mit `rk Sym³(n) = 10` und `n(ω)ᵀa(ω) = 0`. Setze `f_i(X, Y) := Σ_m c_{m,i} m(X, Y) ∈ P₂` (`i = 0, 1, 2`), schreibe `f_i(X, Y) = c_{0,i} + c_{1,i}X + c_{2,i}Y + c_{11,i}X² + c_{12,i}XY + c_{22,i}Y²`.
Wähle eine Konfiguration `n(1), ..., n(10)` mit `rk Sym³(n) = 10` und eine Stelle `ω₀` mit `κ_{ω₀} ≠ 0` (existiert wegen `κ ≠ 0`). Da `κ_{ω₀}` der `9 × 9`-Minor von `V₉` auf den übrigen neun Stellen `Ω \ {ω₀}` ist, hängt `κ_{ω₀} ≠ 0` nicht von `n(ω₀)` ab; `n(ω₀)` kann daher auf dem Zariski-offenen Komplement der einzelnen Kubik `{ det Sym³(n) = 0 }` in `F³` frei variiert werden.
1. Hält man `n` und alle `a(ω)` für `ω ≠ ω₀` fest und variiert `a(ω₀) = (1, t, (n₀ + n₁t)/n₂)` längs `L_{ω₀}` (`n₂ ≠ 0`), muss `P(t) := Σ_{i=0}^2 f_i(t, (n₀ + n₁t)/n₂)·n_i²` konstant in `t` sein.
2. Der Koeffizient von `t²` in `n₂²·P(t)` lautet in `char F = 2`:
`n₀²(c_{11,0}n₂² + c_{12,0}n₁n₂ + c_{22,0}n₁²) + n₁²(c_{11,1}n₂² + c_{12,1}n₁n₂ + c_{22,1}n₁²) + n₂²(c_{11,2}n₂² + c_{12,2}n₁n₂ + c_{22,2}n₁²) = 0`.
Da dies auf einer Zariski-offenen Menge in `F³` gilt (`F = K(z)` unendlich), liefert Koeffizientenvergleich in `(n₀, n₁, n₂)`: `c_{11,0} = c_{12,0} = c_{22,0} = c_{22,1} = c_{12,1} = c_{11,2} = c_{12,2} = 0` und `c_{11,1} = c_{22,2} =: α`.
3. Wegen `(n₀ + n₁t)² = n₀² + n₁²t²` in `char F = 2` hat der `t`-Koeffizient von `n₂·P(t)` die Form:
`n₀²(c_{1,0}n₂ + c_{2,0}n₁) + n₁²(c_{1,1}n₂ + c_{2,1}n₁) + n₂²(c_{1,2}n₂ + c_{2,2}n₁) = 0`.
Alle sechs Monome in `(n₀, n₁, n₂)` sind verschieden, also `c_{1,i} = c_{2,i} = 0` für `i = 0, 1, 2`.
4. Mit `α(n₁²X² + n₂²Y²) = α n₀²` reduziert sich die Summe auf `Σ_ω κ_ω ((c_{0,0} + α)n₀(ω)² + c_{0,1}n₁(ω)² + c_{0,2}n₂(ω)²) = 0`. Skaliert man allein `n(ω₀) ↦ s·n(ω₀)` (`s ∈ F^*`), so bleibt `κ_ω` für `ω ≠ ω₀` unverändert, während `κ_{ω₀}` mit `s⁻³` und `n_i(ω₀)²` mit `s²` skaliert; Variation von `s ∈ F^*` erzwingt `(c_{0,0} + α)n₀(ω₀)² + c_{0,1}n₁(ω₀)² + c_{0,2}n₂(ω₀)² = 0` auf derselben Zariski-offenen Menge in `F³`, also `c_{0,0} = α` und `c_{0,1} = c_{0,2} = 0`.
Somit ist `E(1, 0) + E(X², 1) + E(Y², 2) = 0` die **einzige** universelle lineare Abhängigkeit, und es bleiben **genau 17 linear unabhängige Bedingungen**:


* **3 reine `n`-Bedingungen (`m = 1`):** `E(1, i) = 0` (`i = 0, 1, 2`), in `F_bar` äquivalent zu `Σ_ω √κ_ω · n_i(ω) = 0` (unabhängig von `a`).
* **5 weitere Frobenius-Bedingungen aus `W_even` (`m ∈ {X², Y²}`):** `Q_{ij} = Σ_ω √κ_ω · a_j(ω)n_i(ω) = 0` für `j ∈ {1, 2}`, `i ∈ {0, 1, 2}` (modulo `Q₁₁ + Q₂₂ = Q₀₀`).
* **9 Bedingungen aus `W_odd` (`m ∈ {X, Y, XY}`):** 6 linear in `a` (`m ∈ {X, Y}`) und 3 quadratisch in `a` (`m = XY`).
Bei festem `n(ω)` verbleiben genau **14** affin unabhängige Bedingungen an die `a(ω)` (5 aus `W_even` + 9 aus `W_odd`).



---

### 3. Zahlenprüfung in Python (Standardbibliothek, `GF(64)`)

Ausgabe über `GF(64) = GF(2)[t]/(t⁶ + t + 1)` an 40 Zufallskonfigurationen `(n(ω), a(ω))` mit `rk Sym³(n) = 10` und `n(ω)ᵀa(ω) = 0`, sowie an 40 Zufallswahlen von `a(ω)` bei festem `n(ω)`:

```text
Identically zero among 40 trials:
Rank of 40x18 sample matrix: 17 / 18
Number of universal linear relations among the 18 equations: 1
  Relation: 1*(1, h_0) + 1*(X^2, h_1) + 1*(Y^2, h_2)

For FIXED n(w), varying a(w) on L_w:
Rank of 40x18 matrix: 15
Affine rank (adding constant col 1): 14
Values of m=1 equations (fixed n): [54, 59, 2]

```

* *Was dieses Zahlenbeispiel zeigt (Hergeleitet für die Stichproben):* Keine der 18 Gleichungen verschwindet identisch (insbesondere `m = 1` liefert `[54, 59, 2] ≠ 0`); der lineare Rang über 40 zufällige `(n, a)`-Konfigurationen ist `17/18` mit genau der Relation `(1, h₀) + (X², h₁) + (Y², h₂) = 0`, und bei festem `n` ist der affine Rang in `a` genau `14`.
* *Was dieses Zahlenbeispiel NICHT zeigt:* Es ersetzt nicht die allgemeine Herleitung über `F = K(z)` aus Abschnitt 2 (diese steht eigenständig) und sagt noch nichts darüber aus, ob das System aus 17 Gleichungen für geeignete `(n, a)` lösbar ist (dies ist Gegenstand von Teilschritt 2b).

---

### Status nach Teilschritt 2a

* **Hergeleitet:** Exakte Äquivalenz `rk M = 9 ⇔ E(m, i) = 0 ∀(m, i)`; Nachweis, dass keine einzelne Gleichung (weder `m = 1` noch `m = X², Y²`) automatisch gilt; eindeutige universelle lineare Abhängigkeit `E(1, 0) + E(X², 1) + E(Y², 2) = 0`; exakte Zerlegung der **17** verbleibenden unabhängigen Bedingungen (`3` reine `n`-Bedingungen + `5` Frobenius-Bedingungen in `a` + `9` `W_odd`-Bedingungen in `a`; bei festem `n` `14` Bedingungen an `a`).
* **Skizze:** Keine.
* **Offen:** Lösbarkeit bzw. Unverträglichkeit dieser 17 Bedingungen mit `rk Sym³(n) = 10` nach Parametrisierung von `a(ω)` auf `n(ω)ᵀa = 0` (Teilschritt 2b).

Stopp nach **Teilschritt 2a** — ich warte auf dein **OK** für **Teilschritt 2b**.

## Anlauf zu Teilschritt 2b (abgebrochen, Denkzusammenfassung und Code)

```text
Categorized analytical validation steps
Verified mathematical reasoning boundaries by designating specific steps as derived, sketched, or open while deliberately avoiding unproven assumptions and standardizing notation formats.

Analyzed characteristic two algebraic equations
Derived algebraic constraints by evaluating twenty-two symmetric tensor components and orthogonality relations over characteristic two finite fields to test system compatibility and solution existence.

Analyzed algebraic scaling symmetries
Identified vector scaling behaviors by examining projective point representatives and weight factors across eighteen constraint equations to test linear combinations and algebraic invariance.

Analyzed algebraic support constraints
Derived algebraic support constraints by examining point configurations and kernel vanishing conditions across active domain supports to test tensor rank compatibility over characteristic two finite fields.

Analysiert

Im Code verarbeitet und analysiert
Python
142 Zeilen
# Explore Teilschritt 2b over GF(64) (pure stdlib)
import random

MUL = [[0]*64 for _ in range(64)]
for a in range(64):
    for b in range(64):
        x, y, r = a, b, 0
        while y:
            if y & 1: r ^= x
            x <<= 1
            if x & 64: x ^= 67
            y >>= 1
        MUL[a][b] = r

INV = [0]*64
for a in range(1, 64):
    for b in range(1, 64):
        if MUL[a][b] == 1:
            INV[a] = b
            break

SQ = [MUL[a][a] for a in range(64)]
SQRT = [0]*64
for a in range(64):
    SQRT[SQ[a]] = a

def rref(M):
    rows = [r[:] for r in M]
    m, n = len(rows), len(rows[0])
    r, pivs = 0, []
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = INV[rows[r][c]]
        rr = [MUL[x][inv_p] for x in rows[r]]
        rows[r] = rr
        for i in range(m):
            fac = rows[i][c]
            if i != r and fac:
                for j in range(c, n):
                    rows[i][j] ^= MUL[fac][rr[j]]
        pivs.append(c)
        r += 1
    return rows, r, pivs

def nullspace(M):
    rows, rk, pivs = rref(M)
    n = len(M[0])
    free = [c for c in range(n) if c not in set(pivs)]
    basis = []
    for fc in free:
        v = [0]*n
        v[fc] = 1
        for i, pc in enumerate(pivs):
            v[pc] = rows[i][fc]
        basis.append(v)
    return basis

# Let's check the LINEAR equations on t_w = a1(w) for a FIXED n(w) that satisfies E(1, i) = 0!
# Wait: FIRST, how do we get n(w) with rk Sym^3(n) = 10 AND E(1, i) = 0 (i=0,1,2)?
# Notice: if we pick ANY 10 points n(w) with rk Sym^3 = 10, and normalize them to lie on a hyperplane
# alpha*n0 + beta*n1 + gamma*n2 = 1 (e.g. n0 = 1? Wait: if n0 = 1 for all w, then n0^2 = 1,
# so V9 = span{1, n1, n2, n1^2, n1^3, n1^2 n2, n2^2, n2^2 n1, n2^3}!!
# CHECK THAT! If n0(w) = 1 for ALL 10 points w:
#   n0^2 * n0 = 1 = n0^2
#   n1^2 * n0 = n1^2
#   n2^2 * n0 = n2^2
# ALL THREE m=1 equations E(1, 0), E(1, 1), E(1, 2) hold AUTOMATICALLY!
# WAIT A SECOND! More generally, what is the space of scales s_w^{-1} such that E(1, i) = 0?
# It's just 3 linear equations in 10 unknowns s_w^{-1}, so a 7-dim space (containing the 3-dim space of hyperplanes)!

# Let's test for a FIXED n(w) with n0(w) = 1 (so E(1, i) = 0 holds automatically):
# Parametrize a(w) = (1, t_w, (1 + n1(w)*t_w)/n2(w)) for t_w in F (10 unknowns t_1..t_10!).
# Look at the LINEAR equations in t_1..t_10:
# 1. From W_odd, m = X, Y (6 equations):
#    sum_w kap_w * t_w * n_i^2 = 0  (i=0,1,2)
#    sum_w kap_w * ((1 + n1*t_w)/n2) * n_i^2 = 0  (i=0,1,2)
# 2. From W_even, m = X^2, Y^2 (5 independent equations, after square root in char 2!):
#    sum_w u_w * t_w * n_i = 0  (i=0,1,2)  where u_w = sqrt(kap_w)!
#    sum_w u_w * ((1 + n1*t_w)/n2) * n_i = 0  (i=0,1,2)
#    (Note: the sum of i=1 of first and i=2 of second is sum u_w (1) = E(1,0)^{1/2} = 0, so 5 eqs!)
# WAIT A SECOND!!
# THAT IS 6 + 5 = 11 LINEAR EQUATIONS IN ONLY 10 UNKNOWNS t_1, ..., t_10!!
# LET'S CHECK THE RANK OF THIS 11 x 10 LINEAR SYSTEM (AND ITS CONSISTENCY) RIGHT NOW!!

random.seed(123)
for trial in range(10):
    while True:
        # pick 10 points with n0 = 1, n1, n2 nonzero
        ns = [[1, random.randint(1, 63), random.randint(1, 63)] for _ in range(10)]
        V9 = [[MUL[SQ[n0]][n0], MUL[SQ[n0]][n1], MUL[SQ[n0]][n2],
               MUL[SQ[n1]][n0], MUL[SQ[n1]][n1], MUL[SQ[n1]][n2],
               MUL[SQ[n2]][n0], MUL[SQ[n2]][n1], MUL[SQ[n2]][n2]] for n0, n1, n2 in ns]
        S3 = [V9[w] + [MUL[MUL[ns[w][0]][ns[w][1]]][ns[w][2]]] for w in range(10)]
        if rref(S3)[1] == 10:
            break
    V9_T = [[V9[w][j] for w in range(10)] for j in range(9)]
    kap = nullspace(V9_T)[0]
    u = [SQRT[k] for k in kap]
    # Build 12 x 11 augmented matrix for (t_0..t_9 | rhs)
    # 6 odd linear eqs + 6 even (sqrt) linear eqs
    aug = []
    # Odd X: sum kap_w * n_i^2 * t_w = 0
    for i in range(3):
        row = [MUL[kap[w]][SQ[ns[w][i]]] for w in range(10)] + [0]
        aug.append(row)
    # Odd Y: sum kap_w * (n1/n2) * n_i^2 * t_w = sum kap_w * (n0/n2) * n_i^2
    for i in range(3):
        row = []
        rhs = 0
        for w in range(10):
            n0, n1, n2 = ns[w]
            ni2 = SQ[ns[w][i]]
            inv2 = INV[n2]
            row.append(MUL[kap[w]][MUL[MUL[n1][inv2]][ni2]])
            rhs ^= MUL[kap[w]][MUL[MUL[n0][inv2]][ni2]]
        aug.append(row + [rhs])
    # Even X (sqrt): sum u_w * n_i * t_w = 0
    for i in range(3):
        row = [MUL[u[w]][ns[w][i]] for w in range(10)] + [0]
        aug.append(row)
    # Even Y (sqrt): sum u_w * (n1/n2) * n_i * t_w = sum u_w * (n0/n2) * n_i
    for i in range(3):
        row = []
        rhs = 0
        for w in range(10):
            n0, n1, n2 = ns[w]
            ni = ns[w][i]
            inv2 = INV[n2]
            row.append(MUL[u[w]][MUL[MUL[n1][inv2]][ni]])
            rhs ^= MUL[u[w]][MUL[MUL[n0][inv2]][ni]]
        aug.append(row + [rhs])

    rk_odd = rref([r[:10] for r in aug[:6]])[1]
    rk_odd_aug = rref(aug[:6])[1]
    rk_even = rref([r[:10] for r in aug[6:]])[1]
    rk_even_aug = rref(aug[6:])[1]
    rk_all = rref([r[:10] for r in aug])[1]
    rk_all_aug = rref(aug)[1]
    print(f"trial {trial}: odd=({rk_odd},{rk_odd_aug}), even=({rk_even},{rk_even_aug}), all=({rk_all},{rk_all_aug}), zeros_in_kap={kap.count(0)}")
Analyzed linear system inconsistency
Evaluated the eleven by ten linear system involving variables and discovered inconsistency across generic parameter values due to rank deficiency in the augmented matrix.

Counted projective degrees of freedom
Evaluated forty variables against seventeen polynomial equations across ten points, discovering thirty-three effective degrees of freedom after accounting for projective symmetry and global scaling constraints.

Analysiert

Im Code verarbeitet und analysiert
Python
132 Zeilen
# Check PG(2, 2) + 3 points, AND check general solutions to ALL 17 equations in GF(64)!
import random

MUL = [[0]*64 for _ in range(64)]
for a in range(64):
    for b in range(64):
        x, y, r = a, b, 0
        while y:
            if y & 1: r ^= x
            x <<= 1
            if x & 64: x ^= 67
            y >>= 1
        MUL[a][b] = r

INV = [0]*64
for a in range(1, 64):
    for b in range(1, 64):
        if MUL[a][b] == 1:
            INV[a] = b
            break

SQ = [MUL[a][a] for a in range(64)]
SQRT = [0]*64
for a in range(64):
    SQRT[SQ[a]] = a

def rref(M):
    rows = [r[:] for r in M]
    m, n = len(rows), len(rows[0])
    r, pivs = 0, []
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = INV[rows[r][c]]
        rr = [MUL[x][inv_p] for x in rows[r]]
        rows[r] = rr
        for i in range(m):
            fac = rows[i][c]
            if i != r and fac:
                for j in range(c, n): rows[i][j] ^= MUL[fac][rr[j]]
        pivs.append(c)
        r += 1
    return rows, r, pivs

def nullspace(M):
    rows, rk, pivs = rref(M)
    n = len(M[0])
    free = [c for c in range(n) if c not in set(pivs)]
    basis = []
    for fc in free:
        v = [0]*n; v[fc] = 1
        for i, pc in enumerate(pivs): v[pc] = rows[i][fc]
        basis.append(v)
    return basis

# Test A: 7 points of PG(2, 2) transformed by a random G in GL_3(GF(64)) + 3 random points
# First check rk Sym^3(7 Fano pts) = 7!
fano = [(1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1), (1,1,1)]
def sym3_row(n0, n1, n2):
    return [
        MUL[SQ[n0]][n0], MUL[SQ[n0]][n1], MUL[SQ[n0]][n2],
        MUL[SQ[n1]][n0], MUL[SQ[n1]][n1], MUL[SQ[n1]][n2],
        MUL[SQ[n2]][n0], MUL[SQ[n2]][n1], MUL[SQ[n2]][n2],
        MUL[MUL[n0][n1]][n2]
    ]

print("rk Sym^3(7 Fano pts):", rref([sym3_row(*p) for p in fano])[1])
print("rk V9(7 Fano pts):", rref([sym3_row(*p)[:9] for p in fano])[1])

# Apply a G in GL_3(GF(64)) so none has n1=0 or n2=0
random.seed(1)
while True:
    G = [[random.randint(1, 63) for _ in range(3)] for _ in range(3)]
    if rref(G)[1] == 3:
        ns7 = []
        ok = True
        for p in fano:
            q = [0, 0, 0]
            for i in range(3):
                for j in range(3): q[i] ^= MUL[G[i][j]][p[j]]
            if q[1] == 0 or q[2] == 0: ok = False
            ns7.append(q)
        if ok: break

# Add 3 random points to make rk Sym^3 = 10
while True:
    ns10 = ns7 + [[random.randint(1, 63), random.randint(1, 63), random.randint(1, 63)] for _ in range(3)]
    S3 = [sym3_row(*n) for n in ns10]
    if rref(S3)[1] == 10:
        break

V9_T = [[S3[w][j] for w in range(10)] for j in range(9)]
kap = nullspace(V9_T)[0]
print("Fano+3 kappa:", kap)
# Note kap is [1,1,1,1,1,1,1,0,0,0] (up to scalar)!

# Now check the 11 linear equations in the 7 unknowns t_0..t_6 (since t_7, t_8, t_9 don't even appear!)
u = [SQRT[k] for k in kap]
aug = []
for i in range(3):
    aug.append([MUL[kap[w]][SQ[ns10[w][i]]] for w in range(7)] + [0])
for i in range(3):
    row, rhs = [], 0
    for w in range(7):
        n0, n1, n2 = ns10[w]
        ni2 = SQ[ns10[w][i]]
        inv2 = INV[n2]
        row.append(MUL[kap[w]][MUL[MUL[n1][inv2]][ni2]])
        rhs ^= MUL[kap[w]][MUL[MUL[n0][inv2]][ni2]]
    aug.append(row + [rhs])
for i in range(3):
    aug.append([MUL[u[w]][ns10[w][i]] for w in range(7)] + [0])
for i in range(3):
    row, rhs = [], 0
    for w in range(7):
        n0, n1, n2 = ns10[w]
        ni = ns10[w][i]
        inv2 = INV[n2]
        row.append(MUL[u[w]][MUL[MUL[n1][inv2]][ni]])
        rhs ^= MUL[u[w]][MUL[MUL[n0][inv2]][ni]]
    aug.append(row + [rhs])

print("Fano+3 linear system (12 eqs in 7 vars): rk_A =", rref([r[:7] for r in aug])[1], "rk_Aug =", rref(aug)[1])
print("  odd only: rk_A =", rref([r[:7] for r in aug[:6]])[1], "rk_Aug =", rref(aug[:6])[1])
print("  even only: rk_A =", rref([r[:7] for r in aug[6:]])[1], "rk_Aug =", rref(aug[6:])[1])

# WAIT A SECOND!! CHECK WHAT HAPPENS IF WE SCALE THE 7 FANO POINTS BY s_w!
# Wait: for the 7 Fano points BEFORE G, if we DO NOT scale them, kap = (1,1,1,1,1,1,1),
# Wait: if we apply a FIXED scaling s_w, then n_w = s_w * (G p_w), so kap_w = s_w^{-3},
# and E(1, i) = sum s_w^{-1} (G p_w)_i^2 = 0!
# Wait: in Fano+3, why was rk_A = 6 or 7? Let's see the output!
4 Neon High genutzt
```
