Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Bausteine (10) und (16) aus `chatgpt-restprofile-15-16.md`

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-gegenlesung-15-16.md`. Geprüfte Vorlage: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` (§0, §1.1–1.4, §2.1–2.2), Repo `Justus42/matmul-rank-n2m`, Branch `main` bei SHA `bf6343a9b1b8e3a9c5ce05cb37bd01006f00495a`. Zum Abgleich der Begriffe und Voraussetzungen herangezogen: `erkundung/char2-allgemein/chatgpt-restprofile.md` (§0), `erkundung/steigung-150-31/lean/paket-14/bericht-14.md`, `lean/YangBounds/FamDefs.lean`, `lean/YangBounds/FamV0.lean`, `lean/YangBounds/Fam3K3.lean`, `lean/YangBounds/K327Defs.lean`, `lean/YangBounds/K327Decomp.lean`, `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean`, `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean`, `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean`, `erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean`, `erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean`, `erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean`, `erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean`, `erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean` und `erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean`. Keine Änderungen im Repository außer dieser Berichtsdatei.

## Gesamtergebnis

**hergeleitet (Prosa)** — Alle fünf geprüften Abschnitte — (7)–(8), (9)–(10), (11)–(12), (13)–(16) und (17) — **tragen** über jedem Körper $k$ ohne Charakteristikannahme. Es wurde keine rechnerische Lücke und kein Vorzeichen-, Dimensions- oder Charakteristikfehler gefunden. An zwei Stellen lässt sich die Prosa für eine spätere Lean-Umsetzung präziser fassen: In (8) bleibt die einzeilige Inklusion $HP_1 \subseteq J$ unausgesprochen, und in (9) ist der Buchstabe $j$ doppelt belegt (Tripel und Gradzahl, von der Vorlage selbst angemerkt). Zudem gelten (13)–(16) bereits im skalierten festen Rahmen (`Scaled`) ohne bewegten Rahmen und ohne Wahl einer guten Richtung, und für (11)–(12) genügt allein der kubische Teil von (10) (die quartische Unabhängigkeit wird erst später in §3.3 für C16 benutzt).

| Abschnitt | Inhalt | Urteil | Bemerkung |
| --- | --- | --- | --- |
| 1. (7)–(8) | $\ker(\Delta|_{V_0^3})$, $\dim HP_1 \le 3v + w$, $\dim HP_2 = 3\dim HP_1 - \rho$ ($h^* = 0$) | **trägt** | $HP_1 \subseteq J$ explizit notieren; $w \ge n + 3 - 3v$ nutzt bewegten Rahmen (`degree_two_growth`) |
| 2. (9)–(10) | Kubische ($h \in V_0$) und quartische ($h \in I$) Unabhängigkeit | **trägt** | Charakteristikfrei im bewegten Rahmen; Frobenius-Minor über unvollkommenem $k(z)$ trägt vollständig |
| 3. (11)–(12) | Schnittschranken und Ausschluss A15, A16, B16 ($\dim H \ge 8$ bzw. $\ge 9$) | **trägt** | Nutzt nur den kubischen Teil von (10), K35a, K35b und (7); charakteristikfrei |
| 4. (13)–(16) | Koszul-Repräsentanten, Gleichungen (15), Injektivität und $\dim K_2(E) \le h^* + 3B + 3\eta - s$ | **trägt** | Alle Vorzeichen in (15) exakt; gilt bereits unter `Scaled` ohne bewegten Rahmen oder gute Richtung |
| 5. (17) | Ausschluss von D16 = $(6,0,0,0,0,6,0)$ | **trägt** | $36 = 6n \le \dim HP_2 \le \dim S = 30$; charakteristikfrei mit FE im bewegten Rahmen |

## 1. Prüfung von (7)–(8): Koszul-Kern auf $V_0^3$, $\dim HP_1 \le 3v + w$ und (8)

**hergeleitet (Prosa)** — **Urteil: trägt.** Definition (6) lautet $\Delta(f, g, k) = (a_1 f + a_2 g,\ -f + a_2 k,\ -g - a_1 k)$ und stimmt wörtlich mit `Fam.delta` in `lean/YangBounds/FamDefs.lean:54–64` überein. Der zweite Innenraum ist $I = \{h \in V_0 : a_1 h, a_2 h \in V_0\}$ mit $w = \dim I$.

**hergeleitet (Prosa)** — **Bild und Kern von $\Delta$ auf $V_0^3$:** Für $(f, g, k) \in V_0^3$ gilt nach Definition von $V_0 = \{h \in H : a_1 h, a_2 h \in H\}$, dass $f, g, k \in H$ und $a_1 f, a_2 g, a_2 k, a_1 k \in H$, also $\Delta(V_0^3) \subseteq H^3$. Für die Summenabbildung $\Sigma : H^3 \to HP_1$, $(j_0, j_1, j_2) \mapsto j_0 + a_1 j_1 + a_2 j_2$ (unter `Scaled`, also $a_0 = 1$) folgt kommutativ-ringtheoretisch in jeder Charakteristik $\Sigma(\Delta(f, g, k)) = (a_1 f + a_2 g) + a_1(-f + a_2 k) + a_2(-g - a_1 k) = 0$. Aus $\Delta(f, g, k) = (0, 0, 0)$ folgen die zweite und dritte Komponente $f = a_2 k$ und $g = -a_1 k$; die erste Komponente $a_1 a_2 k - a_2 a_1 k = 0$ ist dann automatisch erfüllt. Die Zugehörigkeit $(a_2 k, -a_1 k, k) \in V_0^3$ ist äquivalent zu $k \in V_0$, $a_2 k \in V_0$ und $a_1 k \in V_0$, also exakt zu $k \in I$. Über die Projektion auf die dritte Komponente ist $\ker(\Delta|_{V_0^3}) = \{(a_2 h, -a_1 h, h) : h \in I\} \cong I$, also $\dim \ker(\Delta|_{V_0^3}) = w$ und $\dim \Delta(V_0^3) = 3s - w$.

**hergeleitet (Prosa)** — **Schranken (7) und Folgerungen:** Da $\Sigma : H^3 \to HP_1$ surjektiv ist und $\Delta(V_0^3) \subseteq \ker(\Sigma|_{H^3})$, liefert die Dimensionsformel $\dim HP_1 = 3n - \dim \ker(\Sigma|_{H^3}) \le 3n - (3s - w) = 3(n - s) + w = 3v + w$. Dies gilt bereits im festen skalierten Rahmen ohne Bedingung an $n$. Für $n \ge 2$ im bewegten Rahmen (`Moves alg M`) liefert `degree_two_growth` (`SlopeGrowthTwo.lean:400–441`) auf $W = H$ die Ungleichung $n + 3 \le \dim HP_1$, zusammen also $w \ge n + 3 - 3v$. Ebenso gilt wegen $IP_1 \subseteq V_0$ und $I \subseteq V_0 \subseteq H \subseteq J$: für $w \ge 2$ liefert `degree_two_growth` auf $I$ sofort $s = \dim V_0 \ge \dim IP_1 \ge w + 3$; für $w = 1$ liefert K35a (`degree_one_independent`, `SlopeGrowth.lean:52`) für $0 \ne h \in I$ direkt $s \ge \dim hP_1 = 3$. Beim Übergang $HP_1 \to HP_2 = HP_1 + a_1^2 H + a_1 a_2 H + a_2^2 H$ annihiliert jede Multiplikation $h \mapsto a_i a_j h + HP_1$ den Unterraum $V_0$ (denn $a_j V_0 \subseteq H$ und damit $a_i a_j V_0 \subseteq a_i H \subseteq HP_1$), sodass jeder der drei Blöcke höchstens $\dim(H/V_0) = v$ neue Dimensionen beiträgt und $\dim HP_2 \le \dim HP_1 + 3v \le 6v + w$ folgt.

