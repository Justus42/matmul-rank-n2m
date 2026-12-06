Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-c16.md`

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-gegenlesung-c16.md`. Geprüfte Vorlage: `erkundung/char2-allgemein/chatgpt-c16.md` (§§0–6 samt Bilanz), Repository `Justus42/matmul-rank-n2m`, Basis `main` bei SHA `9e85e50c5d008834aeef5d802ef33395b352778d`. Als Hintergrund und zum Abgleich der Lean-Definitionen herangezogen: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` (§§3–5), `erkundung/char2-allgemein/gegenlesung-15-16-antigravity.md`, `erkundung/char2-allgemein/pruefung-restprofile-15-16.md`, `erkundung/char2-allgemein/pruefung-paket-15-c16.md`, `lean/YangBounds/FamDefs.lean`, `lean/YangBounds/K327Defs.lean`, `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean`, `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean`, `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean` und `erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean`. Keine Änderungen im Repository außer dieser Berichtsdatei.

## Gesamtergebnis

**hergeleitet (Prosa)** — Alle fünf geprüften Abschnitte — §0 (Identitäten (3)–(7) und Trägerlemmata L1–L3), §1 (Paarbildsättigung zu $U^2$, Ratio-Invarianz von $D$, Trägerfolgerung (11)), §2 ($B = 4$ charakteristikfrei), §3 (Dreieckskopplung (20), Gradientenrang (21), Gradientenformel (22) und Gradientensatz (23)) sowie §§4–5 (Charakteristik 2, $R = 0$ bei $\nu \in \{0, 1\}$ und $R = 1$ samt Ratio-Gruppen §5.4) — **tragen** über jedem Körper unter den übernommenen Eingängen der Restliste §5.2 aus `chatgpt-restprofile-15-16.md`. Es wurde keine rechnerische Lücke, kein Vorzeichenfehler und kein Charakteristikfehler gefunden. Die sieben Zweige der Restliste §5.2 werden eins-zu-eins abgedeckt. Für eine spätere Lean-Formalisierung fallen drei nützliche Präzisierungen auf: Erstens verwendet der gesamte neue Ausschluss §§0–5 nirgends die Parameterableitung $d/dz$, sodass alle Richtungen $\lambda, \mu$ direkt über dem ohnehin unendlichen Funktionenkörper $F = k(z)$ statt über einer Konstantenkörpererweiterung von $k$ gewählt werden können. Zweitens setzt der letzte Satz von L3 implizit $f \in F^\Omega$ und eine $a$-Punkte trennende Richtung $a_\lambda$ voraus (beides ist an allen Einsatzstellen erfüllt). Drittens ist die Einschränkung auf dreidimensionale Unterräume $L \subseteq \mathcal{Q}$ in §5.1 in Charakteristik 2 tatsächlich wesentlich, weil die Gradientenabbildung $\Phi : \wedge^2 P_2 \to (P_3)^3$ auf ganz $\wedge^2 P_2$ drei zusätzliche unzerlegbare Rang-4-Bivektoren im Kern besitzt, die in keinem $\wedge^2 L$ mit $\dim L = 3$ liegen können.

| Punkt | Abschnitt in `chatgpt-c16.md` | Urteil | Kernbefund |
| --- | --- | --- | --- |
| 1 | §0: Identitäten (3)–(7), Trägerlemmata L1, L2, L3 | **trägt** | Alle Vorzeichen exakt; (6) entspricht `koszul_first_error`; L2 gilt exakt in Char 2 ohne Perfektheit (Gegenbeispiel für Char $\ne 2$); L3-Schlusssatz setzt $f \in F^\Omega$ und trennendes $a_\lambda$ voraus |
| 2 | §1: Sättigung $U^2$, Ratio-Invarianz von $D$, (11) | **trägt** | T-43 + $\nu = 0$ liefert $F_\lambda(H) = U^2$; $\dim D = 4 - a_b$ gilt auch bei $\ker(b_0|_U) \ne 0$; Lagrange-Eigenraumzerlegung und $\operatorname{supp}(h|_\Omega) \subseteq \operatorname{supp} U$ charakteristikfrei |
| 3 | §2 ($B = 4$): Ratio-Invarianz, Rang-$\le 1$-Büschel, Kern/Bildgerade | **trägt** | Charakteristikfrei ohne (24)/(26); Normalform erschöpfend über $\mathbb{F}_2, \mathbb{F}_3$ geprüft; Interpolation von $b_0 f$ und $b_0 a f$ bei $N \le 3$ und $XP - Q$ bei $N \ge 4$ exakt |
| 4 | §3: Dreieckskopplung (20), $\operatorname{rk} G \le 1$ (21), (22), Gradientensatz (23) | **trägt** | Dreieckskopplung vermeidet Faktor $2$ auf Nebendiagonale; Gradientenformel (22) und UFD-gcd-Schluss (23) gelten ohne Wurzelziehen auch über unvollkommenem $k(z)$ |
| 5 | §§4–5: Char 2, $R = 0$ ($\nu = 0, 1$) und $R = 1$, (25)–(35), §5.4 | **trägt** | $Y$-Kürzung (27) ohne $b_0 Y_0 \subseteq K'$; (28)–(29) gegen $\dim U + \nu = 2$; (30) erschöpfend über alle $1395$ 3D-Räume in $\mathbb{F}_2$ bestätigt; (31)–(35) und drei Ratio-Gruppen §5.4 lückenlos |

## 1. Prüfung von §0: Identitäten (3)–(7) und Trägerlemmata L1, L2, L3

**hergeleitet (Prosa)** — **Urteil: trägt.** Die Basiserweiterung eines endlichen Konstantenkörpers $k \subseteq k'$ (etwa $k' = \bar k$ oder $k(t)$) erhält sämtliche linearen Dimensionen sowie die Eigenschaften `Scaled`, `Moves` und `FiberProp` (`K327Defs.lean:80–83`), weil $k(z) \hookrightarrow k'(z)$ ein injektiver Körperhomomorphismus ist. Für je zwei verschiedene $a$-Punkte $(a_1(t), a_2(t)) \ne (a_1(t'), a_2(t'))$ in $F^2$ schließt die Gleichung $\lambda_1(a_1(t) - a_1(t')) + \lambda_2(a_2(t) - a_2(t')) = 0$ genau eine projektive Gerade in $\mathbb{P}^1(F)$ und somit höchstens eine projektive Richtung in $\mathbb{P}^1(k)$ aus. Analog schließt $c_\lambda(t) \ne 0$ auf $\Omega$ höchstens $|\Omega|$ projektive Richtungen aus, und für jede lineare Abbildungsschar $\lambda_1 L_1 + \lambda_2 L_2$ ist die Dominanz der Koordinatenränge (`GoodDirection`, `SlopeQuadratic.lean:580–584`) eine kofinite Bedingung. Ergänzender Hinweis für eine Lean-Formalisierung: Da in den §§0–5 von `chatgpt-c16.md` an keiner Stelle nach $z$ abgeleitet wird, können sämtliche Richtungen $\lambda, \mu$ sogar ohne Erweiterung von $k$ direkt in $F^2 = k(z)^2$ gewählt werden, da $k(z)$ stets unendlich ist.

**hergeleitet (Prosa)** — **Identitäten (3)–(6):** Die vier Gleichungen in (3) decken sich exakt mit den Lean-Definitionen in `SlopeBrentFixed.lean:282–290, 414–424` und `SlopeQuadratic.lean:197–201, 224–229`: $\psi_J(j) = (\pi(j) + b_0 j)|_\Omega$, $u_i(h) = \pi(a_i h) - a_i \pi(h) + c_i h$, $w_i(h) = b_0 u_i(h) - c_i(\pi(h) + b_0 h) = b_0 \pi(a_i h) - b_i \pi(h)$ (mit $b_i = a_i b_0 + c_i$) sowie $\psi_J(a_i h) = a_i \psi(h) + u_i(h)|_\Omega - c_i h$ (weil $c_i$ auf $Y$ verschwindet). Sie gelten durch Linearität von $\pi$ ebenso für beliebige lineare Richtungen $a_\lambda, c_\lambda, b_\lambda$. Für $h \in W = V_0$ liegen $a_i h, a_j h$ in $H$, und direktes Ausmultiplizieren ergibt
$$u_i(a_j h) - u_j(a_i h) = a_j \pi(a_i h) - a_i \pi(a_j h) + (a_j c_i - a_i c_j) h = a_j u_i(h) - a_i u_j(h),$$
was (4) global (auf $\Omega$ und $Y$) und charakteristikfrei bestätigt. Für $h \in H$ liegt $(0, a_2 h, -a_1 h)$ in $J^3_0$; mit `brentU_apply` (`SlopeBrentFixed.lean:310`) und $\Theta(0, a_2 h, -a_1 h) = (b_1 a_2 - b_2 a_1) h = (c_1 a_2 - c_2 a_1) h$ folgt
$$u_{\rm Brent}(0, a_2 h, -a_1 h) = a_1 \pi(a_2 h) - a_2 \pi(a_1 h) - (c_1 a_2 - c_2 a_1) h = a_1 u_2(h) - a_2 u_1(h),$$
exakt (5). Die Zerlegung $\Delta(f, g, k) = (a_1 f, -f, 0) + (a_2 g, 0, -g) + (0, a_2 k, -a_1 k)$ liefert mit $u_{\rm Brent}(a_1 f, -f, 0) = u_1(f)$ (Vorzeichen entgegengesetzt zu `directionSyzygy`, genau wie in `directional_factor`, `SlopeBrentFixed.lean:377–404`) und $u_{\rm Brent}(a_2 g, 0, -g) = u_2(g)$ exakt (6), was zudem bereits wörtlich als `koszul_first_error` in `SlopeQuadratic.lean:603–607` vorliegt.

**hergeleitet (Prosa)** — **Identität (7):** Bei $\nu = 0$ für eine gute Richtung erzwingt die Dominanz der Koordinatenränge in `GoodDirection`, dass $u_1(H)|_Y = u_2(H)|_Y = 0$, also auch $u_\lambda(H)|_Y = 0$ für jede Richtung $\lambda$. Aus (3) folgt $w_\lambda(h)|_Y = (b_0 u_\lambda(h))|_Y = 0$ (da $c_\lambda|_Y = 0$), und wegen `directional_d2` liegen $u_\lambda(h), w_\lambda(h)$ in $K'$, also in $U = K' \cap F^\Omega$. Mit (1) ($J^3_0 = \Delta(H^3)$, da $h^* = 0$ für C16) und (6) verschwindet $u_{\rm Brent}(j)$ für jedes $j \in J^3_0$ auf $Y$ und liegt wegen `brent_pair_mem` in $K'$, also $u_{\rm Brent}(J^3_0) \subseteq U$. Schließlich gilt für beliebige Richtungen $\lambda, \mu$ die Identität
$$a_\lambda u_\mu(h) - a_\mu u_\lambda(h) = (\lambda_1 \mu_2 - \lambda_2 \mu_1)\big(a_1 u_2(h) - a_2 u_1(h)\big) = \det(\lambda, \mu)\, u_{\rm Brent}(0, a_2 h, -a_1 h) \in U,$$
wobei dieser zweite Teil von (7) sogar ohne $h^* = 0$ aus (5) allein folgt.

**hergeleitet (Prosa)** — **Trägerlemma L1:** Sei $0 \ne h \in W$, $L(a_1, a_2) = \alpha_0 + \alpha_1 a_1 + \alpha_2 a_2 \ne 0$ eine affine Linearform über $F$, und auf dem Teil von $\operatorname{supp}(h|_\Omega)$ außerhalb $\{L(a) = 0\}$ gelte $c'/c = r_0 \in F$ (für unabhängige gute Richtungen mit $c = c_\lambda$, $c' = c_\mu$). Dann liegt $L(a) h$ in $H$, und auf jedem Index $t$ (sowohl auf $Y$, wo $c = c' = 0$, als auch auf $\Omega$) verschwindet $(c' - r_0 c) L(a) h = c'(L(a) h) + c(-r_0 L(a) h)$. (Ist der verbleibende Träger leer, genügt $r_0 = 0$, also $c' L(a) h = 0$.) Weil $(x, y) \mapsto c x + c' y$ auf $H^2$ nach (2) injektiv ist, folgt $L(a) h = 0$, im Widerspruch zu K35a (`degree_one_independent`) für $0 \ne h \in W \subseteq J$. Für $0 \ne h \in I$ und zwei nichtnullige affine Linearformen $L_1, L_2$ liegt $L_1(a) L_2(a) h$ in $h P_2 \subseteq H$; dieselbe Rechnung liefert $L_1(a) L_2(a) h = 0$, im Widerspruch zu K35b (`degree_two_independent`), da das Produkt $L_1 L_2$ im Integritätsring $F[X_0, X_1, X_2]$ nicht null ist. Liegt der gesamte $\Omega$-Träger von $0 \ne h \in H$ auf einer einzigen Ratio-Klasse $r_0$, erzwingt $(c' - r_0 c) h = 0$ unmittelbar einen Widerspruch zu (2). L1 ist vollständig charakteristikfrei.

**hergeleitet (Prosa)** — **Trägerlemma L2 (nur Charakteristik 2):** Sei $\operatorname{char} F = 2$, $0 \ne h \in H$, und seien $\lambda, \mu$ unabhängige gute Richtungen. Nach (2) hat die Matrix $[c h \mid c' h]$ auf $\operatorname{supp}(h)$ Spaltenrang $2$. Division jeder Zeile $t \in \operatorname{supp}(h)$ durch $h(t) \ne 0$ erhält den Rang $2$, liefert also zwei Indizes $t_1, t_2 \in \operatorname{supp}(h)$ mit $d := c(t_1) c'(t_2) - c'(t_1) c(t_2) \ne 0$. In Charakteristik 2 gilt für die quadrierte $2 \times 2$-Untermatrix $\det = c(t_1)^2 c'(t_2)^2 - c'(t_1)^2 c(t_2)^2 = d^2 \ne 0$; Rückmultiplikation der Zeilen mit $h(t_1), h(t_2) \ne 0$ ergibt linearen Rang $2$ von $[c^2 h \mid c'^2 h]$, ohne Perfektheitsannahme an $F$. (In Charakteristik $\ne 2$ scheitert dies etwa schon für $h = (1, 1)$, $c = (1, 1)$, $c' = (1, -1)$, wo $\operatorname{rk}[c h \mid c' h] = 2$, aber $c^2 h = c'^2 h$.) Für $0 \ne f = (\alpha + \beta r_c^2) c^2 h$ und jedes $t \in \operatorname{supp}(h|_\Omega) \setminus \operatorname{supp}(f)$ folgt $\alpha + \beta r_c(t)^2 = 0$ (da $c(t) \ne 0$ auf $\Omega$). Ist $\beta = 0$, so ist $\alpha \ne 0$ und der Restträger leer. Ist $\beta \ne 0$ und der Restträger nicht leer, wähle ein festes $t_1$ darin und setze $r_0 := r_c(t_1) \in F$; für jedes weitere $t_2$ im Restträger folgt $\beta(r_c(t_2) - r_0)^2 = \beta(r_c(t_2)^2 - r_0^2) = 0$ in Charakteristik 2, also $r_c(t_2) = r_0$, ganz ohne Wurzelziehen in $F$. Liegt $\operatorname{supp}(f)$ auf einer affinen Geraden $\{L(a) = 0\}$ und gilt $h \in W$, widerspricht dies L1. Gilt insbesondere $\dim U \le 2$, $f \in U \setminus \{0\}$ von der Form (9) und $f P_1 \subseteq U$, so sind $f, a_1 f, a_2 f$ in $U$ linear abhängig: Es gibt $(\alpha_0, \alpha_1, \alpha_2) \ne 0$ mit $(\alpha_0 + \alpha_1 a_1 + \alpha_2 a_2) f = 0$; wegen $f \ne 0$ ist $(\alpha_1, \alpha_2) \ne (0, 0)$, sodass $L = \alpha_0 + \alpha_1 a_1 + \alpha_2 a_2$ eine nichtnullige affine Linearform ist, die auf $\operatorname{supp}(f)$ verschwindet (auch bei einelementigem Träger), im Widerspruch zu L1.

**hergeleitet (Prosa)** — **Trägerlemma L3 (FE):** Auf $\Omega$ haben alle $\alpha_t$ den Rang $2 \ne 1$; `FiberProp` (`K327Defs.lean:80–83`, erhalten im bewegten Rahmen durch `moving_fiberProp`, `SlopeFiberK52.lean:66`) erzwingt daher $\alpha_t = \alpha_{t'}$ für je zwei Indizes $t, t' \in \Omega$ mit gleichem $a$-Punkt, sodass $b_0, b_1, b_2$ auf jeder $a$-Faser in $\Omega$ konstant sind. Trennt $a_\lambda$ die endlich vielen verschiedenen $a$-Punkte auf $\Omega$, so hängt $b_0(t)$ auf $\Omega$ allein vom Wert $a_\lambda(t)$ ab; Lagrange-Interpolation über $F$ auf der endlichen Wertemenge $\{a_\lambda(t) : t \in \Omega\}$ liefert ein Polynom $P \in F[X]$ mit $b_0(t) = P(a_\lambda(t))$ für alle $t \in \Omega$. Jeder unter $a_\lambda$ invariante Unterraum $U \subseteq F^\Omega$ ist daher auch unter $P(a_\lambda) = b_0|_\Omega$ invariant. Zur Präzisierung des letzten Satzes in L3: Für $0 \ne f \in F^\Omega$ und eine $a$-Punkte trennende Richtung $a_\lambda$ erzwingt $a_\lambda f = \gamma f$, dass $a_\lambda(t) = \gamma$ und damit der gesamte $a$-Punkt auf $\operatorname{supp}(f) \subseteq \Omega$ konstant ist; nach `FiberProp` sind dann $b_0, b_1, b_2$ auf $\operatorname{supp}(f)$ konstant, also $b_i f \in F f$ für $i = 0, 1, 2$. An allen Einsatzstellen (§2.3, §2.4, §5.2) sind $f \in U \subseteq F^\Omega$ und die Trennungseigenschaft (in §5.2 sogar direkt über beide Koordinaten $a_1, a_2$) ausdrücklich erfüllt.

## 2. Prüfung von §1: Sättigung zu $U^2$, Ratio-Invarianz von $D$ und (11)

**hergeleitet (Prosa)** — **Urteil: trägt.** In den Restzweigen mit $B + R = 4$ aus `chatgpt-restprofile-15-16.md` §5.2 — also $(w, B, R, \nu) \in \{(0, 4, 0, 0), (1, 4, 0, 0), (1, 3, 1, 0)\}$ — gelten $\nu = 0$, $\dim U = 2$, $q = p = 1$, $A \subseteq U$ und $a_b = R$. Für jede gute Richtung $\lambda$ gilt $c_\lambda(t) \ne 0$ auf $\Omega$, sodass T-43 (`rank_directional_H_eq`, `SlopeQuadratic.lean:496`) für das Paarbild $F_\lambda|_H : H \to V \times V$, $h \mapsto (u_\lambda(h), w_\lambda(h))$, den Rang $B + r_E(\lambda)$ liefert. Dabei bleibt $r_E(\lambda) = R$ für kofinit viele Richtungen erhalten: bei $R = 0$ verschwindet $u_\lambda|_E$ für jede Richtung $\lambda$ (da $r_E(e_i) \le R = 0$); bei $R = 1$ gilt $u_i(E) \subseteq EE \subseteq A = F f_0$, also $u_\lambda|_E = (\lambda_1 \phi_1 + \lambda_2 \phi_2) f_0$ mit $(\phi_1, \phi_2) \ne (0, 0)$, sodass $r_E(\lambda) = 1$ höchstens eine projektive Richtung ausschließt. Wegen $\nu = 0$ liegt $F_\lambda(H)$ nach (7) in $U^2$ ($\dim U^2 = 4$); ein 4-dimensionaler Unterraum von $U^2$ ist exakt $U^2$.

**hergeleitet (Prosa)** — **Gleichung (10) und Ratio-Invarianz von $D$:** Anwendung von $G(u, w) = b_0 u - w$ auf $F_\lambda(H) = U^2$ ergibt mittels (3) unmittelbar $D := U + b_0 U = c_\lambda \mathcal{B}$ (da $c_\lambda|_Y = 0$). Weil $c_\lambda$ auf $\Omega$ nirgends verschwindet und $\mathcal{B} \subseteq F^\Omega$, gilt $\dim D = \dim \mathcal{B} = B$. Zugleich ist der Kern von $U \to V/U$, $u \mapsto b_0 u + U$, genau $\{u \in U : b_0 u \in U\}$ der Dimension $a_b$ (auch falls $\ker(b_0|_U) \ne 0$, denn $b_0 u = 0 \in U$ wird in $a_b$ mitgezählt); daher gilt $\dim(D/U) = \dim U - a_b$, also $\dim D = 2 \dim U - a_b = 4 - a_b = B$ und $a_b = 4 - B = R$. Für zwei unabhängige gute Richtungen $\lambda, \mu$ folgt $c_\mu \mathcal{B} = D = c_\lambda \mathcal{B}$, mithin $r_c D = D$ für $r_c = c_\mu / c_\lambda$ auf $\Omega$. Ist ein Unterraum $D \subseteq F^\Omega$ unter einem Diagonaloperator $T = \operatorname{diag}(d_t)$ invariant, so liefern die Lagrange-Interpolationspolynome $p_j(X)$ zu den verschiedenen auf $\operatorname{supp} D$ angenommenen Werten $\lambda_1, \dots, \lambda_m$ Projektoren $P_j = p_j(T)$, die $D$ invariant lassen und $D = \bigoplus_{j=1}^m P_j(D)$ zerlegen; jeder belegte Wert $\lambda_j$ besitzt ein $v \in D$ mit nichtverschwindender Koordinate in der zugehörigen Klasse, also $\dim P_j(D) \ge 1$ und $m \le \dim D$. Dasselbe gilt mit Produktprojektoren $p_j(T_1) q_k(T_2)$ für gemeinsame Eigenwertklassen zweier kommutierender Diagonaloperatoren auf $U$.

**hergeleitet (Prosa)** — **Trägerfolgerung (11):** Da $U \subseteq D = U + b_0 U$ und $\operatorname{supp}(b_0 u) \subseteq \operatorname{supp}(u) \subseteq \operatorname{supp} U$ für jedes $u \in U$, gilt $\operatorname{supp} D = \operatorname{supp} U$. Mit $D = c_\lambda \mathcal{B}$ und $c_\lambda(t) \ne 0$ auf $\Omega$ folgt $\operatorname{supp} \mathcal{B} = \operatorname{supp} U$. Für $h \in W$ liegen sowohl $h$ als auch $a_\lambda h$ in $H$, sodass in (3) alle drei Summanden $\psi(a_\lambda h) \in \mathcal{B}$, $a_\lambda \psi(h)$ (mit $\psi(h) \in \mathcal{B}$) und $u_\lambda(h)|_\Omega \in U$ außerhalb von $\operatorname{supp} U$ verschwinden. Folglich verschwindet auch $c_\lambda h = a_\lambda \psi(h) + u_\lambda(h)|_\Omega - \psi(a_\lambda h)$ außerhalb von $\operatorname{supp} U$; punktweises Kürzen von $c_\lambda(t) \ne 0$ auf $\Omega$ ergibt exakt $\operatorname{supp}(h|_\Omega) \subseteq \operatorname{supp} U$.

## 3. Prüfung von §2 ($B = 4$): Vollständiger Ausschluss in jeder Charakteristik

**hergeleitet (Prosa)** — **Urteil: trägt.** Bei $B = 4, R = 0, \nu = 0$ gilt $a_b = 0$, sodass $D = U \oplus b_0 U$ eine direkte Summe mit $\dim U = 2$ und injektivem $b_0|_U$ ist (denn $b_0 u = 0 \in U$ erzwingt $u = 0$ wegen $a_b = 0$). Die Fallunterscheidung — existiert ein unabhängiges gutes Richtungspaar $(\lambda, \mu)$, unter dessen $r_c = c_\mu / c_\lambda$ der Raum $U$ invariant ist, oder nicht — ist logisch vollständig; auch die Zusatzbemerkung über die gebrochen-lineare Äquivalenz der Ratio-Operatoren (und Erhaltung der Invarianz durch Lagrange-Interpolation des Nenners auf dem endlichen Spektrum) stimmt, wird aber für die Fallunterscheidung nicht einmal benötigt.

**hergeleitet (Prosa)** — **§2.1 ($U$ ist ratio-invariant):** Für ein solches Paar $(\lambda, \mu)$ und jedes $h \in H$ liegen $u_\mu(h), w_\mu(h), r_c u_\lambda(h), r_c w_\lambda(h)$ sämtlich in $U$. Aus $b_0 u_\mu(h) - w_\mu(h) = c' \psi(h) = r_c(b_0 u_\lambda(h) - w_\lambda(h)) = b_0(r_c u_\lambda(h)) - r_c w_\lambda(h)$ und der direkten Summe $D = U \oplus b_0 U$ sowie der Injektivität von $b_0|_U$ folgen eindeutig $u_\mu(h) = r_c u_\lambda(h)$ und $w_\mu(h) = r_c w_\lambda(h)$, exakt (13). Einsetzen in (7) ($a u_\mu(h) - a' u_\lambda(h) \in U$) ergibt $-\ell u_\lambda(h) \in U$ für $\ell = a' - r_c a$; wegen der Surjektivität $u_\lambda(H) = U$ aus §1 ist $U$ unter beiden kommutierenden Diagonaloperatoren $r_c$ und $\ell$ invariant. Da $\dim U = 2$, zerfällt $\operatorname{supp} U$ in höchstens zwei gemeinsame Eigenwertklassen $(r_j, \ell_j)$, von denen jede auf der affinen Geraden $a' - r_j a = \ell_j$ (14) liegt. Für $0 \ne h \in W$ (möglich wegen $\dim W = 3$) gilt $\operatorname{supp}(h|_\Omega) \subseteq \operatorname{supp} U$ nach (11). Gibt es auf $\operatorname{supp} U$ nur einen einzigen Ratio-Wert $r_1$ (auch bei zwei verschiedenen $\ell$-Werten mit gleichem $r_1$), folgt $(c' - r_1 c) h = 0$, im Widerspruch zu (2). Gibt es zwei verschiedene Ratio-Werte $r_1 \ne r_2$, so gibt es exakt zwei Klassen $(r_1, \ell_1)$ und $(r_2, \ell_2)$; die affine Linearform $L = a' - r_1 a - \ell_1$ ist wegen der linearen Unabhängigkeit von $\lambda, \mu$ nicht null, verschwindet auf der ersten Klasse, und auf dem Rest ist $r_c = r_2$ konstant — L1 liefert den Widerspruch.

**hergeleitet (Prosa)** — **§2.2 (Multiplikationsbüschel vom Rang $\le 1$ und Normalform):** Ist $U$ unter keinem guten Paar $(\lambda, \mu)$ ratio-invariant, so existiert zu jeder guten Richtung $\lambda$ (und einer unabhängigen guten Richtung $\mu$) ein $x \in U$ mit $r_c x \notin U$. Aus der Surjektivität des Paarbilds auf $H$ wähle $h \in H$ mit $u_\lambda(h) = 0$, $w_\lambda(h) = x$. Dann gilt $c_\lambda \psi(h) = -x$, also $b_0 u_\mu(h) - w_\mu(h) = c_\mu \psi(h) = -r_c x$. Wäre $u_\mu(h) = 0$, so wäre $r_c x = w_\mu(h) \in U$, Widerspruch. Also ist $y := u_\mu(h) \in U \setminus \{0\}$, und (7) gibt $a_\lambda y = a_\lambda u_\mu(h) - a_\mu u_\lambda(h) \in U$, mithin $0 \ne y \in \ker M_\lambda$ für $M_\lambda = \lambda_1 M_1 + \lambda_2 M_2 : U \to F^\Omega / U$, $M_i(y) = a_i y + U$. Wegen $\dim U = 2$ folgt $\operatorname{rk} M_\lambda \le 1$ für alle (unendlich vielen projektiven) guten Richtungen $\lambda$. Jeder $2 \times 2$-Minor von $T_1 M_1 + T_2 M_2$ ist ein homogenes Polynom vom Grad $2$ in $F[T_1, T_2]$, das an mehr als zwei (sogar unendlich vielen) projektiven Punkten verschwindet und damit das Nullpolynom ist; also hat das gesamte Büschel über $F$ Rang $\le 1$. Die Normalform trägt charakteristikfrei: Ist $M_1 = 0$ oder $M_2 = 0$, gelten beide Alternativen unmittelbar. Haben beide Rang $1$, schreibe $M_i = x_i \phi_i$ ($0 \ne x_i \in F^\Omega / U$, $0 \ne \phi_i \in U^*$). Wären sowohl $x_1, x_2$ als auch $\phi_1, \phi_2$ linear unabhängig, so wäre $u \mapsto (\phi_1(u), \phi_2(u))$ surjektiv auf $F^2$ und $M_1 + M_2$ hätte Bild $\operatorname{span}(x_1, x_2)$ der Dimension $2$, Widerspruch zu $\operatorname{rk}(M_1 + M_2) \le 1$. Also sind entweder $\phi_1, \phi_2$ proportional (gemeinsamer nichtnulliger Kernvektor, da $\dim U = 2$) oder $x_1, x_2$ proportional (gemeinsame Bildgerade).

**hergeleitet (Prosa)** — **§2.3 (Gemeinsamer Kern):** Sei $0 \ne f \in U$ mit $f P_1 \subseteq U$. Wähle eine gute, $a$-Punkte auf $\Omega$ trennende Richtung $a = a_\lambda$. Wäre $a f \in F f$, so wäre $b_0 f \in F f \subseteq U$ nach L3, im Widerspruch zu $a_b = 0$. Also spannen $f, a f$ den zweidimensionalen Raum $U$, insbesondere $\operatorname{supp} U = \operatorname{supp} f$ (16). Die drei Vektoren $f, a_1 f, a_2 f \in U$ sind linear abhängig, liefern also eine nichtnullige affine Linearform $L$ (wegen $f \ne 0$ mit nichttrivialem Linearteil), die auf $\operatorname{supp} f = \operatorname{supp} U$ verschwindet. Für $0 \ne h \in W$ liegt $L(a) h \in H$ und verschwindet nach (11) auf $\Omega$, also $c_1 L(a) h = 0$, mithin $L(a) h = 0$ nach (2), im Widerspruch zu K35a.

**hergeleitet (Prosa)** — **§2.4 (Gemeinsame Bildgerade — Interpolation von $b_0$ und Polynom $X P - Q$):** Hier gilt $\dim(U P_1 / U) \le 1$, also $\dim(U P_1) \le 3$. Wähle eine gute trennende Richtung $a = a_\lambda$ und eine unabhängige Richtung $a' = a_\mu$. Wäre $M_\lambda = 0$, so wäre $U$ unter $a$ und nach L3 auch unter $b_0$ invariant, im Widerspruch zu $a_b = 0$. Also $\operatorname{rk} M_\lambda = 1$; wähle $0 \ne f \in \ker M_\lambda$. Wie in §2.3 folgt $U = \operatorname{span}(f, a f)$ und $\operatorname{supp} U = \operatorname{supp} f$. Die drei Vektoren $f, a f, a^2 f \in U P_1$ sind linear unabhängig (sonst wäre $a^2 f \in U$ und $a U \subseteq U$, also $M_\lambda = 0$), spannen daher ganz $U P_1$ auf. Aus $a' f, a a' f \in U P_1$ folgen $a' f = P(a) f$ und $a a' f = Q(a) f$ (17) mit univariaten Polynomen $P, Q \in F[X]$ vom Grad $\le 2$. Sei $N = |\{a(t) : t \in \operatorname{supp} f\}|$. Ist $N \le 3$ (tatsächlich erzwingt die Unabhängigkeit von $f, a f, a^2 f$ sogar $N = 3$), so hängen auf $\operatorname{supp} f \subseteq \Omega$ sowohl $b_0(t)$ als auch $b_0(t) a(t)$ nach `FiberProp` und der Trennungseigenschaft von $a$ ausschließlich vom Wert $a(t)$ ab; Lagrange-Interpolation auf diesen $N \le 3$ Werten liefert Polynome $R_1, R_2 \in F[X]$ vom Grad $\le N - 1 \le 2$ (auch dann, wenn einer der Werte gleich $0$ ist) mit $b_0 f = R_1(a) f$ und $b_0 a f = R_2(a) f$, sodass $D = U + b_0 U = \operatorname{span}(f, a f, b_0 f, b_0 a f) \subseteq \operatorname{span}(f, a f, a^2 f)$ höchstens Dimension $3 < 4 = \dim D$ besitzt, Widerspruch. Ist $N \ge 4$, so verschwindet das Polynom $X P(X) - Q(X) \in F[X]$ vom Grad $\le 3$ an allen $N \ge 4$ verschiedenen $a$-Werten auf $\operatorname{supp} f$ (da $f(t) \ne 0$ dort), ist also das Nullpolynom. Wegen $\deg Q \le 2$ folgt $\deg P \le 1$, etwa $P(X) = p_0 + p_1 X$. Da $\lambda, \mu$ unabhängig sind, ist $L = a' - p_1 a - p_0$ (selbst für $P = 0$ oder $p_1 = 0$) eine nichtnullige affine Linearform, die auf $\operatorname{supp} f = \operatorname{supp} U$ verschwindet; wie in §2.3 widerspricht dies (11), (2) und K35a. Damit fällt $B = 4$ vollständig und charakteristikfrei, ohne (24) oder (26) zu benutzen.

## 4. Prüfung von §3: Dreieckskopplung (20), Gradientenrang (21), (22) und Gradientensatz (23)

**hergeleitet (Prosa)** — **Urteil: trägt.** Auch der einleitende Kurzschluss zu $w = 1, B = 4$ in Charakteristik $\ne 2$ ist korrekt: $\dim E = 3$ und $\dim(h_0 P_2) = 6$ in $H$ ($\dim H = 7$) liefern $\dim(E \cap h_0 P_2) \ge 2$, zwei unabhängige Quadriken $Q, Q'$ ergeben ein nichtnulliges Element $x_j = q'_j (h_0 Q) - q_j (h_0 Q')$ in $K_2(E)$, während T-42 (`quadratic_kernel_bound`, `SlopeQuadratic.lean:435`) mit $q_Y = 0, EE = 0$ sofort $K_2(E) = 0$ erzwingt.

**hergeleitet (Prosa)** — **Schranke (18) und Dreieckskopplung (20):** Bei $B = 3, R = 1, \nu = 0, w = 1$ gilt $\dim E = 4$, $\dim U = 2$, $EE = A = F f \subseteq U$ ($\dim A = 1$). Wegen $R = 1$ existiert $e \in E$ mit $(u_1(e), u_2(e)) = (\gamma_1 f, \gamma_2 f) \ne (0, 0)$; (7) liefert $\gamma_2 a_1 f - \gamma_1 a_2 f = a_1 u_2(e) - a_2 u_1(e) \in U$, also $\dim((U + a_1 A + a_2 A) / U) \le 1$, exakt (18). Für $x = (x_0, \dots, x_5) \in K_2(E)$ und die obere Dreiecksmatrix $T_x$ aus (19) liegen sowohl $j = T_x \mathbf{a}$ als auch $T_x^T \mathbf{a}$ und damit $j_\nabla = (T_x + T_x^T) \mathbf{a}$ in $J^3_0$, weil alle Einträge in $E \subseteq H$ liegen und $\mathbf{a}^T T_x \mathbf{a} = \mathbf{a}^T T_x^T \mathbf{a} = 0$. Für jede Zeile $v^{(i)} \in E^3$ von $T_x$ gilt nach `row_error_identity` (`SlopeQuadratic.lean:301–319`) auf $\Omega$ die charakteristikfreie Identität $\pi(j_i) + \sum_{k=0}^2 b_k (T_x)_{ik} = u_1((T_x)_{i1}) + u_2((T_x)_{i2}) =: e_i \in A$. Multiplikation mit $a_i$ ($a_0 = 1$) und Summation über $i = 0, 1, 2$ ergibt auf $\Omega$ nach Indexvertauschung im $b$-Term
$$\sum_{i=0}^2 a_i e_i = \sum_{i=0}^2 a_i \pi(j_i) + \sum_{k=0}^2 b_k (T_x^T \mathbf{a})_k = \big(u_{\rm Brent}(j) + \Theta(j)\big) + \Theta(T_x^T \mathbf{a}) = u_{\rm Brent}(j) + \Theta(j_\nabla),$$
genau (20). Auf $Y$ verschwinden alle drei Terme: $e_i \in A \subseteq U \subseteq F^\Omega$, $u_{\rm Brent}(j) \in U \subseteq F^\Omega$ nach (7) (hier geht $h^* = 0$, also $J^3_0 = \Delta(H^3)$, ein) und $\Theta(j_\nabla) = \sum c_k (j_\nabla)_k \in F^\Omega$. Somit gilt (20) global und charakteristikfrei; entscheidend gegenüber `quadratic_coupling` (`SlopeQuadratic.lean:327–329`) ist, dass der Vorfaktor $2$ nicht vor $\Theta(j_\nabla)$ auftritt, sondern nur in den Diagonaleinträgen von $T_x + T_x^T$ erscheint.

**hergeleitet (Prosa)** — **Gradientenrang (21) und Gradientenformel (22):** Aus (20) folgt $\Theta(G(x)) = \sum_i a_i e_i - u_{\rm Brent}(j) \in (U + a_1 A + a_2 A) \cap Z$ für $G : K_2(E) \to J^3_0$, $x \mapsto j_\nabla$. Wegen $Z \cap K' = 0$ und $U \subseteq K'$ gilt $Z \cap U = 0$, sodass die Projektion $(U + a_1 A + a_2 A) \cap Z \to (U + a_1 A + a_2 A) / U$ injektiv ist. Mit (18) folgt $\dim \operatorname{im}(\Theta \circ G) \le 1$, und die Injektivität von $\Theta$ auf $J^3_0$ ergibt $\operatorname{rk} G \le 1$, exakt (21). Für $0 \ne h_0 \in I$ und $\mathcal{Q} \subseteq F[X_0, X_1, X_2]_2$ (identifiziert mit $E \cap h_0 P_2$ über K35b, $\dim \mathcal{Q} \ge 4 + 6 - 7 = 3$) liefert die Koszul-Relation $x_j = q'_j (h_0 Q(a)) - q_j (h_0 Q'(a)) \in E$ nach direkter Komponentenrechnung in $j_\nabla = (T_x + T_x^T) \mathbf{a}$:
- Komponente $0$: $(2 q'_0 + a_1 q'_1 + a_2 q'_2) h_0 Q(a) - (2 q_0 + a_1 q_1 + a_2 q_2) h_0 Q'(a) = h_0 (Q \partial_0 Q' - Q' \partial_0 Q)(a)$,
- Komponente $1$: $(q'_1 + 2 a_1 q'_3 + a_2 q'_4) h_0 Q(a) - (q_1 + 2 a_1 q_3 + a_2 q_4) h_0 Q'(a) = h_0 (Q \partial_1 Q' - Q' \partial_1 Q)(a)$,
- Komponente $2$: $(q'_2 + a_1 q'_4 + 2 a_2 q'_5) h_0 Q(a) - (q_2 + a_1 q_4 + 2 a_2 q_5) h_0 Q'(a) = h_0 (Q \partial_2 Q' - Q' \partial_2 Q)(a)$,
exakt (22), gültig in jeder Charakteristik einschließlich Charakteristik 2. Weil die kubische Monomauswertung $h_0 P_3$ nach (10) der Vorarbeit injektiv ist (für $0 \ne h_0 \in I \subseteq W$), gilt $G(x) = 0$ genau dann, wenn alle drei kubischen Polynome $Q \partial_i Q' - Q' \partial_i Q$ in $F[X_0, X_1, X_2]$ identisch null sind.

**hergeleitet (Prosa)** — **Gradientensatz für zwei Quadriken (23) und Abschluss in Charakteristik $\ne 2$:** Seien $Q, Q' \in F[X_0, X_1, X_2]_2$ linear unabhängig mit $Q \partial_i Q' - Q' \partial_i Q = 0$ ($i = 0, 1, 2$). Im faktoriellen Polynomring $F[X_0, X_1, X_2]$ (faktoriell über jedem Körper $F$, auch über unvollkommenem $k(z)$) ist $D = \gcd(Q, Q')$ homogen vom Grad $2 - k$ ($k \in \{0, 1, 2\}$); schreibe $Q = D Q_0$, $Q' = D Q'_0$ mit teilerfremden homogenen $Q_0, Q'_0$ vom Grad $k$. Unabhängigkeit schließt $k = 0$ aus. Nach Produktregel und Kürzen von $D^2 \ne 0$ gilt $Q_0 \partial_i Q'_0 = Q'_0 \partial_i Q_0$, also wegen $\gcd(Q_0, Q'_0) = 1$ notwendig $Q_0 \mid \partial_i Q_0$ und $Q'_0 \mid \partial_i Q'_0$. Da $\deg(\partial_i Q_0) < k$, folgt $\partial_i Q_0 = \partial_i Q'_0 = 0$ für $i = 0, 1, 2$. Bei $k = 1$ erzwingt dies $Q_0 = 0$ in jeder Charakteristik. Bei $k = 2$ verschwinden in jeder Charakteristik die drei Mischkoeffizienten ($X_0 X_1, X_0 X_2, X_1 X_2$); in Charakteristik $\ne 2$ verschwinden wegen $2 \ne 0$ auch die drei Diagonalkoeffizienten (Widerspruch), während in Charakteristik $2$ exakt $D \in F^\times$ und $Q, Q' \in \mathcal{Q}_{\rm sq} = \operatorname{span}_F(X_0^2, X_1^2, X_2^2)$ verbleiben, ohne jemals Wurzeln aus Koeffizienten in $F$ zu ziehen. Die alternierende bilineare Abbildung $(Q, Q') \mapsto x(Q, Q')$ (mit $x(Q, Q) = 0$ auch in Charakteristik 2) faktorisiert auf einem 3D-Unterraum $L \subseteq \mathcal{Q}$ über $\wedge^2 L$ ($\dim \wedge^2 L = 3$). Wegen $\operatorname{rk} G \le 1$ hat ihr Kern Dimension $\ge 2$. Jeder nichtnullige Bivektor in $\wedge^2 L$ ($\dim L = 3$) ist in jeder Charakteristik zerlegbar: Für $c_{12} e_1 \wedge e_2 + c_{13} e_1 \wedge e_3 + c_{23} e_2 \wedge e_3$ mit $c_{12} \ne 0$ gilt die exakte Faktorisierung $(e_1 - \frac{c_{23}}{c_{12}} e_3) \wedge (c_{12} e_2 + c_{13} e_3)$, bei $c_{12} = 0$ die Faktorisierung $(c_{13} e_1 + c_{23} e_2) \wedge e_3$. In Charakteristik $\ne 2$ schließt der Gradientensatz bereits einen einzigen nichtnulligen Kernvektor aus; damit fallen sämtliche vier Wachstumszweige in Charakteristik $\ne 2$.

## 5. Prüfung von §4 und §5: Charakteristik 2 ($R = 0$ und $R = 1$)

**hergeleitet (Prosa)** — **Urteil: trägt.** Beide verbleibenden Zweigfamilien in Charakteristik 2 ($w = 1, B = 3, R = 0$ mit $\nu \in \{0, 1\}$ in §4 sowie $w = 1, B = 3, R = 1, \nu = 0$ in §5) sind lückenlos und konsistent mit den übernommenen Eingängen aus `chatgpt-restprofile-15-16.md` §§4.5 und 5.2.

**hergeleitet (Prosa)** — **§4: $w = 1, B = 3, R = 0$ ($\nu = 0$ und $\nu = 1$) — Gleichungen (25)–(29):** Aus (24) gilt $G_2 = \operatorname{span}(h, a_1^2 h, a_2^2 h) \subseteq E$ ($0 \ne h = h_0 \in I$) und $u_i(E) = 0$ (wegen $R = 0$ gilt $u_\lambda(E) = 0$ für jede Richtung $\lambda$). Der Wechsel auf zwei unabhängige gute Richtungen als neue Koordinaten $1, 2$ lässt $G_2$ und $h P_2$ invariant, weil in Charakteristik 2 $(\lambda_1 a_1 + \lambda_2 a_2)^2 = \lambda_1^2 a_1^2 + \lambda_2^2 a_2^2$ gilt und die quadrierte Übergangsmatrix invertierbar bleibt. Nun zu (25): Aus $h \in E$ folgt $\psi(a_i h) = a_i \psi(h) + u_i(h)|_\Omega - c_i h = -c_i h$. Aus $a_i^2 h \in G_2 \subseteq E$ folgt $0 = \psi(a_i^2 h) = a_i(-c_i h) + u_i(a_i h)|_\Omega - c_i a_i h = u_i(a_i h)|_\Omega$ (da $2 = 0$), also liegt $e_i := u_i(a_i h)$ in $F^Y$ (bei $\nu = 0$ ist $e_i = 0$; bei $\nu = 1$ liegt $e_i$ in $L \cap F^Y = Y_0$, wobei $L = \{f \in K' : f|_Y \in M_Y\} = U \oplus Y_0$ unabhängig von der Richtung ist). Aus (3) folgt $w_i(a_i h) = b_0 e_i - c_i \psi(a_i h) = b_0 e_i + c_i^2 h$, exakt (25). Zu (26): Anwendung von (4) auf $h \in W$ liefert $u_1(a_2 h) = u_2(a_1 h) =: f_{12}$. Anwendung von (4) auf $a_1 h \in W$ (möglich, da $h \in I$) ergibt mit $u_2(a_1^2 h) = 0$ (da $a_1^2 h \in E$) und $u_1(a_1 h)|_\Omega = 0$ genau $u_1(a_1 a_2 h)|_\Omega = -a_1 f_{12}|_\Omega$, und symmetrisch $u_2(a_1 a_2 h)|_\Omega = -a_2 f_{12}|_\Omega$, exakt (26). Da in beiden Fällen ($\nu = 0$ und $\nu = 1$) der $\Omega$-Teil aller ersten Fehler auf $H$ in $U$ liegt, gilt $f P_1 \subseteq U$ für $f := f_{12}|_\Omega$.

**hergeleitet (Prosa)** — **Ausschluss $f = 0$ in §4.1 ($\nu = 0$) und §4.2 ($\nu = 1$) sowie Rangwiderspruch (28)–(29):** Bei $\nu = 0$ sind $w_i(a_i h) = c_i^2 h \in U$ nach L2 unabhängig, spannen also $U$ ($\dim U = 2$) auf; $f \ne 0$ hätte die Form (9) mit $f P_1 \subseteq U$, im Widerspruch zu L2. Bei $\nu = 1$ ist $\dim U = 1$ und $e_1 = \alpha y$, $e_2 = \beta y$ für eine Basis $y$ von $Y_0$. Wäre $\alpha = \beta = 0$, lägen beide nach L2 unabhängigen Quadrate $c_i^2 h$ im eindimensionalen Raum $U$, unmöglich. Also $(\alpha, \beta) \ne (0, 0)$, und die Linearkombination $\beta w_1(a_1 h) - \alpha w_2(a_2 h) \in K'$ kürzt den $Y$-Term $\alpha \beta b_0 y - \alpha \beta b_0 y = 0$ exakt heraus (ohne $b_0 Y_0 \subseteq K'$ zu verlangen) und liefert $0 \ne \beta c_1^2 h - \alpha c_2^2 h \in K' \cap F^\Omega = U$, exakt (27). Dieser Vektor spannt $U$ auf, sodass jedes $f \in U \setminus \{0\}$ wiederum die Form (9) hat und mit $f P_1 \subseteq U$ zu L2 im Widerspruch steht. Folglich gilt $f = 0$ in beiden Fällen. Damit verschwindet $u_i|_\Omega$ ($i = 1, 2$) auf allen sechs Basisvektoren von $h P_2$ ($h, a_1^2 h, a_2^2 h$ wegen $E$; $a_1 h, a_2 h$ wegen (25) und $f = 0$; $a_1 a_2 h$ wegen (26)). Zugleich ergibt (3) auf $a_2 h$: $\psi(a_1 a_2 h) = a_1(-c_2 h) + 0 - c_1 a_2 h = -(a_1 c_2 + a_2 c_1) h$, also $\psi(h P_2) = \operatorname{span}(c_1 h, c_2 h, (a_1 c_2 + a_2 c_1) h)$ (28). Eine Relation $\gamma_1 c_1 h + \gamma_2 c_2 h + \gamma_3(a_1 c_2 + a_2 c_1) h = c_1(\gamma_1 h + \gamma_3 a_2 h) + c_2(\gamma_2 h + \gamma_3 a_1 h) = 0$ erzwingt nach (2) und K35a sofort $\gamma_1 = \gamma_2 = \gamma_3 = 0$, also $\dim \psi(h P_2) = 3$. Für eine gute Richtung $\lambda$ (etwa Koordinate $1$) gilt auf $h P_2$ wegen $u_\lambda|_{h P_2, \Omega} = 0$ exakt $w_\lambda|_\Omega = -c_\lambda \psi$, also $\operatorname{rk}(w_\lambda|_{h P_2}) \ge \operatorname{rk}(c_\lambda \psi(h P_2)) = 3$ (29). Demgegenüber liegt $w_\lambda(h P_2)$ in $K'$; der Kern der Restriktion auf $Y$ liegt in $K' \cap F^\Omega = U$, und das $Y$-Bild $b_0(u_\lambda(h P_2)|_Y)$ hat Dimension $\le \dim(u_\lambda(H)|_Y) \le \nu$ (bei $\nu = 0$ gleich $0$; bei $\nu = 1$ höchstens $\dim M_Y = 1$). Die Dimensionsformel liefert $\operatorname{rk}(w_\lambda|_{h P_2}) \le \dim U + \nu = 2$ in beiden Zweigen, im Widerspruch zu (29).

**hergeleitet (Prosa)** — **§5.1 ($E \cap h P_2 = G_2$, Gleichung (30)):** Bei $w = 1, B = 3, R = 1, \nu = 0$ in Charakteristik 2 gelten (18)–(23) unverändert. Für jeden dreidimensionalen Unterraum $L \subseteq \mathcal{Q}$ ($\dim \mathcal{Q} \ge 3$) hat der Kern der Gradientenabbildung $\Phi : \wedge^2 L \to J^3_0$ Dimension $\ge 2$. Jeder nichtnullige Vektor darin ist zerlegbar als $Q \wedge Q'$ mit unabhängigen $Q, Q' \in L$, die nach dem Gradientensatz in Charakteristik 2 beide in $\mathcal{Q}_{\rm sq}$ liegen; also $\ker(\Phi|_{\wedge^2 L}) \subseteq \wedge^2(L \cap \mathcal{Q}_{\rm sq})$. Wäre $\dim(L \cap \mathcal{Q}_{\rm sq}) \le 2$, so hätte $\wedge^2(L \cap \mathcal{Q}_{\rm sq})$ höchstens Dimension $1 < 2$. Folglich ist $L = \mathcal{Q}_{\rm sq}$ für jeden 3D-Unterraum $L \subseteq \mathcal{Q}$, was $\mathcal{Q} = \mathcal{Q}_{\rm sq}$ und exakt (30) erzwingt (mit $t = \dim(G_2 \cap h P_1) = 1$). Bemerkenswerter Kontrollbefund aus dem Python-Skript: Auf dem vollen 15-dimensionalen Raum $\wedge^2 P_2$ hat $\Phi$ in Charakteristik 2 Rang $9$ und einen 6-dimensionalen Kern, bestehend aus $\wedge^2 \mathcal{Q}_{\rm sq}$ (Dimension $3$) sowie drei unzerlegbaren Rang-4-Bivektoren (z.B. $X_0^2 \wedge (X_1 X_2) + (X_0 X_1) \wedge (X_0 X_2)$). Gerade deshalb ist die Einschränkung von `chatgpt-c16.md` auf dreidimensionale Unterräume $L \subseteq \mathcal{Q}$ kein bloßes Hilfsmittel, sondern strukturell unentbehrlich; die erschöpfende Zählung aller $1395$ 3D-Unterräume über $\mathbb{F}_2$ bestätigt die exakte Rangverteilung $\{3: 1296,\ 2: 98,\ 0: 1\}$ mit eindeutigem $\operatorname{rk} \le 1 \iff L = \mathcal{Q}_{\rm sq}$.

**hergeleitet (Prosa)** — **§5.2 und §5.3 (Liftidentitäten (31)–(35)):** Ist $(u_1(h), u_2(h)) \ne (0, 0)$, so liefert (30) für jede Richtung $\lambda$ in Charakteristik 2 sofort $\psi(a_\lambda^2 h) = 0$ und mit $\psi(h) = 0$ sowie $\nu = 0$ aus (3) exakt $\psi(a_\lambda h) = u_\lambda(h) - c_\lambda h$ und $0 = a_\lambda(u_\lambda(h) - c_\lambda h) + u_\lambda(a_\lambda h) - c_\lambda a_\lambda h = a_\lambda u_\lambda(h) + u_\lambda(a_\lambda h)$, also (31). Da $u_\lambda(h) = (\lambda_1 \gamma_1 + \lambda_2 \gamma_2) f_0$ mit $(\gamma_1, \gamma_2) \ne (0, 0)$ für zwei unabhängige Richtungen $\lambda, \mu$ nichtnullig ist, folgen $a_\lambda f_0, a_\mu f_0 \in U$, also $f_0 P_1 \subseteq U$. Wäre $\dim(f_0 P_1) = 2$, so wäre $U = f_0 P_1$, $\operatorname{supp} U = \operatorname{supp} f_0$ läge auf einer affinen Geraden (drei Vektoren in 2D), im Widerspruch zu (11) und L1. Also $\dim(f_0 P_1) = 1$, $f_0$ ist auf einer einzigen $a$-Faser in $\Omega$ getragen, und nach `FiberProp` gilt $b_\lambda f_0 \in F f_0 \subseteq U$. Einsetzen von (31) in (3) ergibt exakt (32):
$$w_\lambda(a_\lambda h) = b_0(-a_\lambda u_\lambda(h)) - c_\lambda(u_\lambda(h) - c_\lambda h) = c_\lambda^2 h - (a_\lambda b_0 + c_\lambda) u_\lambda(h) = c_\lambda^2 h - b_\lambda u_\lambda(h).$$
Wegen $w_\lambda(a_\lambda h) \in U$ und $b_\lambda u_\lambda(h) \in U$ liegen $c_\lambda^2 h$ für zwei unabhängige gute Richtungen in $U$, spannen $U$ nach L2 auf, und $0 \ne f_0 \in U$ widerspricht L2 (da sein Träger auf einer Faser und damit auf einer Geraden liegt). Also gilt $u_1(h) = u_2(h) = 0$ (§5.3). Nach Wahl zweier unabhängiger guter Richtungen (mit $c_i \ne 0$ auf $\Omega$ und $r_E(e_i) = 1$, möglich wie in §1 gezeigt) ergeben (31) und (32) sofort $u_i(a_i h) = 0$, $w_i(a_i h) = c_i^2 h \in U$, also $U = \operatorname{span}(c_1^2 h, c_2^2 h)$ und $\psi(a_i h) = -c_i h$ (33). Für $f_{12} := u_1(a_2 h) = u_2(a_1 h) \in U$ liefert (4) auf $a_1 h, a_2 h \in W$ die beiden Identitäten (34), deren linke Seiten wegen $\nu = 0$ in $U$ liegen (ohne $u_i(a_j^2 h) = 0$ zu benötigen). Somit $f_{12} P_1 \subseteq U$, was nach (33) und L2 sofort $f_{12} = 0$ erzwingt. Wie in (28) folgt $\dim \psi(h P_2) = 3 = B$, also $\mathcal{B} = \psi(h P_2) = \operatorname{span}(c_1 h, c_2 h, (a_1 c_2 + a_2 c_1) h)$ (35).

**hergeleitet (Prosa)** — **§5.4 (Höchstens drei Ratio-Gruppen):** Setze $r_c = c_2 / c_1$, $\ell = a_2 - r_c a_1$ ($= a_2 + r_c a_1$ in Charakteristik 2) und $d_h = c_1^2 h$. Wegen $c_1 \ne 0$ auf $\Omega$ und (33) gilt $\operatorname{supp} D = \operatorname{supp} U = \operatorname{supp}(d_h) = \operatorname{supp}(h|_\Omega)$. Da beide Koordinatenrichtungen gut sind, ist $D = c_1 \mathcal{B} = c_2 \mathcal{B}$ unter $r_c$ invariant, $\dim D = 3$, und nach (35) liegen $d_h = c_1(c_1 h)$ und $\ell d_h = c_1(a_1 c_2 + a_2 c_1) h$ in $D$. Nach §1 zerfällt $D = \bigoplus_{j=1}^m D_j$ in $m \le 3$ Eigenwertklassen $\Omega_j = \{t \in \operatorname{supp}(h|_\Omega) : r_c(t) = r_j\}$ mit $\dim D_j \ge 1$. Ist $\dim D_j = 1$, so liegen die Restriktionen $d_h|_{\Omega_j} \ne 0$ und $(\ell d_h)|_{\Omega_j}$ beide in $D_j$; weil $d_h(t) \ne 0$ für alle $t \in \Omega_j$, ist $\ell(t) = \ell_j$ auf ganz $\Omega_j$ konstant, d.h. $\Omega_j$ liegt auf der affinen Geraden $a_2 - r_j a_1 - \ell_j = 0$ (nichtnullige Linearform, da Koeffizient von $a_2$ gleich $1$). Alle drei Fälle für $m$ fallen: Bei $m = 1$ widerspricht $(c_2 - r_1 c_1) h = 0$ direkt (2). Bei $m = 2$ gilt $\dim D_1 + \dim D_2 = 3$, also hat mindestens eine Klasse Dimension $1$; ihre Linearform $L$ annihiliert diese Klasse, auf dem Rest ist $r_c$ konstant, Widerspruch zu L1. Bei $m = 3$ haben alle drei Klassen Dimension $1$; die beiden nichtnulligen Linearformen $L_1, L_2$ der ersten zwei Klassen liefern $L_1 L_2 h \in h P_2 \subseteq H$ mit $(c_2 - r_3 c_1) L_1 L_2 h = 0$ auf ganz $\Omega$ und $Y$, sodass (2) $L_1 L_2 h = 0$ erzwingt, im Widerspruch zu K35b (Zwei-Geraden-Fassung von L1).

## 6. Offene Punkte (außerhalb des Auftrags)

**offen** — Nicht Gegenstand dieser Gegenlesung waren die Vollständigkeit und Richtigkeit der vorausgesetzten Restliste §5.2 aus `chatgpt-restprofile-15-16.md` (insbesondere der dortige Normalformschritt §4.3 für $w = 0, B = 3, R = 1$ in Charakteristik 2, die allgemeine Kernabrechnung (16) für $B = 2$ in Lean sowie der ursprüngliche Fünfer-Restprofilfilter für $m = 16$) und die Lean-Formalisierung der hier bestätigten Schritte aus `chatgpt-c16.md`.

## Anhang: Exakte Python-Kontrollrechnung und Ausgabe

**hergeleitet (Prosa)** — Das folgende eigenständige Python-Skript (Standardbibliothek, ohne externe Pakete) prüft die algebraischen Kernschritte aller fünf Punkte exakt über $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$, $\mathbb{Q}$ sowie über den unvollkommenen Funktionenkörpern $\mathbb{F}_2(z)$, $\mathbb{F}_3(z)$, $\mathbb{F}_5(z)$ und $\mathbb{Q}(z)$, einschließlich des Gegenbeispiels zu L2 in Charakteristik $\ne 2$, der erschöpfenden Prüfung aller Rang-$\le 1$-Büschel ($3 \times 2$) über $\mathbb{F}_2$ und $\mathbb{F}_3$ sowie der erschöpfenden Rangverteilung der Gradientenabbildung auf allen $1395$ dreidimensionalen Unterräumen von $\mathbb{F}_2[X_0, X_1, X_2]_2$.

```python
from fractions import Fraction
from itertools import combinations, product

