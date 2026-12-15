Außerhalb der Stufen, ungeprüft, kein Status.

# Prüfung zu Yangs Lemmata 10 und 11 und ihrer Verwendung in der Produktvariante

## 0. Lesestand, Arbeitsgrenze und Übersicht

**[übernommen (Quelle: Auftrag)]** Lesestand: `Justus42/matmul-rank-n2m`, Branch `main`, Commit `1745cdf456c9da97a44e091e4d7b45f9461324ae` (`Merge pull request #1285 from Justus42/begleitchat-auftraege-familie-yang-lemmata`).

Gelesen wurden ausschließlich die im Auftrag genannten Quellen:
- Jason Yang, *New lower bounds on tensor rank of $(n,2,m)$ matrix multiplication with GPT-6*, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3) (Fassung vom 12.10.2026): §§2–4 (Normalform, Definitionen, Lemmata 10 und 11 mit Beweisen sowie zum Abgleich Lemma 13 und §4.2.1).
- `erkundung/n2n/chatgpt-produktvariante.md` (§§1–2 und Herleitung von (11)).
- `erkundung/n2n/antigravity-gegenlesung-gleichheitsfamilie.md` (§1).

Keine Datei gelesen, deren Name mit `opus-` oder `begleitchat-` beginnt. Ein Durchgang, kein Lean-Build, keine anderen Dateien geändert.

**[hergeleitet]** Übersicht der Urteile:

| Frage | Prüfgegenstand | Urteil | Erste Lücke |
|---|---|---|---|
| 1 | Gültigkeit von Yangs Lemmata 10 und 11 über jedem Körper (inkl. char 2); Annahmen an Länge $r$ und $m$ | **trägt** | keine (Beachtung der WLOG-Reduktion auf unendlichen Körper ohne $\alpha_t \equiv 0$ für die Herstellung von $D(e_{0,0})$ invertierbar sowie rein redaktioneller Tippfehler in Lemma 11) |
| 2 | Gleichung (3) der Produktvariante aus Lemma 10 (1) in derselben Normalform und Größen $e, h, l$; Vergleich bei $n = 4$ mit `antigravity-gegenlesung-gleichheitsfamilie.md` §1 | **trägt** | keine |
| 3 | Einsatzstelle von Lemma 11 und Tragfähigkeit von (11), $\tau + 2\delta \le 6e$ (in der Produktvariante als $t + 2\delta \le 6e$ geschrieben) | **trägt** | keine |

---

## 1. Frage 1: Körper-, Charakteristik-, Längen- und $m$-Abhängigkeit von Yangs Lemmata 10 und 11

**[hergeleitet] Urteil: trägt. Erste Lücke: keine.**

### 1.1 Yangs Lemma 10 (und Gleichungen (1)–(2))

**[übernommen (Quelle: Yang, arXiv:2609.14393v3, §§2, 4)]** Für eine Zerlegung $AB = W D(A) \mathcal{B}(B)$ von $\langle n, 2, m \rangle$ der Länge $r$ über einem Körper $\mathbb{F}$ mit invertierbarem $D(e_{0,0})$ sind definiert:
- $U = \{ \begin{pmatrix} 0 \\ y^T \end{pmatrix} \in \mathbb{F}^{2 \times m} \}$ ($\dim U = m$), $f_i(x) = D(e_{i,0})\mathcal{B}(x)$ ($0 \le i < n$), $J = f_0(U)$ ($\dim J = m$),
- $g(x) = D(e_{0,1})\mathcal{B}(x) - D(e_{0,0})\mathcal{B}(e_{0,1}x)$ (mit $g(U), f_i(U) \subseteq \ker W$),
- $\ell : U^{n-1} \to \ker W$, $\ell(u_1,\dots,u_{n-1}) = \sum_{1 \le i < n} f_i(u_i)$, $L(u) = \ell(u) + J$,
- $U^{\wedge d} := \{ c \in U^{d \times d} : c_{i,i} = 0,\; c_{j,i} = -c_{i,j}\ \forall 1 \le i, j \le d \}$,
- $h : U^{\wedge(n-1)} \to (\ker W)^{n-1}$, $h(c) = (\ell(c_{1,:}), \dots, \ell(c_{n-1,:}))$, $H(c) = h(c) +_{\mathrm{elt}} J$,
- $\Phi : U^{n-1} \oplus U^{\wedge(n-1)} \to \operatorname{im}(L) \oplus (\ker(W)/J)^{n-1}$, $\Phi(u, c) = (\ell(u), \dots, -g(u_i) + h(c)_i, \dots_{1\le i<n}) +_{\mathrm{elt}} J$.