**hergeleitet (Prosa)** — **Gleichheit (8) bei $h^* = 0$:** Auf $H^3$ gilt analog $\ker(\Delta|_{H^3}) = \{(a_2 h, -a_1 h, h) : h \in V_0\} \cong V_0$ mit exakter Dimension $s$ (Hinweis: `famV0_finrank_ker_le` in `FamV0.lean:108–144` nutzt nur $\le s$, die Rückrichtung $(a_2 h, -a_1 h, h) \in H^3$ für $h \in V_0$ ist aber unmittelbar). Damit hat $\Delta(H^3) \subseteq J^3_0$ stets die Dimension $3n - s$, und nach Definition `hStar := ρ - 3*n + s` (`SlopeDimensionsIntegrated.lean:47`) gilt $\dim(J^3_0 / \Delta(H^3)) = h^*$. Für die Summenabbildung $\Sigma : (HP_1)^3 \to HP_2$ ist das Bild gleich $HP_1 + a_1 HP_1 + a_2 HP_1 = HP_2$. Zu ergänzen als explizite Zwischenzeile der Prosa: Aus $H = J \cap a_1^{-1} J \cap a_2^{-1} J$ folgt $HP_1 \subseteq J$, also $(HP_1)^3 \subseteq J^3$ und damit $\ker(\Sigma|_{(HP_1)^3}) \subseteq J^3_0$. Andererseits liegt $\Delta(H^3)$ in $(HP_1)^3$ (alle drei Komponenten von $\Delta(f, g, k)$ sind Linearkombinationen von $f, g, k, a_1 f, a_2 g, a_2 k, a_1 k \in HP_1$) und in $\ker \Sigma$. Damit gilt stets die Kette $\Delta(H^3) \subseteq \ker(\Sigma|_{(HP_1)^3}) \subseteq J^3_0$, also allgemein $3\dim HP_1 - \rho \le \dim HP_2 \le 3\dim HP_1 - \rho + h^*$. Bei $h^* = 0$ gilt $\Delta(H^3) = J^3_0$, die Kette kollabiert zu $\ker(\Sigma|_{(HP_1)^3}) = J^3_0$ der Dimension $\rho$, und die Dimensionsformel liefert exakt $\dim HP_2 = 3\dim HP_1 - \rho$.

## 2. Prüfung von (9)–(10): Kubische und quartische Unabhängigkeit (Kern des Auftrags)

**hergeleitet (Prosa)** — **Urteil: trägt.** Der gesamte Schluss für $\dim hP_3 = 10$ ($0 \ne h \in V_0$) und $\dim hP_4 = 15$ ($0 \ne h \in I$) im bewegten Rahmen $F = k(z)$ (`Moves alg M`) ist charakteristikfrei schlüssig und erweitert exakt das Muster von `degree_two_independent` (`SlopeGrowthTwo.lean:80–169`).

**hergeleitet (Prosa)** — **Rauminklusionen:** Für $h \in V_0$ gilt $hP_1 \subseteq H$, daher $hP_2 = (hP_1)P_1 \subseteq HP_1 \subseteq J$ und $hP_3 = (hP_2)P_1 \subseteq JP_1 = S \subseteq K'$ (die Inklusion $S \subseteq K'$ ist `syzygy_dimension` bzw. `aVec_mul_mem_Kprime`, gültig unter `Scaled` in jeder Charakteristik). Für $h \in I$ gilt $hP_1 \subseteq V_0$, daher $hP_2 \subseteq H$, $hP_3 \subseteq J$ und $hP_4 = (hP_3)P_1 \subseteq JP_1 = S \subseteq K'$. Die Anzahl der homogenen Monome in drei Variablen ist $\binom{3+2}{2} = 10$ für Grad 3 und $\binom{4+2}{2} = 15$ für Grad 4.

**hergeleitet (Prosa)** — **Parameterableitung $a_i' = c_i$, $a_0' = 0$ und Euler-Identität:** Über jedem Körper $k$ (auch in Charakteristik 2 oder 3) existiert auf $F = k(z)$ die eindeutige $k$-Derivation $D = d/dz$ mit $D(z) = 1$ (`exists_parameter_derivation k` in `SlopeGrowth.lean:65,92`). Aus $a_i(t) = (A_{it} + z B_{it}) / (A_{0t} + z B_{0t})$ und $b_i(t) = B_{it} / (A_{0t} + z B_{0t})$ mit $A_{it}, B_{it} \in k$ folgt nach der Quotientenregel (wie in `alpha_derivative`, `SlopeGrowth.lean:33–44`) für alle $i \in \{0, 1, 2\}$ und alle $t$ ohne Charakteristikannahme $D(a_i(t)) = b_i(t) - a_i(t) b_0(t) = c_i(t)$, insbesondere $a_0(t) = 1$ und $D(a_0(t)) = 0 = c_0(t)$. Sei nun $f(X_0, X_1, X_2) = \sum_{|\alpha| = d} f_\alpha X^\alpha \in F[X_0, X_1, X_2]$ homogen vom Grad $d \in \{3, 4\}$ mit $f(a)h = 0$, und setze $j_i := (\partial_i f)(a)h$ für $i = 0, 1, 2$ (hier wird $d$ statt dem doppelt belegten $j$ der Vorlage geschrieben). Da $\partial_i f$ homogen vom Grad $d - 1$ ist, liegt $j_i$ in $hP_{d-1} \subseteq J$. Die formale Euler-Identität $\sum_{i=0}^2 X_i (\partial_i f)(X) = d \cdot f(X)$ gilt in $F[X_0, X_1, X_2]$ über jedem Körper (für jedes Monom $X^\alpha$ mit $\alpha_0 + \alpha_1 + \alpha_2 = d$ ergibt die Summe der Exponenten genau $d$ als Ringelement von $F$). Auswertung bei $a$ und Multiplikation mit $h$ liefert $\sum_{i=0}^2 a_i j_i = d \cdot f(a)h = 0$, auch wenn $d = 0$ in $F$ gilt. Also ist $j = (j_0, j_1, j_2) \in J^3_0$.