# =====================================================================
# Exakte Koerper F_p, Q und unvollkommene Funktionenkoerper K(z)
# =====================================================================
class Fp:
    __slots__ = ("v", "p")
    def __init__(self, v, p): self.v, self.p = v % p, p
    def __add__(self, o): return Fp(self.v + o.v, self.p)
    def __sub__(self, o): return Fp(self.v - o.v, self.p)
    def __neg__(self): return Fp(-self.v, self.p)
    def __mul__(self, o): return Fp(self.v * o.v, self.p)
    def __truediv__(self, o):
        if o.v == 0: raise ZeroDivisionError()
        return Fp(self.v * pow(o.v, self.p - 2, self.p), self.p)
    def __pow__(self, e): return Fp(pow(self.v, e, self.p), self.p)
    def __eq__(self, o): return self.p == o.p and self.v == o.v
    def __hash__(self): return hash((self.v, self.p))
    def __bool__(self): return self.v != 0
    def __repr__(self): return str(self.v)

class Field:
    def __init__(self, name, char, zero, one, coerce):
        self.name, self.char, self.zero, self.one, self.coerce = name, char, zero, one, coerce

def fp_field(p):
    return Field(f"F_{p}", p, Fp(0, p), Fp(1, p), lambda x: x if isinstance(x, Fp) else Fp(int(x), p))

