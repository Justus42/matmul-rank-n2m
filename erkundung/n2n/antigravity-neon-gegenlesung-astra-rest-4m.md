Außerhalb der Stufen, ungeprüft, kein Status.

# Unabhängige Gegenlesung des Astra-Restberichts zu ⟨4,2,8⟩ und ⟨4,2,9⟩ (Antigravity Neon)

Auftrag: `erkundung/n2n/auftrag-antigravity-gegenlesung-astra-rest-4m.md` (mit abweichendem Zieldateinamen `erkundung/n2n/antigravity-neon-gegenlesung-astra-rest-4m.md`).

## 0. Gesamturteil und Lesestand

**Lesestand:** Commit `1a0915d8b174fdba6fbefde914a3112af0662684` auf `main` (Merge pull request #1335 from `Justus42/begleitchat-astra-rest-4m-ablage`; das ist der erste Commit auf `main` in der ersten Elternlinie, der `erkundung/n2n/auftrag-antigravity-gegenlesung-astra-rest-4m.md` enthält; angelegt wurde die Auftragsdatei im Seitenzweig in `aac6039d5f6c8769b6df26cd9bac0aaaae326a44`). Die Regeln 3, 5, 6, 9 und 11 aus `CLAUDE.md` wurden beachtet. Dateien mit dem Präfix `begleitchat-` sowie andere Gegenlesungen von `erkundung/n2n/codex-astra-rest-4m.md` (einschließlich offener Pull Requests dazu) wurden nicht gelesen.

**Gegenstand:** `erkundung/n2n/codex-astra-rest-4m.md` (Codex, Astra 6.3) sowie die Rechentests unter `erkundung/n2n/codex-astra-rest-4m/`.

**Gesamturteil: trägt mit Reparatur.** Relativ zu den im Bericht benannten Eingängen (Pakete A8 und A9, `chatgpt-4210-schlupf-eins.md`, `opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md`, `opus-rest-4m-runde3.md` — letztere mit den zwei Reparaturen aus `antigravity-gegenlesung-opus-rest-4m.md` — sowie `antigravity-rest-4m-m8.md`, `antigravity-rest-4m-m8-konstant.md` und `antigravity-rest-4m-m8-rho6.md`) sind die Ausschlüsse aller sieben offenen Zustände bei $\langle 4,2,8\rangle$ (Länge 50) und $\langle 4,2,9\rangle$ (Länge 56) über jedem Körper einschließlich Charakteristik 2 nach Schließen **einer echten Lücke in §4.1** schlüssig.

- **Prüfpunkte 1, 2, 3 (§2.1, §2.2, §3):** ohne Lücke (**trägt**). Das neue Rückkehr-Lemma §2.1 ist charakteristikfrei (einschließlich Charakteristik 2) und trägt sowohl für alle vier stabilen $(m=8, s=2)$-Fälle in §2.2 als auch für $(7,11,16,0,2)$ bei $m=9$ in §3.
- **Prüfpunkt 4 (§4.1):** **trägt mit Reparatur.** In der linearen Rechnung für $\dim P_{v,x} = 1$ (Zeile 103) ist der Zwischenschluss falsch, dass alle Basispunkte $p_j$ mit $q_j \ne 0$ auf der Geraden durch $p_{j_0}, q_{j_0}$ lägen — da $\dim(v^\perp \cap x^\perp) = 2$, müssen die $q_j$ nicht proportional zu $q_{j_0}$ sein (explizites Gegenbeispiel unten). Das Zähllemma selbst ($g \le 2d$) bleibt jedoch wahr und lässt sich durch eine Fallunterscheidung über das Schnittverhalten der Geraden $\ell_j = \mathbb P(\langle p_j, q_j\rangle)$ vollständig reparieren.
- **Prüfpunkte 5 und 6 (§4.2 und §5):** **trägt** (jeweils unter Verwendung der Reparatur aus Prüfpunkt 4 dort, wo $\dim W_x = 1$ bzw. $\dim P_{v,x} = 1$ eingeht; keine eigenständige Lücke).
- **Prüfpunkt 7 (`codex-astra-rest-4m/`):** **trägt.** Beide Skripte laufen fehlerfrei, reproduzieren `ausgabe.txt` exakt und prüfen genau die in §6 angegebenen Teilidentitäten (wobei sie den globalen Beweis nicht abdecken und insbesondere die Lücke in §4.1 nicht treffen).

Hinweis zu Eingängen und Status (`CLAUDE.md` Regeln 5 und 6): Diese Gegenlesung setzt keinen Status und behauptet keine abschließende Schranke ohne Prüfung der übrigen noch nicht gegengelesenen Vorberichte (insbesondere `antigravity-rest-4m-m8.md` §4, den §2.2 übernimmt).

| Prüfpunkt | Gegenstand | Urteil |
|---|---|---|
| 1 | §2.1: Rückkehr-Lemma ($\dim \ker E \le 2$, inkl. Char. 2) | **trägt** |
| 2 | §2.2: Voraussetzungen von §2.1 in allen vier $(m=8,s=2)$-Fällen | **trägt** (relativ zu den Eingängen) |
| 3 | §3: $(7,11,16,0,2)$ bei $m=9$ ($\dim S = 1, 2$, Paarrang 7) | **trägt** (relativ zu den Eingängen) |
| 4 | §4.1: Zähllemma samt Geometrie der Schnittpunkte | **trägt mit Reparatur** |
| 5 | §4.2: $(6,10,15,1,s)$ ($e \le 2$, $g = 14 - e$, $d = 4, 5, 6$) | **trägt** (nutzt Reparatur aus Punkt 4 für $d = 5$) |
| 6 | §5: $(7,10,16,0,1)$ (Faserabbildung Grad $\le 1$, Alternativen, Endzählung) | **trägt** (nutzt Reparatur aus Punkt 4 für feste Gerade) |
| 7 | Programme unter `erkundung/n2n/codex-astra-rest-4m/` | **trägt** |

---

## 1. Prüfpunkt 1: §2.1 (Die bewegte Zusatzzeile)

**Urteil: trägt.** Keine Lücke (in jeder Charakteristik einschließlich Charakteristik 2).

Ausgangslage (§1 und §2.1): Stabiler Fall $\Delta = 1, \gamma = 0$ mit $R_z = R^c_F \oplus F(a \otimes b)$, wobei $a \otimes b$ eine Originalzeile mit $a = A + zC$, $S = \operatorname{span}_k\{A, C\}$ ($\dim S = 2$, also $A, C \in X_k^*$ linear unabhängig), $Z = S^\perp$ konstant von Dimension 2, und $0 \ne v \in Z_k$ konstant ist (daher $a(v) = 0$). Die Kontraktionen von $R^c$ an $v$ spannen nach SN und $a(v) = 0$ bereits ganz $Y^*$ auf, sodass der volle $R^c$-Kern $T = D^c(v) \subseteq N_v$ und die $R^c$-Rückkehr $E : X \otimes T \to Y$ eindeutig und über $k$ definiert (konstant) sind. Auf $D(v) = T \cap \ker b = \ker \beta$ (mit $\beta := b|_T = B + zJ$) ist $E$ die echte Rückkehr. Vorausgesetzt sind $\dim T = 3$, $B, J \in T_k^*$ linear unabhängig, $s = 2$ und generischer Paarrang $\dim(M(v,Y)+M(x,Y)) - m = m - s$ am Anker $v$.

Ausgeschriebene Prüfung aller Teilschritte:

1. **Symmetrie der Rückkehr auf allen Zeilen (Zeilen 34–38):**
   - Für generisches $x \in X$ (so gewählt, dass $a_t(x) \ne 0$ für alle Originalzeilen $t$ — möglich wegen Nulltermfreiheit — und der Paarrang von $(v, x)$ gleich $m - s$ ist) hat die Abbildung $y' \mapsto M(v, y') \bmod M(x, Y)$ nach SN ($\dim M(v,Y) = \dim M(x,Y) = m$) ein Bild der Dimension $m - s$, also einen Kern der Dimension $s$.
   - Nach Definition von $D(x) = \{y' \in Y : M(X, y') \subseteq M(x, Y)\}$ liegt $D(x)$ in diesem Kern und hat Dimension $\ge s$; Inklusion und Dimension erzwingen $\ker(y' \mapsto M(v, y') \bmod M(x, Y)) = D(x)$.
   - Für jedes $y \in D(v)$ gilt $M(v, E_x y) = M(x, y) \in M(x, Y)$, also $E_x y \in D(x)$. Daher existiert zu jedem $w \in X$ ein eindeutiges $z' := E^x_w(E_x y) \in Y$ mit $M(w, E_x y) = M(x, z')$ auf **allen** Zeilen $t$ (einschließlich solcher mit $a_t(v) = 0$).
   - Auf jeder Zeile $t$ mit $a_t(v) \ne 0$ folgt aus $a_t(v) b_t(E_x y) = a_t(x) b_t(y)$ und $a_t(v) b_t(E_w y) = a_t(w) b_t(y)$ direkt
     $$a_t(x) b_t(z') = a_t(w) b_t(E_x y) = a_t(w)\frac{a_t(x)}{a_t(v)} b_t(y) = a_t(x) b_t(E_w y).$$
     Kürzen des von null verschiedenen Faktors $a_t(x)$ ergibt $b_t(z') = b_t(E_w y)$ für alle $t$ mit $a_t(v) \ne 0$.
   - Diese Zeilen $\{b_t : a_t(v) \ne 0\}$ trennen $Y$: Verschwindet $u \in Y$ auf allen $b_t$ mit $a_t(v) \ne 0$, so gilt $a_t(v) b_t(u) = 0$ für alle $t$, also $M(v, u) = 0$, mithin $u = 0$ nach SN. Folglich gilt $z' = E_w y$, und damit auf **allen** Zeilen:
     $$M(w, E_x y) = M(x, E_w y) \qquad (y \in D(v),\ w \in X,\ x \text{ generisch}).$$
   - Da diese Identität linear in $x$ ist und auf einer nichtleeren Zariski-offenen Teilmenge von $X$ gilt, gilt sie für alle $x \in X$.
   - Für jedes konstante $r \in R^c$ und konstante $w, x \in X_k$ ist $\varphi(y) := r(w, E_x y) - r(x, E_w y)$ wegen der Konstanz von $E$ eine konstante Linearform $\varphi \in T_k^*$, die wegen $w\otimes E_x y - x\otimes E_w y \in \ker M$ auf $D(v) = \ker \beta \subseteq T_F$ verschwindet, also in $T_k^* \cap F\beta$ liegt. Da $B, J \in T_k^*$ linear unabhängig sind, folgt aus $q(z)\varphi = p(z)(B + zJ)$ mit $p, q \in k[z]$ durch Koordinatenvergleich an $B$ und $J$ sofort $p = 0$. Also $\varphi = 0$, d. h. $r(w, E_x y) = r(x, E_w y)$ für alle $r \in R^c_F$, $w, x \in X$ und $y \in T$ (charakteristikfrei).

2. **Konstante Vielfache $\lambda_t$ und $W\lambda = 0$ (Zeilen 40–44):**
   - Die über $k$ definierte lineare Abbildung $\Phi : X^* \otimes Y^* \to (X \otimes T)^*$, $\Phi(r)(x, y) := r(x, y) - r(v, E_x y)$, annulliert $R^c$ nach Definition von $T$ und $E$ und bildet die Zusatzzeile $a \otimes b$ wegen $a(v) = 0$ auf $a \otimes \beta = (A \otimes B) + z(A \otimes J + C \otimes B) + z^2(C \otimes J)$ ab.
   - Da $A, C \in X_k^*$ und $B, J \in T_k^*$ jeweils linear unabhängig sind, sind die vier reinen Tensoren $A\otimes B, A\otimes J, C\otimes B, C\otimes J$ in $X_k^*\otimes T_k^*$ linear unabhängig, also auch die drei Koeffizienten $A\otimes B$, $A\otimes J + C\otimes B$, $C\otimes J$. Folglich sind die drei $z$-Koeffizienten von $a \otimes b$ modulo $R^c$ linear unabhängig.
   - Jede Originalzeile $M_t = a_t \otimes b_t \in R_z = R^c_F \oplus F(a \otimes b)$ erfüllt eindeutig $M_t \equiv \lambda_t (a \otimes b) \pmod{R^c_F}$ für ein $\lambda_t \in F = k(z)$. Anwendung von $\Phi$ liefert $\Phi(M_t) = \lambda_t(z)(A\otimes B + z(A\otimes J + C\otimes B) + z^2 C\otimes J)$. Andererseits ist $\Phi(M_t)(x, y) = a_t(x)b_t(y) - a_t(v)b_t(E_x y)$ für konstante $x, y$ ein Polynom in $k[z]$ vom Grad $\le 2$. Da die drei Koeffizientenvektoren über $k$ unabhängig sind, müssen $\lambda_t(z)$ und $z^2 \lambda_t(z)$ beide Polynome vom Grad $\le 2$ in $k[z]$ sein; dies erzwingt $\lambda_t \in k$ (konstant).
   - Aus $WM = 0$ (d. h. $\sum_t O_t \otimes M_t = 0$ mit $O_t = W(e_t) \in X_k \otimes Y_k$) folgt durch Anwendung von $\operatorname{id} \otimes \Phi$ sofort $(\sum_t \lambda_t O_t) \otimes (a \otimes \beta) = 0$, wegen $a \otimes \beta \ne 0$ also $W\lambda = \sum_t \lambda_t O_t = 0$.

3. **Gleichung (1) und die beiden Ausnahmefälle (Zeilen 46–50):**
   - $\Phi(a_t \otimes b_t) = \lambda_t \Phi(a \otimes b)$ ergibt auf $X \otimes T$ exakt Gleichung (1): $a_t \otimes \beta_t - u\, b_t E = \lambda a \otimes \beta$ mit $u = a_t(v) = u_0 + z u_1$.
   - *Fall $\lambda = 0$:* Sei $\xi = \sum_i x_i \otimes y_i \in N_k = \ker(E : X_k \otimes T_k \to Y_k)$ konstant (da $E$ konstant ist, genügt dies für $(C_t \otimes B_t)|_N = 0$). Dann gilt $(a_t \otimes \beta_t)(\xi) = u\, b_t(E(\xi)) = 0$.
     - Ist $u = 0$, so erzwingt $a_t \otimes \beta_t = 0$ wegen $a_t \ne 0$ (Nulltermfreiheit) bereits $\beta_t = 0$, also $B_t|_T = 0$ und $(C_t \otimes B_t)(\xi) = 0$.
     - Ist $u \ne 0$ und $a_t(z) = f(z) p_t$ projektiv statisch ($p_t \in X_k^*$, $f \in k[z]_{\le 1}\setminus\{0\}$), so folgt aus $f(z)\sum_i p_t(x_i) b_t(y_i) = 0$ durch Übergang zum konstanten Koeffizienten $\sum_i p_t(x_i) B_t(y_i) = 0$, nach Multiplikation mit $\dot f$ also $(C_t \otimes B_t)(\xi) = 0$.
     - Ist $u \ne 0$ und $a_t(z) = A_t + z C_t$ projektiv bewegt, so existieren $x', x'' \in X_k$ mit $a_t(x') = 1, a_t(x'') = z$; für jedes $y \in T_k$ sind $b_t(E_{x'} y) = b_t(y)/u$ und $b_t(E_{x''} y) = z b_t(y)/u$ linear-polynomial, also ist $\mu_t(y) := b_t(y)/u \in k$ konstant (und $B_t(y) = u_0 \mu_t(y)$). Aus $0 = u \sum_i a_t(x_i) \mu_t(y_i)$ folgt nach Kürzen von $u$ am $z$-Koeffizienten $\sum_i C_t(x_i) \mu_t(y_i) = 0$, nach Multiplikation mit $u_0$ also $(C_t \otimes B_t)(\xi) = 0$.
   - *Fall $\lambda \ne 0, u = 0$:* Gleichung (1) wird zu $a_t \otimes \beta_t = \lambda a \otimes \beta$, also $a_t = c(z) a$ und $\beta_t = (\lambda/c(z))\beta$. Wegen der Unabhängigkeit von $A, C$ und $\deg a_t \le 1$ sind $c(z)$ und $z c(z)$ Polynome vom Grad $\le 1$, also $c \in k^\times$ konstant. Koeffizientenvergleich gibt $C_t = c C$ und $B_t|_T = (\lambda/c) B$, also $(C_t \otimes B_t)|_{X\otimes T} = \lambda (C \otimes B)|_{X\otimes T}$.

4. **Zerlegung (2) und Gleichheit aller $Q_t$ (Zeilen 52–59):**
   - *Fall $\lambda \ne 0, u \ne 0$:* Homogenisierung von (1) in $(z_0, z_1)$ auf Grad 2 liefert $\tilde a_t \otimes \tilde\beta_t - \tilde u (\tilde b_t E) = \lambda \tilde a \otimes \tilde\beta$. Am eindeutigen projektiven Nullpunkt $\zeta = (-u_1, u_0) \in k^2 \setminus \{(0,0)\}$ von $\tilde u = u_0 z_0 + u_1 z_1$ sind $\tilde a(\zeta) = -u_1 A + u_0 C \ne 0$ und $\tilde\beta(\zeta) = -u_1 B + u_0 J \ne 0$ (jeweils wegen Unabhängigkeit der beiden Koeffizienten). Aus $\tilde a_t(\zeta) \otimes \tilde\beta_t(\zeta) = \lambda \tilde a(\zeta) \otimes \tilde\beta(\zeta) \ne 0$ folgt eindeutig $\tilde a_t(\zeta) = c \tilde a(\zeta)$ und $\tilde\beta_t(\zeta) = (\lambda/c)\tilde\beta(\zeta)$ für ein $c = c_t \in k^\times$. Daher verschwinden $\tilde a_t - c\tilde a$ und $\tilde\beta_t - (\lambda/c)\tilde\beta$ an $\zeta$ und sind damit durch $\tilde u$ teilbar; Dehomogenisieren ergibt konstante Formen $Q_t \in X_k^*$ und $d_t \in T_k^*$ mit
     $$a_t = c a + u Q_t,\qquad \beta_t = \frac{\lambda}{c}\beta + u d_t$$
     (gilt auch in den Randfällen $u_0 = 0$ und $u_1 = 0$, und Auswertung an $v$ zeigt zudem $Q_t(v) = 1$). Einsetzen in (1) ergibt
     $$u\, b_t E = a_t \otimes \beta_t - \lambda a \otimes \beta = u\left(a_t \otimes d_t + \frac{\lambda}{c} Q_t \otimes \beta\right),$$
     Kürzen durch $u \ne 0$ gibt exakt die dritte Gleichung von (2).
   - *Gleichheit der $Q_t$:* Es gilt $r := a_t \otimes b_t - \lambda a \otimes b \in R^c_F$. Nach der Symmetrie aus Schritt 1 gilt für alle $w, x \in X$ und $y \in T$ die Gleichung $r(w, E_x y) - r(x, E_w y) = 0$. Mit $(\alpha \wedge \gamma)(w, x) := \alpha(w)\gamma(x) - \alpha(x)\gamma(w)$ (alternierend auch in Charakteristik 2, mit $\alpha \wedge \alpha = 0$) ergibt Einsetzen von (2):
     $$\begin{aligned}
     a_t(w) b_t(E_x y) - a_t(x) b_t(E_w y)
     &= (a_t \wedge a_t)(w, x) d_t(y) + \frac{\lambda}{c}(a_t \wedge Q_t)(w, x)\beta(y) \\
     &= \frac{\lambda}{c}\big((c a + u Q_t) \wedge Q_t\big)(w, x)\beta(y) = \lambda (a \wedge Q_t)(w, x)\beta(y).
     \end{aligned}$$
     Gleichsetzen mit $\lambda(a(w)b(E_x y) - a(x)b(E_w y))$ und Division durch $\lambda \in k^\times$ ergibt
     $$a(w) b(E_x y) - a(x) b(E_w y) = (a \wedge Q_t)(w, x)\beta(y).$$
     Die linke Seite ist unabhängig von $t$. Für zwei solche Indizes $t, t'$ folgt $(a \wedge (Q_t - Q_{t'}))\otimes \beta = 0$, wegen $\beta \ne 0$ also $a \wedge (Q_t - Q_{t'}) = 0$ in $\operatorname{Alt}^2(X_F)$. Auch in Charakteristik 2 erzwingt das $Q_t - Q_{t'} \in F a$ (bei linearer Unabhängigkeit über $F$ gäbe es duale Vektoren $w, x$ mit Wert $1 \ne 0$). Da $Q_t - Q_{t'} \in X_k^*$ konstant ist und $F a \cap X_k^* = 0$ gilt, folgt $Q_t = Q_{t'} =: Q$.

5. **Gleichung (3) und $\dim \ker E \le 2$ über B4 (Zeilen 61–64):**
   - Aus (2) folgt $C_t = c C + u_1 Q$ und $B_t|_T = (\lambda/c) B + u_0 d_t$, also auf $X \otimes T$:
     $$C_t \otimes B_t|_T = \lambda C \otimes B + \frac{\lambda}{c} u_1 (Q \otimes B) + u_0 (C_t \otimes d_t).$$
   - Auf $N = \ker E$ verschwindet $b_t E = (A_t \otimes d_t + (\lambda/c) Q \otimes B) + z(C_t \otimes d_t + (\lambda/c) Q \otimes J)$ identisch in $z$, also gilt am $z$-Koeffizienten $(C_t \otimes d_t)|_N = -(\lambda/c)(Q \otimes J)|_N$. Einsetzen ergibt exakt (3):
     $$(C_t \otimes B_t - \lambda C \otimes B)\big|_N = \frac{\lambda}{c}\big(Q \otimes (u_1 B - u_0 J)\big)\big|_N.$$
   - Für jedes $\xi \in N \subseteq X \otimes T \subseteq X \otimes Y$ liefert B4 ($W(CB) = I_{X\otimes Y}$) zusammen mit $W\lambda = 0$:
     $$\xi = \sum_t O_t (C_t \otimes B_t - \lambda_t C \otimes B)(\xi) = (Q \otimes B)(\xi)\, U_1 + (Q \otimes J)(\xi)\, U_2,$$
     da die Zeilen mit $\lambda_t = 0$ und mit $\lambda_t \ne 0, u_t = 0$ null beitragen, und die Zeilen mit $\lambda_t \ne 0, u_t \ne 0$ wegen des gemeinsamen $Q$ nur über $(Q \otimes B)(\xi)$ und $(Q \otimes J)(\xi)$ mit festen Tensoren $U_1 = \sum (\lambda_t u_{t,1}/c_t) O_t$ und $U_2 = -\sum (\lambda_t u_{t,0}/c_t) O_t$ eingehen. Also $N \subseteq \operatorname{span}\{U_1, U_2\}$ und $\dim \ker E \le 2$, in jeder Charakteristik einschließlich Charakteristik 2.

---

## 2. Prüfpunkt 2: §2.2 (Anwendung auf $m = 8, s = 2$)

**Urteil: trägt** (relativ zu den genannten Eingängen aus `antigravity-rest-4m-m8.md` §4 und `opus-rest-4m-runde2.md` §5). Keine Lücke.

Geprüft wurden alle vier verbleibenden Fälle $(l, q) \in \{(8, 5), (9, 4), (9, 5), (10, 5)\}$ der Profile $(6, l, l+5, 0, 2)$ ($\rho = 6, \delta = 0, s = 2, j = 0, \Delta = 1$) gegen sämtliche Voraussetzungen von §2.1:

1. **Vollständigkeit der vier Fälle:** Aus den genannten Eingängen sind in allen drei Profilen der Fall $q = 6$ und der gesamte Zweig $\gamma = 1$ ausgeschlossen (`antigravity-rest-4m-m8.md` §4 Nr. 5–7), ferner $(l, q) = (8, 4)$ über SJ (`opus-rest-4m-runde2.md` §5.1, geprüft in `antigravity-gegenlesung-opus-rest-4m.md`) und $(l, q) = (10, 4)$ (`antigravity-rest-4m-m8.md` §4 Nr. 7 über A8-2 §7.1). Es bleiben genau die vier Paare $(8,5), (9,4), (9,5), (10,5)$ im Zweig $\gamma = 0$.
2. **Stabiler Fall und $\dim S = 2$:** Nach A8-2 §7.1 (QZ auf einer Dreierscheibe) ist $\dim S \le 1$ ausgeschlossen, also $\dim S = 2$. Im Zweig $\gamma = 0$ ist $S = \operatorname{span}_k\{A, C\}$ für die ergänzende Originalzeile $a \otimes b$, und $Z = S^\perp$.
3. **Generischer Paarrang $m - s = 6$ für generisches konstantes $v \in Z$:** In `antigravity-rest-4m-m8.md` §4 (gemeinsame Vorbemerkung) wird nachgewiesen, dass ein konstantes $v \in Z \setminus \{0\}$ mit generischem Paarrang $6 = \rho = m - s$ existiert (bei $q = 5$ schließt lokales VAR sonst $p_* = 0$ gegen QZ aus; bei $(9, 4)$ mit $g = 5 \ge 3$ gäbe Rang-eins-VAR aus A8-2 §6.1 sonst $b_* = 2$ und $g \le 4 < 5$). Da $\operatorname{rk}(F_x^v) \ge 6$ Zariski-offen in $(v, x) \in Z \times X$ ist, gilt dies für generisches konstantes $v \in Z$ und generisches $x \in X$.
4. **$\dim T = 3$ und lineare Unabhängigkeit von $B, J$ auf $T$:** Für ein solches generisches konstantes $v \in Z$ gilt $2 = s \le \dim D(v) \le \dim \ker(F_x^v) = 8 - 6 = 2$, also $\dim D(v) = 2$. Aus $D(v) = T \cap \ker b$ folgt $\dim T \in \{2, 3\}$ (bei $q = 5$ ist $\dim N_v = 3$, bei $q = 4$ ist $\dim N_v = 4$, sodass $T = D^c(v)$ für $q = 4$ ein echter Teilraum von $N_v$ ist). Sowohl $\dim T = 2$ als auch lineare Abhängigkeit von $B, J \in T_k^*$ würden erzwingen, dass $D(v) = T \cap \ker b$ einen zweidimensionalen konstanten Teilraum $D'(v) = T \cap \ker B \cap \ker J$ enthält; dies wird in den Eingängen durch `TR8` + `Q20-hull` (für $l = 8, 9$, wo $\dim R^+ \le 19 < 20$) bzw. `TR8` + `Q-Komm-2` (für $l = 10$, ohne Schranke an $e$) ausgeschlossen. Also ist zwingend $\dim T = 3$ und $\beta = b|_T = B + zJ$ hat unabhängige Koeffizienten $B, J \in T_k^*$.
5. **Widerspruch:** §2.1 liefert $\dim \ker(E : X \otimes T \to Y) \le 2$, während $\dim(X \otimes T) - \dim Y = 4 \cdot 3 - 8 = 4 \le \dim \ker E$. Widerspruch in allen vier Fällen.

---

## 3. Prüfpunkt 3: §3 (Anwendung auf $m = 9$, $(7, 11, 16, 0, 2)$)

**Urteil: trägt** (relativ zu den Eingängen aus `opus-rest-4m-runde3.md` §3 und §7, die ihrerseits in `antigravity-gegenlesung-opus-rest-4m.md` geprüft wurden). Keine Lücke.

Ausgangslage: Bei $m = 9$, $(7, 11, 16, 0, 2)$, $\Delta = 1$ verbleibt nach den Opus-Restberichten nur $q = 6$ in zwei Lagen: (a) $\gamma = 1, \dim S = 1, X^* \otimes J_0 \subseteq R^+$ ($\dim J_0 = 3$) oder (b) $X^* \otimes K \subseteq R^c$ mit konstantem $K \subseteq J_0$, $\dim K = 2$ (beide $\gamma$, beide $\dim S \in \{1, 2\}$).

Ausgeschriebene Prüfung aller Teilschritte:

1. **Zielraum $H = (J')^\perp$ konstanter Rückkehrrelationen (Zeile 76):**
   - Setze $J' = J_0$ ($\dim 3$) in (a) bzw. $J' = K$ ($\dim 2$) in (b), $H = (J')^\perp \subseteq Y$ konstant von Dimension $6$ bzw. $7$. In beiden Fällen gilt $X^* \otimes J' \subseteq R^+$.
   - Ist $\xi = x \otimes y - v \otimes E_x y \in \ker M_z$ eine **konstante** Rückkehrrelation ($x, v \in X_k$, $y, E_x y \in Y_k$), so ist ihr Annulator in $X^* \otimes Y^*$ ein konstanter Teilraum, der $R_z$ enthält; da $R^+$ die kleinste konstante Hülle von $R_z$ ist, annulliert $R^+$ den Tensor $\xi$.
   - Anwendung von $\alpha \otimes \eta \in X^* \otimes J' \subseteq R^+$ auf $\xi$ liefert $\alpha(x)\eta(y) - \alpha(v)\eta(E_x y) = 0$. Für linear unabhängige $x, v$ erzwingen geeignete $\alpha \in X^*$ sowohl $\eta(y) = 0$ als auch $\eta(E_x y) = 0$ für alle $\eta \in J'$, also $y, E_x y \in H$; für $x = v$ gilt $E_v y = y \in H$, per Linearität also $E_x y \in H$ für alle $x$ (ebenso innerhalb jeder konstanten Scheibe $V \ni v$ der Dimension $\ge 2$, da $x\otimes y - v\otimes E^V_x y \in \ker M_z$ konstant bleibt).
   - Ein zweidimensionaler konstanter Teilraum $C \subseteq D(v)$ an einem konstanten $v \in Z \setminus \{0\}$ hätte nach DC eine konstante volle Rückkehr $E : X \otimes C \to H$, die nach FR (gültig am speziellen konstanten Anker $v$ auch bei $a_t(v) = 0$, vgl. §1 Zeile 23) injektiv wäre. Dies ergäbe $8 = 4 \cdot 2 \le \dim H \le 7$, Widerspruch.

2. **Fall $\dim S = 1$ (Zeile 78):**
   - Auf der konstanten Dreierscheibe $V = S^\perp \subset X$ (die $Z$ enthält) ist $R_V = R_z|_{V\otimes Y} = R^c|_{V\otimes Y}$ nach CS konstant.
   - Für festes konstantes $v \in Z \setminus \{0\}$ ist der Scheibenrückkehrkern $D_V(v) = \{y \in Y : M_z(V, y) \subseteq M_z(v, Y)\}$ durch ein lineares Gleichungssystem über $k$ mit eindeutiger Rückkehr $E^V : V \otimes D_V(v) \to Y$ (SN) definiert; beide sind also über $k$ definiert (konstant).
   - Nach Schritt 1 gilt $E^V(V \otimes D_V(v)) \subseteq H$.
   - *Prüfung von FR auf $V$ am speziellen konstanten Anker $v$:* Für eine konstante Relation $\xi = \sum_i x_i \otimes y_i \in \ker(E^V : V \otimes D_V(v) \to Y)$ gilt $M_z(\xi) = M_z(v, E^V(\xi)) = 0$. Auf jeder Zeile $t$ gilt $(C_t \otimes B_t)(\xi) = 0$: bei $a_t|_V \equiv 0$ wegen $C_t|_V = 0$; bei $a_t|_V \not\equiv 0$ und $a_t(v) = 0$ folgt aus $a_t(x)b_t(y_i) = a_t(v)b_t(E^V_x y_i) = 0$ für alle $x \in V$ direkt $b_t(y_i) = 0$, also $B_t(y_i) = 0$; bei $a_t(v) \ne 0$ und statischem bzw. bewegtem $a_t|_V$ wie in Prüfpunkt 1 Schritt 3. B4 ($W(CB) = I$) erzwingt $\xi = 0$.
   - Für $d := \dim D_V(v)$ gelten somit $2 \le \dim D(v) \le d$ (wegen $D(v) \subseteq D_V(v)$) und $3d = \dim(V \otimes D_V(v)) \le \dim H \le 7$, also $d \le 2$. Dies erzwingt $d = 2$ und $D(v) = D_V(v)$, sodass $D(v)$ ein konstanter voller Zweikern an $v \in Z$ ist — Widerspruch zu Schritt 1 ($8 \le \dim H$).
   - Damit fallen die gesamte Lage (a) und der gesamte Teil $\dim S = 1$ von (b).

3. **Fall $\dim S = 2$ in Lage (b) (Zeile 80):**
   - An jedem konstanten $v \in Z \setminus \{0\}$ kann $D(v)$ (Dimension $\ge 2$) nach Schritt 1 keinen konstanten Zweiraum enthalten; insbesondere ist $D(v)$ bewegt.
   - Bei $\gamma = 1, \dim S = 2$ macht RP (A9-2 §4.2) den rechten Träger $B_z$ von $G_z$ konstant; nach DC ist $D(v) = T \cap B_z^\perp$ dann konstant, Widerspruch.
   - Bei $\gamma = 0, \dim S = 2$ gilt $D(v) = T \cap \ker b$ mit $T = D^c(v) \subseteq N_v$ und $\dim N_v = 9 - 6 = 3$. Wäre $\dim T \le 2$, so erzwänge $2 \le \dim D(v) \le \dim T \le 2$ die Konstanz von $D(v) = T$; also gilt $\dim T = 3$ und $T = N_v$. Wären $B, J$ in $\beta = b|_T = B + zJ$ linear abhängig, enthielte $\ker \beta$ einen konstanten Zweiraum; also hat $(B, J)$ auf $T$ Rang 2 (und $\dim D(v) = 2$).

4. **Anstieg des Paarrangs von 6 auf 7 und Einsatz von §2.1 (Zeile 82):**
   - Fixiere konstantes $v \in Z \setminus \{0\}$ und unabhängiges $w \in Z$. Betrachte für $u \in X$ den Dualstern $T_u : R_{z,0} \to Y^*$, $r \mapsto r(u, -)$, auf $R_{z,0} := \{r \in R_z : r(v, -) = 0\}$. Es gilt $(\operatorname{im} T_u)^\perp = \ker(F_u^v)$, also ist $\operatorname{rk}(T_u)$ exakt der Paarrang von $(v, u)$.
   - Für $w \in Z \setminus Fv$ gilt $\operatorname{im}(T_w) = N_v^\perp$ (Dimension $9 - 3 = 6 = q$) und $\ker(T_w) = R_z \cap (Z^\perp \otimes Y^*) = G_z$.
   - Die Zusatzzeile $r_* = a \otimes b$ liegt wegen $a \in S = Z^\perp$ in $G_z = \ker(T_w)$. Wähle $x \in X$ mit $a(x) \ne 0$. Dann gilt $T_x(r_*) = a(x) b \notin N_v^\perp = \operatorname{im}(T_w)$, weil $b|_{N_v} = \beta \ne 0$ ist.
   - Wähle $r_1, \dots, r_6 \in R_{z,0}$ mit Basisbildern $T_w(r_1), \dots, T_w(r_6)$ von $N_v^\perp$ und ergänze sie um $T_x(r_*)$ zu sieben unabhängigen Vektoren in $Y^*$. Auf den Zeilen $r_1, \dots, r_6, r_*$ hat die entsprechende $7 \times 7$-Untermatrix von $T_{w + \tau x} = T_w + \tau T_x$ die Blockgestalt
     $$\begin{pmatrix} I_6 + \tau M & \tau u \\ 0 & \tau \end{pmatrix}$$
     mit Determinante $\tau \det(I_6 + \tau M) = \tau + O(\tau^2) \not\equiv 0$ in $F[\tau]$ (in jeder Charakteristik).
   - Folglich ist der Paarrang von $(v, x')$ für generisches $x' \in X$ mindestens $7$. Andererseits ist er wegen $\dim D(v) \ge 2$ (oder $\rho = 7$) höchstens $9 - 2 = 7$, also exakt $7 = m - s$.
   - Alle Voraussetzungen von §2.1 sind erfüllt; §2.1 liefert $3 = 12 - 9 \le \dim \ker(E : X \otimes T \to Y) \le 2$, Widerspruch.

---

## 4. Prüfpunkt 4: §4.1 (Zähllemma samt Geometrie der Schnittpunkte)

**Urteil: trägt mit Reparatur.**

**Erste Lücke:** In der linearen Rechnung für den Fall eines eindimensionalen Auswertungskerns (Zeile 103 von `codex-astra-rest-4m.md`) wird nach Wahl von $j_0$ mit $q_{j_0} \ne 0$ behauptet:
> „Alle Punkte mit $\lambda_i \ne 0$ liegen auf der projektiven Geraden durch $p_{j_0}, q_{j_0}$, ebenso alle Basispunkte mit $q_j \ne 0$ (mindestens ein $\lambda_i$ ist nichtnull).“

Der zweite Teil dieser Behauptung ist **falsch**. Der Raum $v^\perp \cap x^\perp \subset X^*$ hat Dimension $4 - 2 = 2$ (nicht $1$). Für ein $j \ne j_0$ mit $q_j \ne 0$ liefert die Gleichung $h_{i^*, j}(p_{i^*} - p_j) = \lambda_{i^*} q_j$ (an einem $i^*$ mit $\lambda_{i^*} \ne 0$) nur $p_j \in \langle p_{i^*}, q_j \rangle$, aber nicht $q_j \in k q_{j_0}$, sodass $[p_j]$ im Allgemeinen **nicht** auf der Geraden $\mathbb P(\langle p_{j_0}, q_{j_0} \rangle)$ liegt.

**Explizites Gegenbeispiel zum Zwischenschluss:** Sei $X^* = \operatorname{span}\{e_0, e_1, e_2, e_3\}$, $v = e_0^*$, $x = e_1^*$ (also $v^\perp = \langle e_1, e_2, e_3 \rangle$, $v^\perp \cap x^\perp = \langle e_2, e_3 \rangle$), $H^* = \operatorname{span}\{d_1, d_2\}$ ($d = 2$). Wähle drei paarweise komplementäre feste Ebenen $L_1, L_2, L_3 \subset X^*$, die $v^\perp$ in den drei **nicht-kollinearen** Punkten $p_1 = e_1$, $p_2 = e_1 + e_2$, $p_3 = e_1 + e_3$ treffen (alle normiert auf $p_i(x) = 1$), und setze $d_3 := d_1 + d_2$ sowie $P := \operatorname{span}\{p_1 \otimes d_1,\, p_2 \otimes d_2,\, p_3 \otimes d_3\}$. Dann hat $P_{v,x} = W_x$ Dimension $1$, erzeugt von
$$\omega = \Delta_3 = p_3 \otimes (d_1 + d_2) - p_1 \otimes d_1 - p_2 \otimes d_2 = e_3 \otimes d_1 + (e_3 - e_2) \otimes d_2,$$
also $q_1 = e_3 \ne 0$, $q_2 = e_3 - e_2 \ne 0$, $\lambda_3 = 1 \ne 0$. Mit $j_0 = 1$ gilt $p_1, p_3 \in \langle e_1, e_3 \rangle$, aber der Basispunkt $p_2 = e_1 + e_2$ mit $q_2 \ne 0$ liegt **nicht** auf $\mathbb P(\langle p_1, q_1 \rangle)$.

**Reparatur der linearen Rechnung für $\dim W_x = 1$:**
Die Aussage von §4.1 ($g \le 2d$ bei $\dim W_x \le 1$) ist dennoch richtig und charakteristikfrei belegbar. Sei $W := \operatorname{span}\{p_i \otimes d_i\} \subseteq P_v$ und $W_x := W \cap P_{v,x} = k\omega$ mit $\omega = \sum_{j=1}^d q_j \otimes d_j \ne 0$, $q_j \in v^\perp \cap x^\perp$. Setze $J_+ := \{j \in \{1,\dots,d\} : q_j \ne 0\}$ und $I_+ := \{i : \lambda_i \ne 0\} \ne \emptyset$. Für jedes $j \in J_+$ sind $p_j$ und $q_j$ wegen $p_j(x) = 1 \ne 0 = q_j(x)$ linear unabhängig und definieren eine projektive Gerade $\ell_j := \mathbb P(\langle p_j, q_j \rangle) \subset \mathbb P(v^\perp) \cong \mathbb P^2$. Aus $h_{ij}(p_i - p_j) = \lambda_i q_j$ folgt für jedes $i \in I_+$ und jedes $j \in J_+$ sowohl $h_{ij} \ne 0$ als auch $[p_i] \in \ell_j$. Nun unterscheidet man zwei Fälle:

- **Fall 1: Alle Geraden $\ell_j$ ($j \in J_+$) fallen in eine einzige Gerade $\ell \subset \mathbb P(v^\perp)$ zusammen.** Dann liegen sämtliche Basispunkte $[p_j]$ ($j \in J_+$) und sämtliche Punkte $[p_i]$ ($i \in I_+$) auf $\ell$. Setze $J_\ell := \{j \in \{1,\dots,d\} : [p_j] \in \ell\}$, $b := |J_\ell| \ge 1$ und $B_\ell := \operatorname{span}\{d_j : j \in J_\ell\}$.
  - Für jeden Index $i$ mit $[p_i] \notin \ell$ gilt $\lambda_i = 0$, also $h_{ij}(p_i - p_j) = 0$ für alle $j$, mithin $d_i \in \operatorname{span}\{d_j : p_j = p_i\}$ (und $p_i$ ist ein Basispunkt außerhalb $\ell$). Gruppierung nach Punkten außerhalb $\ell$ liefert (da gleiche Punkte nach der Geometrie gleiche Ebenen erzwingen und $p_i \otimes d_i \in P$ gilt) höchstens $d - b$ Dimensionen modulo $P$.
  - Für jeden Index $i$ mit $[p_i] \in \ell$ gilt für alle $j \notin J_\ell$ sowohl $q_j = 0$ als auch $p_i \ne p_j$, also $h_{ij} = 0$, mithin $d_i \in B_\ell$. Gibt es auf $\ell$ höchstens zwei verschiedene Punkte $[p_i]$, so liefern deren höchstens zwei Ebenen (jeweils nach Abzug von $p_i \otimes d_i \in P$) höchstens $2b$ Dimensionen modulo $P$. Gibt es auf $\ell$ mindestens drei verschiedene Punkte $[p_i]$, so liegen nach der Geometrie alle zugehörigen Ebenen $L_i$ in einem gemeinsamen Dreiraum $M \subset X^*$; dann liegen alle $c_i \otimes d_i$ in $M \otimes B_\ell$ ($\dim 3b$), worin die $b$ linear unabhängigen Basisprodukte $\{p_j \otimes d_j : j \in J_\ell\} \subseteq P \cap (M \otimes B_\ell)$ verschwinden, was ebenfalls höchstens $3b - b = 2b$ Dimensionen modulo $P$ ergibt.
  - Zusammen folgt $g \le 2b + (d - b) = d + b \le 2d$.

- **Fall 2: Es gibt $j_1, j_2 \in J_+$ mit $\ell_{j_1} \ne \ell_{j_2}$.** Da zwei verschiedene projektive Geraden in $\mathbb P(v^\perp) \cong \mathbb P^2$ höchstens einen Schnittpunkt besitzen, müssen alle $[p_i]$ mit $i \in I_+$ mit dem eindeutigen Schnittpunkt $[p_*] := \ell_{j_1} \cap \ell_{j_2}$ übereinstimmen; wegen der Normierung $p_i(x) = 1$ gilt $p_i = p_*$ für alle $i \in I_+$.
  - Alle Indizes $i$ mit $\lambda_i = 0$ erfüllen $h_{ij}(p_i - p_j) = 0$ für alle $j$ und tragen wie im Fall $\dim W_x = 0$ zusammen höchstens $d$ Dimensionen modulo $P$ bei.
  - Alle Indizes $i \in I_+$ haben denselben Punkt $p_*$ und nach der Geometrie daher dieselbe Ebene $L_* \ni p_*$. Wählt man $\ell_* \in L_* \setminus k p_*$, so gilt wegen $p_* \otimes d_i \in P$ für jedes $i \in I_+$ die Kongruenz $c_i \otimes d_i \in (\ell_* \otimes \langle d_1, \dots, d_d \rangle) \bmod P$. Dieser Raum hat Dimension höchstens $d$ (tatsächlich liefern die Verhältnisse $p_* - p_j = \mu_j q_j$ für $j \in J_+$ sogar $d_i \in \operatorname{span}\{d_j : j \notin J_+,\, p_j = p_*\} + k \sum_{j \in J_+} \mu_j^{-1} d_j$, also höchstens $1$ zusätzliche Dimension über die $\lambda_i = 0$-Beiträge hinaus).
  - Zusammen folgt $g \le d + 1 \le 2d$ (bzw. unmittelbar $g \le d + d = 2d$).

**Prüfung der übrigen Bestandteile von §4.1 (alle lückenfrei):**

1. **Abhängigkeit der $d_i$ von $v$:** Im Einsatz (§4.2 und §5) sind nur die endlich vielen Ebenen $L_i$ vor $v$ fest, während $d_i$ über $z_i = -A_i(v)/C_i(v)$ von $v$ abhängen darf. Das ist mit dem Beweis vollständig verträglich: Der Geometrieteil verwendet ausschließlich die endlich vielen festen Ebenen $L_i$, und die lineare Rechnung arbeitet bei fest gewähltem generischem $v$ und anschließend generisch gewähltem $x$.
2. **Geometrie der Schnittpunkte (Zeile 95):**
   - Generisches $v \in X_k \setminus \{0\}$ vermeidet $L_i^\perp$ (so dass $\dim(L_i \cap v^\perp) = 1$) und die endlich vielen festen Schnittgeraden $(L_i \cap L_j)^\perp$ für $L_i \ne L_j$ mit $\dim(L_i \cap L_j) = 1$; verschiedene Ebenen liefern daher verschiedene projektive Punkte $[p_i] \in \mathbb P(v^\perp)$.
   - Für ein Tripel paarweise verschiedener Ebenen $(U, V, W)$ ohne gemeinsamen Dreiraum ($\dim(U + V + W) = 4$) zeigen wir, dass die nichtleere Zariski-offene Bedingung der Nicht-Kollinearität der Schnittpunkte erfüllt ist:
     - Schneiden sich zwei Ebenen, etwa $\dim(U \cap V) = 1$, so ist $M := U + V$ ein Dreiraum und $W \cap M$ eine feste Gerade. Vermeidet $v^\perp$ diese Gerade (sowie $U, V, W$ und $U \cap V$), so liegt $\langle p_U, p_V \rangle \subset M$, aber $p_W \notin M$, also sind $p_U, p_V, p_W$ unabhängig.
     - Sind $U, V, W$ paarweise komplementär, so sind die Projektionen $U \to X^*/W$ und $V \to X^*/W$ Isomorphismen; man wähle $u \in U\setminus\{0\}, w' \in V\setminus\{0\}$ mit unabhängigen Bildern in $X^*/W$, also $\langle u, w' \rangle \cap W = 0$. Jede Hyperebene $H = \langle u, w', t \rangle$ mit $t \in W\setminus\{0\}$ erfüllt $H \cap W = \langle t \rangle$, und sie enthält $U$ bzw. $V$ genau dann, wenn $t$ in der eindimensionalen Geraden $(U \oplus \langle w' \rangle) \cap W$ bzw. $(V \oplus \langle u \rangle) \cap W$ liegt. Da $k$ algebraisch abgeschlossen (sogar schon bei $|k| \ge 2$) ist, existiert $t \in W$ außerhalb dieser beiden Geraden; dann sind $H \cap U = \langle u \rangle$, $H \cap V = \langle w' \rangle$, $H \cap W = \langle t \rangle$ linear unabhängig.
   - Liegen für generisches $v$ (vermeidend alle endlich vielen schlechten Tripel) $k \ge 3$ verschiedene Schnittpunkte $[p_{i_1}], \dots, [p_{i_k}]$ auf einer Geraden, so legt das erste Tripel $(L_{i_1}, L_{i_2}, L_{i_3})$ den eindeutigen Dreiraum $M = L_{i_1} + L_{i_2}$ fest, und jedes weitere Tripel $(L_{i_1}, L_{i_2}, L_{i_r})$ erzwingt $L_{i_r} \subset M$.
3. **Lineare Rechnung für $\dim W_x = 0$ (Zeile 97):** Nach Streichen der Indizes mit $d_i = 0$ und Wahl einer Basis $d_1, \dots, d_d$ sowie generischem $x$ (mit $p_i(x) \ne 0$, normiert auf $p_i(x) = 1$) sind $p_1 \otimes d_1, \dots, p_d \otimes d_d \in W$ unabhängig und spannen unter $\operatorname{ev}_x$ ganz $\langle d_i \rangle$ auf. Bei $\dim W_x = 0$ gilt $\Delta_i = \sum_j h_{ij}(p_i - p_j)\otimes d_j = 0$, also $h_{ij} = 0$ für $p_j \ne p_i$. Jede Punktklasse mit Basisdimension $b_\alpha$ hat dieselbe Ebene $L^{(\alpha)}$ und trägt wegen $\pi_\alpha \otimes B_\alpha \subseteq P$ höchstens $b_\alpha$ modulo $P$ bei, zusammen $g \le \sum b_\alpha = d$. Dies gilt auch, wenn nur $\dim W_x = 0$ (nicht $\dim P_{v,x} = 0$) vorausgesetzt wird.

---

## 5. Prüfpunkt 5: §4.2 (Beide Profile $(6, 10, 15, 1, s)$)

**Urteil: trägt** (unter Einbeziehung der Reparatur von §4.1 aus Prüfpunkt 4 für den Fall $d = 5$; keine eigenständige Lücke).

Ausgeschriebene Prüfung aller Schritte für $m = 8$, $(6, 10, 15, 1, s)$, $s \in \{0, 1\}$, $\Delta = 1$:

1. **Übernommene Lage:** Nach `antigravity-rest-4m-m8.md` §4 Nr. 8–9 ($q = 6$ fällt) und `opus-rest-4m-runde2.md` §5.3 ($q = 4$ fällt; geprüft in `antigravity-gegenlesung-opus-rest-4m.md`) bleibt nur $q = 5$ mit $\dim J_0 = 2q - 8 = 2$, $\dim G_z = l - q = 5$ und $X^* \otimes J_0 \subseteq R^c$.
2. **$e \le 2$ auch bei $\gamma = 1$ (Zeile 109):** Wegen $X^* \otimes J_0 \subseteq R^c$ liegt der vierdimensionale konstante Raum $Z^\perp \otimes J_0$ in $G^c = R^c \cap G_z$. Mit $\dim G_z = 5$ und $R_z = R^c + G_z$ (CS) folgt $\dim(R_z / R^c) = \dim(G_z / G^c) \le 5 - 4 = 1$. Da die Originalzeilen $a_t(z)\otimes b_t(z)$ unabhängig von $\gamma$ ganz $R_z$ über $F$ aufspannen, genügt bei nichtkonstantem $R_z$ eine einzige Originalzeile $a_{t_0} \otimes b_{t_0} \notin R^c_F$, sodass $R_z = R^c_F \oplus F(a_{t_0} \otimes b_{t_0})$ gilt. Ihre höchstens drei $z$-Koeffizienten erhöhen die Dimension über $R^c$ um höchstens $3$, über $R_z$ also um höchstens $2$: $e \le 2$, gültig sowohl für $\gamma = 0$ als auch für $\gamma = 1$.
3. **Reduktion auf $H = J_0^\perp$ und Dimensionen (Zeilen 109–111):** Es gilt $\dim H = 6$, $\dim R^+ = 8 + 10 + e = 18 + e$, und wegen $\ker(R^+ \to (X\otimes H)^*) = X^* \otimes J_0$ ($\dim 8$) hat der konstante Raum $P := R^+|_{X\otimes H} \subseteq X^* \otimes H^*$ Dimension $10 + e$. Nach SN ist $\operatorname{ev}_v : P \to H^*$ surjektiv, also $\dim P_v = (10 + e) - 6 = 4 + e \le 6$.
4. **Wurzelwahl und $g = 14 - e \ge 12$ (Zeile 111):** Es gilt $P^\perp = \mathcal L^+ \subseteq X \otimes H$ von Dimension $24 - (10 + e) = 14 - e$. Nach B4 ($W(CB) = I$) spannen die Klassen $C_i \otimes B_i|_H \bmod P$ ganz $(\mathcal L^+)^* = (X \otimes H)^* / P$ auf, also $g = 14 - e \ge 12$. Die Menge der aktiven Indizes ($C_i \otimes B_i|_H \notin P$) hängt nicht von $v$ ab. Für jeden aktiven Index liegen wegen der Konstanz von $P$ alle drei Koeffizienten von $a_i \otimes b_i|_H$ in $P$; wäre $a_i$ oder $b_i|_H$ projektiv statisch, ergäbe Kürzen des skalaren linearen Faktors und Koeffizientenvergleich in $P$ sofort $C_i \otimes B_i|_H \in P$, Widerspruch. Also sind alle aktiven $L_i = \langle A_i, C_i \rangle$ feste Ebenen und alle $b_i(z_i)|_H \ne 0$. Für generisches konstantes $v$ (mit $C_i(v) \ne 0$ für alle aktiven $i$ und den Bedingungen aus §4.1 für die festen Ebenen $L_i$) liefern $z_i = -A_i(v)/C_i(v)$, $p_i = a_i(z_i) \in L_i \cap v^\perp \setminus \{0\}$ und $d_i = b_i(z_i)|_H \in H^* \setminus \{0\}$ sowohl $p_i \otimes d_i \in P_v$ als auch $C_i \otimes B_i|_H \equiv C_i \otimes d_i \pmod P$ (wegen $C_i \otimes J_i|_H \in P$).
5. **Fallunterscheidung $d = 4, 5, 6$ (Zeile 113):** Sei $D' := \langle d_i : i \text{ aktiv} \rangle \subseteq H^*$ ($d := \dim D' \le 6$) und $W := \operatorname{span}\{p_i \otimes d_i\} \subseteq P_v \cap (X^* \otimes D')$. Für generisches $x$ nach $v$ hat $\operatorname{ev}_x : W \to D'$ vollen Rang $d$, also $\dim W = d + \dim W_x \ge d$. Aus $C_i \otimes d_i \in X^* \otimes D'$ und $W \subseteq P \cap (X^* \otimes D')$ folgt
   $$12 \le g \le 4d - \dim W \le 3d,$$
   also $d \in \{4, 5, 6\}$:
   - *$d = 4$:* $12 \le 16 - \dim W$ erzwingt $\dim W \le 4$, zusammen mit $\dim W = 4 + \dim W_x$ also $\dim W_x = 0$. §4.1 (lückenfreier Fall $\dim W_x = 0$) ergibt $g \le d = 4 < 12$, Widerspruch.
   - *$d = 5$:* Aus $W \subseteq P_v$ folgt $5 + \dim W_x = \dim W \le \dim P_v \le 6$, also $\dim W_x \le 1$. §4.1 (mit der Reparatur aus Prüfpunkt 4) ergibt $g \le 2d = 10 < 12$, Widerspruch.
   - *$d = 6$:* Aus $W \subseteq P_v$ folgt $6 + \dim W_x = \dim W \le \dim P_v \le 6$, also $\dim W_x = 0$. §4.1 ergibt $g \le d = 6 < 12$, Widerspruch.

Damit fallen beide Profile $(6, 10, 15, 1, 0)$ und $(6, 10, 15, 1, 1)$ vollständig in jeder Charakteristik.

---

## 6. Prüfpunkt 6: §5 (Konstantes Profil $(7, 10, 16, 0, 1)$)

**Urteil: trägt** (unter Einbeziehung der Reparatur von §4.1 aus Prüfpunkt 4 für die Alternative „feste Gerade“; die beiden linearen Alternativen nutzen nur den bereits lückenfreien Fall $\dim P_{v,x} = 0$ von §4.1; keine eigenständige Lücke).

Ausgeschriebene Prüfung aller Schritte für $m = 8$, $(7, 10, 16, 0, 1)$, $\Delta = 0$ ($R$ konstant über $k = \bar k$):

1. **Grunddaten (Zeile 117):** $\dim R = 18$, $\dim R_v = 10$ (SN), $\dim R_{v,x} = 18 - (8 + 7) = 3$. Unter $Y_* = E(X \otimes D) \cong X$ ($\dim 4$) ist das Bild von $R$ in $X^* \otimes X^*$ nach Q10 der 10-dimensionale Raum der symmetrischen Bilinearformen (auch in Charakteristik 2, da $\ker(X \otimes X \to \operatorname{Sym}^2 X) = \operatorname{span}\{x\otimes x' - x'\otimes x\}$); sein Kern $R_0 = R \cap (X^* \otimes Y_*^\perp)$ hat Dimension $18 - 10 = 8$. Eine Rang-1-Form $p \otimes q$ ($p \ne 0$) ist genau dann symmetrisch, wenn $q \in k p$ (auch in Charakteristik 2). Nach `SPEC-t` gilt $3 \le 2t$ und $14 + t \le 16$, also $t = 2$; für generisches $U = \langle v, x \rangle^\perp$ liegt $G = R_{v,x}$ ($\dim 3$) in $U \otimes K_U$ mit $\dim K_U = 2$.

2. **Eindimensionale generische Faser (Zeile 119):**
   - Für generisches $U$ ist $G$ eine Hyperebene in $U \otimes K_U$ ($\dim 4$); für jedes $0 \ne p \in U$ gilt $\dim(G \cap (p \otimes K_U)) \ge 2 + 3 - 4 = 1$, also enthält $F(p) := \{b \in Y^* : p \otimes b \in R\}$ einen Nichtnullvektor.
   - Die minimale Faserdimension $f_{\min}$ wird auf einer nichtleeren konischen Zariski-offenen Menge $\Omega \subseteq X^* \setminus \{0\}$ angenommen. Wäre $f_{\min} \ge 2$, so schnitte ein generisches $U$ die Menge $\Omega$ in zwei unabhängigen Punkten $p_1, p_2$, was $(p_1 \otimes F(p_1)) \oplus (p_2 \otimes F(p_2)) \subseteq G$ von Dimension $\ge 4 > 3 = \dim G$ gäbe, Widerspruch.
   - Also gilt $\dim F(p) = 1$ auf $\Omega$. Durch Lösen der linearen Gleichungen $M(p) b = 0$ (Cramersche Regel auf einer generisch regulären $7 \times 7$-Untermatrix) definiert $p \mapsto [F(p)]$ eine rationale Abbildung $\Phi : \mathbb P(X^*) \dashrightarrow \mathbb P(Y^*)$.

3. **Grad $\le 1$ der rationalen Faserabbildung und $P_T$ (Zeilen 121–125):**
   - Schreibe $\Phi(p) = [f_1(p) : \dots : f_8(p)]$ mit homogenen Polynomen $f_j \in k[X^*]$ gleichen Grades $D \ge 0$ und $\gcd(f_1, \dots, f_8) = 1$ im faktoriellen Ring $k[x_0, x_1, x_2, x_3]$.
   - Die gemeinsame Nullmenge $B := V(f_1, \dots, f_8) \subset \mathbb P^3$ hat keine Hyperflächenkomponente (nach dem Nullstellensatz über $k = \bar k$ teilte deren definierendes irreduzibles Polynom alle $f_j$, gegen $\gcd = 1$), also $\operatorname{codim}_{\mathbb P^3}(B) \ge 2$, d. h. $\dim B \le 1$.
   - Die Inzidenzmenge $\{(q, \ell) \in B \times \operatorname{Gr}(2, 4) : q \in \ell\}$ hat Dimension $\le 1 + 2 = 3 < 4 = \dim \operatorname{Gr}(2, 4)$, sodass eine generische Gerade $\ell = \mathbb P(U)$ die Menge $B$ vermeidet ($\ell \cap B = \emptyset$), die offene Menge $\Omega$ trifft und generisch für `SPEC-t` ist.
   - Wegen $\ell \cap B = \emptyset$ haben die eingeschränkten homogenen Polynome $f_1|_\ell, \dots, f_8|_\ell \in k[s, t]_D$ keine gemeinsame Nullstelle auf $\mathbb P^1$, also (über $k = \bar k$) $\gcd(f_1|_\ell, \dots, f_8|_\ell) = 1$ und exakt Grad $D$.
   - Auf $\ell = \mathbb P(U)$ wird $G \subset U \otimes K_U$ in einer Basis $e_1, e_2$ von $K_U$ durch eine einzige nichttriviale Gleichung $c_1 \ell_1(p) + c_2 \ell_2(p) = 0$ ($\ell_1, \ell_2 \in U^*$) ausgeschnitten. Sind $\ell_1, \ell_2$ linear abhängig, ist die Lösung auf $\ell \cap \Omega$ konstant ($[b_0]$), was $D = 0$ erzwingt. Sind $\ell_1, \ell_2$ unabhängig, so liefert $b(p) = -\ell_2(p) e_1 + \ell_1(p) e_2$ lineare Koordinaten $g_1, \dots, g_8 \in k[s, t]_1$ ohne gemeinsame Nullstelle auf $\mathbb P^1$ ($\gcd = 1$), die auf der dichten Menge $\ell \cap \Omega$ mit $[f_1|_\ell : \dots : f_8|_\ell]$ übereinstimmen; aus $f_i|_\ell g_j = f_j|_\ell g_i$ und beiderseitiger Teilerfremdheit folgt $f_i|_\ell = \lambda g_i$ ($\lambda \in k^\times$), also $D = 1$.
   - *Alternative $D = 0$:* Es gibt eine feste Gerade $k \beta \subset Y^*$ mit $X^* \otimes \beta \subseteq R$ (da $p \otimes \beta \in R$ auf dem dichten $\Omega$ gilt).
   - *Alternative $D = 1$:* Die Linearformen $f_1, \dots, f_8$ definieren eine lineare Abbildung $T : X^* \to Y^*$. Wäre $\operatorname{rk} T = 1$, hätten alle $f_j$ eine gemeinsame Linearform als Teiler, gegen $\gcd = 1$; also $r := \operatorname{rk} T \ge 2$. Da $p \otimes Tp \in R$ auf dem dichten $\Omega \setminus \ker T$ gilt und Zariski-abgeschlossen ist, gilt $P_T := \langle p \otimes Tp : p \in X^* \rangle \subseteq R$.
   - *Dimension von $P_T$ (auch in Charakteristik 2):* Mit $(p + q)\otimes T(p + q) - p\otimes Tp - q\otimes Tq = p\otimes Tq + q\otimes Tp \in P_T$ (ohne Division durch $2$) und einer an $\ker T = \langle u_1, \dots, u_{4-r} \rangle$ mit Komplement $\langle e_1, \dots, e_r \rangle$ ($w_i := T e_i$) angepassten Basis wird $P_T$ frei aufgespannt von den $(4 - r) r$ Tensoren $u_a \otimes w_i$, den $r$ Diagonaltermen $e_i \otimes w_i$ und den $\binom{r}{2}$ Kreuztermen $e_i \otimes w_j + e_j \otimes w_i$ ($i < j$). Gesamtanzahl: $(4 - r)r + r + \binom{r}{2} = 4r - \binom{r}{2}$ (für $r = 2, 3, 4$ also $7, 9, 10$).

4. **Alternative „feste Gerade“ ($X^* \otimes \beta \subseteq R$, Zeile 127):**
   - Auf $H := \ker \beta$ ($\dim H = 7$) hat $P := R|_{X\otimes H} \cong R / (X^* \otimes \beta)$ Dimension $18 - 4 = 14$ und $\dim P_v = 14 - 7 = 7$ (SN).
   - Liftet man ein $\bar r \in P_{v,x}$ zu $r \in R$, so gelten $r(v, -) = c_v \beta$ und $r(x, -) = c_x \beta$; für passendes $\alpha \in X^*$ mit $\alpha(v) = c_v, \alpha(x) = c_x$ liegt $r - \alpha \otimes \beta$ in $G = R_{v,x}$. Wegen $G \cap (X^* \otimes \beta) = U \otimes \beta$ ($\dim 2$) gilt exakt $\dim P_{v,x} = \dim G - 2 = 3 - 2 = 1$.
   - Die Wurzelrechnung (§4.2, angewandt auf $P$) liefert $g = \dim((X\otimes H)^*/P) = 28 - 14 = 14$. Andererseits liegt jedes $d_i$ in $\operatorname{im}(\operatorname{ev}_x : P_v \to H^*)$, dessen Dimension $\dim P_v - \dim P_{v,x} = 7 - 1 = 6$ ist; also $d \le 6$.
   - §4.1 (mit der Reparatur aus Prüfpunkt 4 für $\dim P_{v,x} = 1$) liefert $g \le 2d \le 12 < 14$, Widerspruch.

5. **Alternative „linearer Fall“, Skalar null (Zeile 129):**
   - Die Komposition $\bar T : X^* \xrightarrow{T} Y^* \to Y_*^* \cong X^*$ erfüllt wegen Symmetrie von $p \otimes \bar T(p)$ für alle $p \in X^*$ die Bedingung $\bar T(p) \in k p$. Auswertung auf einer Basis und den paarweisen Summen $e_i + e_j$ erzwingt $\bar T = \lambda \operatorname{id}_{X^*}$ ($\lambda \in k$, charakteristikfrei).
   - Bei $\lambda = 0$ gilt $\operatorname{im} T \subseteq Y_*^\perp$, also $P_T \subseteq R_0$ ($\dim R_0 = 8$). Da $r \ge 3$ bereits $\dim P_T \ge 9 > 8$ gäbe, folgt $r = 2$ und $\dim P_T = 7$.
   - Setze $H := (\operatorname{im} T)^\perp$ ($\dim H = 6$) und $P := R|_{X\otimes H}$. Auf generischem $U = \langle v, x \rangle^\perp$ ist $T|_U$ injektiv ($U \cap \ker T = 0$), sodass die drei unabhängigen Tensoren $p_1\otimes Tp_1, p_2\otimes Tp_2, p_1\otimes Tp_2 + p_2\otimes Tp_1$ (auch in Charakteristik 2) ganz $G$ ($\dim 3$) aufspannen: $G \subset P_T$.
   - Die Restriktion $P_T \to (\langle v, x \rangle \otimes Y)^*$ hat Kern $G$ ($\dim 3$), also Bilddimension $7 - 3 = 4 = \dim(\langle v, x \rangle^* \otimes \operatorname{im} T)$, schöpft mithin alle Formen auf $\langle v, x \rangle \otimes Y$ mit rechtem Faktor in $\operatorname{im} T = H^\perp$ aus. Zu jedem $\bar r \in P_{v,x}$ und Lift $r \in R$ existiert daher $r' \in P_T$ mit $r - r' \in R_{v,x} = G \subset P_T$, also $r \in P_T \subseteq X^* \otimes H^\perp$ und $\bar r = 0$. Somit $P_{v,x} = 0$.
   - *Prüfung der B4-Surjektivität trotz $\mathcal L \not\subseteq X \otimes H$:* Es gilt $P^\perp = (R|_{X\otimes H})^\perp = \mathcal L \cap (X \otimes H)$. Für jedes $\xi \in \mathcal L \cap (X \otimes H) \subseteq X \otimes Y$ gilt nach B4 ($W(CB) = I_{X\otimes Y}$) exakt $\xi = \sum_i O_i (C_i \otimes B_i|_H)(\xi)$; ein von allen $C_i \otimes B_i|_H$ annulliertes $\xi \in P^\perp$ ist also null. Daher spannen die Klassen $C_i \otimes B_i|_H \bmod P$ ganz $(X \otimes H)^* / P$ auf, und wegen $\dim P = \dim R - \dim(R \cap (X^* \otimes \operatorname{im} T)) \le 18 - 7 = 11$ gilt
     $$g = 24 - \dim P \ge 24 - 11 = 13.$$
   - Andererseits liefert die Wurzelrechnung auf dem konstanten Raum $P$ mit $P_{v,x} = 0$ nach §4.1 (lückenfreier Fall $\dim P_{v,x} = 0$) sofort $g \le d \le \dim H^* = 6 < 13$, Widerspruch.

6. **Alternative „linearer Fall“, Skalar ungleich null (Zeile 131):**
   - Normiere $\lambda = 1$ (Skalierung von $T$ ändert $P_T$ nicht). Dann spaltet $T$ die Restriktion $Y^* \to Y_*^*$, also $\operatorname{rk} T = 4$, $Y^* = \operatorname{im} T \oplus Y_*^\perp$ und $\dim P_T = 10$. Da $P_T$ isomorph auf alle 10 symmetrischen Bilinearformen auf $X \otimes Y_*$ abbildet (auch in Charakteristik 2), gilt $R = P_T \oplus R_0$.
   - Wie im vorigen Fall spannen die drei unabhängigen Formen in $P_T \cap (U \otimes Y^*)$ ganz $G$ auf, also $G \subset P_T$ und $(R_0)_{v,x} = R_0 \cap G \subseteq R_0 \cap P_T = 0$.
   - Für den vollen konstanten Raum $R \subseteq X^* \otimes Y^*$ liefert die Wurzelrechnung $g = \dim((X \otimes Y)^* / R) = 32 - 18 = 14$ aktive Klassen $C_i \otimes d_i \bmod R$ mit $p_i \otimes d_i \in R$.
   - Wegen der Symmetrie von $p_i \otimes d_i$ auf $X \otimes Y_*$ (Q10) existiert $\alpha_i \in k$ mit $d_i|_{Y_*} = \alpha_i p_i = (\alpha_i T p_i)|_{Y_*}$, also $d_i = \alpha_i T p_i + d_i'$ mit $d_i' \in Y_*^\perp$. Wegen $p_i \otimes (\alpha_i T p_i) \in P_T \subseteq R$ folgt $p_i \otimes d_i' \in R \cap (X^* \otimes Y_*^\perp) = R_0$.
   - Nun zerlegt man $C_i \otimes d_i = \alpha_i (C_i \otimes T p_i) + C_i \otimes d_i'$:
     - Die ersten Summanden liegen in $(X^* \otimes \operatorname{im} T) \bmod R$, was wegen $P_T \subseteq R \cap (X^* \otimes \operatorname{im} T)$ höchstens Dimension $16 - 10 = 6$ hat.
     - Für die zweiten Summanden $C_i \otimes d_i'$ wendet man §4.1 (lückenfreier Fall $\dim(R_0)_{v,x} = 0$) auf den konstanten Raum $R_0 \subseteq X^* \otimes Y_*^\perp$ an; sie spannen modulo $R_0$ (und erst recht modulo $R$) höchstens Dimension $\dim \langle d_i' \rangle \le \dim Y_*^\perp = 4$ auf.
   - Zusammen folgt $14 = g \le 6 + 4 = 10$, Widerspruch.

Damit fällt auch das konstante Profil $(7, 10, 16, 0, 1)$ vollständig in jeder Charakteristik.

---

## 7. Prüfpunkt 7: Programme unter `erkundung/n2n/codex-astra-rest-4m/`

**Urteil: trägt.** Beide Skripte (`rows.py` und `sections.py`) wurden mit Python 3 im Verzeichnis `erkundung/n2n/codex-astra-rest-4m/` mit aktiven Assertions ausgeführt und reproduzieren `ausgabe.txt` zeichengleich (`GF(2): 48 rows, 3 nonzero corrections`, `GF(3): 1296 rows, 8 nonzero corrections`, `GF(2): 35 planes, 6545 triples, 525 dependent sections`).

Im Einzelnen testen die Programme Folgendes:

1. **`rows.py`:**
   - Arbeitet über $\mathrm{GF}(2)$ und $\mathrm{GF}(3)$ auf einem reduzierten Modell mit drei linken Koordinaten ($v = e_1$, $a = x_1 + z x_2$) und zwei rechten Koordinaten ($\beta = (1, z)$) sowie normiertem $\lambda = 1$.
   - Zählt alle Zeilen $(A_t, C_t, B_t, J_t)$ mit $u(z) = u + z w \ne 0$, für die $a_t$ am homogenen Nullpunkt $\zeta = (w, -u)$ nicht verschwindet und dort die Rang-1-Bedingung $\tilde a_t(\zeta) \otimes \tilde\beta_t(\zeta) = \tilde a(\zeta) \otimes \tilde\beta(\zeta)$ aus der Homogenisierung von (1) erfüllt ist (exakt $(p^2 - 1)(p - 1) p^4$, also $48$ über $\mathrm{GF}(2)$ und $1296$ über $\mathrm{GF}(3)$).
   - Prüft per Assertion die rechte Zerlegung $\beta_t = c^{-1}\beta + u d_t$ sowie die algebraische Identität vor Reduktion auf $N = \ker E$:
     $$C_t \otimes B_t - C \otimes B - c^{-1} Q_t \otimes (u_1 B - u_0 J) = u_0(C_t \otimes d_t + c^{-1} Q_t \otimes J),$$
     und stellt fest, dass alle $p^2 - 1$ nichttrivialen Korrekturrichtungen $(u_1/c, -u_0/c)$ auftreten.
   - **Nicht getestet** werden die Symmetrie der Rückkehr, die Konstanz von $\lambda_t$ und $W\lambda = 0$, die Gleichheit von $Q_t$ über verschiedene Zeilen $t$ hinweg, der B4-Abschluss oder die Existenz einer Brent-Zerlegung.

2. **`sections.py`:**
   - Zählt alle $35$ zweidimensionalen Unterräume (Ebenen) in $\mathrm{GF}(2)^4$ und alle $\binom{35}{3} = 6545$ Tripel verschiedener Ebenen.
   - Für jedes Tripel bildet `section(plane, i)` die Koeffizienten der formalen Schnittvektoren $p_P(v) = (b \cdot v) a + (a \cdot v) b \in \mathbb F_2[x_0, x_1, x_2, x_3]^4$ in den vier formalen Variablen $x_0, \dots, x_3$ (ohne Reduktion modulo $x_i^2 - x_i$, also tatsächlich generisch über $\overline{\mathbb F}_2$).
   - `dependent(triple)` testet über die multilineare Entwicklung, ob alle vier $3 \times 3$-Minoren identisch als formale kubische Polynome in $\mathbb F_2[x_0, x_1, x_2, x_3]$ verschwinden, und `assert result == flat(triple)` vergleicht dies mit der Existenz eines gemeinsamen Dreiraums $v^\perp$ (beides gilt für exakt die $15 \cdot \binom{7}{3} = 525$ koplanaren Tripel).
   - Dies ist eine exakte Verifikation der Tripel-Geometrie aus §4.1 in Charakteristik 2 für alle über $\mathbb F_2$ definierten Ebenen. **Nicht getestet** werden Ebenen über echten Erweiterungen von $\mathbb F_2$, andere Charakteristiken oder die lineare Zählrechnung von §4.1 (weshalb der Test die Lücke in Zeile 103 nicht aufdecken konnte).

Die Beschreibung beider Programme in §6 von `codex-astra-rest-4m.md` gibt ihren tatsächlichen Prüfumfang zutreffend wieder.

---

## 8. Tabelle der nach dieser Lesung noch offenen Zustände

Relativ zu den in `codex-astra-rest-4m.md` übernommenen Eingängen (Pakete A8 und A9, `chatgpt-4210-schlupf-eins.md`, Opus-Restberichte mit den zwei Reparaturen aus `antigravity-gegenlesung-opus-rest-4m.md` sowie die noch gesondert gegenzulesenden Berichte `antigravity-rest-4m-m8*.md`) und **mit der Reparatur von §4.1 (Prüfpunkt 4)** bleiben von den sieben Ausgangszuständen keine mehr offen:

| $m$ | Noch offene Zustände nach dieser Lesung | Anmerkung |
|---|---|---|
| $9$ | keine | $(7,11,16,0,2)$ in beiden Lagen (a) und (b) geschlossen durch §3 und §2.1 (ohne Bedarf an der Reparatur in §4.1) |
| $8$ | keine | $(6,8,13,0,2)$, $(6,9,14,0,2)$, $(6,10,15,0,2)$ geschlossen durch §2.1–§2.2 (übernimmt `antigravity-rest-4m-m8.md` §4); $(6,10,15,1,0)$ und $(6,10,15,1,1)$ geschlossen durch §4.2 mit repariertem §4.1; $(7,10,16,0,1)$ geschlossen durch §5 mit repariertem §4.1 |

Übersicht über die sieben geschlossenen Ausgangszustände und ihre Abhängigkeiten:

| $m$ | Profil $(\rho,l,h,\delta,s)$ | Zustand | Geschlossen durch | Benötigt Reparatur in §4.1? |
|---|---|---|---|---|
| $9$ | $(7,11,16,0,2)$ | $\Delta = 1, q = 6$ (Lagen (a), (b)) | §3 + §2.1 | nein |
| $8$ | $(6,8,13,0,2)$ | $\Delta = 1, q = 5, \gamma = 0$ | §2.2 + §2.1 | nein |
| $8$ | $(6,9,14,0,2)$ | $\Delta = 1, q \in \{4,5\}, \gamma = 0$ | §2.2 + §2.1 | nein |
| $8$ | $(6,10,15,0,2)$ | $\Delta = 1, q = 5, \gamma = 0$ | §2.2 + §2.1 | nein |
| $8$ | $(6,10,15,1,0)$ | $\Delta = 1, q = 5$ | §4.2 + §4.1 | ja (für $d = 5$) |
| $8$ | $(6,10,15,1,1)$ | $\Delta = 1, q = 5$ | §4.2 + §4.1 | ja (für $d = 5$) |
| $8$ | $(7,10,16,0,1)$ | $\Delta = 0$, $R$ konstant | §5 + §4.1 | ja (für feste Gerade; lineare Fälle ohne Reparatur) |

Keine weiteren Dateien geändert. Keine Mails, keine Posts, keine Einreichung.