**hergeleitet (Prosa)** — **Warum $\Theta(j) = \sum_i c_i j_i = -\dot f(a) h \in K'$ gilt:** Nach Definition (`K327Defs.lean:184`) ist $\Theta(j) = \sum_{i=0}^2 b_i j_i$. Mit $b_i = c_i + a_i b_0$ (und $c_0 = 0$) ergibt sich $\Theta(j) = \sum_{i=0}^2 c_i j_i + b_0 \sum_{i=0}^2 a_i j_i = \sum_{i=0}^2 c_i j_i$, da $\sum_{i=0}^2 a_i j_i = 0$ ist. Koordinatenweise am Index $t$: Ist $h(t) = 0$, so verschwinden sowohl $\sum_i c_i(t) j_i(t)$ als auch $-\dot f(a(t)) h(t)$ trivialerweise. Ist $h(t) \ne 0$, so erzwingt $f(a(t)) h(t) = 0$ im Körper $F$ die skalare Gleichung $f(a(t)) = 0$. Anwendung der $k$-Derivation $D$ auf $\sum_{|\alpha|=d} f_\alpha a(t)^\alpha = 0$ mittels Produktregel (die für jede Potenz $D(x^n) = n x^{n-1} D(x)$ in jeder Charakteristik gilt) liefert
$$0 = D\big(f(a(t))\big) = \sum_{|\alpha|=d} D(f_\alpha)\, a(t)^\alpha + \sum_{i=0}^2 (\partial_i f)(a(t))\, D(a_i(t)) = \dot f(a(t)) + \sum_{i=0}^2 c_i(t)\, (\partial_i f)(a(t)).$$
Multiplikation mit $h(t)$ ergibt für jedes $t$ exakt $\sum_{i=0}^2 c_i(t) j_i(t) = -\dot f(a(t)) h(t)$, also $\Theta(j) = -\dot f(a) h$. Entscheidend für $\Theta(j) \in K'$ ist, dass $\dot f(X) = \sum_{|\alpha|=d} D(f_\alpha) X^\alpha$ erneut ein homogenes Polynom vom Grad $d$ in $F[X_0, X_1, X_2]$ ist (unabhängig davon, ob $D(f_\alpha) = 0$ in positiver Charakteristik etwa für $f_\alpha \in k(z^p)$ eintritt — ein Verschwinden von $\dot f$ schadet nicht, weil $0 \in K'$ erst recht gilt). Daher liegt $-\dot f(a) h$ in $hP_d \subseteq S \subseteq K'$. Wegen $j \in J^3_0$ liegt $\Theta(j)$ zugleich in $Z = \Theta(J^3_0)$. Aus $Z \cap K' = 0$ und der Injektivität von $\Theta$ auf $J^3_0$ (`decomp_gen` unter `Scaled`) folgt $\Theta(j) = 0$ und somit $j_0 = j_1 = j_2 = 0$.

**hergeleitet (Prosa)** — **Übergang von $(\partial_i f)(a) h = 0$ zu $f = 0$:** Bei Grad $d = 3$ ($0 \ne h \in V_0 \subseteq H$) sind die $\partial_i f$ homogen vom Grad 2; K35b (`degree_two_independent`, charakteristikfrei) erzwingt $\partial_0 f = \partial_1 f = \partial_2 f = 0$ als formale Polynome in $F[X_0, X_1, X_2]$. Bei Grad $d = 4$ ($0 \ne h \in I \subseteq V_0$) sind die $\partial_i f$ homogen vom Grad 3; die gerade erhaltene kubische Unabhängigkeit erzwingt ebenso $\partial_0 f = \partial_1 f = \partial_2 f = 0$. Für ein Monom $X_0^{\alpha_0} X_1^{\alpha_1} X_2^{\alpha_2}$ mit Koeffizient $f_\alpha$ bedeutet dies $\alpha_0 f_\alpha = \alpha_1 f_\alpha = \alpha_2 f_\alpha = 0$ in $F$. Die vollständige Prüfung aller Exponententripel zeigt:
Bei $d = 3$ haben $(2,1,0)$ (und Permutationen) sowie $(1,1,1)$ mindestens einen Exponenten $1$, was $f_\alpha = 0$ in jeder Charakteristik erzwingt; nur $(3,0,0), (0,3,0), (0,0,3)$ haben ausschließlich durch 3 teilbare Exponenten. In Charakteristik $\ne 3$ folgt $f = 0$; in Charakteristik 3 bleiben exakt die drei reinen Kuben $X_0^3, X_1^3, X_2^3$.
Bei $d = 4$ haben $(3,1,0)$ und $(2,1,1)$ (samt Permutationen) einen Exponenten $1$, sodass $f_\alpha = 0$ in jeder Charakteristik folgt; nur $(4,0,0), (0,4,0), (0,0,4)$ und $(2,2,0), (2,0,2), (0,2,2)$ haben ausschließlich gerade Exponenten. Da $2$ der einzige Primteiler von $4$ ist, folgt in jeder Charakteristik $\ne 2$ (insbesondere auch in Charakteristik 3, da $2, 4 \not\equiv 0 \pmod 3$) sofort $f = 0$; in Charakteristik 2 bleiben exakt die sechs Monome mit geraden Exponenten, also die Quadrate der sechs quadratischen Monome $X_0^2, X_0 X_1, X_0 X_2, X_1^2, X_1 X_2, X_2^2$.

**hergeleitet (Prosa)** — **Frobenius-Minor in Charakteristik 3 (Grad 3) und 2 (Grad 4) ohne Perfektheitsannahme:** Sei $S_h = \{t : h_t \ne 0\}$ der Träger von $h$. Für $d = 3$, $\operatorname{char} F = 3$ (bzw. $d = 4$, $\operatorname{char} F = 2$) sei $A$ die $|S_h| \times 3$-Matrix mit Zeilen $(1, a_1(t), a_2(t))$ (bzw. die $|S_h| \times 6$-Matrix mit Zeilen $(1, a_1(t), a_2(t), a_1(t)^2, a_1(t) a_2(t), a_2(t)^2)$) für $t \in S_h$. Eine nichttriviale Spaltenrelation $A v = 0$ liefert nach zeilenweiser Multiplikation mit $h_t$ eine nichttriviale lineare (bzw. quadratische) Polynomrelation auf allen Indizes $t$ (für $t \notin S_h$ ist $h_t = 0$), im Widerspruch zu K35a (bzw. K35b). Also hat $A$ vollen Spaltenrang $3$ (bzw. $6$) und besitzt eine invertierbare $3 \times 3$-Untermatrix (bzw. $6 \times 6$-Untermatrix) $P$ mit $\det(P) \ne 0$. In Charakteristik $p \in \{3, 2\}$ ist der Frobenius-Endomorphismus $\Phi_p : F \to F$, $x \mapsto x^p$ ein Ringhomomorphismus (die Surjektivität bzw. Perfektheit von $F = k(z)$ wird nicht gebraucht; tatsächlich ist $k(z)$ für $\operatorname{char} k = p$ unvollkommen, da $z \notin k(z)^p$). Da die Determinante ein ganzzahliges Polynom in den Matrixeinträgen ist, gilt für die eintragsweise potenzierte Matrix $P^{(p)} = (\Phi_p(P_{ij}))$ exakt $\det(P^{(p)}) = \Phi_p(\det(P)) = (\det P)^p \ne 0$, weil $F$ ein Körper und damit nullteilerfrei ist. Die Gleichung $f(a(t)) h_t = 0$ auf $S_h$ dividiert durch $h_t \ne 0$ lautet gerade $P^{(3)} c = 0$ (bzw. $P^{(2)} c = 0$) für den Koeffizientenvektor $c$ der verbleibenden 3 (bzw. 6) Monome; wegen $\det(P^{(p)}) \ne 0$ folgt $c = 0$, also $f = 0$. (Alternativ kann die Division durch $h_t$ wie in `square_columns_independent`, `SlopeGrowthTwo.lean:51–77`, vermieden werden, indem $f(a(t)) h_t = 0$ mit $h_t^{p-1}$ multipliziert wird; beide Wege sind gleichwertig und exakt.)

## 3. Prüfung von (11) und (12): Schnittschranken und $\dim H \ge 8$ bzw. $\ge 9$

**hergeleitet (Prosa)** — **Urteil: trägt.** Beide Ausschlüsse hängen ausschließlich von $(n, s, v)$, (7), K35a, K35b und dem kubischen Teil von (10) ab (die quartische Unabhängigkeit $\dim hP_4 = 15$ wird weder in (11) noch in (12) benutzt). Sie gelten in jeder Charakteristik im bewegten Rahmen.