Lemma 10 behauptet $\ker(\Phi) = 0 \oplus \ker(H)$, woraus durch Dimensionsvergleich und Rang-Nullität unmittelbar Yangs Gleichung (1) folgt:
$$(n-1)\dim(U) + \operatorname{rk}(H) \le \operatorname{rk}(L) + (n-1)\dim(\ker(W)/J).$$

**[hergeleitet]** Prüfung über jedem Körper, Charakteristik 2 eingeschlossen:
1. **Charakteristik 2**: Die Inklusion $0 \oplus \ker(H) \subseteq \ker(\Phi)$ ist trivial. Für $\Phi(u, c) = 0$ bildet Yang die Linearkombination $D(e_{0,1})\ell(u) + \sum_{1\le i<n} D(e_{i,0})(-g(u_i) + h(c)_i) \in D(e_{0,1})J + \sum_{1\le i<n} D(e_{i,0})J$. Entscheidend für Charakteristik 2 ist, dass Yang in der Definition von $U^{\wedge d}$ **explizit die Nulldiagonale $c_{i,i} = 0$** zusammen mit $c_{j,i} = -c_{i,j}$ verlangt (und nicht versucht, $c_{i,i} = 0$ aus $c_{i,i} = -c_{i,i}$ abzuleiten). Dadurch gilt in **jeder Charakteristik**:
   $$\sum_{i=1}^{n-1} D(e_{i,0}) h(c)_i = \sum_{i=1}^{n-1} \sum_{j=1}^{n-1} D(e_{i,0}) D(e_{j,0}) \mathcal{B}(c_{i,j}) = \sum_{1 \le i < j < n} D(e_{i,0}) D(e_{j,0}) \mathcal{B}(c_{i,j} + c_{j,i}) = 0,$$
   weil die Diagonalmatrizen kommutieren, alle Diagonalterme $i = j$ wegen $c_{i,i} = 0$ verschwinden und jedes Paar $\{i, j\}$ wegen $c_{j,i} = -c_{i,j}$ ohne Division durch $2$ herausfällt. Auch $\dim(U^{\wedge(n-1)}) = \binom{n-1}{2}\dim(U)$ gilt in Charakteristik 2. Die übrigen Schritte — Kürzung von $D(e_{0,1})D(e_{i,0})\mathcal{B}(u_i)$ gegen $-D(e_{i,0})D(e_{0,1})\mathcal{B}(u_i)$, Ausklammern des invertierbaren $D(e_{0,0})$, Linksmultiplikation mit $W$ zu $\sum_{i=1}^{n-1} e_{i,1} u_i \in e_{0,1} U$, Zeilenvergleich zu $u = 0$ und schließlich $H(c) = 0$ — nutzen nur Ring- und Vektorraumaxiome und keinerlei Charakteristikannahme.