Q = Field("Q", 0, Fraction(0), Fraction(1), lambda x: x if isinstance(x, Fraction) else Fraction(x))

def p_trim(a):
    a = list(a)
    while a and not a[-1]: a.pop()
    return a

def p_add(a, b, F):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else F.zero) + (b[i] if i < len(b) else F.zero) for i in range(n)])

def p_sub(a, b, F):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else F.zero) - (b[i] if i < len(b) else F.zero) for i in range(n)])

def p_mul(a, b, F):
    if not a or not b: return []
    r = [F.zero] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = r[i + j] + x * y
    return p_trim(r)

def p_divmod(a, b, F):
    a, b = p_trim(a), p_trim(b)
    if len(a) < len(b): return [], a
    q, rem = [F.zero] * (len(a) - len(b) + 1), list(a)
    while len(rem) >= len(b):
        c, d = rem[-1] / b[-1], len(rem) - len(b)
        q[d] = c
        for i in range(len(b)): rem[d + i] = rem[d + i] - c * b[i]
        rem = p_trim(rem)
    return p_trim(q), rem

def p_gcd(a, b, F):
    a, b = p_trim(a), p_trim(b)
    while b: a, b = b, p_divmod(a, b, F)[1]
    return [c / a[-1] for c in a] if a else []

