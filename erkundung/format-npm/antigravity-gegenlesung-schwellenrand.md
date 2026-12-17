Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Schwellenrand (Leser 2: Antigravity, Gemini 4 Neon)

| Punkt | Gegenstand | Urteil | Kurzbegründung |
|---|---|---|---|
| 1 | Reduktion, nur L5 (`opus-plus-zwei-ueberall.md` §3 „Gestalt des Rands, analytisch“) | **trägt** | Im gesamten L5-Rand ($p=3, n \ge 7, n \le m < m_0(n,3)$) folgt aus den als gegeben übernommenen Grundlagen S1, S2 und `(K-DG)`/`(K-P+)` lückenlos das Restprofil $(u,q,l,s)=(0,0,d,0)$ mit $2 \le \lceil(2m-d)/(d-1)\rceil \le \delta \le \lfloor d/2\rfloor - 1$. Hinweis zur Darstellung in Opus §3: der Vorab-Nachweis $l < 2d$ (insbesondere der Randfall $d=6$ über `(12+)` + `(10)`) und die Obergrenze $k+l < Q_n - 1$ stehen in der zitierten Grundlage §2.1.3; zudem muss in Schritt 2 logisch zuerst $u=0$ (ohne $\delta \ge 2$), dann $s=0$ und $\delta \ge 2$ aus `(1)`, und erst zuletzt $q=0$ geschlossen werden. |
| 2 | `(Z)`, $H_\eta$ und Verkürzung (`chatgpt-schwellenrand.md` §§2 und 4) | **trägt** | Alle Dimensionszählungen, die lineare Unabhängigkeit der $b-2d$ Koordinaten auf $B(N')$ und damit auf $P$, die Schnittdimension $3d$, die Quantorenreihenfolge (Zielhyperebene $\to$ Koordinaten $\to$ $\eta$ $\to$ $H_\eta$), die Inklusion $\mathcal{A}_{H_\eta}^2 B_\eta \subseteq P \cap \ker \Pi_T$ sowie die Widerspruchsungleichung $\binom{u_*+4}{2} > 6u_* \ge 3d$ und die Zahlenbeispiele $\langle 7,3,7\rangle, \langle 7,3,8\rangle$ sind vollständig schlüssig. |
| 3 | `(Q)` mit `(A)` einschließlich Charakteristik 2 (`chatgpt-schwellenrand.md` §3) | **trägt** | Alle Terme und Vorzeichen der Ableitungsidentität `(A)` stimmen exakt, auch bei $z$-abhängigen Vektoren $x \in H_\eta$ mit $\partial_i x \notin H_\eta$ und $z$-abhängigem $\eta$. Der Übergang $\mu Q(A)=0 \Rightarrow (\partial_i \mu)Q(A)=0$ ohne Differentiation der Koeffizienten von $Q$, der Schluss $T + T^{\mathsf T} = 0$, der Fall $\operatorname{char} K \ne 2$ sowie die Elimination der reinen Quadratsumme in $\operatorname{char} K = 2$ (auch über dem unvollkommenen Körper $F = K(z_1,\dots,z_a)$) sind fehlerfrei. |

---

## 0. Lesestand und Offenlegung

**übernommen (Auftrag und Repo-Stand).** Auftrag: `erkundung/format-npm/auftrag-gegenlesung-schwellenrand.md`, Abschnitt „Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)“. Lesestand ist der Kopf von `main` beim Start: Commit `7c9618a364341ca618d88885c5fe4eef95c76241` (`7c9618a`).