**hergeleitet (Prosa)** — **Nachrechnung von (11) für A15 und A16 mit $(n, s, v) = (7, 4, 3)$:** Wegen $n = 7 \ge 2$ liefert (7) die Untergrenze $w \ge 7 + 3 - 9 = 1$, es gibt also $0 \ne h \in I$. Nach Definition von $I$ liegt $hP_1$ in $V_0$ (Dimension 3 nach K35a) und $hP_2 = (hP_1)P_1 \subseteq V_0 P_1 \subseteq H$ (Dimension 6 nach K35b). Da $\dim V_0 = s = 4 > 3 = \dim hP_1$, existiert $h' \in V_0 \setminus hP_1$; insbesondere ist $h' \ne 0$, $h'P_1 \subseteq H$ und $\dim h'P_1 = 3$ (K35a). Angenommen, $\dim(h'P_1 \cap hP_2) \ge 2$. Dann gibt es zwei linear unabhängige Vektoren $u_1, u_2 \in h'P_1 \cap hP_2$, also lineare Formen $l_1, l_2$ und quadratische Formen $Q_1, Q_2$ mit $u_i = l_i(a) h' = Q_i(a) h$. Aus der Unabhängigkeit von $u_1, u_2$ folgt unmittelbar, dass $l_1, l_2 \in F[X_0, X_1, X_2]_1$ linear unabhängig über $F$ sind. Koordinatenweise Kreuzmultiplikation ergibt $(l_2 Q_1 - l_1 Q_2)(a) h = l_2(a) l_1(a) h' - l_1(a) l_2(a) h' = 0$. Da $l_2 Q_1 - l_1 Q_2$ homogen vom Grad 3 ist und $0 \ne h \in I \subseteq V_0$, liefert (10) die Polynomidentität $l_2 Q_1 = l_1 Q_2$ in $F[X_0, X_1, X_2]$. Weil $F[X_0, X_1, X_2]$ über jedem Körper faktoriell ist und nichtproportionale Linearformen nicht-assoziierte Primelemente und daher teilerfremd sind, folgt $l_1 \mid Q_1$, also $Q_1 = l_1 L$ für eine homogene Linearform $L$, und nach Kürzen von $l_1 \ne 0$ auch $Q_2 = l_2 L$. Einsetzen in $l_1(a) h' = Q_1(a) h$ gibt $l_1(a)(h' - L(a) h) = 0$. Da $h' \in V_0$ und $L(a) h \in hP_1 \subseteq V_0$, liegt $h' - L(a) h$ in $V_0 \subseteq J$; mit $l_1 \ne 0$ erzwingt K35a die Gleichheit $h' = L(a) h \in hP_1$, Widerspruch. Somit ist $\dim(h'P_1 \cap hP_2) \le 1$, und Grassmann ergibt $\dim H \ge \dim(hP_2 + h'P_1) = 6 + 3 - \dim(h'P_1 \cap hP_2) \ge 8 > 7$.

**hergeleitet (Prosa)** — **Nachrechnung von (12) für B16 mit $(n, s, v) = (8, 5, 3)$:** Wegen $n = 8 \ge 2$ liefert (7) die Untergrenze $w \ge 8 + 3 - 9 = 2$ (zusammen mit $s \ge w + 3$ sogar exakt $w = 2$). Wähle linear unabhängige $h, h' \in I$. Beide dreidimensionalen Räume $hP_1, h'P_1$ liegen in $V_0$ ($\dim V_0 = 5$), schneiden sich also nach Grassmann mindestens eindimensional ($\ge 3 + 3 - 5 = 1$). Wähle $0 \ne u = l(a) h = l'(a) h'$ mit linearen Formen $l, l' \ne 0$. Wären $l, l'$ proportional ($l' = \lambda l$), so wäre $l(a)(h - \lambda h') = 0$ mit $0 \ne h - \lambda h' \in I \subseteq J$, im Widerspruch zu K35a. Also sind $l, l'$ linear unabhängig und im faktoriellen Ring $F[X_0, X_1, X_2]$ teilerfremd. Für jedes $v = Q(a) h = Q'(a) h' \in hP_2 \cap h'P_2$ mit quadratischen Formen $Q, Q'$ liefert Kreuzmultiplikation mit $l'(a)$ die kubische Relation $(l' Q - l Q')(a) h = 0$, also nach (10) die Polynomidentität $l' Q = l Q'$. Faktorielle Teilbarkeit gibt $Q = l L$ und $Q' = l' L$ für eine lineare Form $L$ (auch im Fall $Q = 0$ mit $L = 0$). Somit gilt $hP_2 \cap h'P_2 \subseteq (l(a) h) P_1$, was Dimension $\le 3$ hat (tatsächlich genau 3). Da $hP_2, h'P_2 \subseteq H$ jeweils Dimension 6 haben (K35b), folgt $\dim H \ge \dim(hP_2 + h'P_2) \ge 6 + 6 - 3 = 9 > 8$.

## 4. Prüfung von (13)–(16): Koszul-Repräsentanten und neue Kernabrechnung

**hergeleitet (Prosa)** — **Urteil: trägt.** Bemerkenswerter Befund: Die gesamte Kette (13)–(16) benötigt weder den bewegten Rahmen noch eine gute Richtung noch eine Annahme an die Charakteristik; sie trägt bereits für jedes skalierte Verfahren (`Scaled`) über einem beliebigen Körper $K$.

**hergeleitet (Prosa)** — **Wohldefiniertheit von $\psi_J$ und Identität (13):** Weil die Vektoren $q_1, \dots, q_m$ linear unabhängig sind (`S8.qVec_linearIndependent`), ist $\pi : J \to V$ als lineare Abbildung `piJ` (`lean/YangBounds/Fam3K3.lean:65`) auf ganz $J$ wohldefiniert, und damit auch $\psi_J(j) = (\pi(j) + b_0 j)|_\Omega : J \to F^\Omega$ (einschränkend auf $H$ gleich $\psi$). Für $h \in H$ liegt $a_i h$ in $J$ ($i = 1, 2$), und aus der Definition $u_i(h) = \pi(a_i h) - a_i \pi(h) + c_i h$ folgt $\pi(a_i h) + b_0 a_i h = a_i(\pi(h) + b_0 h) + u_i(h) - c_i h$. Restriktion auf $\Omega$ liefert exakt (13): $\psi_J(a_i h) = a_i \psi(h) + u_i(h)|_\Omega - c_i h$, da $c_i$ unter `Scaled` außerhalb von $\Omega$ verschwindet (`cVec_zero_off_Om`, `SlopeRestProfiles.lean:71–79`). Für $h \in E = \ker(\psi|_H)$ vereinfacht sich dies zu $\psi_J(h) = 0$ und $\psi_J(a_i h) = u_i(h)|_\Omega - c_i h$.

**hergeleitet (Prosa)** — **Syzygie (14) und Raum $M$:** Für $x = (x_0, \dots, x_5) \in K_2(E) \subseteq E^6$ gilt $x_0, \dots, x_5 \in E \subseteq H$, also liegen alle drei Komponenten von $j(x) = (x_0 + a_1 x_1 + a_2 x_2,\ a_1 x_3 + a_2 x_4,\ a_2 x_5)$ in $J$, und $j_0(x) + a_1 j_1(x) + a_2 j_2(x) = x_0 + a_1 x_1 + a_2 x_2 + a_1^2 x_3 + a_1 a_2 x_4 + a_2^2 x_5 = 0$. Also ist $j : K_2(E) \to J^3_0$ eine wohldefinierte lineare Abbildung. Der Unterraum $K_2^\Delta(E) := \{x \in K_2(E) : j(x) \in \Delta(H^3)\}$ ist der Kern der Verknüpfung $K_2(E) \to J^3_0 \to J^3_0 / \Delta(H^3)$; da $\dim(J^3_0 / \Delta(H^3)) = \rho - (3n - s) = h^*$, gilt $\dim K_2^\Delta(E) \ge \dim K_2(E) - h^*$. Auf dem linearen Raum $M = \{(x, f, g, k) \in K_2(E) \times H^3 : \Delta(f, g, k) = j(x)\}$ ist die Projektion $(x, f, g, k) \mapsto x$ surjektiv auf $K_2^\Delta(E)$ mit Kern $\{0\} \times \ker(\Delta|_{H^3}) \cong V_0$ der Dimension $s$. Folglich gilt $\dim M = \dim K_2^\Delta(E) + s \ge \dim K_2(E) - h^* + s$ (als Ganzzahl-Ungleichung stets gültig, auch falls $\dim K_2(E) < h^*$).

**hergeleitet (Prosa)** — **Übergang auf $M_0$ und exakte Vorzeichenprüfung von (15):** Die lineare Abbildung $\Psi : M \to \mathcal{B}^3$, $(x, f, g, k) \mapsto (\psi(f), \psi(g), \psi(k))$ hat Rang höchstens $3B$. Ihr Kern $M_0 = \{(x, f, g, k) \in M : f, g, k \in E\}$ erfüllt also $\dim M_0 \ge \dim M - 3B \ge \dim K_2(E) - h^* + s - 3B$. Für $(x, f, g, k) \in M_0$ liegen alle neun Vektoren $x_0, \dots, x_5, f, g, k$ in $E$. Anwendung von $\psi_J$ auf die drei Komponenten von $\Delta(f, g, k) = j(x)$ ergibt mit $\psi_J(h) = 0$ und $\psi_J(a_i h) = u_i(h)|_\Omega - c_i h$ für $h \in E$:
Erstens: $\psi_J(a_1 f + a_2 g) = \psi_J(x_0 + a_1 x_1 + a_2 x_2) \iff u_1(f)|_\Omega - c_1 f + u_2(g)|_\Omega - c_2 g = u_1(x_1)|_\Omega - c_1 x_1 + u_2(x_2)|_\Omega - c_2 x_2 \iff c_1(x_1 - f) + c_2(x_2 - g) = (u_1(x_1) + u_2(x_2) - u_1(f) - u_2(g))|_\Omega$.
Zweitens: $\psi_J(-f + a_2 k) = \psi_J(a_1 x_3 + a_2 x_4) \iff u_2(k)|_\Omega - c_2 k = u_1(x_3)|_\Omega - c_1 x_3 + u_2(x_4)|_\Omega - c_2 x_4 \iff c_1 x_3 + c_2(x_4 - k) = (u_1(x_3) + u_2(x_4) - u_2(k))|_\Omega$.
Drittens: $\psi_J(-g - a_1 k) = \psi_J(a_2 x_5) \iff -u_1(k)|_\Omega + c_1 k = u_2(x_5)|_\Omega - c_2 x_5 \iff c_1 k + c_2 x_5 = (u_2(x_5) + u_1(k))|_\Omega$.
Alle drei Zeilen und sämtliche Vorzeichen in (15) stimmen exakt.

**hergeleitet (Prosa)** — **Zielraum, Injektivität und Abrechnung (16):** Für jedes $(x, f, g, k) \in M_0$ liegt jede rechte Seite von (15) in $EE|_\Omega$ (da $EE = u_1(E) + u_2(E)$ und alle Argumente in $E$ liegen) und zugleich wegen der linken Seite in $Z_E = c_1 E + c_2 E \subseteq Z_H = c_1 H + c_2 H$. Die lineare Abbildung $\Phi : M_0 \to ((EE|_\Omega) \cap Z_H)^3$, gegeben durch die drei Seiten von (15), ist also wohldefiniert (mit $\dim((EE|_\Omega) \cap Z_H)^3 = 3\eta$). Sei $\Phi(x, f, g, k) = (0, 0, 0)$. Da $(h_1, h_2) \mapsto c_1 h_1 + c_2 h_2$ auf $H^2$ unter `Scaled` über jedem Körper injektiv ist (`c_comb_injective`, `SlopeFiberK52.lean:299–320`), liefert die dritte Gleichung $k = x_5 = 0$, danach die zweite $x_3 = x_4 = 0$, danach die erste $x_1 = f$ und $x_2 = g$. Einsetzen in $\Delta(f, g, 0) = j(x)$ ergibt aus Zeile 3 sofort $-g = 0$, aus Zeile 2 sofort $-f = 0$ (damit auch $x_1 = x_2 = 0$) und aus Zeile 1 schließlich $0 = x_0$. Also ist $(x, f, g, k) = 0$ und $\Phi$ injektiv. Es folgt $\dim K_2(E) - h^* + s - 3B \le \dim M_0 \le 3\eta$, also $\dim K_2(E) \le h^* + 3B + 3\eta - s$. Wegen $\dim E = n - B$ und $\operatorname{im}(\operatorname{ev}_2 : E^6 \to HP_2) \subseteq HP_2$ liefert die Dimensionsformel unmittelbar die zweite Ungleichung von (16): $6(n - B) \le \dim HP_2 + h^* + 3B + 3\eta - s$. Auch die Zusatzbemerkung trägt: Gilt $EE \subseteq U = K' \cap F^\Omega$, so folgt $EE|_\Omega = EE \subseteq K'$, und wegen $Z_H \subseteq Z$ (`c_comb_mem_Z`) und $Z \cap K' = 0$ gilt $(EE|_\Omega) \cap Z_H = 0$, also $\eta = 0$. (Plausibilitätsprobe zum negativen Term $-s$: Schon für $x = 0$ zeigt $(0, a_2 v, -a_1 v, v) \in M$ für $v \in V_0$, dass $s \le 3B + \eta \le h^* + 3B + 3\eta$ stets erfüllt ist.)

## 5. Prüfung von (17): Ausschluss von D16 = $(6, 0, 0, 0, 0, 6, 0)$

**hergeleitet (Prosa)** — **Urteil: trägt.** Für $m = 16$, $r = 78$ gilt $x = 5 \cdot 78 - 24 \cdot 16 = 6$, und das Profil D16 = $(v, g, d, e, h^*, n, s) = (6, 0, 0, 0, 0, 6, 0)$ erfüllt DIM1 ($6 = 6$) und DIM2 ($0 = 48 - 48$).

**hergeleitet (Prosa)** — **Nullsetzen der Fehlerbudgets bei $d = 0$ mit FE:** Im bewegten Rahmen (`Moves alg M`, `Scaled M`, `FiberProp M`) liefern die charakteristikfreien Sätze `zero_d_brentU` und `zero_d_brentQ` (`SlopeHasse.lean:480–486`) das Verschwinden beider Brent-Fehlerabbildungen. Da $F = k(z)$ stets unendlich ist, existiert eine gute Richtung (`exists_good_direction`), und `zero_brent_quadratic_budgets` (`SlopeFiberK52.lean:202–215`) liefert $B = b_E = 0$ und $EE = 0$ (sowie `zero_d_s_eq_zero` unabhängig $s = 0$). Aus $B = 0$ folgt $E = \ker(\psi|_H) = H$; aus $EE = 0$ folgt $\eta = 0$.

**hergeleitet (Prosa)** — **Widerspruch (17):** Einsetzen von $B = 0$, $\eta = 0$, $h^* = 0$ und $s = 0$ in (16) liefert $\dim K_2(H) \le 0$, also $K_2(H) = 0$ und $6n \le \dim HP_2$. Nach `HP2_le_S` (`SlopeFiberK52.lean:218–245`) gilt $HP_2 \subseteq S$, und nach `decomp_finrank_Kprime` (`K327Decomp.lean:111`) mit $g = \dim K' - \dim S$ gilt $\dim S = r - 3m - g$. Für D16 ergibt sich $36 = 6 \cdot 6 \le \dim HP_2 \le 78 - 48 - 0 = 30$, ein Widerspruch über jedem Körper. Auch die allgemeine Bemerkung am Ende von §2.2 stimmt: Bei $d = 0$ mit FE und beliebigem $h^*$ vereinfacht sich (16) wegen $B = s = \eta = 0$ exakt zu $6n \le \dim HP_2 + h^*$.

## 6. Offene Punkte (außerhalb des Auftrags)

**offen** — Nicht Gegenstand dieser Gegenlesung waren §2.3 (ergänzende Diagonalschranke (18)), §3–§5 (Raumstruktur und Zweigfilter für das verbleibende Restprofil C16 = $(4, 0, 1, 0, 0, 7, 3)$, insbesondere das Normalformlemma §4.3) sowie eine Lean-Formalisierung der hier bestätigten Bausteine (7)–(17).

## Anhang: Exakte Python-Kontrollrechnung und Ausgabe

**hergeleitet (Prosa)** — Das folgende eigenständige Python-Skript (nur Standardbibliothek, keine externen Pakete) prüft alle fünf Abschnitte exakt über $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$, $\mathbb{Q}$ sowie über den unvollkommenen rationalen Funktionenkörpern $\mathbb{F}_2(z)$, $\mathbb{F}_3(z)$, $\mathbb{F}_5(z)$ und $\mathbb{Q}(z)$. Zusätzlich wurde in einem separaten Scratch-Lauf ein echtes, in den bewegten Rahmen geschertes $\langle 3, 2, 2 \rangle$-Verfahren (Rang 11 über $\mathbb{F}_3(z), \mathbb{Q}(z)$ bzw. Rang 14 mit Rang-2-$\alpha_t$ über $\mathbb{F}_2(z)$) gegen (13) und (16) geprüft (ebenfalls ohne Fehler).

```python
from fractions import Fraction
from itertools import product

# --- Exakte Körper F_p, Q und K(z) ---
class Fp:
    __slots__ = ("v", "p")
    def __init__(self, v, p): self.v, self.p = v % p, p
    def __add__(self, o): return Fp(self.v + o.v, self.p)
    def __sub__(self, o): return Fp(self.v - o.v, self.p)
    def __neg__(self): return Fp(-self.v, self.p)
    def __mul__(self, o): return Fp(self.v * o.v, self.p)
    def __truediv__(self, o): return Fp(self.v * pow(o.v, self.p - 2, self.p), self.p)
    def __pow__(self, e): return Fp(pow(self.v, e, self.p), self.p)
    def __eq__(self, o): return self.p == o.p and self.v == o.v
    def __bool__(self): return self.v != 0

class Field:
    def __init__(self, name, zero, one, coerce):
        self.name, self.zero, self.one, self.coerce = name, zero, one, coerce

def fp_field(p): return Field(f"F_{p}", Fp(0, p), Fp(1, p), lambda x: x if isinstance(x, Fp) else Fp(int(x), p))
Q = Field("Q", Fraction(0), Fraction(1), lambda x: x if isinstance(x, Fraction) else Fraction(x))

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
def p_der(a, F): return p_trim([F.coerce(i) * a[i] for i in range(1, len(a))])

class RF:
    __slots__ = ("n", "d", "F")
    def __init__(self, n, d, F):
        self.F, n, d = F, p_trim(n), p_trim(d)
        if not n: self.n, self.d = [], [F.one]
        else:
            g = p_gcd(n, d, F)
            if len(g) > 1: n, d = p_divmod(n, g, F)[0], p_divmod(d, g, F)[0]
            inv = F.one / d[-1]
            self.n, self.d = [c * inv for c in n], [c * inv for c in d]
    def __add__(self, o): return RF(p_add(p_mul(self.n, o.d, self.F), p_mul(o.n, self.d, self.F), self.F), p_mul(self.d, o.d, self.F), self.F)
    def __sub__(self, o): return RF(p_sub(p_mul(self.n, o.d, self.F), p_mul(o.n, self.d, self.F), self.F), p_mul(self.d, o.d, self.F), self.F)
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
    def __bool__(self): return bool(self.n)
    def der(self):
        return RF(p_sub(p_mul(p_der(self.n, self.F), self.d, self.F), p_mul(self.n, p_der(self.d, self.F), self.F), self.F),
                  p_mul(self.d, self.d, self.F), self.F)

def rf_field(F):
    return Field(f"{F.name}(z)", RF([], [F.one], F), RF([F.one], [F.one], F),
                 lambda x: x if isinstance(x, RF) else RF([F.coerce(x)], [F.one], F))

# --- Lineare Algebra ---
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
def basis(vs, F):
    R, p = rref(vs, F)
    return R[:len(p)]
def null(M, nc, F):
    R, pivs = rref(M, F)
    ps, out = set(pivs), []
    for fc in [c for c in range(nc) if c not in ps]:
        v = [F.zero] * nc; v[fc] = F.one
        for ri, pc in enumerate(pivs): v[pc] = -R[ri][fc]
        out.append(v)
    return out
def det(M, F):
    A, n, s, d = [list(r) for r in M], len(M), F.one, F.one
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c]), None)
        if p is None: return F.zero
        if p != c: A[c], A[p], s = A[p], A[c], -s
        d = d * A[c][c]; inv = F.one / A[c][c]
        for i in range(c + 1, n):
            if A[i][c]:
                f = A[i][c] * inv
                for j in range(c, n): A[i][j] = A[i][j] - f * A[c][j]
    return s * d
def subP1(B, a1, a2, F):
    return basis(list(B) + [[a1[t]*v[t] for t in range(len(a1))] for v in B]
                 + [[a2[t]*v[t] for t in range(len(a1))] for v in B], F)
def inner(B, a1, a2, F):
    if not B: return []
    r, k = len(a1), len(B)
    ann = null(B, r, F)
    if not ann: return list(B)
    eqs = [[sum((w[t]*a[t]*B[i][t] for t in range(r)), F.zero) for i in range(k)]
           for a in (a1, a2) for w in ann]
    return basis([[sum((c[i]*B[i][t] for i in range(k)), F.zero) for t in range(r)]
                  for c in null(eqs, k, F)], F)

# --- 0. Kontrolle (7)-(8): ker(Delta|V0^3)=I, dim HP1 <= 3v+w, dim HP2 = 3*dim HP1 - rho (h*=0) ---
print("[0] (7)-(8) Koszul-Kern auf V0^3, dim HP1 <= 3v+w und Gleichheit (8) bei h*=0:")
for F in [fp_field(2), fp_field(3), Q]:
    r = 12
    a1 = [F.coerce(i % 2 if F.name == "F_2" else i + 1) for i in range(r)]
    a2 = [F.coerce((i // 2) % 2 if F.name == "F_2" else i * i + 1) for i in range(r)]
    h0 = [F.one] * r
    J = subP1(subP1([h0], a1, a2, F), a1, a2, F)  # J = h0 P_2
    H = inner(J, a1, a2, F); V0 = inner(H, a1, a2, F); I = inner(V0, a1, a2, F)
    S = subP1(J, a1, a2, F); HP1 = subP1(H, a1, a2, F); HP2 = subP1(HP1, a1, a2, F)
    n, s, w = len(H), len(V0), len(I); v = n - s
    rho = 3 * len(J) - len(S); hstar = rho - (3 * n - s)
    M_V0 = []
    for t in range(r):
        M_V0.append([a1[t]*b[t] for b in V0] + [a2[t]*b[t] for b in V0] + [F.zero]*s)
        M_V0.append([-b[t] for b in V0] + [F.zero]*s + [a2[t]*b[t] for b in V0])
        M_V0.append([F.zero]*s + [-b[t] for b in V0] + [-a1[t]*b[t] for b in V0])
    kV0 = len(null(M_V0, 3 * s, F))
    assert kV0 == w and len(HP1) <= 3 * v + w and len(HP2) <= 6 * v + w
    assert (hstar != 0) or (len(HP2) == 3 * len(HP1) - rho)
    print(f"  {F.name}: (n,s,v,w)=({n},{s},{v},{w}), ker(Delta|V0^3)={kV0}==w, h*={hstar}, "
          f"dimHP1={len(HP1)}<={3*v+w}, dimHP2={len(HP2)}, 3*dimHP1-rho={3*len(HP1)-rho} -> OK")

# --- 1. Kontrolle (9)-(10): Ableitung, Euler, Monome, Frobenius-Minor über F_2(z), F_3(z), Q(z) ---
print("[1] (9)-(10) Ableitung a_i'=c_i, Euler, Theta(j)=-fdot(a)h:")
for base in [fp_field(2), fp_field(3), fp_field(5), Q]:
    Kz = rf_field(base); z = RF([base.zero, base.one], [base.one], base)
    A = [base.coerce(1), base.coerce(2), base.coerce(1)]
    B = [base.coerce(1), base.coerce(1), base.coerce(2)]
    den = Kz.coerce(A[0]) + z * Kz.coerce(B[0])
    a = [(Kz.coerce(A[i]) + z * Kz.coerce(B[i])) / den for i in range(3)]
    b = [Kz.coerce(B[i]) / den for i in range(3)]
    c = [b[i] - a[i] * b[0] for i in range(3)]
    assert all(a[i].der() == c[i] for i in range(3)) and a[0] == Kz.one and c[0] == Kz.zero
    for deg in (3, 4):
        mons = [(e0, e1, deg - e0 - e1) for e0 in range(deg + 1) for e1 in range(deg + 1 - e0)]
        cfs = {m: RF([base.coerce(i + 1), base.coerce(i + 2)], [base.one, base.coerce((i % 2) + 1)], base)
               for i, m in enumerate(mons)}
        ev = lambda d: sum((cf * (a[0]**m[0]) * (a[1]**m[1]) * (a[2]**m[2]) for m, cf in d.items()), Kz.zero)
        cfs[(deg, 0, 0)] = cfs[(deg, 0, 0)] - ev(cfs)
        assert ev(cfs) == Kz.zero
        parts = [{}, {}, {}]
        for (e0, e1, e2), cf in cfs.items():
            if e0: parts[0][(e0-1, e1, e2)] = Kz.coerce(e0) * cf
            if e1: parts[1][(e0, e1-1, e2)] = Kz.coerce(e1) * cf
            if e2: parts[2][(e0, e1, e2-1)] = Kz.coerce(e2) * cf
        fdot = {m: cf.der() for m, cf in cfs.items()}
        h = z + Kz.one
        j = [ev(parts[i]) * h for i in range(3)]
        assert sum((a[i] * j[i] for i in range(3)), Kz.zero) == Kz.zero
        assert sum((b[i] * j[i] for i in range(3)), Kz.zero) == sum((c[i] * j[i] for i in range(3)), Kz.zero) == -ev(fdot) * h
    print(f"  {Kz.name}: OK (deg 3 und deg 4)")

print("[2] (10) Verbleibende Monome bei d_0 f = d_1 f = d_2 f = 0:")
for deg in (3, 4):
    mons = [(e0, e1, deg - e0 - e1) for e0 in range(deg + 1) for e1 in range(deg + 1 - e0)]
    for ch in (0, 2, 3, 5):
        rem = [m for m in mons if all((e == 0 if ch == 0 else e % ch == 0) for e in m)]
        print(f"  deg={deg}, char={ch}: {len(rem)} -> {rem}")

F3 = fp_field(3); F3z = rf_field(F3); z3 = RF([F3.zero, F3.one], [F3.one], F3)
P3 = [[F3z.one, z3, z3*z3], [F3z.one, z3+F3z.one, z3], [F3z.one, F3z.zero, z3+F3z.one]]
d3, d3c = det(P3, F3z), det([[x**3 for x in r] for r in P3], F3z)
assert d3 and d3c == d3**3
F2 = fp_field(2); F2z = rf_field(F2); z2 = RF([F2.zero, F2.one], [F2.one], F2)
pts2 = [(F2z.zero, F2z.zero), (z2, F2z.zero), (F2z.zero, z2), (z2, z2), (z2+F2z.one, z2*z2), (z2*z2, z2+F2z.one)]
P2 = [[F2z.one, u, v, u*u, u*v, v*v] for u, v in pts2]
d2, d2s = det(P2, F2z), det([[x**2 for x in r] for r in P2], F2z)
assert d2 and d2s == d2**2
print("[3] (10) Frobenius-Minoren über unvollkommenen Körpern:")
print(f"  F_3(z) (3x3, Grad 3): det(P)!=0, det(P^(3))==det(P)^3!=0 -> OK")
print(f"  F_2(z) (6x6, Grad 4): det(P)!=0, det(P^(2))==det(P)^2!=0 -> OK")

# --- 2. Kontrolle (11)-(12): dim{(Q,Q') in P_2^2 : l' Q = l Q'} = 3 ---
print("[4] (11)-(12) Kreuzmultiplikations-Kern dim{(Q,Q') : l'Q = lQ'}:")
m1 = [(1,0,0),(0,1,0),(0,0,1)]
m2 = [(e0,e1,2-e0-e1) for e0 in range(3) for e1 in range(3-e0)]
m3 = [(e0,e1,3-e0-e1) for e0 in range(4) for e1 in range(4-e0)]
i3 = {m: i for i, m in enumerate(m3)}
for F in [fp_field(2), fp_field(3), Q]:
    l, lp = [F.one, F.one, F.zero], [F.zero, F.one, F.one]
    M = [[F.zero]*12 for _ in range(10)]
    for j, a in enumerate(m2):
        for k, b in enumerate(m1):
            r = i3[(a[0]+b[0], a[1]+b[1], a[2]+b[2])]
            M[r][j] = M[r][j] + lp[k]; M[r][6+j] = M[r][6+j] - l[k]
    d = len(null(M, 12, F)); assert d == 3
    print(f"  {F.name}: dim = {d} -> OK")

# --- 3. Kontrolle (13)-(16): Gleichungen (15), Injektivität und Schranke (16) ---
print("[5] (13)-(16) Synthetisches Modell mit nichttrivialem K2(E), B, s, eta:")
for F in [fp_field(2), fp_field(3), Q]:
    r = 4
    a1 = [F.coerce(x) for x in ([1,1,0,0] if F.name=="F_2" else [1,1,2,2])]
    a2 = [F.coerce(x) for x in ([0,0,1,1] if F.name=="F_2" else [2,2,1,1])]
    c1 = [F.coerce(x) for x in [1,0,1,0]]
    c2 = [F.coerce(x) for x in [0,1,0,1]]
    H = [[F.coerce(x) for x in [1,1,0,0]], [F.coerce(x) for x in [0,0,1,1]]]
    b0 = [F.coerce(x) for x in [1,0,0,1]]
    pi_im = [[-(b0[t]*H[0][t]) for t in range(r)], [F.coerce(1), F.coerce(0), F.coerce(1), F.coerce(1)]]
    piJ = lambda v: [v[0]*pi_im[0][t] + v[2]*pi_im[1][t] for t in range(r)]
    psi = lambda v: [piJ(v)[t] + b0[t]*v[t] for t in range(r)]
    u = lambda i, h: [piJ([(a1 if i==1 else a2)[t]*h[t] for t in range(r)])[t]
                      - (a1 if i==1 else a2)[t]*piJ(h)[t] + (c1 if i==1 else c2)[t]*h[t] for t in range(r)]
    assert rk([[c1[t]*h[t] for h in H] + [c2[t]*h[t] for h in H] for t in range(r)], F) == 4
    E = [H[0]]; assert all(x == F.zero for x in psi(E[0])) and any(x != F.zero for x in psi(H[1]))
    w6 = [[F.one]*r, a1, a2, [a1[t]*a1[t] for t in range(r)], [a1[t]*a2[t] for t in range(r)], [a2[t]*a2[t] for t in range(r)]]
    K2E = null([[w6[w][t]*E[0][t] for w in range(6)] for t in range(r)], 6, F)
    eqM0 = []
    for t in range(r):
        e = E[0][t]
        eqM0.append([-e, -a1[t]*e, -a2[t]*e, F.zero, F.zero, F.zero, a1[t]*e, a2[t]*e, F.zero])
        eqM0.append([F.zero, F.zero, F.zero, -a1[t]*e, -a2[t]*e, F.zero, -e, F.zero, a2[t]*e])
        eqM0.append([F.zero, F.zero, F.zero, F.zero, F.zero, -a2[t]*e, F.zero, -e, -a1[t]*e])
    M0 = null(eqM0, 9, F)
    imgs = []
    for v in M0:
        xs = [[v[i]*E[0][t] for t in range(r)] for i in range(9)]
        x0, x1, x2, x3, x4, x5, f, g, k = xs
        l1 = [c1[t]*(x1[t]-f[t]) + c2[t]*(x2[t]-g[t]) for t in range(r)]
        r1 = [u(1,x1)[t] + u(2,x2)[t] - u(1,f)[t] - u(2,g)[t] for t in range(r)]
        l2 = [c1[t]*x3[t] + c2[t]*(x4[t]-k[t]) for t in range(r)]
        r2 = [u(1,x3)[t] + u(2,x4)[t] - u(2,k)[t] for t in range(r)]
        l3 = [c1[t]*k[t] + c2[t]*x5[t] for t in range(r)]
        r3 = [u(2,x5)[t] + u(1,k)[t] for t in range(r)]
        assert l1 == r1 and l2 == r2 and l3 == r3
        imgs.append(l1 + l2 + l3)
    EE = [u(1, E[0]), u(2, E[0])]
    ZH = [[c1[t]*h[t] for t in range(r)] for h in H] + [[c2[t]*h[t] for t in range(r)] for h in H]
    eta = rk(EE, F) + rk(ZH, F) - rk(EE + ZH, F)
    assert rk(imgs, F) == len(M0) and len(K2E) <= 0 + 3*1 + 3*eta - 2
    print(f"  {F.name}: (n,s,B,eta)=(2,2,1,{eta}), dimK2(E)={len(K2E)}, dimM0={len(M0)}=rk(Phi), {len(K2E)}<={3+3*eta-2} -> OK")

# --- 4. Kontrolle (17) und vollständige Restprofile für m=15, 16 ---
print("[6] (17) Restprofile m=15 (r=73) und m=16 (r=78):")
for m, r in [(15, 73), (16, 78)]:
    x = 5*r - 24*m
    for v, g, d, e, hs in product(range(x + 1), repeat=5):
        if v + g + 2*d + 2*e + hs != x: continue
        rhs = 3*m - 8*x + 10*g + 15*d + 15*e + 5*hs
        if rhs < 0 or rhs % 5: continue
        s = rhs // 5; n = s + v
        if (s > 0 and v < 2) or (s >= 2 and v < 3) or (d == 0 and s > 0) or s > 3*g + 6*d or n > m: continue
        wlb = max(0, n + 3 - 3*v)
        print(f"  m={m}, r={r}: (v,g,d,e,h*,n,s)={(v,g,d,e,hs,n,s)}, w>={wlb}, 6n={6*n}, dimS={r-3*m-g}")
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe dieses Skripts (Python 3.12, Exitcode 0):

```text
[0] (7)-(8) Koszul-Kern auf V0^3, dim HP1 <= 3v+w und Gleichheit (8) bei h*=0:
  F_2: (n,s,v,w)=(4,4,0,4), ker(Delta|V0^3)=4==w, h*=0, dimHP1=4<=4, dimHP2=4, 3*dimHP1-rho=4 -> OK
  F_3: (n,s,v,w)=(3,3,0,3), ker(Delta|V0^3)=3==w, h*=0, dimHP1=3<=3, dimHP2=3, 3*dimHP1-rho=3 -> OK
  Q: (n,s,v,w)=(3,1,2,0), ker(Delta|V0^3)=0==w, h*=0, dimHP1=5<=6, dimHP2=7, 3*dimHP1-rho=7 -> OK
[1] (9)-(10) Ableitung a_i'=c_i, Euler, Theta(j)=-fdot(a)h:
  F_2(z): OK (deg 3 und deg 4)
  F_3(z): OK (deg 3 und deg 4)
  F_5(z): OK (deg 3 und deg 4)
  Q(z): OK (deg 3 und deg 4)
[2] (10) Verbleibende Monome bei d_0 f = d_1 f = d_2 f = 0:
  deg=3, char=0: 0 -> []
  deg=3, char=2: 0 -> []
  deg=3, char=3: 3 -> [(0, 0, 3), (0, 3, 0), (3, 0, 0)]
  deg=3, char=5: 0 -> []
  deg=4, char=0: 0 -> []
  deg=4, char=2: 6 -> [(0, 0, 4), (0, 2, 2), (0, 4, 0), (2, 0, 2), (2, 2, 0), (4, 0, 0)]
  deg=4, char=3: 0 -> []
  deg=4, char=5: 0 -> []
[3] (10) Frobenius-Minoren über unvollkommenen Körpern:
  F_3(z) (3x3, Grad 3): det(P)!=0, det(P^(3))==det(P)^3!=0 -> OK
  F_2(z) (6x6, Grad 4): det(P)!=0, det(P^(2))==det(P)^2!=0 -> OK
[4] (11)-(12) Kreuzmultiplikations-Kern dim{(Q,Q') : l'Q = lQ'}:
  F_2: dim = 3 -> OK
  F_3: dim = 3 -> OK
  Q: dim = 3 -> OK
[5] (13)-(16) Synthetisches Modell mit nichttrivialem K2(E), B, s, eta:
  F_2: (n,s,B,eta)=(2,2,1,2), dimK2(E)=5, dimM0=6=rk(Phi), 5<=7 -> OK
  F_3: (n,s,B,eta)=(2,2,1,2), dimK2(E)=5, dimM0=6=rk(Phi), 5<=7 -> OK
  Q: (n,s,B,eta)=(2,2,1,2), dimK2(E)=5, dimM0=6=rk(Phi), 5<=7 -> OK
[6] (17) Restprofile m=15 (r=73) und m=16 (r=78):
  m=15, r=73: (v,g,d,e,h*,n,s)=(3, 0, 1, 0, 0, 7, 4), w>=1, 6n=42, dimS=28
  m=16, r=78: (v,g,d,e,h*,n,s)=(3, 0, 1, 0, 1, 7, 4), w>=1, 6n=42, dimS=30
  m=16, r=78: (v,g,d,e,h*,n,s)=(3, 1, 1, 0, 0, 8, 5), w>=2, 6n=48, dimS=29
  m=16, r=78: (v,g,d,e,h*,n,s)=(4, 0, 1, 0, 0, 7, 3), w>=0, 6n=42, dimS=30
  m=16, r=78: (v,g,d,e,h*,n,s)=(6, 0, 0, 0, 0, 6, 0), w>=0, 6n=36, dimS=30
```