def p_eval(a, x, F):
    acc = F.zero
    for c in reversed(a):
        acc = acc * x + c
    return acc

class RF:
    __slots__ = ("n", "d", "F")
    def __init__(self, n, d, F):
        self.F, n, d = F, p_trim(n), p_trim(d)
        if not d: raise ZeroDivisionError()
        if not n:
            self.n, self.d = (), (F.one,)
        else:
            g = p_gcd(n, d, F)
            if len(g) > 1:
                n, d = p_divmod(n, g, F)[0], p_divmod(d, g, F)[0]
            inv = F.one / d[-1]
            self.n = tuple(c * inv for c in n)
            self.d = tuple(c * inv for c in d)
    def __add__(self, o):
        return RF(p_add(p_mul(self.n, o.d, self.F), p_mul(o.n, self.d, self.F), self.F),
                  p_mul(self.d, o.d, self.F), self.F)
    def __sub__(self, o):
        return RF(p_sub(p_mul(self.n, o.d, self.F), p_mul(o.n, self.d, self.F), self.F),
                  p_mul(self.d, o.d, self.F), self.F)
    def __neg__(self): return RF([-c for c in self.n], self.d, self.F)
    def __mul__(self, o): return RF(p_mul(self.n, o.n, self.F), p_mul(self.d, o.d, self.F), self.F)
    def __truediv__(self, o): return RF(p_mul(self.n, o.d, self.F), p_mul(self.d, o.n, self.F), self.F)
    def __pow__(self, e):
        r, b = RF([self.F.one], [self.F.one], self.F), self
        while e:
            if e & 1: r = r * b
            b, e = b * b, e >> 1
        return r
    def __eq__(self, o): return self.n == o.n and self.d == o.d
    def __hash__(self): return hash((self.n, self.d))
    def __bool__(self): return bool(self.n)

