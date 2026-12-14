Außerhalb der Stufen, ungeprüft, kein Status.

Gemini 4 Neon über Antigravity (Reasoning High), 14.12.2026, enger Auftrag aus dem Begleitchat: Satz Z in `erkundung/claude-425-teilsymmetrien.md` (§1, §3). Von Justus in den Begleitchat kopiert, unverändert übernommen; die Links zeigen auf die Arbeitskopie von Antigravity.

Viewed claude-425-teilsymmetrien.md:1-360

**Urteil: Fehler (mit Gegenbeispiel) in der wörtlichen Formulierung für $m \le n - 2$; trägt vollständig für $m \ge n - 1$** (insbesondere für $(n,m)=(4,5)$). Allgemein für alle $n \ge 3$, $m \ge 1$ trägt der Beweis die korrigierten Schranken $\dim \widehat{\mathfrak M} \le \max(1, m - n + 2)$ bzw. $\max(0, m - n + 1)$ für $\vartheta \in b(Y)$.

### 1. Gegenbeispiel und Fehlerstelle (bilineare Schranke)

Satz Z ([claude-425-teilsymmetrien.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/claude-425-teilsymmetrien.md#L98-L138)) setzt nur $n \ge 3$ voraus, nicht $m \ge n - 1$. Für jedes $n \ge 3$ und $1 \le m \le n - 2$ (z. B. die Standardzerlegung von $\langle 4, 2, 2 \rangle$, wo $m - n + 2 = 0$ und $m - n + 1 = -1$ ist) versagt die Aussage:

- Wähle einen beliebigen Index $t_0 \in \{1, \dots, r\}$ und setze $\vartheta = e_{t_0}$, $\widehat{\mathfrak M} = \bar F e_{t_0}$. Dann gilt für alle $\mu = \lambda e_{t_0} \in \widehat{\mathfrak M}$ und $x \in X$:
  $$\mu \odot a(x) = \lambda A_{t_0}(x)\, e_{t_0} \in \bar F \vartheta \subseteq b(Y) + \bar F \vartheta.$$
  Dabei ist $\vartheta \notin b(Y)$ (nach (SN) hat jeder Vektor $b(y) \ne 0$ Trägergröße mindestens $n \ge 3 > 1$). Es ist $\dim \widehat{\mathfrak M} = 1 > 0 \ge m - n + 2$.
- Im Zusatz $\vartheta \in b(Y)$ verletzt bereits $\widehat{\mathfrak M} = \{0\}$ (mit $\vartheta = 0$) die Ungleichung $0 \le m - n + 1 \le -1$.

**Ursache in der bilinearen Schranke ([Lemma 2.4](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/claude-425-teilsymmetrien.md#L94)):** Benutzt wird die projektive/affine Dimensionsschranke für nichtsinguläre bilineare Abbildungen $\beta : k^p \times k^q \to k^N$ über einem algebraisch abgeschlossenen Körper $k$: Existiert kein Paar $(u,w) \ne (0,0)$ mit $\beta(u,w) = 0$, so muss $N \ge p + q - 1$ gelten (der affine Segre-Kegel der Tensoren vom Rang $\le 1$ in $k^p \otimes k^q$ ist irreduzibel von Dimension $p + q - 1$, und sein Schnitt mit $\ker \tilde\beta$ durch $0$ hat nach dem affinen Dimensionssatz bzw. Krulls Hauptidealsatz Dimension $\ge p + q - 1 - N$; das gilt über jedem algebraisch abgeschlossenen Körper beliebiger Charakteristik).

In Lemma 2.4 fehlt jedoch die Voraussetzung **$p \ge 1$ und $q \ge 1$**: Für $p = 0$ ist der Segre-Kegel nur $\{0\}$ (Dimension $0 \ne p + q - 1$), es gibt kein $u \ne 0$, und die Nullabbildung $k^0 \times k^q \to k^N$ ist vakuumhaft nichtsingulär ohne Schranke an $N$. Genau daran scheitert der Beweis von Satz Z für $m \le n - 2$:

- in (Z0) für $\dim \widehat{\mathfrak M} = 0$ ($p = 0$),
- in (Z1)/(Z3) für $m \le n - 3$ ($k = m - n + 3 \le 0$),
- in (Z6) für $m = n - 2$, wo $k = 1$ und damit $p = k - 1 = 0$ ist.

Setzt man $m \ge n - 1$ voraus (oder wählt für $m \le n - 2$ die Testdimension $k = 2$ statt $m - n + 3$ und verlangt in (Z0) $\dim \widehat{\mathfrak M} \ge 1$), so gilt bei jeder Anwendung von Lemma 2.4 tatsächlich $p \ge 1$ und $q = n \ge 3$.

### 2. Prüfung von (SN) über $\bar F$ und der übrigen Schritte

- **Beweis von (SN) über $\bar F$ ([§1](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/claude-425-teilsymmetrien.md#L42)):** Trägt in beliebiger Charakteristik ohne Zusatzbedingungen an $K$. Für $0 \ne y \in \bar F^m$ und $I = \operatorname{supp}(b(y))$ erzwingt die nach $\bar F$ basisgewechselte Zerlegungsidentität mit $q = (0,1)$ ($qv = 1$), dass $\alpha_t(xq) = 0$ ($\forall t \in I$) zu $xy^T = 0$, also $x = 0$ führt (insbesondere $|I| \ge n$ und Injektivität von $b$ auf $\bar F^m$). Da $I$ eine bloße Indexmenge ist, hängen die Einträge der Matrix $(\alpha_t(e_i q))_{t \in I, i}$ nur von $K$ ab, nicht von $y$; ein bei $q = (0,1)$ nichtverschwindender $n \times n$-Minor $P(q_1, q_2) \in K[q_1, q_2]$ ist homogen vom Grad $n$ mit $P(0,1) \ne 0$, sodass $P(1, z) \in K[z]$ den Leitkoeffizienten $P(0,1) \ne 0$ hat und wegen der Transzendenz von $z$ über $K$ in $\bar F$ nicht verschwindet.
- **Anwendungen von (SN) über $\bar F$ in Satz Z:** Alle vier Stellen sind korrekt:
  1. **Injektivität von $b: \bar F^m \to \bar F^r$** in (Z0), (Z1), (Z3), (Z4).
  2. **(Z0):** Aus $\mu \odot a(x) = 0$ ($x \ne 0$) folgt $a(x) \odot b(y') = a(x') \odot (\mu \odot a(x)) = 0$ für $b(y') = \mu \odot a(x')$, per (SN) über $\bar F$ also $y' = 0$ für alle $x'$, somit $\mu = 0$.
  3. **(Z2):** Für einen Nullteiler $(\mu^*, x^*)$ und $x \in \ker \xi^*$ folgt $a(x^*) \odot b(y_x) = a(x) \odot (\mu^* \odot a(x^*)) = 0$, per (SN) also $y_x = 0$; damit $\xi^* \ne 0$, $A_t = c_t \xi^*$ ($c_t \ne 0$) auf $T^* = \operatorname{supp}(\mu^*) \ne \varnothing$, $\operatorname{supp}(\nu) = T^*$ und $\nu - \vartheta \in b(Y)$.
  4. **(Z4):** Bei proportionalen $\xi' = \lambda \xi^*$ ergibt $\mu'' = \mu' - \lambda \mu^* \ne 0$ mit $0 \ne x \in \ker \xi^*$ einen Nullteiler mit $\tau(\mu'', \cdot) = 0$ gegen (Z2). Bei unabhängigen $\xi', \xi^*$ ist $T' \cap T^* = \varnothing$, daher $\operatorname{supp}(\nu' - \nu) = T' \cup T^* \ne \varnothing$, also $\nu' - \nu = b(y'') \ne 0$; wegen $n \ge 3$ existiert $0 \ne x''' \in \ker \xi' \cap \ker \xi^* \subseteq \bar F^n$ mit $a(x''')|_{T' \cup T^*} = 0$, also $\Psi(x''', y'') = 0$ gegen (SN) über $\bar F$.
- **(Z5) und Generalvoraussetzung aus §1:** Alle drei Unterfälle in (Z5) schließen lückenlos. In (Z0) und (Z2) wird wesentlich benutzt, dass kein $A_t$ null ist (wäre $A_t = 0$, könnte $\bar F e_t$ beliebig oft zu $\widehat{\mathfrak M}$ addiert werden); das ist in [§1](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/claude-425-teilsymmetrien.md#L40) als stehende Konvention festgehalten und äquivalent zu $\alpha_t \ne 0$.