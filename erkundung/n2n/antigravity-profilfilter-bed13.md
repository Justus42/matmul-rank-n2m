Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Prüfung: Profilfilter, Bedingungen 1 und 3 (Mehrkernschranke)

## 0. Lesestand und Urteilsübersicht

- **Lesestand:** `main` an Commit `8e0f238c6e5b42027405c659b360470f0e69301c` (kurz `8e0f238`, Merge #1257 nach #1258).
- **Gelesene Dateien (streng nach Auftrag):**
  - `erkundung/n2n/auftrag-antigravity-profilfilter-bed13.md`
  - `erkundung/n2n/antigravity-gegenlesung-profilfilter.md` (Vor-Gegenlesung)
  - `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§3.1–3.5 (Z. 89–172)
  - `erkundung/n2n/lean/paket-n4/N4Barrier.lean` (Dateikopf, Satzköpfe und Voraussetzungen zu `(P_s)` und `(K5)`, Axiom-Liste)
  - `erkundung/n2n/lean/paket-n4/N4Coupling.lean` (Dateikopf, Satzköpfe und Voraussetzungen zu `(Gdim)` und `(P5)`, Axiom-Liste)
  - Kein Lean-Build ausgeführt; keine weiteren Repo-Dateien gelesen und keine anderen Dateien geändert.

### Urteile je Bedingung

| Bedingung | Urteil | Unabhängig von der Länge $r$? | Gilt über jedem Körper? | Kurzbegründung |
|---|---|---|---|---|
| **1.** $k \ge 5$ (mit $k = 10 - s$) | **trägt** | **Ja** (für jede Zerlegung von $\langle 4,2,10\rangle$ ohne linke Nullterme; beliebige Länge $r$) | **Ja** (einschl. $\operatorname{char} 2, 3$ sowie endlicher/imperfekter Körper) | Aus `chatgpt-n4-beweisfassung.md` §§3.1–3.4 folgt `(K5)`: $s \ge 2 \Rightarrow s \le m - 5$, also $s \le 5$ für $m = 10$ (und $s \in \{0,1\} \Rightarrow k \in \{9,10\} \ge 5$). Lean `N4Barrier.lean` (`n4_kernel_bound`, Z. 477–479) bestätigt dies ohne Längen-, $m$- oder Körperannahme. |
| **3.** $2(l - \rho) \le 3t + k - p$ (insb. $s \ge 3$) | **trägt** | **Ja** (für jede Zerlegung von $\langle 4,2,10\rangle$ ohne linke Nullterme; beliebige Länge $r$) | **Ja** (einschl. $\operatorname{char} 2, 3$ sowie endlicher/imperfekter Körper) | Schritt 3A ($2(l-\rho) \le 3t + k - p_*$) und $s \in \{0,1,2\}$ trugen bereits in der Vor-Gegenlesung. Die offene Lücke $s \ge 2 \Rightarrow p_* \ge 5$ (insb. $s \ge 3$) folgt direkt aus `(Gdim)` (§3.3 Z. 131) + `(P_s)` (§3.4 Z. 149) über jedem Körper für jedes $r$ und $m$. Lean `N4Coupling.lean` (`n4_P5`, Z. 359–361) formalisiert genau diese Kombination ohne Längen-, $m$- oder Körperannahme. |

---

## 1. Prüfung der Mehrkernschranke in `chatgpt-n4-beweisfassung.md` §§3.1–3.5

Die in der Vor-Gegenlesung fehlende Aussage lautet:
$$s \ge 2 \implies p_* \ge 5 \quad \text{und} \quad s \le m - 5 \quad (\text{für } m = 10\text{ also } s \le 5,\ k = 10 - s \ge 5).$$
Sie wird in `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§3.1–3.4 vollständig und charakteristikfrei hergeleitet; §3.5 (`(HK)` und `(Qshort)`) wird dafür nicht benötigt.

### 1.1 Schrittweise Prüfung (§§3.1–3.4)

1. **Rückkehrabbildungen $E_y$ und polare Identität `(R)` (§3.1, Z. 91–111):**
   - Für eine normalisierte Zerlegung von $\langle 4,2,m\rangle$ beliebiger Länge $r$ ohne linke Nullterme ($\alpha_j \ne 0$, sodass in der generischen 1-Parameter-Scheibe über $F = k(z)$ — nach ggf. rein transzendenter Erweiterung $k/K$, damit ein konstantes $x_0 \in k^4$ mit $u_j = a_j(x_0) \ne 0$ existiert — alle Einträge von $u$ invertierbar sind) ist für jedes $y \in D = \bigcap_{i=1}^3 \ker F_i$ die lineare Abbildung $E_y : X \to Y$ eindeutig durch $b(E_y x) = \mu_y \odot a(x)$ mit $\mu_y = b(y) \oslash u$ und $E_y x_0 = y$ bestimmt (`(S_y)`, Z. 95). Insbesondere gilt $\mathcal A \odot b(D) \subseteq \mathcal B = b(Y)$ (Z. 97).
   - Aus den Brent-Identitäten `(Br)` und $(\partial p)v = 1$, $p(\partial v) = -1$ folgen für die Ableitungen $\dot a, \dot b$ der ursprünglichen konstanten Faktoren unmittelbar die Identitäten `(8)` (Z. 101):
     $$W(a(x)\odot b(y')) = 0,\quad W(\dot a(x)\odot b(y')) = x(y')^T,\quad W(a(x)\odot \dot b(y')) = -x(y')^T.$$
     Daraus folgen sowohl die Injektivität von $b$ (aus $b(y') = 0$ folgt $x(y')^T = 0$ für alle $x$) als auch `(SN)` (wie bereits in der Vor-Gegenlesung §1.2 Z. 56 charakteristikfrei verifiziert) und damit die Injektivität von $E_y$ für jedes $0 \ne y \in D$.
   - Differenzieren von `(S_y)` für konstante Basisvektoren $x$, Multiplikation mit $a(x')$ und Anwendung von $W$ mittels `(8)` und `(S_y)` ergeben exakt
     $$W((\partial\mu)\odot a(x)\odot a(x')) = -x'(Ex)^T - x(Ex')^T \tag{R}$$
     (Z. 103–111): Der Term $W(a(x')\odot b((\partial E)x))$ verschwindet nach `(8)`, $W(a(x')\odot \dot b(Ex)) = -x'(Ex)^T$ und $W(\mu \odot \dot a(x) \odot a(x')) = W(\dot a(x) \odot b(Ex')) = x(Ex')^T$. Die Gleichung ist $F$-bilinear in $(x, x')$ und gilt daher für alle Argumente, über jedem Körper, ohne Längen- oder $m$-Annahme.

2. **Quadrikenschluss `(QS)` (§3.2, Z. 113–122):**
   - Für $0 \ne y \in D$ ist $\operatorname{Sym}^2 X \to F^r$, $xx' \mapsto \mu_y \odot a(x) \odot a(x')$, injektiv.
   - Ist $\mu_t q_0(a_t) = 0$ für alle $t \in \{1,\dots,r\}$, so folgt im Körper $F = k(z)$ koordinatenweise $\mu_t = 0$ (dann $\partial\mu_t = 0$) oder $q_0(a_t) = 0$, also stets $(\partial\mu_t) q_0(a_t) = 0$ — ohne Differentiation der Quadrik $q_0$ (Z. 119).
   - Für $q_0 = \sum_{i \le j} q_{ij} e_i e_j$ mit oberer Dreiecksmatrix $Q_0$ liefert $W$ zusammen mit `(R)` exakt $-(Q_0 + Q_0^T)E^T = 0$. Da $E$ injektiv ist, besitzt $E^T$ eine Rechtsinverse, also $Q_0 + Q_0^T = 0$. Für $i < j$ folgt $q_{ij} = 0$ in jeder Charakteristik; für $i = j$ folgt $2 q_{ii} = 0$, also $q_{ii} = 0$ bei $\operatorname{char} K \ne 2$.
   - Bei $\operatorname{char} K = 2$ (Z. 121) verbleibt $q_0(A) = \sum_i q_{ii} A(e_i)^2$, das additiv ist mit $q_0(\lambda A) = \lambda^2 q_0(A)$. Da $bE = \operatorname{diag}(\mu)a$ injektiv ist, haben die aktiven Linearformen $\{a_t : \mu_t \ne 0\}$ trivialen gemeinsamen Kern, spannen also ganz $X^*$ auf. Da $q_0$ auf ihnen verschwindet, verschwindet $q_0$ auf ganz $X^*$ (ohne Quadratwurzeln oder Perfektheit); Auswertung an der dualen Basis liefert $q_{ii} = 0$.
   - Vollständig tragfähig über jedem Körper, unabhängig von $r$ und $m$.

3. **Kopplung `(C)` und Dimensionsformel `(Gdim)` (§3.3, Z. 123–134):**
   - Für $G_i(y) = \pi(E_y x_i) : D \to U$ ($U = Y/D$) und $U_* = \sum_{i=1}^3 G_i(D)$ gilt $b(\sum_{y\in D} E_y(X)) = \mathcal A \odot b(D)$. Da $E_y x_0 = y$, liegt $D = \ker\pi$ in $\sum_{y\in D} E_y(X)$, und das Bild unter $\pi$ ist $U_*$. Wegen Injektivität von $b$ folgt
     $$p_* = \dim U_* = \dim(\mathcal A \odot b(D)) - s. \tag{Gdim}$$
   - Reine lineare Algebra; unabhängig von $r$, $m$ und $K$.

4. **Zweikernbarriere `(I1)`, Paarbound `(P7)`, Mehrkernschranke `(P_s)` und `(K5)` (§3.4, Z. 135–156):**
   - **`(I1)` (Z. 137–141):** Für linear unabhängige $y', y'' \in D$ gilt $\dim(E_{y'}(X) \cap E_{y''}(X)) \le 1$. Wäre die Schnittdimension $\ge 2$, lieferte die Injektivität von $E_{y'}, E_{y''}$ unabhängige $a'_1, a'_2 \in X$ und $a''_1, a''_2 \in X$ mit $\mu_{y'}\odot a(a'_i) = \mu_{y''}\odot a(a''_i)$ ($i = 1, 2$). Kreuzmultiplikation ergibt $\mu_{y'} \odot (a(a'_1)a(a''_2) - a(a'_2)a(a''_1)) = 0$, nach `(QS)` also $a'_1 a''_2 - a'_2 a''_1 = 0$ in $\operatorname{Sym}^2 X$. Ergänzt man $a'_1, a'_2$ zu einer Basis von $X$, erzwingt der Koeffizientenvergleich in der Monombasis von $\operatorname{Sym}^2 X$ (charakteristikfrei, ohne Faktor 2) $a''_i = \lambda a'_i$ mit demselben $\lambda \in F^\times$ für $i = 1, 2$. Dann gibt $(\mu_{y'} - \lambda\mu_{y''})\odot a(a'_1) = 0$ nach Multiplikation mit $u$ und `(SN)` den Widerspruch $y' = \lambda y''$.
   - **`(P7)` (Z. 143–145):** Für jeden 2-dimensionalen Teilraum $D' = \operatorname{span}(y', y'') \subseteq D$ folgt aus `(I1)`, der Injektivität von $E_{y'}, E_{y''}$ und $\dim X = 4$:
     $$\dim(\mathcal A \odot b(D')) = \dim(E_{y'}(X) + E_{y''}(X)) \ge 4 + 4 - 1 = 7.$$
   - **`(P_s)` (Z. 147–149):** Sei $s = \dim D \ge 2$. Da $b$ injektiv ist, hat $b(D) \subseteq F^r$ Dimension $s$; es existieren $s - 2$ unabhängige Koordinatenprojektionen, deren gemeinsame Projektion $\operatorname{pr} : F^r \to F^{s-2}$ auf $b(D)$ surjektiv ist (für $s = 2$ die leere Koordinatenmenge). Ihr Kern in $D$ ist ein 2-dimensionaler Teilraum $D' \subseteq D$. Wegen $1 = a(x_0)\oslash u \in \mathcal A$ gilt $b(D) \subseteq V_D := \mathcal A \odot b(D)$, sodass $\operatorname{pr}$ auch auf $V_D$ surjektiv ist. Koordinatenweise Multiplikation erhält Nullkoordinaten, daher liegt $\mathcal A \odot b(D')$ in $\ker(\operatorname{pr}|_{V_D})$. Rang-Nullität und `(P7)` geben
     $$\dim(\mathcal A \odot b(D)) = \dim V_D \ge (s - 2) + \dim(\mathcal A \odot b(D')) \ge s + 5. \tag{P_s}$$
   - **Schlussfolgerungen `(K5)` und `(P5)`:**
     - Da $V_D = \mathcal A \odot b(D) \subseteq \mathcal B = b(Y)$ (§3.1 Z. 97) und $\dim\mathcal B = m$, folgt aus `(P_s)` unmittelbar
       $$s \ge 2 \implies s + 5 \le m \iff s \le m - 5 \tag{K5}$$
       (Z. 151–153). Für $m = 10$ ergibt sich $s \le 5$, also $k = 10 - s \ge 5$ (und bei $s \in \{0,1\}$ ist $k \in \{9,10\} \ge 5$ trivial).
     - Zusammen mit `(Gdim)` (§3.3 Z. 131) ergibt `(P_s)` unmittelbar
       $$s \ge 2 \implies p_* = \dim U_* = \dim(\mathcal A \odot b(D)) - s \ge (s + 5) - s = 5.$$
       *(Redaktionelle Beobachtung: In §3.4 Z. 155 notiert die Beweisfassung explizit nur die Spezialfälle $s = m - 5$ als `(Gspan)` und $s = m - 6$ als `(G6)`, nicht die allgemeine Zeile $p_* \ge 5$ für alle $s \ge 2$; diese ist jedoch eine unmittelbare Ein-Zeilen-Subtraktion aus Z. 131 und Z. 149 und wird in Lean `N4Coupling.lean` Z. 359–364 als `n4_P5` explizit ausformuliert.)*

### 1.2 Rolle von §3.5

§3.5 (Z. 157–172) leitet `(HK)` ($s - d \le 3\dim U - h$) und `(Qshort)` ($d > 0 \Rightarrow \dim V_0 \ge d + 9 \Rightarrow d + 9 \le m$) her — ebenfalls ohne Längen-, $m$- oder Körperannahme. Beide Ungleichungen werden für die Mehrkernschranke (`s ≥ 2 ⟹ p_* ≥ 5 und s ≤ 5`) nicht benötigt (`(HK)` stützt Bedingung 2, wie bereits in der Vor-Gegenlesung gezeigt).

---

## 2. Prüfung der Lean-Satzköpfe in `N4Barrier.lean` und `N4Coupling.lean`

*(Gemäß Auftrag ohne Lean-Build und ohne Lektüre von `N4Quadric.lean` / `N4Quotient.lean`; geprüft wurden ausschließlich die Satzköpfe und Voraussetzungen in `N4Barrier.lean` und `N4Coupling.lean`.)*

### 2.1 Übersicht der Satzköpfe und Voraussetzungen

| Datei / Satz | Zeilen | Allgemeine Parameter | Voraussetzungen | Aussage (für $n = 4$, also $d = 3$) |
|---|---|---|---|---|
| `N4Barrier.lean`: `multi_kernel_bound` (abstraktes `(P_s)`) | Z. 315, 386–388 | `{K : Type u} [Field K] {d m r : ℕ}` `(alg : BilinearAlgorithm K (d + 1) 2 m r)` | `(h1 : SN1 alg)` `(h2 : SN2 alg)` `(hQ : QuadPolar alg)` `(hD : D ≤ commonKer alg)` `(hs : 2 ≤ finrank K D)` | `finrank K D + 2 * d ≤ finrank K (prodSpan alg D) + 1` (bei $d = 3$: $s + 5 \le \dim(\mathcal A \odot b(D))$) |
| `N4Barrier.lean`: `kernel_bound` (abstraktes `(K5)`) | Z. 315, 423–424 | wie oben | `(h1 : SN1 alg)` `(h2 : SN2 alg)` `(hQ : QuadPolar alg)` `(hs : 2 ≤ finrank K (commonKer alg))` | `finrank K (commonKer alg) + 2 * d ≤ m + 1` (bei $d = 3$: $s + 5 \le m$) |
| `N4Barrier.lean`: `n4_multi_kernel_bound` (konkretes `(P_s)`) | Z. 437, 468–471 | `{K : Type u} [Field K] {m r : ℕ}` `(alg : BilinearAlgorithm K 4 2 m r)` | `(hα : ∀ t, alg.alpha t ≠ 0)` `(hD : D ≤ commonKer (genAlgR alg))` `(hs : 2 ≤ finrank (GField K 3) D)` | `finrank (GField K 3) D + 5 ≤ finrank (GField K 3) (prodSpan (genAlgR alg) D)` |
| `N4Barrier.lean`: `n4_kernel_bound` (konkretes `(K5)`) | Z. 437, 477–479 | `{K : Type u} [Field K] {m r : ℕ}` `(alg : BilinearAlgorithm K 4 2 m r)` | `(hα : ∀ t, alg.alpha t ≠ 0)` `(hs : 2 ≤ finrank (GField K 3) (commonKer (genAlgR alg)))` | `finrank (GField K 3) (commonKer (genAlgR alg)) + 5 ≤ m` |
| `N4Coupling.lean`: `finrank_Ustar` (`(Gdim)`) | Z. 59, 114, 228–230 | `{K : Type u} [Field K] {d m r : ℕ}` `(alg : BilinearAlgorithm K (d + 1) 2 m r)` | `(h1 : SN1 alg)` | `finrank K (Ustar alg h1) + finrank K (commonKer alg) = finrank K (prodSpan alg (commonKer alg))` |
| `N4Coupling.lean`: `Ustar_bound` (abstraktes `(P5)`) | Z. 298, 350–352 | `{K : Type u} [Field K] {m r : ℕ}` `{d : ℕ}` `(alg : BilinearAlgorithm K (d + 1) 2 m r)` | `(h1 : SN1 alg)` `(h2 : SN2 alg)` `(hQ : QuadPolar alg)` `(hs : 2 ≤ finrank K (commonKer alg))` | `2 * d ≤ finrank K (Ustar alg h1) + 1` (bei $d = 3$: $5 \le \dim U_*$) |
| `N4Coupling.lean`: `n4_P5` (konkretes `(P5)`) | Z. 298, 359–361 | `{K : Type u} [Field K] {m r : ℕ}` `(alg : BilinearAlgorithm K 4 2 m r)` | `(hα : ∀ t, alg.alpha t ≠ 0)` `(hs : 2 ≤ finrank (GField K 3) (commonKer (genAlgR alg)))` | `5 ≤ finrank (GField K 3) (Ustar (genAlgR alg) (genSN1R alg hα))` |

### 2.2 Prüfung auf versteckte Annahmen

1. **Keine Längenannahme (`r`):** In sämtlichen Satzköpfen ist `r : ℕ` vollständig unbeschränkt. Es gibt weder eine Annahme $r \le 6m + 1$ noch $r = 62$ noch eine Minimalitätsannahme an die Zerlegungslänge.
2. **Keine $m$-Annahme (`m`):** In sämtlichen Satzköpfen ist `m : ℕ` vollständig unbeschränkt (insbesondere nicht auf $m \in \{6, 7, 8, 9\}$ eingeschränkt, anders als der Gesamttitel von `chatgpt-n4-beweisfassung.md` vermuten lassen könnte). Für `m = 10` liefert `n4_kernel_bound` unmittelbar $s \ge 2 \Rightarrow s + 5 \le 10$, also $s \le 5$.
3. **Keine Körper- oder Charakteristikannahme (`K`):** Alle Sätze quantifizieren über `{K : Type u} [Field K]` ohne jede Typklasse wie `CharZero`, `Infinite`, `PerfectField` oder `ringChar K ≠ 2`.
4. **Einzige Voraussetzung an `alg` (`hα : ∀ t, alg.alpha t ≠ 0`):** Die konkreten `n4_*`-Sätze verlangen lediglich, dass kein linker Faktor $\alpha_t$ identisch null ist (nicht einmal `alg.beta t ≠ 0` wird verlangt). Für eine beliebige Zerlegung von $\langle 4,2,10\rangle$ beliebiger Länge $r$ lassen sich etwaige Nullsummanden ($\alpha_t = 0$) vorab streichen, ohne den dargestellten Tensor zu verändern (Länge $r' \le r$); zudem ist $\alpha_t \ne 0$ bereits Grundvoraussetzung der Normalform ($u_t = a_t(x_0) \ne 0$), in der $D, s, k, U, U_*, p_*$ überhaupt erst definiert sind.
5. **Modellunterschied (`GField K 3` vs. $F = k(z)$):** Wie `N4Barrier.lean` Z. 54–55 dokumentiert, beziehen sich `n4_multi_kernel_bound`, `n4_kernel_bound` und `n4_P5` auf die generische Normalform `genAlgR alg` über `GField K 3` („Generic point instead of `K(z)`“), während der 238er-Filter in `chatgpt-laenge-6m2-m10.md` und die Beweisfassung §§3.1–3.4 in der 1-Parameter-Scheibe über $F = k(z)$ arbeiten. Beide Ebenen sind sauber abgedeckt:
   - Für das $F = k(z)$-Setting des Profilfilters trägt der direkte Beweis aus `chatgpt-n4-beweisfassung.md` §§3.1–3.4 vollständig (und passt außerdem direkt zu den abstrakten Lean-Sätzen `multi_kernel_bound`, `kernel_bound`, `Ustar_bound` über einem beliebigen Körper `K` mit `SN1`, `SN2`, `QuadPolar`).
   - Am generischen Punkt `GField K 3` gelten `n4_multi_kernel_bound`, `n4_kernel_bound` und `n4_P5` unmittelbar (ohne dass hier `N4Quadric.lean` gelesen oder gebaut wurde).

---

## 3. Urteile für die Bedingungen 1 und 3

### 3.1 Bedingung 1: $k \ge 5$ (mit $k = 10 - s$)

**Urteil: trägt.**

- **Begründung:** Für jede normalisierte Zerlegung von $\langle 4,2,10\rangle$ ohne linke Nullterme (unabhängig von der Länge $r$, über jedem Körper $K$) gilt bei $s \ge 2$ nach `(K5)` (`chatgpt-n4-beweisfassung.md` §3.4 Z. 153; Lean `N4Barrier.lean` `n4_kernel_bound` Z. 477–479) die Schranke $s \le 10 - 5 = 5$, also $k = 10 - s \ge 5$. Bei $s \in \{0, 1\}$ ist $k = 10 - s \in \{9, 10\} \ge 5$ trivial.
- **Längen- und Körperunabhängigkeit:** Vollständig unabhängig von $r$ und über jedem Körper $K$ (einschließlich $\operatorname{char} 2, 3$ sowie endlicher und imperfekter Körper; nach ggf. rein transzendenter Erweiterung $k/K$ zur Herstellung der Normalform).

### 3.2 Bedingung 3: $2(l - \rho) \le 3t + k - p$

**Urteil: trägt.**

- **Begründung:**
  - Schritt 3A ($2(l - \rho) \le 3t + k - p_*$ mit $p_* = \dim U_*$) sowie die Schranke $p_* \ge p$ für $s \in \{0, 1, 2\}$ wurden bereits in der Vor-Gegenlesung (`antigravity-gegenlesung-profilfilter.md` §3.2) vollständig und über jedem Körper verifiziert (sie benutzen ebenfalls keine Längenannahme).
  - Die zuvor offene Lücke für $s \ge 3$ ($p_* \ge 5$) schließt sich lückenlos durch `(Gdim)` (§3.3 Z. 131: $p_* = \dim(\mathcal A \odot b(D)) - s$) und `(P_s)` (§3.4 Z. 149: $\dim(\mathcal A \odot b(D)) \ge s + 5$ für alle $s \ge 2$), in Lean formalisiert als `n4_P5` (`N4Coupling.lean` Z. 359–361). Insbesondere sind damit auch die 6 Schlupf-2-Zusatzprofile mit $s \in \{3, 4, 5\}$ aus der Vor-Gegenlesung (§3.2 Z. 148) abgedeckt.
- **Längen- und Körperunabhängigkeit:** Vollständig unabhängig von $r$ und über jedem Körper $K$.

---

## 4. Gesamtfazit (zusammen mit der Vor-Gegenlesung)

Mit der Prüfung von `chatgpt-n4-beweisfassung.md` §§3.1–3.5 und den Satzköpfen aus `N4Barrier.lean` und `N4Coupling.lean` ist die offene Lücke der Vor-Gegenlesung geschlossen:
- **Bedingung 1** ($k \ge 5$) **trägt** — unabhängig von der Länge $r$, über jedem Körper.
- **Bedingung 2** ($h \le \min(3k, 4k - 10)$) **trägt** — bereits in der Vor-Gegenlesung geprüft (nutzt die Länge $r = 62$ über $d = 0$), über jedem Körper.
- **Bedingung 3** ($2(l - \rho) \le 3t + k - p$) **trägt** — unabhängig von der Länge $r$, über jedem Körper.