def rf_field(F):
    return Field(f"{F.name}(z)", F.char, RF([], [F.one], F), RF([F.one], [F.one], F),
                 lambda x: x if isinstance(x, RF) else RF([F.coerce(x)], [F.one], F))

def rf_var(F):
    return RF([F.zero, F.one], [F.one], F)

# =====================================================================
# Lineare Algebra & Lagrange-Interpolation
# =====================================================================
def rref(M, F):
    if not M: return [], []
    A, m, n, pivs, r = [list(row) for row in M], len(M), len(M[0]), [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c]), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        inv = F.one / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        pivs.append(c); r += 1
        if r == m: break
    return A, pivs

def rk(M, F): return len(rref(M, F)[1])

def null(M, nc, F):
    R, pivs = rref(M, F)
    ps, out = set(pivs), []
    for fc in [c for c in range(nc) if c not in ps]:
        v = [F.zero] * nc; v[fc] = F.one
        for ri, pc in enumerate(pivs): v[pc] = -R[ri][fc]
        out.append(v)
    return out

def transpose(M):
    return [list(col) for col in zip(*M)] if M else []

def in_colspan(cols, v, F):
    if not cols: return all(not x for x in v)
    M = transpose(cols)
    M2 = transpose(cols + [v])
    return rk(M, F) == rk(M2, F)