2. **Beliebige (auch endliche) Körper**: Als Aussage über eine bereits mit invertierbarem $D(e_{0,0})$ gegebene Zerlegung gilt Lemma 10 über **jedem** Körper $\mathbb{F}$. Um diese Normalform aus einer beliebigen Zerlegung über einem **endlichen** Körper $K$ überhaupt herzustellen, reicht ein $K$-Basiswechsel im Allgemeinen nicht aus (ein einzelner Rang-1-Punkt in $K^{n \times 2}$ kann allen $\ker(\alpha_t)$ nicht notwendig ausweichen). Yang geht daher in §2 ohne Beschränkung der Allgemeinheit zu einem unendlichen Erweiterungskörper ($\overline{K}$, im Repo stattdessen $F = K(z)$) über und schließt $\alpha_t \equiv 0$ aus. Da der Tensorrang unter Körpererweiterung höchstens fällt, bleiben die daraus gefolgerten unteren Rangschranken über jedem endlichen Körper gültig.
3. **Keine starke Normalisierung erforderlich**: Lemma 10 nutzt Lemma 6 (starke Normalisierung) **nicht**. Benötigt werden ausschließlich die Bilinearidentität $W D(A)\mathcal{B}(B) = AB$ (aus der $\mathcal{B}$ injektiv und $W$ surjektiv folgen) sowie die Invertierbarkeit von $D(e_{0,0})$.
4. **Annahme an die Länge $r$**: Es gibt **keine** obere Schranke und keine spezielle Annahme an $r$. Für eine fest gegebene Zerlegung der Länge $r$ muss lediglich kein $\alpha_t \equiv 0$ auftreten, damit $D(e_{0,0})$ invertierbar wählbar ist (bei minimalen Zerlegungen automatisch erfüllt; treten Nullterme auf, liefert Streichen derselben eine kürzere Zerlegung der Länge $r' < r$, für die (1)–(2) gelten).
5. **Annahme an $m$ (und $n$)**: Zwar leitet Yang §4 mit „$m, n \ge 3$“ ein, doch der Beweis von Lemma 10 und Gleichungen (1)–(2) verwendet **keine** Voraussetzung $m \ge n$ und auch **kein** $m \ge 3$. Alle Dimensionsformeln ($\dim U = m$, $\dim \ker W = r - nm$, $\dim J = m$, $\dim(\ker W / J) = r - (n+1)m$) und jeder Beweisschritt gelten für alle $n \ge 2$ und alle $m \ge 1$ (für $n = 2$ ist $U^{\wedge 1} = \{0\}$ und Lemma 10 fällt mit Shitovs Lemma 3 zusammen; $m \ge n$ geht erst in Yangs Lemma 14 ein).

### 1.2 Yangs Lemma 11

**[übernommen (Quelle: Yang, arXiv:2609.14393v3, §4)]** Für Vektorräume $V, W$, eine ganze Zahl $d \ge 1$, eine lineare Abbildung $\ell : V^d \to W$ und $h : V^{\wedge d} \to W^d$, $h(c) := (\ell(c_{1,:}), \dots, \ell(c_{d,:}))$, behauptet Lemma 11:
$$\operatorname{rk}(h) \ge \frac{d-1}{2}\operatorname{rk}(\ell).$$

**[hergeleitet]** Prüfung über jedem Körper, Charakteristik 2 eingeschlossen:
1. **Charakteristik 2 und beliebige Körper**: Der Beweis betrachtet $\mu : (V^{\wedge d})^2 \to (V^d)^{d-1}$,
   $$\mu(c, c') := \big(c_{1,:} + c'_{2,:},\; \dots,\; c_{d-1,:} + c'_{d,:}\big).$$
   Bei $\mu(c, c') = 0$ gilt $c_{i,j} + c'_{i+1,j} = 0$ für alle $1 \le i \le d - 1$ und $1 \le j \le d$. Per Induktion über $k = |i - j| \in \{0, \dots, d-1\}$ folgt $c_{a,b} = c'_{a,b} = 0$ für alle $|a - b| = k$:
   - *Induktionsanfang ($k = 0$)*: $c_{a,a} = c'_{a,a} = 0$ gilt nach Definition von $V^{\wedge d}$ **auch in Charakteristik 2**.
   - *Induktionsschritt ($k \to k+1$)*: Für $1 \le a \le d - k - 1$ liefert $(i, j) = (a, a+k+1)$ die Gleichung $c_{a, a+k+1} = -c'_{a+1, a+k+1} = 0$ (Abstand $k$), und $(i, j) = (a+k, a)$ (zulässig wegen $1 \le a+k \le d-1$) liefert $c'_{a+k+1, a} = -c_{a+k, a} = 0$ (Abstand $k$); Antisymmetrie ergibt die transponierten Einträge.
   Nirgends wird durch $2$ im Körper $\mathbb{F}$ geteilt.
   Über die lineare Projektion $T : W^d \oplus W^d \to W^{d-1}$, $T(w, w') = (w_1 + w'_2, \dots, w_{d-1} + w'_d)$, gilt $T(h(c), h(c')) = \ell_{\mathrm{elt}}(\mu(c, c'))$. Da $\mu$ surjektiv ist, deckt $T(\operatorname{im}(h) \oplus \operatorname{im}(h))$ ganz $(\operatorname{im}\ell)^{d-1}$ ab, sodass $2\operatorname{rk}(h) \ge (d-1)\operatorname{rk}(\ell)$. Die Division durch $2$ geschieht ausschließlich in der Ungleichung ganzer Dimensionen, nicht im Grundkörper.
2. **Annahme an Länge $r$ oder $m$**: Keine — Lemma 11 ist ein allgemeines Lemma der linearen Algebra ohne Bezug zu Tensorzerlegungen, $r$ oder $m$ (es gilt für jedes $d \ge 1$; für $d = 1$ trivial $0 \ge 0$).
3. **Rein redaktionelle Stellen im Text von Lemma 11 (keine sachliche Lücke)**:
   - In der abgesetzten Formel für $\mu(c, c')$ fehlt im ersten Eintrag der Strich (`c_{1,:} + c_{2,:}` statt `c_{1,:} + c'_{2,:}`), und im Folgesatz fehlt `= 0` nach $c_{i,j} + c'_{i+1,j}$. Die gesamte weitere Argumentation und die abschließende Identität $h(c)_i + h(c')_{i+1}$ verwenden korrekt $c'_{i+1,:}$.
   - Der Schluss von Injektivität auf Surjektivität von $\mu$ über Dimensionsgleichheit $\dim((V^{\wedge d})^2) = d(d-1)\dim(V) = \dim((V^d)^{d-1})$ setzt implizit $\dim(V) < \infty$ voraus. In allen Anwendungen ist $\dim(U) = m < \infty$ erfüllt; überdies ist $\mu$ sogar für unendlichdimensionales $V$ surjektiv, da sich $c_{i,j} + c'_{i+1,j} = y^{(i)}_j$ mit derselben Diagonalrekursion nach $k = |i - j|$ explizit lösen lässt ($c_{a,a+k+1} = y^{(a)}_{a+k+1} - c'_{a+1,a+k+1}$ und $c'_{a+k+1,a} = y^{(a+k)}_a - c_{a+k,a}$).

---

## 2. Frage 2: Gleichung (3) der Produktvariante vs. Lemma 10 (1) und Gegenlesung §1

**[hergeleitet] Urteil: trägt. Erste Lücke: keine.**

### 2.1 Normalform und Größen $e, h, l$ in `chatgpt-produktvariante.md` §1.1

**[hergeleitet]** Ausgangspunkt in `chatgpt-produktvariante.md` §1.1 (Zeilen 27–55) ist eine minimale Zerlegung $(\alpha_t, \beta_t, C_t)_{1\le t\le r}$ von $\langle n, 2, m \rangle$ über $K$ (dort $K = \mathbb{F}_q$, die Rechnung in §1.1 nutzt aber nur, dass $F = K(z)$ ein unendlicher Erweiterungskörper ist). Mit $p = (1, z)$ und $v = (-z, 1)^T$ werden $a(x)_t = \alpha_t(xp)$, $B(y)_t = \beta_t(vy^T)$, $f_x(y) = a(x) \odot B(y)$ und $W(c) = \sum_t c_t C_t$ gesetzt.

1. **Existenz von $x_0$**: Minimalität schließt $\alpha_t \equiv 0$ aus. Weil $z$ transzendent über $K$ ist, verschwindet $a_t(x) = \alpha_t(x(1,z))$ genau dann identisch auf $F^n$, wenn beide Spaltenkoeffizienten von $\alpha_t$ über $K$ verschwinden. Also ist jedes $a_t \not\equiv 0$, und über dem unendlichen Körper $F$ existiert $x_0 \in F^n$ mit $a_t(x_0) \neq 0$ für alle $t$.
2. **Exakte Übereinstimmung mit Yangs Normalform**: Mit einer Basisergänzung $S = (x_0, \dots, x_{n-1}) \in \mathrm{GL}_n(F)$ und $T = \begin{pmatrix} 1 & -z \\ 0 & 1 \end{pmatrix}$ ($T^{-1} = \begin{pmatrix} 1 & z \\ 0 & 1 \end{pmatrix}$) setzt `chatgpt-produktvariante.md` (Zeile 41):
   $$\alpha'_t(A) = \alpha_t(S A T^{-1}), \qquad \beta'_t(B') = \beta_t(T B'), \qquad C'_t = S^{-1} C_t.$$
   Direktes Nachrechnen zeigt:
   - $\sum_t \alpha'_t(A)\beta'_t(B')C'_t = S^{-1} (S A T^{-1})(T B') = A B'$, also eine gültige Zerlegung von $\langle n, 2, m \rangle$ über $F$ (Yangs Gruppenaktion aus §2 mit $S_{\text{Yang}} = S^{-1}$, $T_{\text{Yang}} = T^{-1}$).
   - Für die Standard-Einheitsmatrizen $e_{i,0} = e_i e_0^T$ ($0 \le i < n$) gilt $S e_{i,0} T^{-1} = x_i (1, 0) T^{-1} = x_i (1, z) = x_i p$, also $\alpha'_t(e_{i,0}) = a(x_i)_t$. Insbesondere ist $D'(e_{0,0}) = \operatorname{diag}(a(x_0))$ invertierbar.
   - Für $B' = \begin{pmatrix} 0 \\ y^T \end{pmatrix} \in U$ gilt $T B' = \begin{pmatrix} -z \\ 1 \end{pmatrix} y^T = v y^T$, also $\beta'_t(B') = B(y)_t$.
   - Folglich stimmen Yangs Abbildungen $f_i(B') = D'(e_{i,0})\mathcal{B}'(B')$ koordinatenweise exakt mit $f_{x_i}(y) = a(x_i) \odot B(y)$ überein.
   - Wegen $W'(c) = S^{-1}W(c)$ gilt $\ker W' = \ker W$ (Dimension $r - nm$). Zudem ist $J = f_0(U) = f_{x_0}(Y) \subseteq \ker W$ (da $pv = 0$) mit $\dim J = m$ (da $D'(e_{0,0})$ invertierbar und $\mathcal{B}'$ injektiv ist), also $\mathcal{Q} = \ker W / J$ von Dimension $r - (n+1)m$.
3. **Exakte Übereinstimmung von $e, h, l$ und Gleichung (3) mit Lemma 10 (1)**:
   Unter der Identifikation $U \cong Y$, $\begin{pmatrix} 0 \\ y^T \end{pmatrix} \leftrightarrow y$, sind $F_i = f_{x_i} \bmod J$, die Summenabbildung $L(y_1, \dots, y_{n-1}) = \sum_{i=1}^{n-1} F_i(y_i)$ sowie deren alternierende Augmentation $H$ (mit Nulldiagonale auch in Charakteristik 2) identisch mit Yangs $L$ und $H$. Somit stimmen $l = \operatorname{rk}(L)$ und $h = \operatorname{rk}(H)$ exakt überein. Mit $e = r - (n+2)m$ gilt $\dim \mathcal{Q} = m + e$, und Yangs Gleichung (1)
   $$(n-1)\dim(U) + \operatorname{rk}(H) \le \operatorname{rk}(L) + (n-1)\dim(\ker(W)/J)$$
   lautet nach Einsetzen von $\dim U = m$ und $\dim(\ker(W)/J) = m + e$:
   $$(n-1)m + h \le l + (n-1)(m + e) \iff (n-1)e \ge h - l.$$
   Das ist exakt Gleichung (3) in `chatgpt-produktvariante.md` (und entspricht den zwei unmittelbaren Umformungszeilen zwischen (1) und (2) in Yangs Text). Die in §1.1 zusätzlich kontrollierte starke Normalisierung (Gl. (1) der Produktvariante) ist für (3) nicht einmal erforderlich.

### 2.2 Vergleich bei $n = 4$ mit `antigravity-gegenlesung-gleichheitsfamilie.md` §1

**[hergeleitet]** Gleichung (3) bei $n = 4$ ist **exakt dasselbe Budget** wie in `antigravity-gegenlesung-gleichheitsfamilie.md` §1:
- Beide Dateien nutzen denselben Erweiterungskörper $F = K(z)$, dieselben inneren Vektoren $p = (1, z)$ und $v = (-z, 1)^T$, dieselbe Basisänderung $(S, T)$ mit $S = (x_0, x_1, x_2, x_3)$ und $T = \begin{pmatrix} 1 & -z \\ 0 & 1 \end{pmatrix}$, denselben Quotientenraum $Q = \ker W / J$ und dieselben Abbildungen $L$ und $H$. Speziell parametrisiert für $n = 4$ jede alternierende Matrix $c = \begin{pmatrix} 0 & p_1 & p_2 \\ -p_1 & 0 & p_3 \\ -p_2 & -p_3 & 0 \end{pmatrix} \in Y^{\wedge 3}$ exakt die in `antigravity-gegenlesung-gleichheitsfamilie.md` §1 (Zeile 17) ausgeschriebene Abbildung
  $$H(p_1, p_2, p_3) = (F_2 p_1 + F_3 p_2,\; -F_1 p_1 + F_3 p_3,\; -F_1 p_2 - F_2 p_3),$$
  also sind $l = \operatorname{rk} L$ und $h = \operatorname{rk} H$ identisch.
- In `antigravity-gegenlesung-gleichheitsfamilie.md` §1 (Zeilen 21–23) wird — über die zu Yangs $\Phi$ duale Abbildung $\Phi : Q^3 \to Y^3$ mit $\operatorname{im} H \subseteq \ker \Phi$ und $\ker L \subseteq \operatorname{im} \Phi$, ohne jede Längenannahme und charakteristikfrei — zunächst das allgemeine Budget
  $$3m + h \le l + 3\dim Q \qquad (\text{mit Hinweis: allgemein } (n-1)m + h \le l + (n-1)\dim Q)$$
  hergeleitet. Mit $\dim Q = (r - 4m) - m = r - 5m = m + e$ (für $e = r - 6m$) lautet dies exakt
  $$3m + h \le l + 3(m + e) \iff 3e \ge h - l,$$
  also wortgleich Gleichung (3) der Produktvariante bei $n = 4$. (Erst im letzten Satz von Zeile 23 spezialisiert die Gegenlesungsdatei auf die dort untersuchte Länge $r = 6m + 1$, d. h. $e = 1$, $\dim Q = m + 1$, zu $h \le l + 3$.)

---

## 3. Frage 3: Einsatzstelle von Lemma 11 und Prüfung von (11), $\tau + 2\delta \le 6e$

**[hergeleitet] Urteil: trägt. Erste Lücke: keine.**

*(Hinweis zur Notation: In `chatgpt-produktvariante.md` §2.1 heißt die Defektgröße $t = 3\rho - l$ und Gleichung (11) lautet $t + 2\delta \le 6e$; sie entspricht dem $\tau$ im Auftrag.)*

### 3.1 Wo genau Lemma 11 eingeht

**[hergeleitet]** Man muss zwischen Yangs Originaltext und der Verwendung in `chatgpt-produktvariante.md` unterscheiden:
- **In Yangs Paper (`arXiv:2609.14393v3`, §4)**: Lemma 11 wird zweimal herangezogen:
  1. Direkt mit $d = n - 1$: $\operatorname{rk}(H) \ge \frac{n-2}{2}\operatorname{rk}(L)$ (bei $n = 4$ ergibt das $\operatorname{rk}(H) \ge \operatorname{rk}(L)$, woraus mit (2) bereits $r \ge 6m$, also $e \ge 0$ folgt).
  2. Im Beweis von Yangs Lemma 13 mit **$d = n - 2$** auf der Restabbildung nach Herausfaktorisieren von $F_1$.
- **In `chatgpt-produktvariante.md` (§1.1, Zeile 64, Herleitung von (4))**: Lemma 11 geht **genau an einer Stelle** ein — mit **$d = n - 2$** auf dem Quotienten $\mathcal{Q}/I$ (wobei $I = \operatorname{im} F_1$ für eine Maximalrangrichtung $x_1$ mit $\operatorname{rk} F_1 = \rho$):
  - Betrachte die Quotientenabbildungen $\overline{F}_j : Y \to \mathcal{Q}/I$ ($2 \le j \le n-1$), ihre Summenabbildung $\overline{L} : Y^{n-2} \to \mathcal{Q}/I$, $\overline{L}(u_2,\dots,u_{n-1}) = \sum_{j=2}^{n-1} \overline{F}_j(u_j)$, und deren alternierende Augmentation $\overline{H} : Y^{\wedge(n-2)} \to (\mathcal{Q}/I)^{n-2}$.
  - Wegen $I = \operatorname{im} F_1 \subseteq \operatorname{im} L$ gilt $\operatorname{im}(\overline{L}) = (\operatorname{im} L)/I$, also $\operatorname{rk}(\overline{L}) = l - \rho$.
  - **Lemma 11 mit $d = n - 2$** liefert unmittelbar:
    $$\operatorname{rk}(\overline{H}) \ge \frac{(n-2) - 1}{2}\operatorname{rk}(\overline{L}) = \frac{n-3}{2}(l - \rho).$$
  - Speziell für $n = 4$ ist $d = 2$. Hier ist $Y^{\wedge 2} \cong Y$, $\overline{H}(p_3) = (\overline{F}_3 p_3, -\overline{F}_2 p_3)$, und Lemma 11 für $d = 2$ ($2\operatorname{rk}\overline{H} \ge l - \rho$) fällt sachlich genau mit der elementaren Komponentenprojektion $2\operatorname{rk}\overline{H} \ge \operatorname{rk}\overline{F}_2 + \operatorname{rk}\overline{F}_3 \ge \dim(\operatorname{im}\overline{F}_2 + \operatorname{im}\overline{F}_3) = l - \rho$ zusammen, die in `antigravity-gegenlesung-gleichheitsfamilie.md` §1 (Zeile 25) ohne Verweis auf Lemma 11 direkt bewiesen wurde.

**[hergeleitet]** **Wichtige Abgrenzung zu Yangs Lemma 13**: Yangs gedruckter Beweis von Lemma 13 enthält drei Ungenauigkeiten: (i) Seine Definition $\Gamma := \{ [c_{i,j}]_{1\le i,j<n} \in U^{\wedge(n-1)} : c_{i,:} = 0\ \forall i \ge 2 \}$ zwingt wegen Antisymmetrie $c = 0$ (gemeint war $c_{i,j} = 0$ für alle $i, j \ge 2$); (ii) für eine solche Sternmatrix ist die erste Komponente von $H(c)$ nicht $0$, sondern $\sum_{j=2}^{n-1} F_j(c_{1,j})$; (iii) die Abbildung $\underline{H}(c) = [H(c+\Gamma)_i]_{2\le i<n}$ ist erst nach Quotientierung des Zielraums modulo $I = \operatorname{im} F_1$ wohldefiniert. `chatgpt-produktvariante.md` §1.1 (Zeile 64) weist ausdrücklich darauf hin, dass **nicht** Yangs wörtliche Sternraumdefinition verwendet wird, und repariert alle drei Punkte sauber.

### 3.2 Vollständige Prüfung von (4) und der Folgerung (11), $t + 2\delta \le 6e$

**[hergeleitet]** Jeder Schritt von der Normalform bis Gleichung (11) trägt charakteristikfrei (einschließlich Charakteristik 2) und für jedes $m \ge 1$:

1. **Basiswahl mit $\operatorname{rk} F_1 = \rho$**: Wähle $\gamma \in F^{n-1}$ mit $\operatorname{rk}(\sum_{i=1}^{n-1} \gamma_i F_i) = \rho$. (Für $\rho = 0$ ist jede Basis zulässig; sonst ist $\gamma \neq 0$ und lässt sich zu einer Basisergänzung $x_1, \dots, x_{n-1}$ von $x_0$ erweitern.) Ein Basiswechsel $\xi \in \mathrm{GL}_{n-1}(F)$ auf $F_1, \dots, F_{n-1}$ erhält $\operatorname{rk}(L) = l$ und $\operatorname{rk}(H) = h$ auch in Charakteristik 2: Die Kongruenz $c \mapsto \xi^T c \xi$ erhält $U^{\wedge(n-1)}$ inklusive Nulldiagonale, da
   $$(\xi^T c \xi)_{i,i} = \sum_a \xi_{a,i}^2 c_{a,a} + \sum_{a < b} \xi_{a,i}\xi_{b,i}(c_{a,b} + c_{b,a}) = 0,$$
   und es gilt $H(\xi^T c \xi) = \xi^T H'(c)$.
2. **Sternbilddimension**: Auf dem Sternraum $\mathcal{S} = \{ c \in Y^{\wedge(n-1)} : c_{i,j} = 0\ \forall i,j \ge 2 \}$ (parametriert durch $p_j = c_{1,j}$ für $2 \le j \le n-1$) gilt
   $$H(c) = \Big(\sum_{j=2}^{n-1} F_j(p_j),\; -F_1(p_2),\; \dots,\; -F_1(p_{n-1})\Big).$$
   Die Projektion von $H(\mathcal{S})$ auf die letzten $n - 2$ Komponenten hat Bild $I^{n-2}$ (Dimension $(n-2)\rho$) und Kern $\{(\sum_{j=2}^{n-1} F_j(p_j), 0, \dots, 0) : p_2, \dots, p_{n-1} \in N\}$ mit $N = \ker F_1$, also Dimension $\delta = \dim \sum_{j=2}^{n-1} F_j(N)$ (in $\mathcal{Q}$, nicht modulo $I$). Folglich gilt exakt $\dim H(\mathcal{S}) = (n-2)\rho + \delta$.
3. **Projektion modulo $I$ und Einsatz von Lemma 11**: Die Projektion $P : \mathcal{Q}^{n-1} \to (\mathcal{Q}/I)^{n-2}$, $(q_1, q_2, \dots, q_{n-1}) \mapsto (q_2 \bmod I, \dots, q_{n-1} \bmod I)$, annihiliert $H(\mathcal{S})$ (da $-F_1(p_i) \in I$ für $i \ge 2$). Für beliebiges $c \in Y^{\wedge(n-1)}$ und $2 \le i \le n-1$ ist $H(c)_i \equiv \sum_{j=2}^{n-1} \overline{F}_j(c_{i,j}) \pmod I$, sodass $P(\operatorname{im} H) = \operatorname{im}(\overline{H})$. Rang-Nullität für $P|_{\operatorname{im} H}$ und Lemma 11 (mit $d = n - 2$) ergeben:
   $$h = \dim \ker(P|_{\operatorname{im} H}) + \operatorname{rk}(P|_{\operatorname{im} H}) \ge \dim H(\mathcal{S}) + \operatorname{rk}(\overline{H}) \ge (n-2)\rho + \delta + \frac{n-3}{2}(l - \rho).$$
   Subtraktion von $l = \rho + (l - \rho)$ liefert exakt Gleichung (4) der Produktvariante:
   $$h - l \ge (n-3)\rho + \delta + \frac{n-5}{2}(l - \rho).$$
4. **Spezialisierung auf $n = 4$ und Folgerung (11)**: Für $n = 4$ und $t = 3\rho - l$ gilt zunächst $t \ge 0$, da $l = \dim(\operatorname{im} F_1 + \operatorname{im} F_2 + \operatorname{im} F_3) \le \operatorname{rk} F_1 + \operatorname{rk} F_2 + \operatorname{rk} F_3 \le 3\rho$. Einsetzen von $n = 4$ in (4) liefert
   $$h - l \ge \rho + \delta - \frac{1}{2}(l - \rho) = \frac{3\rho - l}{2} + \delta = \frac{t}{2} + \delta$$
   (was zu $2h \ge 3\rho + l + 2\delta$, Gleichung (S) in `antigravity-gegenlesung-gleichheitsfamilie.md` §1, äquivalent ist). Zusammen mit Gleichung (3) bei $n = 4$, $3e \ge h - l$, folgt
   $$3e \ge h - l \ge \frac{t}{2} + \delta \implies t + 2\delta \le 6e.$$
   Das ist exakt Gleichung (11). Weder $m \ge 4$, noch Endlichkeit von $K$, noch $\operatorname{char} K \neq 2$, noch starke Normalisierung oder Yangs Satz 2 werden für (11) benötigt.

**[offen]** Außerhalb dieses Auftrags und hier nicht geprüft bleiben die weiterführenden Teile von `chatgpt-produktvariante.md` (insbesondere §§1.2–1.4 und §§2.2–2.5: Produktidentität, Rückkehrkosten, $\kappa \le t$ und die daraus abgeleiteten Steigungskonstanten) sowie (ZW) und Astras Brücke.