**übernommen (Positivliste / Offenlegung nach `CLAUDE.md` Regel 12).** Gelesen wurden ausschließlich `CLAUDE.md`, `erkundung/format-npm/auftrag-gegenlesung-schwellenrand.md`, `erkundung/format-npm/chatgpt-schwellenrand.md` (SR), aus `erkundung/format-npm/opus-plus-zwei-ueberall.md` nur §3 (Zeilen 86–125) sowie die darin referenzierten Stellen der als gegeben eingestuften Grundlagen: S1 (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, §§3–5), S2 (`erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`, §§1–3) und `erkundung/format-npm/antigravity-stapleton-potential.md` (§2.1). Nicht gelesen wurden der Bericht von Leser 1, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` oder sonstige Dateien. Kein Projektgedächtnis eingeblendet, keine Fremdmodelle, keine Subagenten. Keine Reparatur.

---

## 1. Punkt 1: Reduktion im Schwellenrand L5 (`opus-plus-zwei-ueberall.md` §3)

**übernommen (S1, S2, `antigravity-stapleton-potential.md` §2.1).** Betrachtet wird L5: $p = 3$ ($a = 2$), $n \ge 7$ ($d = n - 1 \ge 6$), $n \le m < m_0(n, 3)$ mit
\[
m_0(n, 3) = \left\lfloor \frac{d + (d-1)(\lfloor d/2 \rfloor - 1)}{2} \right\rfloor + 1,
\]
bei der hypothetischen Zerlegungslänge $r = (n+3)m + d$ (also $e = d$, $b = 2m$). Nach S1 (§6) sind alle kürzeren Längen für $(d, a) = (d, 2)$ mit $d \ge 6, m \ge 7$ ausgeschlossen, sodass die S1-Normalform mit $u = \rho - d \ge 0$, $q = l - \rho \ge 0$, $l = d + u + q \le m + d$, $s = \dim D_R \ge 0$, $k = 2m - s$ vorliegt. Als gegebene Grundlagen stehen insbesondere bereit: `(1)` $d+u \le k \le d+u+(d-1)\delta$, `(2)` $h \ge (d-1)(d+u) + \delta + \frac{d-2}{2}q$, `(10)` $s \ge 2 \Rightarrow k \ge 2d - 1$, `(12+)` $(2d-3)u + 2\delta + (d-3)q \le 3d$, `(Q-out)` $s > 0 \Rightarrow k + l \ge Q_n - 1 = \frac{d(d+3)}{2}$, sowie aus `antigravity-stapleton-potential.md` §2.1.2 die Schlupfschranke `(K-DG-Kette)` $\sigma_w \ge d - l/2$ (gültig für alle $e = d, d \ge 4, a \ge 2, m \ge d + 1$) und der Filter `(K-P+)` unter der Voraussetzung $l < 2d$.

**hergeleitet (Voraussetzung $l < 2d$ für `(K-P+)`).** Für `(K-P+)` wird im Klein-$j$-Zweig $l < ad = 2d$ benötigt, damit $w \le \lfloor l/2 \rfloor \le d - 1$ gilt und `(G+)` $l \ge d + 1 + w$ greift (bei $a = 2$ folgt `(G+)` für $0 \le w \le d - 1$ direkt aus S1 `(7)` und für $w \le -1$ trivial aus $l \ge d$). Dass $l < 2d$ im gesamten L5-Bereich gilt, prüft sich getrennt für $d \ge 7$ und $d = 6$:
- Für $d \ge 7$ liefert `(12+)` wegen $2d - 3 > d - 3 > 0$ unmittelbar $(d-3)(u+q) \le 3d$, also $u + q \le \lfloor 3d/(d-3) \rfloor \le 5 \le d - 2$, somit $l = d + u + q \le d + 5 < 2d$.
- Für $d = 6$ lautet `(12+)` $9u + 2\delta + 3q \le 18$, also $3u + q \le 6$ und $u + q \le 6 - 2u \le 6$. Gleichheit $l = 12$ tritt genau dann ein, wenn $u = 0, q = 6$ und damit auch $\delta = 0$ gilt. Dann erzwingt `(1)` jedoch $k \le 6$, sodass $s = 2m - k \ge 14 - 6 = 8 \ge 2$, im Widerspruch zu `(10)` ($k \ge 2d - 1 = 11$; zugleich verletzt $k + l \le 18 < 27 = Q_7 - 1$ auch `(Q-out)`). Daher gilt auch für $d = 6$ stets $l \le 11 < 12 = 2d$.

Damit sind in ganz L5 sämtliche Voraussetzungen von `(K-P+)` bei $a = 2$ erfüllt:
\[
\delta + \left(d - \frac{5}{2}\right) u + \frac{d-5}{2} q \le \frac{d}{2} - 1. \tag{K-P+, $a=2$}
\]

**hergeleitet (Erzwingung von $u = 0$, $s = 0$, $\delta \ge 2$ und $q = 0$ ohne Zirkularität).** Aus `(K-P+)` folgen nacheinander:
1. **$u = 0$:** Da $d \ge 6$, gilt $d - \frac{5}{2} > \frac{d}{2} - 1$ (Differenz $\frac{d-3}{2} \ge \frac{3}{2} > 0$), $\frac{d-5}{2} \ge \frac{1}{2} > 0$ und $\delta, q \ge 0$. Also erzwingt `(K-P+)` ohne jede Vorannahme über $s$ oder $\delta$ sofort $u = 0$, mithin $\rho = d$.
2. **$s = 0$ und $k = 2m$:** Mit $u = 0$ gilt nach `(1)` $k \le d + (d-1)\delta$ und $l = d + q$, also $k + l \le 2d + (d-1)\delta + q$. Wegen $(d-1)\frac{d-5}{2} \ge \frac{5}{2} > 1$ für $d \ge 6$ liefert `(K-P+)`
   \[
   k + l \le 2d + (d-1)\left(\delta + \frac{d-5}{2}q\right) \le 2d + (d-1)\left(\frac{d}{2} - 1\right) = \frac{d^2 + d + 2}{2} = Q_n - d < Q_n - 1.
   \]
   Daher schließt `(Q-out)` jedes $s > 0$ aus; es folgt $s = 0$ und $k = b = 2m$. *(Bemerkung: Im Rand $m < m_0(n,3)$ schließt `(Q-out)` zusammen mit $2m \le d + (d-1)(\lfloor d/2\rfloor - 1) \le \frac{d^2-d+2}{2}$ und $l \le \min(2d-1, d+5)$ jedes $s > 0$ sogar bereits vor Anwendung von `(K-P+)` aus, weil für $d \ge 7$ gilt $k + l \le \frac{d^2-d}{2} + d + 5 = \frac{d^2+d+10}{2} < \frac{d^2+3d}{2} = Q_n - 1$ und für $d = 6$ gilt $k + l \le 15 + 11 = 26 < 27$.)*
3. **$\delta \ge 2$:** Mit $s = 0$ ($k = 2m$), $u = 0$ ($\rho = d$) und $m \ge n = d + 1$ ergibt `(1)`:
   \[
   2(d + 1) \le 2m = k \le d + (d - 1)\delta \implies (d - 1)\delta \ge d + 2 > d - 1,
   \]
   also $\delta \ge \lceil (2m - d)/(d - 1) \rceil \ge \lceil (d + 2)/(d - 1) \rceil = 2$.
4. **$q = 0$ und $\delta$-Bereich:** Einsetzen von $u = 0$ und $\delta \ge 2$ in `(K-P+)` ergibt
   \[
   \frac{d-5}{2} q \le \frac{d}{2} - 1 - \delta \le \frac{d-6}{2} \implies q \le \frac{d-6}{d-5} < 1,
   \]
   also $q = 0$ und damit $l = \rho = d$. Aus `(K-P+)` bei $u = q = 0$ folgt $\delta \le \lfloor d/2 \rfloor - 1$. Die Bedingung $m < m_0(n, 3)$ ist exakt äquivalent zu $2m \le d + (d-1)(\lfloor d/2\rfloor - 1)$, also zu $\lceil (2m-d)/(d-1) \rceil \le \lfloor d/2 \rfloor - 1$, und wegen $3d - 2 > 2d + 2$ für $d \ge 6$ ist der Bereich für $m \ge d + 1$ nichtleer.

**hergeleitet (Darstellungsbefund zu Opus §3 und Kontrollrechnung).** Die analytische Reduktion in Opus §3 (Zeilen 101–108) ist für L5 mathematisch vollständig gedeckt. Zwei komprimierte Stellen im Text von Opus §3 verdienen lediglich eine redaktionelle Anmerkung (keine mathematische Lücke, da durch die zitierte Grundlage `antigravity-stapleton-potential.md` §2.1.3 abgedeckt): (i) Der Ausschluss von $l = 2d$ bei $d = 6$ über `(12+)` + `(10)` sowie die Obergrenze $k + l < Q_n - 1$ für `(Q-out)` werden in Opus §3 nicht nochmals ausgeschrieben; (ii) in Schritt 2 steht „Dabei geht $\delta \ge a$ ein“ am Ende des Satzes über $u = 0$ und $q = 0$ — tatsächlich darf $\delta \ge 2$ aus `(1)` erst *nach* $u = 0$ und $s = 0$ benutzt werden, was hier problemlos funktioniert, weil $u = 0$ allein aus $d - \frac{5}{2} > \frac{d}{2} - 1$ folgt. Eine ergänzende Python-Kontrollrechnung über alle 945 ganzzahligen Paare $(d, m)$ in L5 für $6 \le d \le 25$ bestätigt ohne jede Abweichung, dass genau die Profile $(0,0,d,0)$ mit $\lceil(2m-d)/(d-1)\rceil \le \delta \le \lfloor d/2\rfloor - 1$ (stets $\ge 2$) verbleiben. **Urteil zu Punkt 1: trägt.**

---

## 2. Punkt 2: `(Z)`, $H_\eta$ und Verkürzung (`chatgpt-schwellenrand.md` §§2 und 4)

**übernommen (SR §§1–2).** Vorausgesetzt wird das Restprofil $(u, q, l, s) = (0, 0, d, 0)$ mit $\rho = l = d$, $k = b = am$, $a \ge 2$, $m \ge d + 1$ und $a \le \delta \le \lfloor d/2 \rfloor - 1$ (für L5: $a = 2, d \ge 6$). In S1-Normalform gilt $\dim X = n = d + 1$, $\dim U = \dim B = b$, $\dim P = b + l = b + d$, $B \subset P \subset F^r$ und $D_R = \{0\}$, sodass $U' = U$ und $f_i = F_{x_i}: U \to P/B$ für die Basis $x_0, x_1, \dots, x_d$ von $X$ mit $q_{x_0} = 1$ ($f_0 = 0$) und $\operatorname{rk} f_1 = \rho = d$ ($x_0, x_1$ sind linear unabhängig, da $f_0 = 0$ und $\operatorname{rk} f_1 = d \ge 1$).

**hergeleitet (Prüfung von `(Z)`).** Mit $N = \ker f_1 \subseteq U$ gilt nach Dimensionssatz $\dim N = \dim U - \operatorname{rk} f_1 = b - d$. Der Zielraum $D = \sum_{i=2}^d f_i(N) \subseteq P/B$ hat nach Definition $\dim D = \delta$. Da $\delta \ge a \ge 2$ (schon $\delta \ge 1$ genügt), existiert eine Hyperebene $D' \subset D$ der Dimension $\delta - 1$ mit eindimensionalem Quotienten $\pi: D \to D/D' \cong F$. Für jedes $i \in \{2, \dots, d\}$ gilt nach Definition $f_i(N) \subseteq D$, sodass $\phi_i := \pi \circ (f_i|_N): N \to D/D'$ eine wohldefinierte $F$-Linearform auf $N$ ist. Da $N' = \bigcap_{i=2}^d \ker \phi_i$ der Schnitt der Kerne von $d - 1$ Linearformen auf $N$ ist, folgt
\[
\dim N' \ge \dim N - (d - 1) = (b - d) - (d - 1) = b - 2d + 1. \tag{Z}
\]
Wegen $b = am \ge 2(d + 1) = 2d + 2$ gilt $\dim N' \ge 3 > 0$. Alle Schritte sind elementare lineare Algebra über $F$ (beliebige Charakteristik).

**hergeleitet (Prüfung von $H_\eta$).** Für jedes fest gewählte $\eta \in N' \setminus \{0\}$ ist $\psi_\eta: X \to P/B$, $x \mapsto F_x(\eta) = q_x B_\eta \bmod B$, $F$-linear, weil $x \mapsto A_x = (\alpha_t(xP_0))_t$ und damit $x \mapsto q_x = A_x / u_0$ $F$-linear sind. Auf der Basis $x_0, \dots, x_d$ gilt:
- $\psi_\eta(x_0) = 1 \cdot B_\eta \bmod B = 0 \in D'$,
- $\psi_\eta(x_1) = f_1(\eta) = 0 \in D'$ (da $\eta \in N' \subseteq \ker f_1$),
- $\psi_\eta(x_i) = f_i(\eta) \in D'$ für $i = 2, \dots, d$ (nach Definition von $N'$).

Da $D'$ ein $F$-Unterraum von $P/B$ ist, gilt $\psi_\eta(X) \subseteq D'$. Für $H_\eta = \ker \psi_\eta$ ergibt der Dimensionssatz
\[
\dim H_\eta = \dim X - \operatorname{rk} \psi_\eta \ge (d + 1) - (\delta - 1) = d + 2 - \delta.
\]
(Äquivalent: $\operatorname{span}(x_0, x_1) \subseteq H_\eta$ hat Dimension $2$, und auf $\operatorname{span}(x_2, \dots, x_d)$ hat $\psi_\eta$ nach $D'$ einen Kern der Dimension $\ge (d - 1) - (\delta - 1) = d - \delta$, zusammen $d + 2 - \delta$; keine Doppelzählung.)

**hergeleitet (Prüfung der Koordinatenverkürzung und Quantorenreihenfolge, SR §4).** Wegen $b \ge 2d + 2$ ist $b - 2d \ge 2 > 0$. Da $B: U \to F^r$ injektiv ist (S1 §3), gilt $\dim B(N') = \dim N' \ge b - 2d + 1 > b - 2d$. Eine Basis von $B(N')$ als $(\dim N' \times r)$-Matrix hat Rang $\dim N'$, besitzt also insbesondere $b - 2d$ linear unabhängige Spalten mit Indexmenge $T \subseteq \{1, \dots, r\}$, $|T| = b - 2d$. Die Koordinatenprojektion $\Pi_T: F^r \to F^{b-2d}$ ist daher bereits auf $B(N')$ surjektiv (die $b - 2d$ Koordinatenfunktionale sind auf $B(N')$ linear unabhängig).
- **Unabhängigkeit auf $P$ und Schnittdimension $3d$:** Wegen $B(N') \subseteq B \subseteq P$ (da $1 = q_{x_0} \in \mathcal{A}$) ist $\Pi_T|_P: P \to F^{b-2d}$ erst recht surjektiv. Folglich hat der gemeinsame Nullraum in $P$ exakt Dimension
  \[
  \dim(P \cap \ker \Pi_T) = \dim P - (b - 2d) = (b + d) - (b - 2d) = 3d.
  \]
- **Existenz von $\eta \ne 0$:** Da $\dim N' \ge b - 2d + 1 > b - 2d$, hat $\ker(\eta \mapsto \Pi_T(B_\eta))$ in $N'$ mindestens Dimension $1$. Es existiert also $\eta \in N' \setminus \{0\}$ mit $(B_\eta)_t = 0$ für alle $t \in T$.
- **Inklusion der gewichteten Quadriken:** Erst für dieses fest gewählte $\eta$ wird $H_\eta$ gebildet — eine zirkuläre Abhängigkeit zwischen $T$ und $H_\eta$ besteht nicht, da $T$ nur von $N'$ abhängt. Für beliebige $x, x' \in H_\eta$ gilt:
  1. $q_x B_\eta \in B$ nach Definition von $H_\eta$, also $q_{x'} q_x B_\eta = q_{x'}(q_x B_\eta) \in \mathcal{A}B = P$;
  2. für jedes $t \in T$ gilt $(q_{x'} q_x B_\eta)_t = (q_{x'})_t (q_x)_t (B_\eta)_t = (q_{x'})_t (q_x)_t \cdot 0 = 0$ (jedes $(q_x)_t = (A_x)_t / (u_0)_t \in F$ ist wohldefiniert, da $u_0$ koordinatenweise nichtnull ist).

  Durch lineare Spannbildung folgt $\mathcal{A}_{H_\eta}^2 B_\eta \subseteq P \cap \ker \Pi_T$, mithin $\dim(\mathcal{A}_{H_\eta}^2 B_\eta) \le 3d$.

**hergeleitet (Widerspruchsungleichung und Beispiele, SR §4).** Mit $u_* = \lceil d/2 \rceil$ gilt exakt $d - \lfloor d/2 \rfloor = u_*$ und $3d \le 6u_*$. Unter $\delta \le \lfloor d/2 \rfloor - 1$ folgt $\dim H_\eta \ge d + 2 - (\lfloor d/2 \rfloor - 1) = u_* + 3$. Zusammen mit `(Q)` entsteht
\[
3d \ge \dim(\mathcal{A}_{H_\eta}^2 B_\eta) = \binom{\dim H_\eta + 1}{2} \ge \binom{u_* + 4}{2} = 6u_* + \frac{u_*^2 - 5u_* + 12}{2} = 6u_* + \frac{(u_* - 5/2)^2 + 23/4}{2} > 6u_* \ge 3d,
\]
ein strikter Widerspruch für jedes ganze $u_*$ (insbesondere alle $d \ge 6$). Für die Zahlenbeispiele in SR §4: bei $\langle 7,3,7\rangle$ ($d=6, a=2, m=7, b=14, \delta=2$) gilt $\dim N' \ge 3$, Verkürzung um $2$ Koordinaten gibt Schnittdimension $18$, $\dim H_\eta \ge 6$ erzwingt $\binom{7}{2} = 21 > 18$, was Länge $76$ ausschließt; bei $\langle 7,3,8\rangle$ ($b=16$) gibt $\dim N' \ge 5$ eine Verkürzung um $4$ Koordinaten auf Schnittdimension $18$ gegen $21$, was Länge $86$ ausschließt. Auch der konditionale Hinweis auf L6 (SR §4 Zeile 88: $\lfloor d/a \rfloor - a + 1 \le \lfloor d/2 \rfloor - 1$ und $b \ge 2(d+1)$ für $a \ge 3$) ist unter dem dort genannten Vorbehalt korrekt. **Urteil zu Punkt 2: trägt.**

---

## 3. Punkt 3: `(Q)` mit `(A)` einschließlich Charakteristik 2 (`chatgpt-schwellenrand.md` §3)

**übernommen (S1 §3, SR §3).** Über einem beliebigen Ausgangskörper $K$ liegt eine Zerlegung $AB = \sum_{t=1}^r \alpha_t(A)\beta_t(B)O_t$ mit über $K$ konstanten Linearformen $\alpha_t, \beta_t$ und Matrizen $O_t$ vor. In $F = K(z_1, \dots, z_a)$ operiert die partielle Ableitung $\partial_i = \partial / \partial z_i$ als $K$-lineare Derivation (in jeder Charakteristik einschließlich $\operatorname{char} K = 2$) und kommutiert daher mit $\alpha_t, \beta_t$ und $W$. Mit $P_0 = e_0^{\mathsf T} + \sum_{j=1}^a z_j e_j^{\mathsf T}$, $v_0 = e_0$, $v_j = e_j - z_j e_0$ ($1 \le j \le a$) gelten die Relationen $P_0 v_0 = 1$, $P_0 v_j = 0$, $e_i^{\mathsf T} v_j = \delta_{ij}$ sowie die Ableitungen $\partial_i P_0 = e_i^{\mathsf T}$ und $\partial_i v_j = -\delta_{ij} e_0$.

**hergeleitet (Prüfung der drei Brent-Identitäten).** Für alle $x \in X = F^n$, $\zeta = (y_1, \dots, y_a) \in U = Y^a$ und $y \in Y = F^m$ gilt unmittelbar aus der $F$-linearen Fortsetzung der Brent-Gleichung:
1. $W(A_x B_\zeta) = (x P_0)\bigl(\sum_{j=1}^a v_j y_j^{\mathsf T}\bigr) = x \sum_{j=1}^a (P_0 v_j) y_j^{\mathsf T} = 0$,
2. $W(A_x D_y^{(0)}) = (x P_0)(e_0 y^{\mathsf T}) = x (P_0 e_0) y^{\mathsf T} = x \otimes y$,
3. $W(A_x^{(i)} B_\zeta) = (x e_i^{\mathsf T})\bigl(\sum_{j=1}^a v_j y_j^{\mathsf T}\bigr) = x \sum_{j=1}^a (e_i^{\mathsf T} v_j) y_j^{\mathsf T} = x \otimes y_i = x \otimes \pi_i \zeta$.

Alle drei Identitäten in SR §3 Zeile 52 stimmen exakt.

**hergeleitet (Prüfung der Ableitungsidentität `(A)` einschließlich $\partial_i x$, $\partial_i \mu$ und Vorzeichen).** Fixiere $\eta \in U \setminus \{0\}$ und $H = H_\eta = \{x \in X : q_x B_\eta \in B\}$. Mit $\mu = B_\eta / u_0 \in F^r$ (wohldefiniert, da $u_0 = A_{x_0}$ koordinatenweise nichtnull ist) gilt für jedes $x \in H$ eindeutig $A_x \mu = q_x B_\eta = B_{E_\eta x}$ mit $F$-linearem $E_\eta: H \to U$. Aus $E_\eta x = 0$ folgt $A_x B_\eta = u_0 (A_x \mu) = 0$, also $x = 0$ nach `(SN)` (S1 §3, gültig für alle $x \ne 0, \eta \ne 0$); damit ist $E_\eta$ injektiv.

Seien nun $x, x' \in H$ beliebig — insbesondere dürfen $x, x' \in F^n$ und $\eta \in F^{am}$ beliebig von $z_1, \dots, z_a$ abhängen. Differenzieren der Gleichung $A_x \mu = B_{E_\eta x}$ nach $z_i$:
- **Linke Seite:** Wegen $\partial_i(x P_0) = (\partial_i x)P_0 + x e_i^{\mathsf T}$ und der Konstanz von $\alpha_t$ über $K$ gilt $\partial_i A_x = A_{\partial_i x} + A_x^{(i)}$, wobei $\partial_i x \in X = F^n$ wohldefiniert ist (ohne dass $\partial_i x \in H$ benötigt wird). Die Produktregel liefert
  \[
  \partial_i(A_x \mu) = A_{\partial_i x} \mu + A_x^{(i)} \mu + (\partial_i \mu) A_x.
  \]
  Allfällige Ableitungen von $\eta$ oder $u_0$ gehen vollständig in den einzelnen Term $\partial_i \mu \in F^r$ ein und werden nicht weiter zerlegt.
- **Rechte Seite:** Mit $\zeta = E_\eta x = (y_1, \dots, y_a)$ liefert $\partial_i\bigl(\sum_{j=1}^a v_j y_j^{\mathsf T}\bigr) = \sum_{j=1}^a (-\delta_{ij} e_0) y_j^{\mathsf T} + \sum_{j=1}^a v_j (\partial_i y_j)^{\mathsf T} = -e_0 (\pi_i E_\eta x)^{\mathsf T} + \sum_{j=1}^a v_j (\partial_i y_j)^{\mathsf T}$ wegen der Konstanz von $\beta_t$ über $K$:
  \[
  \partial_i(B_{E_\eta x}) = - D_{\pi_i E_\eta x}^{(0)} + B_{\partial_i(E_\eta x)}.
  \]
- **Multiplikation mit $A_{x'}$ und Anwendung von $W$:** Unter Benutzung der Rückkehridentität $\mu A_{x'} = B_{E_\eta x'}$ (da $x' \in H$) und der drei Brent-Identitäten ergibt sich:
  - $W(A_{\partial_i x} \mu A_{x'}) = W(A_{\partial_i x} B_{E_\eta x'}) = 0$ (gilt für *jedes* $\partial_i x \in X$, nicht nur in $H$),
  - $W(A_x^{(i)} \mu A_{x'}) = W(A_x^{(i)} B_{E_\eta x'}) = +\, x \otimes \pi_i E_\eta x'$,
  - $W(A_{x'} B_{\partial_i(E_\eta x)}) = 0$,
  - $-W(A_{x'} D_{\pi_i E_\eta x}^{(0)}) = -\, x' \otimes \pi_i E_\eta x$.

Umstellen liefert exakt
\[
W\big((\partial_i \mu) A_x A_{x'}\big) = - x' \otimes \pi_i E_\eta x - x \otimes \pi_i E_\eta x'. \tag{A}
\]
Die Vorzeichen sind konsistent (beide negativ, symmetrisch in $x, x'$, passend zu $\partial_i(P_0 v_j) = 0$).

**hergeleitet (Prüfung von $T + T^{\mathsf T} = 0$ und Charakteristik $\ne 2$).** Sei $h_1, \dots, h_e$ eine $F$-Basis von $H$ ($e = \dim H$) und $Q(Z) = \sum_{1 \le k \le l \le e} T_{kl} Z_k Z_l \in F[Z_1, \dots, Z_e]$ mit oberer Dreiecksmatrix $T$ ($T_{kl} = 0$ für $k > l$) und $\mu \cdot Q(A_{h_1}, \dots, A_{h_e}) = 0$.
1. **Ohne Differentiation von $Q$:** Für jede Koordinate $t \in \{1, \dots, r\}$ folgt im Körper $F$ aus $\mu_t \cdot Q((A_{h_1})_t, \dots, (A_{h_e})_t) = 0$: entweder ist der Auswertungswert $0$ oder $\mu_t = 0$ im Körper $F$, womit auch $\partial_i \mu_t = 0$ ist. In beiden Fällen gilt $(\partial_i \mu_t) Q((A_{h_1})_t, \dots, (A_{h_e})_t) = 0$, also koordinatenweise $(\partial_i \mu) Q(A_{h_1}, \dots, A_{h_e}) = 0$ für alle $i = 1, \dots, a$.
2. **Anwendung von $W$ und `(A)`:** Mit $T_{kl} = 0$ für $k > l$ liefert die $F$-Linearität von $W$ und `(A)`:
   \[
   0 = \sum_{1 \le k \le l \le e} T_{kl} W\big((\partial_i \mu) A_{h_k} A_{h_l}\big)
   = -\sum_{k=1}^e \sum_{l=1}^e (T_{kl} + T_{lk}) \, h_k \otimes \pi_i E_\eta h_l
   = -\sum_{k=1}^e h_k \otimes \pi_i E_\eta\!\left(\sum_{l=1}^e (T + T^{\mathsf T})_{kl} h_l\right).
   \]
   (Auf der Diagonalen $k = l$ steht $-2T_{kk} h_k \otimes \pi_i E_\eta h_k$, exakt entsprechend $(T+T^{\mathsf T})_{kk} = 2T_{kk}$; außerhalb der Diagonalen $k < l$ ergibt $T_{kl}$ beide Terme $-T_{kl} h_k \otimes \pi_i E_\eta h_l$ und $-T_{kl} h_l \otimes \pi_i E_\eta h_k$, exakt entsprechend $(T+T^{\mathsf T})_{kl} = (T+T^{\mathsf T})_{lk} = T_{kl}$.)
3. **Schluss auf $T + T^{\mathsf T} = 0$:** Da $h_1, \dots, h_e$ in $X$ linear unabhängig sind, verschwindet der rechte Tensorfaktor für jedes $k$ und jedes $i \in \{1, \dots, a\}$. Da die Kanalprojektionen $\pi_1, \dots, \pi_a: Y^a \to Y$ gemeinsam injektiv sind, folgt $E_\eta\bigl(\sum_l (T+T^{\mathsf T})_{kl} h_l\bigr) = 0$ für alle $k$. Injektivität von $E_\eta$ auf $H$ und lineare Unabhängigkeit der $h_l$ liefern $T + T^{\mathsf T} = 0$.
4. **Fall $\operatorname{char} K \ne 2$:** Da $T$ obere Dreiecksmatrix ist, folgt $T_{kl} = (T + T^{\mathsf T})_{kl} = 0$ für $k < l$ und $2 T_{kk} = (T + T^{\mathsf T})_{kk} = 0 \Rightarrow T_{kk} = 0$, also $Q = 0$.

**hergeleitet (Prüfung von Charakteristik 2 und Abschluss zu `(Q)`).** In $\operatorname{char} K = 2$ folgt aus $T + T^{\mathsf T} = 0$ für die obere Dreiecksmatrix $T$ weiterhin $T_{kl} = 0$ für alle $k < l$; es verbleibt eine reine Quadratsumme $Q(Z) = \sum_{k=1}^e c_k Z_k^2$ mit $c_k = T_{kk} \in F$.
- Sei $S = \{t \in \{1, \dots, r\} : (B_\eta)_t \ne 0\} = \{t : \mu_t \ne 0\}$, und für $t \in S$ sei $\lambda_t \in H^*$ die $F$-Linearform $\lambda_t(x) := (A_x)_t = \alpha_t(x P_0)$.
- **Erzeugendeneigenschaft in $H^*$:** Gilt $\lambda_t(x) = 0$ für alle $t \in S$, so ist $(\mu A_x)_t = 0$ für alle $t \in \{1, \dots, r\}$, also $B_{E_\eta x} = \mu A_x = 0$, mithin $x = 0$ (Injektivität von $B$ und $E_\eta$). Weil $H$ endlichdimensional ist, folgt aus $\bigcap_{t \in S} \ker \lambda_t = \{0\}$ unmittelbar $\operatorname{span}_F\{\lambda_t : t \in S\} = H^*$.
- **Verschwinden auf $H^*$ und $Q = 0$:** Definiere $\widetilde Q: H^* \to F$ durch $\widetilde Q(\lambda) := \sum_{k=1}^e c_k (\lambda(h_k))^2$. Für jedes $t \in S$ liefert $\mu_t \widetilde Q(\lambda_t) = 0$ wegen $\mu_t \ne 0$ sofort $\widetilde Q(\lambda_t) = 0$. In $\operatorname{char} F = 2$ ist $\widetilde Q$ additiv ($\widetilde Q(\lambda + \lambda') = \widetilde Q(\lambda) + \widetilde Q(\lambda')$) und skaliert quadratisch ($\widetilde Q(a\lambda) = a^2 \widetilde Q(\lambda)$ für alle $a \in F$). Da $\{\lambda_t : t \in S\}$ ganz $H^*$ aufspannt, lässt sich jedes $\lambda \in H^*$ als $\lambda = \sum_{t \in S} a_t \lambda_t$ schreiben, woraus $\widetilde Q(\lambda) = \sum_{t \in S} a_t^2 \widetilde Q(\lambda_t) = 0$ folgt — insbesondere auf der Dualbasis $h_1^*, \dots, h_e^* \in H^*$, wo $0 = \widetilde Q(h_m^*) = c_m$ für alle $m = 1, \dots, e$ gilt. Es werden keine Quadratwurzeln gezogen; der Schluss gilt somit auch über dem unvollkommenen Körper $F = K(z_1, \dots, z_a)$ (einschließlich $K = \mathbb{F}_2$).
- **Dimensionsformel `(Q)`:** Die Auswertungsabbildung $Q \mapsto \mu Q(A_{h_1}, \dots, A_{h_e})$ ist in jeder Charakteristik injektiv auf dem $\binom{e+1}{2}$-dimensionalen Raum der homogenen Quadriken in $e$ Variablen. Wegen $\mu A_x A_{x'} = u_0 \cdot (q_x q_{x'} B_\eta)$ mit koordinatenweise invertierbarem $u_0$ folgt
  \[
  \dim(\mathcal{A}_H^2 B_\eta) = \binom{\dim H + 1}{2}, \qquad \mathcal{A}_H^2 B_\eta \subseteq P. \tag{Q}
  \]

**hergeleitet (symbolische Kontrollrechnung).** An einer expliziten $\langle 4, 2, 2 \rangle$-Zerlegung (zwei Strassen-Blöcke, $r = 14$) mit $z$-abhängigem $x_0$ und einem echten zweidimensionalen $z$-abhängigen Teilrückkehrraum $H_\eta \subsetneq F^4$, dessen Basisvektor $\partial_z h_0 \notin H_\eta$ erfüllt, wurden `(A)` für sämtliche Basispaare und $\dim(\mathcal{A}_{H_\eta}^2 B_\eta) = 3 = \binom{3}{2}$ exakt symbolisch sowohl über $\mathbb{Q}(z)$ als auch über $\mathbb{F}_2(z)$ bestätigt. **Urteil zu Punkt 3: trägt.**