def vmul(u, v): return [x * y for x, y in zip(u, v)]
def vadd(u, v): return [x + y for x, y in zip(u, v)]
def vsub(u, v): return [x - y for x, y in zip(u, v)]
def vsmul(c, u): return [c * x for x in u]

def lagrange_interp(xs, ys, F):
    poly = []
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        num = [F.one]
        den = F.one
        for j, xj in enumerate(xs):
            if i == j: continue
            num = p_mul(num, [-xj, F.one], F)
            den = den * (xi - xj)
        scale = yi / den
        poly = p_add(poly, [c * scale for c in num], F)
    return poly

# =====================================================================
# [1] Test §0: Identitaeten (3)-(7) und Traegerlemmata L2, L3
# =====================================================================
print("[1] §0 Identitaeten (3)-(7) auf synthetischem Scaled-Modell mit Omega und Y:")
for base in [fp_field(2), fp_field(3), fp_field(5), Q]:
    F = rf_field(base); z = rf_var(base)
    r = 6  # Omega = {0,1,2,3}, Y = {4,5}
    Om = {0, 1, 2, 3}
    a1 = [z + F.coerce(i) for i in range(r)]
    a2 = [z * z + F.coerce(2 * i + 1) for i in range(r)]
    b0 = [z + F.coerce(i + 2) for i in range(r)]
    c1 = [z + F.coerce(i + 1) if i in Om else F.zero for i in range(r)]
    c2 = [F.coerce(i + 1) * z + F.one if i in Om else F.zero for i in range(r)]
    b1 = [c1[t] + a1[t] * b0[t] for t in range(r)]
    b2 = [c2[t] + a2[t] * b0[t] for t in range(r)]

    pi_mat = [[(z + F.coerce((i + 1) * (j + 2))) for j in range(r)] for i in range(r)]
    def pi(v):
        return [sum((pi_mat[i][j] * v[j] for j in range(r)), F.zero) for i in range(r)]
    def onOm(v):
        return [v[t] if t in Om else F.zero for t in range(r)]
    def psi(j):
        return onOm(vadd(pi(j), vmul(b0, j)))
    def u_dir(lam, h):
        al = vadd(vsmul(lam[0], a1), vsmul(lam[1], a2))
        cl = vadd(vsmul(lam[0], c1), vsmul(lam[1], c2))
        return vadd(vsub(pi(vmul(al, h)), vmul(al, pi(h))), vmul(cl, h))
    def w_dir(lam, h):
        al = vadd(vsmul(lam[0], a1), vsmul(lam[1], a2))
        bl = vadd(vsmul(lam[0], b1), vsmul(lam[1], b2))
        return vsub(vmul(b0, pi(vmul(al, h))), vmul(bl, pi(h)))
    def Theta(j0, j1, j2):
        return vadd(vadd(vmul(b0, j0), vmul(b1, j1)), vmul(b2, j2))
    def brentU(j0, j1, j2):
        s = vadd(vadd(pi(j0), vmul(a1, pi(j1))), vmul(a2, pi(j2)))
        return vsub(s, Theta(j0, j1, j2))
    def Delta(f, g, k):
        return (vadd(vmul(a1, f), vmul(a2, g)),
                vadd(vsmul(-F.one, f), vmul(a2, k)),
                vsub(vsmul(-F.one, g), vmul(a1, k)))

    h = [F.coerce(t + 1) + z for t in range(r)]
    f = [F.coerce(2 * t + 3) for t in range(r)]
    g = [z + F.coerce(t * t + 1) for t in range(r)]
    k = [F.coerce(t + 5) * z for t in range(r)]
    e1, e2 = (F.one, F.zero), (F.zero, F.one)
    lam, mu = (F.one, z), (z + F.one, F.one)

    for d in (e1, e2, lam, mu):
        al = vadd(vsmul(d[0], a1), vsmul(d[1], a2))
        cl = vadd(vsmul(d[0], c1), vsmul(d[1], c2))
        assert w_dir(d, h) == vsub(vmul(b0, u_dir(d, h)), vmul(cl, vadd(pi(h), vmul(b0, h))))
        assert psi(vmul(al, h)) == vsub(vadd(vmul(al, psi(h)), onOm(u_dir(d, h))), vmul(cl, h))
    al, am = vadd(vsmul(lam[0], a1), vsmul(lam[1], a2)), vadd(vsmul(mu[0], a1), vsmul(mu[1], a2))
    assert vsub(u_dir(lam, vmul(am, h)), u_dir(mu, vmul(al, h))) == \
           vsub(vmul(am, u_dir(lam, h)), vmul(al, u_dir(mu, h)))
    assert brentU([F.zero]*r, vmul(a2, h), vsmul(-F.one, vmul(a1, h))) == \
           vsub(vmul(a1, u_dir(e2, h)), vmul(a2, u_dir(e1, h)))
    j0, j1, j2 = Delta(f, g, k)
    assert brentU(j0, j1, j2) == vadd(vadd(u_dir(e1, f), u_dir(e2, g)),
                                      vsub(vmul(a1, u_dir(e2, k)), vmul(a2, u_dir(e1, k))))
    det_lm = lam[0] * mu[1] - lam[1] * mu[0]
    assert vsub(vmul(al, u_dir(mu, h)), vmul(am, u_dir(lam, h))) == \
           vsmul(det_lm, brentU([F.zero]*r, vmul(a2, h), vsmul(-F.one, vmul(a1, h))))
    print(f"  {F.name}: (3), (4), (5), (6), (7)-Identitaet exakt -> OK")

print("[2] §0 Traegerlemma L2 (Char 2 ueber unvollkommenem F_2(z) vs Gegenbeispiel Char != 2):")
F2 = fp_field(2); F2z = rf_field(F2); z2 = rf_var(F2)
h2 = [F2z.one, z2, z2 + F2z.one, z2 * z2 + F2z.one]
c_a = [F2z.one, z2, F2z.one, z2 + F2z.one]
c_b = [z2, z2 * z2 + F2z.one, z2 + F2z.one, z2]
assert rk(transpose([vmul(c_a, h2), vmul(c_b, h2)]), F2z) == 2
assert rk(transpose([vmul(vmul(c_a, c_a), h2), vmul(vmul(c_b, c_b), h2)]), F2z) == 2
rc_vals = [c_b[t] / c_a[t] for t in range(4)]
alpha, beta = rc_vals[0] * rc_vals[0], F2z.one
zeros = {r for r in rc_vals if alpha + beta * r * r == F2z.zero}
assert len(zeros) == 1
for F in [fp_field(3), Q]:
    h_ce = [F.one, F.one]
    c1_ce, c2_ce = [F.one, F.one], [F.one, -F.one]
    r1 = rk(transpose([vmul(c1_ce, h_ce), vmul(c2_ce, h_ce)]), F)
    r2 = rk(transpose([vmul(vmul(c1_ce, c1_ce), h_ce), vmul(vmul(c2_ce, c2_ce), h_ce)]), F)
    assert r1 == 2 and r2 == 1
print("  F_2(z): rk[c^2 h | c'^2 h] = 2, Nullstellenmenge von alpha+beta*r^2 hat <= 1 Wert -> OK")
print("  F_3, Q: Gegenbeispiel c=(1,1), c'=(1,-1): rk[ch|c'h]=2, aber rk[c^2 h|c'^2 h]=1 (nur char 2) -> OK")

# =====================================================================
# [3] Test §1: dim(U + b0 U) = 2 dim U - a_b (auch mit ker(b0|_U) != 0) & Eigenwertzerlegung
# =====================================================================
print("[3] §1 Dimensionsformel dim(U+b0*U)=2*dimU-a_b und Lagrange-Eigenraumzerlegung:")
for base in [fp_field(2), fp_field(3), Q]:
    F = rf_field(base); z = rf_var(base)
    u1 = [F.one, z, F.zero, F.zero]
    u2 = [F.zero, F.zero, F.one, z + F.one]
    b0_s = [F.zero, F.zero, z, z + F.one]
    U_cols = [u1, u2]
    D_cols = [u1, u2, vmul(b0_s, u1), vmul(b0_s, u2)]
    dimU, dimD = rk(transpose(U_cols), F), rk(transpose(D_cols), F)
    a_b = 2 * dimU - dimD
    assert dimU == 2 and dimD == 3 and a_b == 1
    r1, r2 = z, z + F.one
    T_diag = [r1, r1, r2, r2]
    assert all(in_colspan(D_cols, vmul(T_diag, v), F) for v in D_cols)
    p1 = lagrange_interp([r1, r2], [F.one, F.zero], F)
    p2 = lagrange_interp([r1, r2], [F.zero, F.one], F)
    P1_D = [[p_eval(p1, T_diag[t], F) * v[t] for t in range(4)] for v in D_cols]
    P2_D = [[p_eval(p2, T_diag[t], F) * v[t] for t in range(4)] for v in D_cols]
    assert rk(transpose(P1_D), F) == 1 and rk(transpose(P2_D), F) == 2
    assert all(in_colspan(D_cols, v, F) for v in P1_D + P2_D)
    print(f"  {F.name}: dimU={dimU}, a_b={a_b} (ker(b0|_U)!=0), dimD={dimD}=4-a_b, dim(D1)+dim(D2)=1+2=3 -> OK")

# =====================================================================
# [4] Test §2: Rang-<=1-Bueschel Normalform (erschoepfend F_2, F_3) & Interpolation (17)
# =====================================================================
print("[4] §2.2 Normalform Rang-<=1-Bueschel (erschoepfend ueber F_2 und F_3):")
for p in (2, 3):
    F = fp_field(p)
    elems = [Fp(i, p) for i in range(p)]
    total_rank1_pencils = 0
    for vals in product(elems, repeat=12):
        M1 = [[vals[0], vals[1]], [vals[2], vals[3]], [vals[4], vals[5]]]
        M2 = [[vals[6], vals[7]], [vals[8], vals[9]], [vals[10], vals[11]]]
        all_zero = True
        for i, j in ((0, 1), (0, 2), (1, 2)):
            A = M1[i][0] * M1[j][1] - M1[i][1] * M1[j][0]
            B = (M1[i][0] * M2[j][1] + M2[i][0] * M1[j][1]) - (M1[i][1] * M2[j][0] + M2[i][1] * M1[j][0])
            C = M2[i][0] * M2[j][1] - M2[i][1] * M2[j][0]
            if A or B or C:
                all_zero = False
                break
        if not all_zero:
            continue
        total_rank1_pencils += 1
        common_ker = len(null(M1 + M2, 2, F)) >= 1
        common_im = rk([M1[r] + M2[r] for r in range(3)], F) <= 1
        assert common_ker or common_im
    print(f"  F_{p}: alle {total_rank1_pencils} Rang-<=1-Bueschel (3x2) erfuellen (gemeinsamer Kern ODER gemeinsame Bildgerade) -> OK")

print("[5] §2.4 Interpolation von b0*f und b0*a*f bei N <= 3 (inkl. a(t)=0) ueber F_2(z), F_3(z), Q(z):")
for base in [fp_field(2), fp_field(3), Q]:
    F = rf_field(base); z = rf_var(base)
    a_vals = [F.zero, F.zero, z, z, z + F.one]
    b0_vals = [z * z + F.one, z * z + F.one, F.coerce(2) + z, F.coerce(2) + z, z * z]
    f = [F.one, z, z + F.one, F.coerce(3) + z, z * z + F.one]
    basis3 = [f, vmul(a_vals, f), vmul(vmul(a_vals, a_vals), f)]
    assert rk(transpose(basis3), F) == 3
    assert in_colspan(basis3, vmul(b0_vals, f), F)
    assert in_colspan(basis3, vmul(b0_vals, vmul(a_vals, f)), F)
    xs = [F.zero, z, z + F.one]
    R1 = lagrange_interp(xs, [z * z + F.one, F.coerce(2) + z, z * z], F)
    R2 = lagrange_interp(xs, [F.zero, (F.coerce(2) + z) * z, z * z * (z + F.one)], F)
    assert len(R1) <= 3 and len(R2) <= 3
    assert [p_eval(R1, a_vals[t], F) * f[t] for t in range(5)] == vmul(b0_vals, f)
    assert [p_eval(R2, a_vals[t], F) * f[t] for t in range(5)] == vmul(b0_vals, vmul(a_vals, f))
    print(f"  {F.name}: b0*f und b0*a*f in span(f, af, a^2 f) (deg R1,R2 <= 2) -> OK")

# =====================================================================
# [6] Test §3: Dreieckskopplung (20), Gradientenformel (22), Gradientensatz (23) & §5.1
# =====================================================================
print("[6] §3.1 Dreieckskopplung (20) und Gradientenformel (22) in char 2, 3, 5, 0:")
for base in [fp_field(2), fp_field(3), fp_field(5), Q]:
    F = rf_field(base); z = rf_var(base)
    r8 = 8
    a1 = [F.zero, F.one, z, z + F.one, z * z, z * z + F.one, z * z + z, z ** 3]
    a2 = [F.zero, z, F.one, z * z, z + F.one, z ** 3, z * z + F.one, z * z + z]
    b0 = [z ** (i % 4) + F.coerce(i + 1) * z + F.one for i in range(r8)]
    c1 = [z ** (i % 3) + F.coerce(i + 1) + z for i in range(r8)]
    c2 = [z ** ((i + 1) % 4) + z + F.coerce(i + 2) for i in range(r8)]
    b1 = [c1[t] + a1[t] * b0[t] for t in range(r8)]
    b2 = [c2[t] + a2[t] * b0[t] for t in range(r8)]
    h0 = [F.one + z ** ((i % 3) + 1) for i in range(r8)]
    m2 = [[F.one]*r8, a1, a2, vmul(a1, a1), vmul(a1, a2), vmul(a2, a2)]
    assert rk(transpose([vmul(m, h0) for m in m2]), F) == 6
    q  = [F.one, z, F.one, z + F.one, F.one, z * z]
    qp = [z, F.one, z + F.one, F.one, z, z * z + F.one]
    def eval_q(cfs):
        v = [F.zero] * r8
        for cf, mv in zip(cfs, m2):
            v = vadd(v, vsmul(cf, mv))
        return v
    hQ, hQp = vmul(eval_q(q), h0), vmul(eval_q(qp), h0)
    basis8 = [hQ, hQp]
    for i in range(r8):
        ei = [F.one if j == i else F.zero for j in range(r8)]
        if not in_colspan(basis8, ei, F):
            basis8.append(ei)
        if len(basis8) == r8: break
    assert len(basis8) == r8
    targets8 = [vsmul(-F.one, vmul(b0, hQ)), vsmul(-F.one, vmul(b0, hQp))] + \
               [[F.coerce((k + 1) * (t + 2)) + z for t in range(r8)] for k in range(r8 - 2)]
    BT_aug = [ [basis8[r_i][c] for c in range(r8)] + [targets8[r_i][c] for c in range(r8)] for r_i in range(r8) ]
    R_bt, pivs = rref(BT_aug, F)
    assert len(pivs) == r8
    PT = [row[r8:] for row in R_bt]
    P_pi = transpose(PT)
    def pi8(v):
        return [sum((P_pi[i][j] * v[j] for j in range(r8)), F.zero) for i in range(r8)]
    assert pi8(hQ) == vsmul(-F.one, vmul(b0, hQ)) and pi8(hQp) == vsmul(-F.one, vmul(b0, hQp))
    def u8(idx, v):
        ai = a1 if idx == 1 else a2
        ci = c1 if idx == 1 else c2
        return vadd(vsub(pi8(vmul(ai, v)), vmul(ai, pi8(v))), vmul(ci, v))
    def Theta8(j0, j1, j2):
        return vadd(vadd(vmul(b0, j0), vmul(b1, j1)), vmul(b2, j2))
    def brentU8(j0, j1, j2):
        return vsub(vadd(vadd(pi8(j0), vmul(a1, pi8(j1))), vmul(a2, pi8(j2))), Theta8(j0, j1, j2))

    x = [vsub(vsmul(qp[k], hQ), vsmul(q[k], hQp)) for k in range(6)]
    rel = [F.zero] * r8
    for k in range(6): rel = vadd(rel, vmul(m2[k], x[k]))
    assert all(not val for val in rel)
    Tx = [[x[0], x[1], x[2]],
          [[F.zero]*r8, x[3], x[4]],
          [[F.zero]*r8, [F.zero]*r8, x[5]]]
    avec = [[F.one]*r8, a1, a2]
    j_tri = [vadd(vadd(vmul(avec[0], Tx[i][0]), vmul(avec[1], Tx[i][1])), vmul(avec[2], Tx[i][2])) for i in range(3)]
    j_trp = [vadd(vadd(vmul(avec[0], Tx[0][i]), vmul(avec[1], Tx[1][i])), vmul(avec[2], Tx[2][i])) for i in range(3)]
    j_nab = [vadd(j_tri[i], j_trp[i]) for i in range(3)]
    ei = [vadd(u8(1, Tx[i][1]), u8(2, Tx[i][2])) for i in range(3)]
    lhs20 = vadd(vadd(vmul(avec[0], ei[0]), vmul(avec[1], ei[1])), vmul(avec[2], ei[2]))
    rhs20 = vadd(brentU8(*j_tri), Theta8(*j_nab))
    assert lhs20 == rhs20

    def eval_d(cfs, var):
        two = F.coerce(2)
        if var == 0:
            return vadd(vadd(vsmul(two * cfs[0], avec[0]), vsmul(cfs[1], avec[1])), vsmul(cfs[2], avec[2]))
        elif var == 1:
            return vadd(vadd(vsmul(cfs[1], avec[0]), vsmul(two * cfs[3], avec[1])), vsmul(cfs[4], avec[2]))
        else:
            return vadd(vadd(vsmul(cfs[2], avec[0]), vsmul(cfs[4], avec[1])), vsmul(two * cfs[5], avec[2]))
    Q_ev, Qp_ev = eval_q(q), eval_q(qp)
    for var in range(3):
        expected = vmul(h0, vsub(vmul(Q_ev, eval_d(qp, var)), vmul(Qp_ev, eval_d(q, var))))
        assert j_nab[var] == expected
    assert any(any(val for val in comp) for comp in j_nab)
    print(f"  {F.name}: (20) Dreieckskopplung & (22) Gradientenformel exakt (j_nab != 0) -> OK")

print("[7] §3.1/§5.1 Gradientenmap Phi: wedge^2 P_2 -> (P_3)^3 und erschoepfender 3D-Test ueber F_2:")
m2_exp = [(2,0,0), (1,1,0), (1,0,1), (0,2,0), (0,1,1), (0,0,2)]
m3_exp = [(e0,e1,3-e0-e1) for e0 in range(4) for e1 in range(4-e0)]
idx3 = {m: i for i, m in enumerate(m3_exp)}
pairs15 = [(i, j) for i in range(6) for j in range(i + 1, 6)]

def build_grad_map(F):
    M = [[F.zero] * 15 for _ in range(30)]
    for col, (i, j) in enumerate(pairs15):
        ei, ej = m2_exp[i], m2_exp[j]
        for var in range(3):
            if ej[var] > 0:
                t = list(ej); t[var] -= 1
                m = (ei[0] + t[0], ei[1] + t[1], ei[2] + t[2])
                M[10 * var + idx3[m]][col] = M[10 * var + idx3[m]][col] + F.coerce(ej[var])
            if ei[var] > 0:
                t = list(ei); t[var] -= 1
                m = (ej[0] + t[0], ej[1] + t[1], ej[2] + t[2])
                M[10 * var + idx3[m]][col] = M[10 * var + idx3[m]][col] - F.coerce(ei[var])
    return M

for F in [fp_field(2), fp_field(3), fp_field(5), Q, rf_field(fp_field(2)), rf_field(fp_field(3))]:
    M = build_grad_map(F)
    rM = rk(M, F)
    K = null(M, 15, F)
    if F.char == 2:
        assert rM == 9 and len(K) == 6
        for c in (pairs15.index((0, 3)), pairs15.index((0, 5)), pairs15.index((3, 5))):
            assert all(not M[row][c] for row in range(30))
        print(f"  {F.name}: rk(Phi)={rM}, dim ker(Phi)={len(K)} (3 zerlegbare in wedge^2(Q_sq) + 3 unzerlegbare Rang-4-Bivektoren) -> OK")
    else:
        assert rM == 15 and len(K) == 0
        print(f"  {F.name}: rk(Phi)={rM}, ker(Phi)=0 (injektiv auf ganz wedge^2 P_2!) -> OK")

F2 = fp_field(2)
M_F2 = build_grad_map(F2)
subspaces_3d = []
for pivs in combinations(range(6), 3):
    free_cols = [c for c in range(6) if c not in pivs]
    allowed = [(r_i, c) for r_i, pc in enumerate(pivs) for c in free_cols if c > pc]
    for bits in product((0, 1), repeat=len(allowed)):
        B = [[F2.zero]*6 for _ in range(3)]
        for r_i, pc in enumerate(pivs): B[r_i][pc] = F2.one
        for (r_i, c), b in zip(allowed, bits): B[r_i][c] = Fp(b, 2)
        subspaces_3d.append(B)
assert len(subspaces_3d) == 1395

rank_counts = {}
rk_le1 = []
for B in subspaces_3d:
    wcols = []
    for a, b in ((0, 1), (0, 2), (1, 2)):
        w = [B[a][i] * B[b][j] - B[a][j] * B[b][i] for i, j in pairs15]
        img = [sum((M_F2[row][c] * w[c] for c in range(15)), F2.zero) for row in range(30)]
        wcols.append(img)
    rL = rk(transpose(wcols), F2)
    rank_counts[rL] = rank_counts.get(rL, 0) + 1
    if rL <= 1:
        rk_le1.append(B)
assert len(rk_le1) == 1
assert rk_le1[0] == [[Fp(1,2),Fp(0,2),Fp(0,2),Fp(0,2),Fp(0,2),Fp(0,2)],
                     [Fp(0,2),Fp(0,2),Fp(0,2),Fp(1,2),Fp(0,2),Fp(0,2)],
                     [Fp(0,2),Fp(0,2),Fp(0,2),Fp(0,2),Fp(0,2),Fp(1,2)]]
print(f"  Erschoepfend F_2 (alle 1395 3D-Unterraeume L <= P_2): Rangverteilung {rank_counts}, eindeutig rk<=1 <=> L=Q_sq -> OK")

# =====================================================================
# [8] Test §4 (nu=1 Y-Linien-Kuerzung (27) und (25)-(29)) & §5 ((31)-(35) und §5.4)
# =====================================================================
print("[8] §4 (Char 2, R=0, nu=1) und §5 (Char 2, R=1) Identitaeten (25)-(29), (31)-(35) ueber F_2(z):")
F = rf_field(fp_field(2)); z = rf_var(fp_field(2))
r = 6  # Omega = {0,1,2,3}, Y = {4,5}
Om = {0, 1, 2, 3}
h = [F.one, z, z + F.one, z * z + F.one, F.one, z]
c1 = [F.one, z, z + F.one, z * z, F.zero, F.zero]
c2 = [z, z + F.one, z * z + F.one, F.one, F.zero, F.zero]
b0 = [z + F.coerce(i) for i in range(r)]
y_vec = [F.zero, F.zero, F.zero, F.zero, F.one, z + F.one]
alpha, beta = z + F.one, z * z
e1_v, e2_v = vsmul(alpha, y_vec), vsmul(beta, y_vec)
w1_v = vadd(vmul(b0, e1_v), vmul(vmul(c1, c1), h))
w2_v = vadd(vmul(b0, e2_v), vmul(vmul(c2, c2), h))
comb = vsub(vsmul(beta, w1_v), vsmul(alpha, w2_v))
expected_comb = vsub(vsmul(beta, vmul(vmul(c1, c1), h)), vsmul(alpha, vmul(vmul(c2, c2), h)))
assert comb == expected_comb
assert all(not comb[t] for t in (4, 5)) and any(comb[t] for t in Om)

a1 = [z + F.coerce(i) for i in range(r)]
a2 = [z * z + F.coerce(i + 1) for i in range(r)]
b1 = [c1[t] + a1[t] * b0[t] for t in range(r)]
b2 = [c2[t] + a2[t] * b0[t] for t in range(r)]
u0 = [z, F.one, z + F.one, z * z, F.zero, F.zero]
psi_ah = vsub(u0, vmul(c1, h))
u_ah = vsmul(-F.one, vmul(a1, u0))
w_ah = vsub(vmul(b0, u_ah), vmul(c1, psi_ah))
assert w_ah == vsub(vmul(vmul(c1, c1), h), vmul(b1, u0))

r_s = 6  # 3 Ratio-Klassen: {0,1}, {2,3}, {4,5}
r_vals = [z, z, z + F.one, z + F.one, z * z, z * z]
l_vals = [F.one, F.one, z, z, z + F.one, z + F.one]
dh = [F.one, z, z + F.one, z * z, z * z + F.one, z + F.one]
c1s = [F.one] * r_s
c2s = list(r_vals)
a1s = [F.coerce(t) + z for t in range(r_s)]
a2s = [l_vals[t] + r_vals[t] * a1s[t] for t in range(r_s)]
D_cols = [dh, vmul(r_vals, dh), vmul(l_vals, dh)]
assert rk(transpose(D_cols), F) == 3
assert all(in_colspan(D_cols, vmul(r_vals, v), F) for v in D_cols)
L1 = [a2s[t] - r_vals[0] * a1s[t] - l_vals[0] for t in range(r_s)]
L2 = [a2s[t] - r_vals[2] * a1s[t] - l_vals[2] for t in range(r_s)]
prod_vec = [(c2s[t] - r_vals[4] * c1s[t]) * L1[t] * L2[t] * dh[t] for t in range(r_s)]
assert all(not val for val in prod_vec)
print("  F_2(z): (27) Y-Kuerzung, (32) w_lam(a_lam h)=c_lam^2 h - b_lam u_lam(h), §5.4 3 Ratio-Klassen -> OK")
print("ALLE KONTROLLRECHNUNGEN BESTANDEN.")
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe dieses Skripts (Python 3.12, Exitcode 0):

```text
[1] §0 Identitaeten (3)-(7) auf synthetischem Scaled-Modell mit Omega und Y:
  F_2(z): (3), (4), (5), (6), (7)-Identitaet exakt -> OK
  F_3(z): (3), (4), (5), (6), (7)-Identitaet exakt -> OK
  F_5(z): (3), (4), (5), (6), (7)-Identitaet exakt -> OK
  Q(z): (3), (4), (5), (6), (7)-Identitaet exakt -> OK
[2] §0 Traegerlemma L2 (Char 2 ueber unvollkommenem F_2(z) vs Gegenbeispiel Char != 2):
  F_2(z): rk[c^2 h | c'^2 h] = 2, Nullstellenmenge von alpha+beta*r^2 hat <= 1 Wert -> OK
  F_3, Q: Gegenbeispiel c=(1,1), c'=(1,-1): rk[ch|c'h]=2, aber rk[c^2 h|c'^2 h]=1 (nur char 2) -> OK
[3] §1 Dimensionsformel dim(U+b0*U)=2*dimU-a_b und Lagrange-Eigenraumzerlegung:
  F_2(z): dimU=2, a_b=1 (ker(b0|_U)!=0), dimD=3=4-a_b, dim(D1)+dim(D2)=1+2=3 -> OK
  F_3(z): dimU=2, a_b=1 (ker(b0|_U)!=0), dimD=3=4-a_b, dim(D1)+dim(D2)=1+2=3 -> OK
  Q(z): dimU=2, a_b=1 (ker(b0|_U)!=0), dimD=3=4-a_b, dim(D1)+dim(D2)=1+2=3 -> OK
[4] §2.2 Normalform Rang-<=1-Bueschel (erschoepfend ueber F_2 und F_3):
  F_2: alle 232 Rang-<=1-Bueschel (3x2) erfuellen (gemeinsamer Kern ODER gemeinsame Bildgerade) -> OK
  F_3: alle 3537 Rang-<=1-Bueschel (3x2) erfuellen (gemeinsamer Kern ODER gemeinsame Bildgerade) -> OK
[5] §2.4 Interpolation von b0*f und b0*a*f bei N <= 3 (inkl. a(t)=0) ueber F_2(z), F_3(z), Q(z):
  F_2(z): b0*f und b0*a*f in span(f, af, a^2 f) (deg R1,R2 <= 2) -> OK
  F_3(z): b0*f und b0*a*f in span(f, af, a^2 f) (deg R1,R2 <= 2) -> OK
  Q(z): b0*f und b0*a*f in span(f, af, a^2 f) (deg R1,R2 <= 2) -> OK
[6] §3.1 Dreieckskopplung (20) und Gradientenformel (22) in char 2, 3, 5, 0:
  F_2(z): (20) Dreieckskopplung & (22) Gradientenformel exakt (j_nab != 0) -> OK
  F_3(z): (20) Dreieckskopplung & (22) Gradientenformel exakt (j_nab != 0) -> OK
  F_5(z): (20) Dreieckskopplung & (22) Gradientenformel exakt (j_nab != 0) -> OK
  Q(z): (20) Dreieckskopplung & (22) Gradientenformel exakt (j_nab != 0) -> OK
[7] §3.1/§5.1 Gradientenmap Phi: wedge^2 P_2 -> (P_3)^3 und erschoepfender 3D-Test ueber F_2:
  F_2: rk(Phi)=9, dim ker(Phi)=6 (3 zerlegbare in wedge^2(Q_sq) + 3 unzerlegbare Rang-4-Bivektoren) -> OK
  F_3: rk(Phi)=15, ker(Phi)=0 (injektiv auf ganz wedge^2 P_2!) -> OK
  F_5: rk(Phi)=15, ker(Phi)=0 (injektiv auf ganz wedge^2 P_2!) -> OK
  Q: rk(Phi)=15, ker(Phi)=0 (injektiv auf ganz wedge^2 P_2!) -> OK
  F_2(z): rk(Phi)=9, dim ker(Phi)=6 (3 zerlegbare in wedge^2(Q_sq) + 3 unzerlegbare Rang-4-Bivektoren) -> OK
  F_3(z): rk(Phi)=15, ker(Phi)=0 (injektiv auf ganz wedge^2 P_2!) -> OK
  Erschoepfend F_2 (alle 1395 3D-Unterraeume L <= P_2): Rangverteilung {3: 1296, 2: 98, 0: 1}, eindeutig rk<=1 <=> L=Q_sq -> OK
[8] §4 (Char 2, R=0, nu=1) und §5 (Char 2, R=1) Identitaeten (25)-(29), (31)-(35) ueber F_2(z):
  F_2(z): (27) Y-Kuerzung, (32) w_lam(a_lam h)=c_lam^2 h - b_lam u_lam(h), §5.4 3 Ratio-Klassen -> OK
ALLE KONTROLLRECHNUNGEN BESTANDEN.
```
