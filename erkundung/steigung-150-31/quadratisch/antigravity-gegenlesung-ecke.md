Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des linearen Schnitts (N1) und der Steigung 1647/340

## 0. Rahmen, Leseliste und Gesamtbefund

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter Lesestand `354ba9e1b6a16e5144af2cb3629fbf5a60f1d19c`. Auftrag `erkundung/steigung-150-31/auftrag-antigravity-gegenlesung-ecke.md`. Gegenlesung von `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` (§4 und §5 einschließlich Anhang A) durch Antigravity (andere Modellfamilie, keine Subagenten, keine Fremdmodell-Anfragen). Gelesen wurden ausschließlich die im Auftrag genannten Dateien: `CLAUDE.md`, `erkundung/steigung-150-31/auftrag-antigravity-gegenlesung-ecke.md`, `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` (ganz), `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` (§0, §1, §4, §5), `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` (§0 bis §2), `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (§0 und §3) sowie bei Bedarf `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md` (§3.2 und Anhang A.2). Keine weiteren Dateien wurden geöffnet, insbesondere nicht `pruefung-*.md`, `LOG.md`, `STATUS.md` oder `erkundung/lage-n2m.md`.

**hergeleitet (Prosa)** — Gesamtbefund: Alle fünf Kontrollpunkte **tragen** charakteristikfrei. Die Herleitung der Schnitte (N0) und (N1), die Vorzeichen in (4), (10), (11), (14) und (17), die Hebekosten (13) unter Verwendung zweier unabhängiger Richtungen, die Dimensionszählung (18)–(19), die Viererschicht-Spezialisierung (21)–(22) sowie das ganzzahlige Zertifikat (23) mit der Steigung $1647/340$ über jedem Körper sind nachvollziehbar und rechnerisch bestätigt. Das Skript aus Anhang A reproduziert sämtliche Optimalwerte und Primalpunkte exakt (mit erwarteten Abweichungen nur bei nicht eindeutigen dualen Multiplikatoren).

**hergeleitet (Prosa)** — Zwei ergänzende Beobachtungen ohne Auswirkung auf die Gültigkeit von (N0)/(N1): (i) In §5.2 kürzt sich in (14) der Term $b_0 m(h_f)$ gegen den $b_0 m$-Anteil von $\delta(m, w)$, sodass $c_2 f = -w(h_f) + a_1 w_f + c_1 g_f \in U + a_1 U + c_1 U_S \subseteq \mathcal{M} + a_1 \mathcal{M} + c_1 U_S$ folgt; die globale $S$-Wertigkeit von $m(h_f)$ wird für (15) also nicht einmal zwingend benötigt (sie gilt im bewegten Rahmen dennoch). (ii) Aus demselben Eingang $V = K' \oplus \Theta(J^3)$ aus `chatgpt-restprofile-9-11.md` §3 ergibt sich auf $Y$ sogar $F^Y = K'_Y + b_0 S_Y$ und damit die exakte Identität $D_S = u + d_\Omega + q \le g + u_S + d_\Omega + q$; sie verschärft (8) und führt im LP (ohne LPQ) sogar auf $591/122$ (unten als separater offener Zusatzbefund dokumentiert).

| Kontrollpunkt | Urteil | Kurzbefund |
|---|---|---|
| 1 — K2 (§4) | **trägt** | Identität (4) inkl. aller Vorzeichen, $\dim \mathscr{D} = \Delta_A$ für beliebiges $d$ und Folgerung (5) charakteristikfrei nachgerechnet. |
| 2 — Paarraum $\mathscr{D}_S$ (§5.1) | **trägt** | (7) und (8) korrekt; $S$-Wertigkeit der gerichteten und globalen ersten Fehler im bewegten Rahmen durch Quellenlage und Ableitungsidentität $\dot{a}=-b, \dot{Q}=p$ gestützt (Quellenzitat zu RP §0 präzisiert). |
| 3 — Gemischte Koszul-Identität (§5.2) | **trägt** | (10), (11), (14) mit allen Vorzeichen, (15), (16) und Hebekosten (13) korrekt; einheitliche $Y$-Rangschranke $\nu$ gilt für jede Richtung auf $H$. |
| 4 — Lift und Rangkosten (§5.3) | **trägt** | (17), (18), $\dim(c_1^2 W + c_1 c_2 W) = 2s$, (19) sowie (N0) und (N1) vollständig korrekt. |
| 5 — Viererschicht und Zertifikat (§5.4–§5.5, Anhang A) | **trägt** | (21), (22) und das ganzzahlige Zertifikat (23)/(N2)/(24) exakt geprüft; Anhang-A-Skript erfolgreich ausgeführt (Rohausgabe im Anhang). |

---

## 1. Kontrollpunkt 1 — K2 (§4)

**hergeleitet (Prosa)** — Urteil: **trägt**.

**hergeleitet (Prosa)** — *Dimension des Paarraums für beliebiges $d$.* Aus den allgemeinen Eingängen $\dim K' = r - 3m$, $\dim S = r - 3m - g$, $\rho_J = 6m - r + g$, $\dim C = 3m + g + d$ und $U \oplus Z \subseteq C \cap F^\Omega$ folgt mit $d_\Omega = \dim(C \cap F^\Omega) - u - \rho_J$ zunächst $0 \le d_\Omega \le d$ (Injektion von $(C \cap F^\Omega)/(U \oplus Z)$ in $C/(K' \oplus Z)$ der Dimension $d$), $|\Omega| = \rho_J + u + d_\Omega + q$ und $|Y| = 2r - 6m - g - u - d_\Omega - q$. Die lineare Abbildung $\Phi: K'_Y \times K'_Y \to F^Y$, $(f_Y, w_Y) \mapsto w_Y - b_0 f_Y$, hat Bild $K'_Y + b_0 K'_Y = F^Y$ (aus $V = K' \oplus \Theta(J^3)$ und $\Theta(j)|_Y = b_0 \sum a_i j_i|_Y$ wie in `chatgpt-restprofile-9-11.md` §3) und Kern $\{(f_Y, b_0 f_Y) : f_Y \in M_{Y,0}\} \cong M_{Y,0}$ (hierfür wird nicht einmal $b_0|_Y \ne 0$ benötigt). Rang-Nullität liefert $\ell_0 = \dim M_{Y,0} = 2(r - 3m - u) - |Y| = g + d_\Omega + q - u$ für beliebiges $d$. Die Restriktion $\mathscr{D} \to M_{Y,0}$, $(f, w) \mapsto f_Y$, ist surjektiv mit Kern $U \times U$, also $\dim \mathscr{D} = 2u + \ell_0 = g + u + d_\Omega + q = \Delta_A$.

**hergeleitet (Prosa)** — *Identität (4) und Vorzeichen.* Mit $\delta(f, w) = b_0 f - w$, $u_B(j) = \sum_{i=0}^2 a_i \pi(j_i) - \Theta(j)$, $\Theta(j) = \sum_{i=0}^2 b_i j_i$ und $w_B(j) = \sum_{i=0}^2 b_i \pi(j_i)$ ergibt Ausmultiplizieren für $j \in J^3_0$ ($\sum a_i j_i = 0$):
\[
\begin{aligned}
\delta(u_B(j), w_B(j))
&= b_0 \sum_{i=0}^2 a_i \pi(j_i) - b_0 \Theta(j) - \sum_{i=0}^2 b_i \pi(j_i) \\
&= \sum_{i=0}^2 (a_i b_0 - b_i) \pi(j_i) - b_0 \sum_{i=0}^2 b_i j_i \\
&= -\sum_{i=0}^2 c_i \pi(j_i) - b_0 \sum_{i=0}^2 c_i j_i \\
&= -c_1 \psi(j_1) - c_2 \psi(j_2),
\end{aligned}
\]
wobei $\sum b_i j_i = \sum (c_i + a_i b_0) j_i = \sum c_i j_i$, $c_0 = 0$ und $c_i|_Y = 0$ eingehen. Für $j_1(h) = (-a_1 h, h, 0) \in J^3_0$ gilt $\Theta(j_1(h)) = c_1 h$, $u_B(j_1(h)) = -(\pi(a_1 h) - a_1 \pi(h) + c_1 h) = -u_1(h)$ und $w_B(j_1(h)) = -(b_0 \pi(a_1 h) - b_1 \pi(h)) = -w_1(h)$; analog für $j_2(h) = (-a_2 h, 0, h)$. Einsetzen in (4) liefert $-\delta(u_i(h), w_i(h)) = -c_i \psi(h)$, also $\delta(u_i(h), w_i(h)) = +c_i \psi(h)$, in exakter Übereinstimmung mit `chatgpt-restprofile-9-11.md` §0 (2) und `chatgpt-gegenlesung-r43.md` §0 (I). Alle Vorzeichen in (4) und der nachfolgenden Zeile stimmen über jedem Körper; dies wurde zusätzlich punktweise über $\mathbb{F}_{2^4}$ und $\mathbb{F}_7$ kontrolliert (Anhang B).

**hergeleitet (Prosa)** — *Folgerung (5).* Da $\delta$ nach $F^\Omega$ abbildet (auf $Y$ gilt $w_Y = b_0 f_Y$) und $\ker \delta = \{(f, b_0 f) : f \in K', b_0 f \in K'\} \cong A''$, folgt $\dim \delta(\mathscr{D}) = \Delta_A - a''$. Aus $(u_i(h), w_i(h)) \in \mathscr{D}$ und $U \times U \subseteq \mathscr{D}$ folgen $c_1 \mathcal{B} + c_2 \mathcal{B} \subseteq \delta(\mathscr{D})$ und $U + b_0 U \subseteq \delta(\mathscr{D})$, mithin $\dim(c_1 \mathcal{B} + c_2 \mathcal{B}) + a'' \le \Delta_A$. Auf $E = \ker(\psi|_H)$ gilt $b_0 u_i(e) = w_i(e) \in K'$, also $EE \subseteq A''$ und damit $a'' \ge \dim EE \ge R$; ferner $\{f \in U : b_0 f \in U\} \subseteq A''$, also $a'' \ge a_b$. Insgesamt $a'' \ge \max(R, a_b)$. Auch die Sättigungsfolgerungen bei $B + R = \Delta_A$ ($a'' = R$, $\beta_2 = 0$, $a_b \le R$, $\delta(\mathscr{D}) = c_\lambda \mathcal{B}$) sind korrekt.

---

## 2. Kontrollpunkt 2 — Paarraum $\mathscr{D}_S$ (§5.1)

**hergeleitet (Prosa)** — Urteil: **trägt**.

**übernommen (Quelle)** — *Quellenlage zur $S$-Wertigkeit der ersten Fehler.* `chatgpt-gegenlesung-r43.md` §0 (Zeile 31) stellt für den gemeinsamen bewegten Rahmen ausdrücklich fest: „Die erste Brent-Abbildung $u_B(j) = \sum a_i \pi(j_i) - \Theta(j)$ hat Bild in $K'$ (im bewegten Rahmen sogar in $S$).“ Dort werden `Übergabe §§1.1, 2.2, 5.2` (nicht in unserer Leseliste) und `Restprofile §0(1)–(2)` zitiert. Präzisierung: In `chatgpt-restprofile-9-11.md` §0(1)–(2) selbst ist $u_B(j) \in S$ nicht explizit ausgeschrieben; allerdings nutzen `chatgpt-restprofile-9-11.md` §3 (16)–(17) ($\varepsilon - \nu \le u_S$, globaler erster Fehlerraum $\mathcal{L} = \{f \in S : f_Y \in M_{Y,0}\}$) und §5.1 (Zeile 303, gemischter Koszul-Fehler in $S$) genau diese $S$-Wertigkeit, und für gerichtete Fehler nennt `chatgpt-gegenlesung-r43.md` §4 (Zeile 220, nach Bericht 14) $\operatorname{im} u_\lambda \subseteq X_\lambda \subseteq S$.

**hergeleitet (Prosa)** — *Eigenständige Kontrolle der $S$-Wertigkeit im bewegten Rahmen.* Im bewegten Rahmen über $F = k'(z)$ entsteht die parametrisierte Zerlegung aus einer Ausgangszerlegung durch Scherung der inneren Dimension $2$: $a(z) = \alpha_0 - z \alpha_1$, $b = \alpha_1$, $Q(z) = \beta_0 + z \beta_1$, $p = \beta_1$ (sodass $\dot{a} = -b$, $\dot{Q} = p$, und die Normierung $a_0(z) = 1$ durch $\tilde{a}_i = a_i / a_0$, $\tilde{b}_i = b_i / a_0$, $\tilde{Q} = a_0 Q$, $\tilde{p} = a_0 p$ sämtliche Produkte $\tilde{a}_i \tilde{Q}$, $\tilde{a}_i \tilde{p}$, $\tilde{b}_i \tilde{Q}$, $\tilde{b}_i \tilde{p}$ unverändert lässt). Jede Syzygie $j = (Q \xi_0, Q \xi_1, Q \xi_2) \in J^3_0$ erfüllt $\sum_{i=0}^2 a_i(z) Q(z) \xi_i(z) = 0$. Formales Ableiten nach $z$ — eine $k'$-Derivation über *jedem* Körper, ohne Division durch $2$ — liefert
\[
-\sum_{i=0}^2 b_i Q \xi_i + \sum_{i=0}^2 a_i p \xi_i + \sum_{i=0}^2 a_i Q \dot{\xi}_i = 0,
\qquad\text{also}\qquad
u_B(j) = -\sum_{i=0}^2 a_i (Q \dot{\xi}_i) \in J P_1 = S.
\]
Damit liegen im bewegten Rahmen über jedem Körper sowohl alle globalen ersten Fehler $u_B(j)$ ($j \in J^3_0$) als auch alle gerichteten ersten Fehler $u_\lambda(h) = -u_B((-a_\lambda h, \lambda_1 h, \lambda_2 h))$ in $S$. Dies trägt charakteristikfrei und wurde zusätzlich an konkreten bewegten Brent-Zerlegungen über $\mathbb{F}_{2^8}$ und $\mathbb{F}_{101}$ (auch mit $g > 0$) verifiziert (Anhang C).

**hergeleitet (Prosa)** — *Prüfung von (7).* Mit $\mathscr{D}_S = \{(f, w) \in S \times K' : w_Y = b_0 f_Y\}$, $D_S = \dim \mathscr{D}_S$, $\mathcal{M} = \delta(\mathscr{D}_S)$ und $a''_S = \dim \{f \in S : b_0 f \in K'\}$ gilt:
1. $\ker(\delta|_{\mathscr{D}_S}) = \{(f, b_0 f) : f \in S, b_0 f \in K'\} \cong \{f \in S : b_0 f \in K'\}$, also $\dim \mathcal{M} = D_S - a''_S$ nach Rang-Nullität.
2. Für $e \in E$ ist $u_1(e) \in S$ und $b_0 u_1(e) = w_1(e) \in K'$, also $u_1(E) \subseteq \{f \in S : b_0 f \in K'\}$. Da Richtung 1 den Maximalrang $R = \operatorname{rk}(u_1|_E)$ erreicht, folgt $a''_S \ge R$ (sogar $a''_S \ge \dim EE \ge R$).
3. Wegen $U_S \times U \subseteq \mathscr{D}_S$ gilt $U + b_0 U_S = \delta(U_S \times U) \subseteq \mathcal{M}$.
4. Für $h \in H$ und $i \in \{1, 2\}$ liegt $(u_i(h), w_i(h))$ in $\mathscr{D}_S$ (wegen $u_i(h) \in S$, $w_i(h) \in K'$ und $w_i(h)|_Y = b_0 u_i(h)|_Y$), und $\delta(u_i(h), w_i(h)) = c_i \psi(h)$, also $c_i \mathcal{B} \subseteq \mathcal{M}$.

Alle vier Aussagen in (7) sind korrekt.

**hergeleitet (Prosa)** — *Prüfung von (8) und (9).* Die Restriktion $\mathscr{D}_S \to S_Y \cap M_{Y,0}$, $(f, w) \mapsto f_Y$, ist wohldefiniert (für $(f, w) \in \mathscr{D}_S$ ist $f_Y \in S_Y$ und $b_0 f_Y = w_Y \in K'_Y$), surjektiv (jedes $y \in S_Y \cap M_{Y,0}$ hat Urbilder $f \in S$ mit $f_Y = y$ und $w \in K'$ mit $w_Y = b_0 y$) und hat Kern $(S \cap F^\Omega) \times (K' \cap F^\Omega) = U_S \times U$ der Dimension $u_S + u$. Mit $\ell_0 = \dim M_{Y,0} = g + d_\Omega + q - u$ folgt exakt
\[
D_S = u_S + u + \dim(S_Y \cap M_{Y,0}) \le u_S + u + \ell_0 = g + u_S + d_\Omega + q,
\]
also (8). Da $F_1: H \to \mathscr{D}_S$, $h \mapsto (u_1(h), w_1(h))$, für die gute Richtung 1 (mit $c_1(\omega) \ne 0$ auf ganz $\Omega$ und $\operatorname{rk}(u_1|_E) = R$) Kern $\ker(u_1|_E)$ der Dimension $N - R = n - B - R$ hat, gilt $\dim F_1(H) = B + R \le D_S$, mithin $\zeta = D_S - (B + R) \ge 0$ in (9).

**hergeleitet (Prosa)** — *Zusatzbefund zu (8) (Verschärfung, offen für unabhängige Gegenlesung).* Aus demselben Eingang $V = K' \oplus \Theta(J^3)$ (`chatgpt-restprofile-9-11.md` §3, Zeile 214) folgt auf $Y$ sogar $\Theta(J^3)_Y = \{b_0 \sum a_i j_i|_Y : j \in J^3\} = b_0 S_Y$ (nicht nur $\subseteq b_0 K'_Y$), also $F^Y = K'_Y + b_0 S_Y$. Rang-Nullität auf $S \times K' \to F^Y$, $(f, w) \mapsto (w - b_0 f)|_Y$, liefert damit die exakte Formel
\[
D_S = \dim S + \dim K' - |Y| = (r - 3m - g) + (r - 3m) - (2r - 6m - g - u - d_\Omega - q) = u + d_\Omega + q
\]
(und $\dim(S_Y \cap M_{Y,0}) = d_\Omega + q - u_S \ge 0$). Wegen $u - u_S = \dim(U/(S \cap U)) \le \dim(K'/S) = g$ gilt stets $u + d_\Omega + q \le g + u_S + d_\Omega + q$; Gleichung (8) ist also gültig und wird durch diese schärfere Identität übertroffen. Im LP liefert (N0) zusammen mit $D_S = u + d_\Omega + q$ (ohne LPQ) sogar $x/m = 27/122$ bzw. $r/m = 591/122$ (Anhang B, Teil 3).

---

## 3. Kontrollpunkt 3 — Gemischte Koszul-Identität (§5.2)

**hergeleitet (Prosa)** — Urteil: **trägt**.

**hergeleitet (Prosa)** — *Prüfung von (10) und (11).* Für $h \in H$ liegen $a_1 h, a_2 h \in J$, sodass $j = (0, a_2 h, -a_1 h) \in J^3_0$ gilt ($\sum a_i j_i = a_1 a_2 h - a_2 a_1 h = 0$). Einsetzen von $\pi(a_i h) = a_i \pi(h) - c_i h + u_i(h)$ und $\Theta(j) = (b_1 a_2 - b_2 a_1) h = (a_2 c_1 - a_1 c_2) h$ liefert über jedem Körper:
\[
\begin{aligned}
m(h) &= u_B(j) = a_1(a_2 \pi(h) - c_2 h + u_2(h)) - a_2(a_1 \pi(h) - c_1 h + u_1(h)) - (a_2 c_1 - a_1 c_2) h \\
&= a_1 u_2(h) - a_2 u_1(h), \\
w(h) &= w_B(j) = b_1(a_2 \pi(h) - c_2 h + u_2(h)) - b_2(a_1 \pi(h) - c_1 h + u_1(h)) \\
&= (b_1 a_2 - b_2 a_1)\pi(h) + (b_2 c_1 - b_1 c_2) h + b_1 u_2(h) - b_2 u_1(h) \\
&= b_1 u_2(h) - b_2 u_1(h) + (a_2 c_1 - a_1 c_2)\psi(h),
\end{aligned}
\]
denn $b_1 a_2 - b_2 a_1 = a_2 c_1 - a_1 c_2$, $b_2 c_1 - b_1 c_2 = (c_2 + a_2 b_0) c_1 - (c_1 + a_1 b_0) c_2 = b_0(a_2 c_1 - a_1 c_2)$, und $a_2 c_1 - a_1 c_2$ verschwindet auf $Y$, sodass $(a_2 c_1 - a_1 c_2)(\pi(h) + b_0 h) = (a_2 c_1 - a_1 c_2)\psi(h)$. Daraus folgt für $\delta(m(h), w(h)) = b_0 m(h) - w(h)$:
\[
\delta(m(h), w(h)) = (b_2 - a_2 b_0) u_1(h) - (b_1 - a_1 b_0) u_2(h) - (a_2 c_1 - a_1 c_2)\psi(h)
= c_2 u_1(h) - c_1 u_2(h) - (a_2 c_1 - a_1 c_2)\psi(h).
\]
Unabhängige Gegenprobe über (4) und die Liftidentität: $\delta(u_B(j), w_B(j)) = -c_1 \psi(a_2 h) + c_2 \psi(a_1 h) = -c_1(a_2 \psi(h) + u_2(h)|_\Omega - c_2 h) + c_2(a_1 \psi(h) + u_1(h)|_\Omega - c_1 h) = c_2 u_1(h) - c_1 u_2(h) - (a_2 c_1 - a_1 c_2)\psi(h)$. Da $(m(h), w(h)) \in \mathscr{D}_S$, liegt das Ergebnis in $\mathcal{M}$. (10) und (11) sind vollständig korrekt.

**hergeleitet (Prosa)** — *Prüfung der Hebekosten (13) und Rechtfertigung der zwei unabhängigen Richtungen.* Zunächst zu (12): In $\mathscr{D}_S$ haben $U_S \times \{0\}$ Dimension $u_S$ und $F_1(H)$ Dimension $B + R = D_S - \zeta$. Nach Grassmann gilt $\dim V_1 = \dim((U_S \times \{0\}) \cap F_1(H)) \ge u_S + (B + R) - D_S = u_S - \zeta$, also $\operatorname{codim}_{U_S} V_1 \le \zeta$. Durch Wahl von Urbildern auf einer Basis von $V_1$ existiert eine lineare Hebung $f \mapsto h_f \in H$ mit $u_1(h_f) = f$ und $w_1(h_f) = 0$ (ohne Injektivitätsannahme an $F_1$). Der Kern $V_2 = \{f \in V_1 : u_2(h_f)|_Y = 0\}$ der linearen Abbildung $f \mapsto u_2(h_f)|_Y$ hat in $V_1$ Kodimension höchstens $\operatorname{rk}(u_2|_Y \text{ auf } H)$.

**hergeleitet (Prosa)** — Zur entscheidenden Frage, ob zwei unabhängige Richtungen mit derselben $Y$-Rangschranke $\nu$ gerechtfertigt sind: **Ja, vollständig.** Im Einzelnen:
1. Nach zulässiger Erweiterung des Konstantenkörpers $k \subseteq k'$ (etwa auf einen unendlichen Körper $k'$, wie in `chatgpt-restprofile-9-11.md` §0 und `chatgpt-gegenlesung-r43.md` §5.1 vorgesehen) schließen die endlich vielen `GoodDirection`-Bedingungen — insbesondere $c_\lambda(\omega) \ne 0$ für alle $\omega \in \Omega$, nichtverschwindender Maximalminor von $u_\lambda|_E$ (Rang $R$), nichtverschwindender Maximalminor des Büschels $\lambda \mapsto u_\lambda|_Y$ auf $H$ (Rang $\nu_H := \max_{\mu} \operatorname{rk}(u_\mu|_Y \text{ auf } H)$) sowie die übrigen Paket-14-Bedingungen — nur endlich viele Geraden in $(k')^2$ aus. Es existiert daher eine gute konstante Richtung $\lambda^{(1)} \in (k')^2$ und eine davon linear unabhängige konstante Richtung $\lambda^{(2)} \in (k')^2$ (sogar beide gut).
2. Der konstante Koordinatenwechsel $(a_1, a_2) \mapsto (a_{\lambda^{(1)}}, a_{\lambda^{(2)}})$ durch eine Matrix in $\mathrm{GL}_2(k')$ lässt die Räume $P_1, S, C, H, W, K', U, U_S, \mathscr{D}_S, \mathcal{M}$, die Trägermengen $\Omega, Y$, die Abbildung $\psi$, die kombinierte $c$-Paar-Injektivität auf $H^2$ sowie die bewegte Struktur ($\dot{a}'_i = -b'_i$, $u_B \in S$) unverändert.
3. Sämtliche LP-Größen $\varepsilon, \sigma, R, \nu$ beziehen sich einheitlich auf die **eine** gute Richtung $\lambda^{(1)}$ (insbesondere $\nu = \operatorname{rk}(u_{\lambda^{(1)}}|_Y \text{ auf } H_{\lambda^{(1)}})$). In (13) wird $u_2|_Y$ ausschließlich auf dem **richtungsunabhängigen** Raum $H$ ausgewertet, *nicht* auf $H_{\lambda^{(2)}}$. Weil $\lambda^{(1)}$ den Rang des linearen Büschels $\mu \mapsto u_\mu|_Y$ auf $H$ maximiert und $H \subseteq H_{\lambda^{(1)}}$ gilt, erfüllt **jede** Richtung $\lambda^{(2)}$ automatisch
\[
\operatorname{rk}(u_{\lambda^{(2)}}|_Y \text{ auf } H) \le \nu_H = \operatorname{rk}(u_{\lambda^{(1)}}|_Y \text{ auf } H) \le \operatorname{rk}(u_{\lambda^{(1)}}|_Y \text{ auf } H_{\lambda^{(1)}}) = \nu.
\]
(Dasselbe Argument trägt bereits für C4–C5 in R43, `chatgpt-gegenlesung-r43.md` §1.1.) Bemerkenswert ist, dass Richtung 2 für §5.1–§5.3 nicht einmal selbst „gut“ sein muss; lineare Unabhängigkeit von $\lambda^{(1)}$ genügt. Damit gilt $\operatorname{codim}_{U_S} V_2 \le \zeta + \nu$, also (13).

**hergeleitet (Prosa)** — *Prüfung von (14) mit Vorzeichen.* Für $f \in V_2$ gilt $u_1(h_f) = f \in U_S$, $w_1(h_f) = 0$, $g_f := u_2(h_f) \in S$ mit $g_f|_Y = 0$ (also $g_f \in U_S$), $w_f := w_2(h_f) \in K'$ mit $w_f|_Y = b_0 g_f|_Y = 0$ (also $w_f \in U$), sowie $m(h_f) = a_1 g_f - a_2 f \in S$ mit $m(h_f)|_Y = 0$ (also $m(h_f) \in U_S$). Die gerichteten $\delta$-Gleichungen lauten $c_1 \psi(h_f) = b_0 f$ und $c_2 \psi(h_f) = b_0 g_f - w_f$. Einsetzen in (11) gibt ohne Division:
\[
\begin{aligned}
\delta(m(h_f), w(h_f))
&= c_2 f - c_1 g_f - a_2(c_1 \psi(h_f)) + a_1(c_2 \psi(h_f)) \\
&= c_2 f - c_1 g_f - a_2 b_0 f + a_1(b_0 g_f - w_f) \\
&= c_2 f - c_1 g_f + b_0(a_1 g_f - a_2 f) - a_1 w_f \\
&= c_2 f - c_1 g_f + b_0 m(h_f) - a_1 w_f.
\end{aligned}
\]
Alle Vorzeichen stimmen exakt. (Gegenprobe direkt aus (10) durch Subtraktion von $b_0 m(h_f)$: $w(h_f) = (c_1 + a_1 b_0)g_f - (c_2 + a_2 b_0)f + a_2 b_0 f - a_1(b_0 g_f - w_f) = c_1 g_f - c_2 f + a_1 w_f$.)

**hergeleitet (Prosa)** — *Prüfung von (15) und (16).* Umstellen von (14) liefert
\[
c_2 f = \delta(m(h_f), w(h_f)) - b_0 m(h_f) + a_1 w_f + c_1 g_f.
\]
Hierbei liegen $\delta(m(h_f), w(h_f)) \in \mathcal{M}$, $b_0 m(h_f) \in b_0 U_S \subseteq \mathcal{M}$, $w_f \in U \subseteq \mathcal{M}$ und $c_1 g_f \in c_1 U_S$, also $c_2 V_2 \subseteq \mathcal{M} + a_1 \mathcal{M} + c_1 U_S = X$, exakt (15). Zusatzbeobachtung: Da $\delta(m(h_f), w(h_f)) - b_0 m(h_f) = -w(h_f)$ und $w(h_f) \in K'$ wegen $w(h_f)|_Y = b_0 m(h_f)|_Y = 0$ direkt in $U \subseteq \mathcal{M}$ liegt, gilt sogar $c_2 V_2 \subseteq U + a_1 U + c_1 U_S \subseteq X$; für (15) wird die globale $S$-Wertigkeit $m(h_f) \in S$ also nicht einmal zwingend gebraucht. Mit einer Ergänzung $U_S = V_2 \oplus L_2$, $\dim L_2 = \operatorname{codim}_{U_S} V_2 \le \zeta + \nu$, folgt $X + c_2 U_S = X + c_2 V_2 + c_2 L_2 = X + c_2 L_2$ und
\[
\dim(X + c_2 U_S) \le \dim \mathcal{M} + \dim(a_1 \mathcal{M}) + \dim(c_1 U_S) + \dim(c_2 L_2) \le 2(D_S - a''_S) + u_S + \zeta + \nu,
\]
exakt (16) (auch für Randfälle wie $V_2 = 0$, $U_S = 0$ oder $\zeta + \nu > u_S$).

---

## 4. Kontrollpunkt 4 — Lift und Rangkosten (§5.3)

**hergeleitet (Prosa)** — Urteil: **trägt**.

**hergeleitet (Prosa)** — *Prüfung von (17).* Die Liftidentität `chatgpt-restprofile-9-11.md` §0 (2) bzw. `chatgpt-gegenlesung-r43.md` §0 (I) lautet für $h \in H$: $\psi(a_1 h) = a_1 \psi(h) + u_1(h)|_\Omega - c_1 h$. Umstellen nach $c_1 h$ und koordinatenweise Multiplikation mit $c_1$ bzw. $c_2$ liefert charakteristikfrei exakt (17):
\[
c_1^2 h = a_1 c_1 \psi(h) + c_1 u_1(h)|_\Omega - c_1 \psi(a_1 h), \qquad
c_1 c_2 h = a_1 c_2 \psi(h) + c_2 u_1(h)|_\Omega - c_2 \psi(a_1 h).
\]
Für $h \in W$ liegen sowohl $h$ als auch $a_1 h$ in $H$, daher $\psi(h), \psi(a_1 h) \in \mathcal{B}$ und nach (7) alle vier $\psi$-Terme in $\mathcal{M}$ bzw. $a_1 \mathcal{M}$.

**hergeleitet (Prosa)** — *Prüfung von (18) und $\dim(c_1^2 W + c_1 c_2 W) = 2s$.* Die Abbildung $h \mapsto u_1(h)|_Y$ auf $H$ hat Rang $\le \nu$ (da $H \subseteq H_1$). Ihr Kern $H_0 \subseteq H$ erfüllt $u_1(H_0) \subseteq S \cap F^\Omega = U_S$. Wählt man eine Ergänzung $H = H_0 \oplus H_1'$ mit $\dim H_1' \le \nu$ und setzt $V_3 = \{u_1(h')|_\Omega : h' \in H_1'\} \subseteq F^\Omega$ (mit Nullfortsetzung auf $Y$), so gilt $\dim V_3 \le \nu$ und $u_1(H)|_\Omega \subseteq U_S + V_3$. Einsetzen in (17) gibt für jedes $h \in W$:
\[
c_1^2 h \in a_1 \mathcal{M} + c_1 U_S + c_1 V_3 + \mathcal{M} = X + c_1 V_3, \qquad
c_1 c_2 h \in a_1 \mathcal{M} + c_2 U_S + c_2 V_3 + \mathcal{M} \subseteq X + c_2 U_S + c_2 V_3,
\]
also $c_1^2 W + c_1 c_2 W \subseteq X + c_2 U_S + c_1 V_3 + c_2 V_3$, genau (18). Zur Dimension der linken Seite: Die lineare Abbildung $\Psi: W \times W \to F^\Omega$, $(h, k) \mapsto c_1^2 h + c_1 c_2 k = c_1(c_1 h + c_2 k)$, ist injektiv. Denn $c_1 h + c_2 k$ ist auf $\Omega$ getragen ($c_i|_Y = 0$), und für die gute Richtung 1 gilt $c_1(\omega) \ne 0$ an jeder Stelle $\omega \in \Omega$; aus $c_1(c_1 h + c_2 k) = 0$ folgt daher $c_1 h + c_2 k = 0$. Da $h, k \in W \subseteq H$ und die kombinierte $c$-Paar-Injektivität auf $H^2$ unter dem Koordinatenwechsel in $\mathrm{GL}_2(k')$ erhalten bleibt, folgt $h = k = 0$. Somit $\dim(c_1^2 W + c_1 c_2 W) = 2s$.

**hergeleitet (Prosa)** — *Prüfung von (19), (N0) und (N1).* Aus (18), (16) und $\dim(c_i V_3) \le \dim V_3 \le \nu$ ergibt sich unmittelbar
\[
2s \le 2(D_S - a''_S) + u_S + \zeta + \nu + 2\nu = 2(D_S - a''_S) + u_S + \zeta + 3\nu,
\]
exakt (19). Einsetzen von $\zeta = D_S - (B + R)$ aus (9) liefert
\[
2s + B + R + 2a''_S \le 3 D_S + u_S + 3\nu, \tag{N0}
\]
und weiteres Einsetzen von $a''_S \ge R$ aus (7) sowie $D_S \le g + u_S + d_\Omega + q$ aus (8) liefert
\[
2s + B + 3R \le 3g + 4u_S + 3d_\Omega + 3q + 3\nu. \tag{N1}
\]
Alle Schritte sind elementar, charakteristikfrei und ohne Lücke.

---

## 5. Kontrollpunkt 5 — Viererschicht und Zertifikat (§5.4, §5.5, Anhang A)

**hergeleitet (Prosa)** — Urteil: **trägt**.

**hergeleitet (Prosa)** — *Viererschicht (21) und (22).* Unter $g = 0$, $u = 2d$, $\nu = 0$ erzwingen $\ell_0 = g + d_\Omega + q - u = d_\Omega + q - 2d \ge 0$, $d_\Omega \le d$ und $q \le g + d = d$ genau $d_\Omega = q = d$ und $\ell_0 = 0$. Wegen $g = 0$ ist $S = K'$, $U_S = U$ ($u_S = 2d$) und $D_S = \Delta_A = 4d$. Bei voller Sättigung $B + R = 4d$ ergibt K2 (5) $a''_S = a'' = R$ und $\zeta = 0$; (19) wird zu $2s \le 2(4d - R) + 2d = 10d - 2R$, also nach ganzzahliger Division durch $2$ genau $s + R \le 5d$ (21). Ohne volle Sättigung liefert (N1) unmittelbar $2s + B + 3R \le 4(2d) + 3d + 3d = 14d$, also $B + R \le \min(4d, 14d - 2s - 2R)$ (22). An der alten Ecke ($m = 83$, $d = 9$, $s = 48$, $B = 36$, $R = 0$) ergibt (22) links $132$ gegen rechts $126$ (Verstoß $6$, bzw. $B + R \le 10d/3$ statt $4d$). Für $d = 1$ ($B_{10}, B_{11}, E_{11}$) folgt aus $\ell_0 = 0$ und $S = K'$ tatsächlich $a''_S = a_b \le 1$, und (N0) lautet $2s + B + R + 2a_b \le 14$, was alle dortigen Hilfstupel mit Reserve erfüllen.

**hergeleitet (Prosa)** — *Ganzzahliges Zertifikat (23), (N2) und (24).* Alle Gewichte in §5.5 wurden exakt per Hand und unabhängig mit `fractions.Fraction` (Anhang B) nachgerechnet:
- Gleichungssumme $106 \cdot \mathrm{DIM1} + 10 \cdot \mathrm{DIM3} + 50 \cdot (v - n + s)$:
  $136x - 56v - 156g - 262d - 262e - 106h^* + 50s = 30m$.
- Summe der 11 mit nichtnegativen Gewichten $(30, 18, 6, 18, 41, 25, 49, 4, 4, 24, 7)$ multiplizierten $\le 0$-Ungleichungen:
  $50s + 26R - 156g - 262d \le 0$ (sämtliche Koeffizienten von $t, B, EE, \kappa, \nu, d_\Omega, q, u, u_S$ heben sich exakt zu $0$ weg).
- Subtraktion der Ungleichungssumme von der Gleichungssumme liefert exakt
  \[
  136x \ge 30m + 56v + 262e + 106h^* + 26R. \tag{23}
  \]
- Ganzzahlige Division durch $2$ ergibt $68x \ge 15m + 28v + 131e + 53h^* + 13R$ (N2). Mit $x = 5r - 24m$ und Nichtnegativität von $v, e, h^*, R$ folgt $340r \ge (1632 + 15)m = 1647m$, und über die Rangbrücke (`chatgpt-gegenlesung-r43.md` §5.2) $1647m \le 340 R_K(\langle 3, 2, m \rangle)$ (24) über jedem Körper. Keine der 11 Ungleichungen benutzt LPQ oder $\delta_T$; alle 11 gelten im selben bewegten Rahmen für allgemeines $d$ und in jeder Charakteristik (insbesondere auch $u_S \le d + q$ durch Rang-Nullität von $Pb_0|_{U_S}$ mit Kern $U_S \cap L_0 \subseteq A$ der Dimension $\le d$ und Bild in $P(F^\Omega)$ der Dimension $\le q$). Auch der angegebene Primalpunkt bei $m = 340$ erfüllt sämtliche Gleichungen und Ungleichungen (mit $\delta_T = 96$ für LPQ bzw. $\delta_T = 0$ ohne LPQ) exakt.

**hergeleitet (Prosa)** — *Ausführung des Skripts aus Anhang A.* Das Skript aus `chatgpt-ecke-deltaA-vier.md` Anhang A wurde unverändert unter Python 3.12 (SymPy + SciPy/HiGHS) ausgeführt (vollständige Rohausgabe in Anhang A). Alle 11 Läufe bestehen sämtliche exakten `assert`-Prüfungen (Primalzulässigkeit, Dualzulässigkeit, Nichtnegativität, starke Dualität) mit Exitcode 0. Sämtliche 11 Optimalwerte `x`, `r/m` und alle Primalpunkte stimmen **identisch** mit der Vorlage überein. Wie erwartet treten Abweichungen ausschließlich bei einzelnen nicht eindeutigen dualen Multiplikatoren auf (etwa in `Schnitt nur D_S` und `Schnitt nur D_S ohne LPQ`, wo unser Lauf die äquivalente Gleichungsbasis `DIM1: 7/17, DIM2: 5/68` statt `DIM1: 53/68, DIM3: 5/68, v=n-s: 25/68` sowie mit LPQ `EE<=2R: 31/136` mit Rest `EE: 13/136` statt `R: 13/68` wählt).

**offen** — Diese Gegenlesung prüft die Prosa-Herleitung, die Vorzeichen, die Rahmenverträglichkeit und die rationalen LP-Zertifikate auf Grundlage der im Auftrag genannten Quellen; die darin übernommenen Lean-Bausteine aus den nicht geöffneten Paketen wurden nicht aus dem Lean-Quellcode kontrolliert, und es fand keine Lean-Formalisierung statt. Der oben vermerkte Zusatzbefund $D_S = u + d_\Omega + q$ (mit LP-Wert $591/122$ ohne LPQ) ist neue Prosa dieser Gegenlesung und bedarf seinerseits einer unabhängigen Prüfung.

---

## Anhang A — Rohausgabe des Skripts aus Anhang A der Vorlage

**hergeleitet (Prosa)** — Unveränderter Lauf des Python-Skripts aus `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` Anhang A (Python 3.12.16, SymPy, SciPy/HiGHS, Exitcode 0):

```text
Kette x= 6/31 r/m= 150/31
primal: {'x': '6/31', 'd': '3/31', 'n': '18/31', 's': '18/31', 't': '6/31', 'B': '12/31', 'eps': '6/31', 'sig': '6/31', 'u': '6/31', 'dO': '3/31', 'q': '3/31', 'us': '6/31'}
dual eq: {'DIM2': '5/31', 'DIM3': '-3/31', 'v=n-s': '-15/31'}
dual le (subtract): {'s<=t+B': '10/31', '2t<=B+2R': '5/31', 'B+R<=eps+sig': '15/31', 'eps<=g+2d': '25/62', 'nu+sig<=g+2d': '25/62', 'dO<=d': '5/31', 'q<=g+d': '5/31', 'nu<=ell0': '5/62', 'eps+sig<=DeltaA': '5/62'}
rest: {'v': '15/31', 'e': '60/31', 'h': '25/31', 'R': '5/31', 'nu': '15/31'}
ohne R43 x= 78/373 r/m= 1806/373
primal: {'x': '78/373', 'd': '39/373', 'n': '216/373', 's': '216/373', 't': '72/373', 'B': '144/373', 'R': '12/373', 'EE': '24/373', 'eps': '78/373', 'sig': '78/373', 'dT': '144/373', 'u': '78/373', 'dO': '39/373', 'q': '39/373', 'us': '78/373'}
dual eq: {'DIM1': '295/373', 'DIM3': '26/373', 'v=n-s': '40/373'}
dual le (subtract): {'s<=t+B': '40/373', '2t<=B+2nu': '20/373', 'EE<=2R': '90/373', 'Q19': '180/373', 'LPQ': '30/373', 'dT<=2(n-B)': '30/373'}
rest: {'v': '105/373', 'g': '65/373', 'e': '720/373', 'h': '265/373', 'nu': '20/373'}
voll x= 18/83 r/m= 402/83
primal: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
dual eq: {'DIM1': '65/83', 'DIM3': '6/83', 'v=n-s': '30/83'}
dual le (subtract): {'s<=t+B': '25/83', 'EE<=2R': '15/83', 'B+R<=eps+sig': '15/166', 'R43': '5/83', 'kap<=B+EE-2t': '15/83', 'Q19': '65/166', 'dO<=d': '15/83', 'q<=g+d': '15/83', 'nu<=ell0': '15/166', 'eps+sig<=DeltaA': '15/166'}
rest: {'v': '35/83', 'e': '160/83', 'h': '65/83', 'R': '10/83', 'nu': '20/83'}
dT=0 x= 6/25 r/m= 606/125
primal: {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '39/250', 'B': '21/50', 'R': '3/50', 'EE': '3/25', 'eps': '6/25', 'sig': '6/25', 'kap': '57/250', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25'}
dual eq: {'DIM1': '19/25', 'DIM3': '2/25'}
dual le (subtract): {'EE<=2R': '6/25', 'B+R<=eps+sig': '1/10', 'Q19': '19/50', 'LPQ': '2/25', 'dO<=d': '1/5', 'q<=g+d': '1/5', 'nu<=ell0': '1/10', 'eps+sig<=DeltaA': '1/10', 'dT=0': '2/25'}
rest: {'v': '9/25', 'e': '48/25', 'h': '17/25', 'nu': '4/25'}
u<=d (bedingt) x= 12/47 r/m= 228/47
primal: {'x': '12/47', 'd': '6/47', 'n': '27/47', 's': '27/47', 't': '9/47', 'B': '18/47', 'eps': '12/47', 'sig': '6/47', 'nu': '6/47', 'dT': '3/47', 'u': '6/47', 'dO': '6/47', 'q': '6/47', 'us': '6/47'}
dual eq: {'DIM1': '35/47', 'DIM3': '4/47', 'v=n-s': '20/47'}
dual le (subtract): {'s<=t+B': '20/47', 'EE<=2R': '10/47', 'B+R<=eps+sig': '55/94', 'kap<=B+EE-2t': '10/47', 'Q19': '5/94', 'dO<=d': '25/47', 'q<=g+d': '25/47', 'us<=u': '5/47', 'sig<=us': '5/94', 'eps-nu<=us': '5/94', 'eps+sig<=DeltaA': '25/47', 'u<=d': '30/47'}
rest: {'v': '15/47', 'e': '90/47', 'h': '35/47', 'R': '10/47', 'kap': '10/47'}
K2 x= 18/83 r/m= 402/83
primal: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
dual eq: {'DIM1': '65/83', 'DIM3': '6/83', 'v=n-s': '20/83'}
dual le (subtract): {'s<=t+B': '50/249', 'EE<=2R': '20/83', 'R43': '10/249', 'kap<=B+EE-2t': '10/83', 'Q19': '65/166', 'LPQ': '10/249', 'dT<=2(n-B)': '10/249', 'dO<=d': '15/83', 'q<=g+d': '15/83', 'nu<=ell0': '15/166', 'K2': '15/166'}
rest: {'v': '85/249', 'e': '160/83', 'h': '185/249', 'nu': '40/249'}
neuer Schnitt x= 7/32 r/m= 155/32
primal: {'x': '7/32', 'g': '1/96', 'd': '5/48', 'n': '7/12', 's': '7/12', 't': '7/48', 'B': '7/16', 'eps': '7/32', 'sig': '7/32', 'dT': '7/24', 'kap': '7/48', 'u': '11/48', 'dO': '5/48', 'q': '11/96', 'us': '7/32'}
dual eq: {'DIM1': '5/12', 'DIM2': '7/96', 'v=n-s': '-5/32'}
dual le (subtract): {'s<=t+B': '25/192', 'EE<=2R': '15/64', 'R43': '5/192', 'kap<=B+EE-2t': '5/64', 'Q19': '25/64', 'LPQ': '5/96', 'dT<=2(n-B)': '5/96', 'dO<=d': '35/192', 'q<=g+d': '35/192', 'nu<=ell0': '5/48', 'Schnitt': '5/192'}
rest: {'v': '5/16', 'e': '185/96', 'h': '35/48', 'nu': '5/48'}
neuer Schnitt mit u_S x= 9/41 r/m= 993/205
primal: {'x': '9/41', 'g': '3/205', 'd': '21/205', 'n': '24/41', 's': '24/41', 't': '6/41', 'B': '18/41', 'eps': '9/41', 'sig': '9/41', 'dT': '12/41', 'kap': '6/41', 'u': '48/205', 'dO': '21/205', 'q': '24/205', 'us': '9/41'}
dual eq: {'DIM1': '17/41', 'DIM2': '3/41', 'v=n-s': '-7/41'}
dual le (subtract): {'s<=t+B': '25/246', 'EE<=2R': '19/82', 'R43': '5/246', 'kap<=B+EE-2t': '5/82', 'Q19': '29/82', 'LPQ': '7/123', 'dT<=2(n-B)': '7/123', 'dO<=d': '15/82', 'q<=g+d': '21/82', 'nu<=ell0': '3/41', 'us<=d+q': '3/41', 'SchnittS': '3/82'}
rest: {'v': '37/123', 'e': '79/41', 'h': '89/123', 'nu': '1/123'}
Schnitt mit delta(D_S) x= 24/109 r/m= 528/109
primal: {'x': '24/109', 'g': '2/109', 'd': '11/109', 'n': '64/109', 's': '64/109', 't': '16/109', 'B': '48/109', 'eps': '24/109', 'sig': '24/109', 'dT': '32/109', 'kap': '16/109', 'u': '26/109', 'dO': '11/109', 'q': '13/109', 'us': '24/109'}
dual eq: {'DIM1': '45/109', 'DIM2': '8/109', 'v=n-s': '-15/218'}
dual le (subtract): {'s<=t+B': '75/436', 'EE<=2R': '25/109', 'R43': '15/436', 'kap<=B+EE-2t': '45/436', 'Q19': '35/109', 'LPQ': '5/218', 'dT<=2(n-B)': '5/218', 'dO<=d': '20/109', 'q<=g+d': '35/109', 'nu<=ell0': '5/109', 'us<=d+q': '15/109', 'SchnittSS': '5/109'}
rest: {'v': '40/109', 'e': '210/109', 'h': '165/218', 'EE': '25/436'}
Schnitt nur D_S x= 15/68 r/m= 1647/340
primal: {'x': '15/68', 'g': '3/340', 'd': '9/85', 'n': '99/170', 's': '99/170', 't': '3/20', 'B': '147/340', 'eps': '15/68', 'sig': '18/85', 'nu': '3/340', 'dT': '24/85', 'kap': '9/68', 'u': '15/68', 'dO': '9/85', 'q': '39/340', 'us': '15/68'}
dual eq: {'DIM1': '7/17', 'DIM2': '5/68'}
dual le (subtract): {'s<=t+B': '15/68', 'EE<=2R': '31/136', 'R43': '3/68', 'kap<=B+EE-2t': '9/68', 'Q19': '41/136', 'dO<=d': '25/136', 'q<=g+d': '49/136', 'nu<=ell0': '1/34', 'us<=u': '1/34', 'us<=d+q': '3/17', 'SchnittSSS': '7/136'}
rest: {'v': '7/17', 'e': '131/68', 'h': '53/68', 'EE': '13/136'}
Schnitt nur D_S ohne LPQ x= 15/68 r/m= 1647/340
primal: {'x': '15/68', 'g': '3/340', 'd': '9/85', 'n': '99/170', 's': '99/170', 't': '3/20', 'B': '147/340', 'eps': '15/68', 'sig': '18/85', 'nu': '3/340', 'kap': '9/68', 'u': '15/68', 'dO': '9/85', 'q': '39/340', 'us': '15/68'}
dual eq: {'DIM1': '7/17', 'DIM2': '5/68'}
dual le (subtract): {'s<=t+B': '15/68', 'EE<=2R': '9/68', 'R43': '3/68', 'kap<=B+EE-2t': '9/68', 'Q19': '41/136', 'dO<=d': '25/136', 'q<=g+d': '49/136', 'nu<=ell0': '1/34', 'us<=u': '1/34', 'us<=d+q': '3/17', 'SchnittSSS': '7/136'}
rest: {'v': '7/17', 'e': '131/68', 'h': '53/68', 'R': '13/68'}
```

---

## Anhang B — Eigenes Prüfskript und Rohausgabe

**hergeleitet (Prosa)** — Eigenständiges Python-Prüfskript (exakte `fractions.Fraction`-Prüfung von (23) und dem $m=340$-Primalpunkt, punktweise Vorzeichen- und Identitätsprüfung über $\mathbb{F}_{2^4}$ und $\mathbb{F}_7$ sowie exakte LP-Rechnung für den Zusatzbefund $D_S = u + d_\Omega + q$):

```python
"""Unabhaengige Gegenpruefung zu chatgpt-ecke-deltaA-vier.md (§4, §5).
Teil 1: Exakte Fraction-Pruefung des Zertifikats (23), des Primalpunkts (m=340)
        und der Viererschicht (21)/(22) an der alten Ecke (m=83).
Teil 2: Punktweise Identitaetstests (4), (10), (11), (14), (17) ueber GF(2^4) und GF(7).
Teil 3: Zusatzbefund — exaktes LP mit D_S = u + d_Omega + q (ohne LPQ).
"""
from fractions import Fraction as F
import random
from sympy import Matrix, Rational as Q
from sympy.solvers.simplex import linprog
from scipy.optimize import linprog as float_lp

# --- Teil 1: Exakte Zertifikats- und Primalpunktpruefung ---
V = 'x v g d e h n s t B R EE eps sig nu dT kap u dO q us'.split()
idx = {k: i for i, k in enumerate(V)}
def vec(**kw): return [F(kw.get(k, 0)) for k in V]

eqs = {
    'DIM1': (vec(x=1, v=-1, g=-1, d=-2, e=-2, h=-1), F(0)),
    'DIM2': (vec(s=5, x=8, g=-10, d=-15, e=-15, h=-5), F(3)),
    'DIM3': (vec(n=5, x=3, g=-5, d=-5, e=-5), F(3)),
    'v=n-s': (vec(v=1, n=-1, s=1), F(0)),
}
les = {
    's<=t+B': vec(s=1, t=-1, B=-1),
    '2t<=B+EE': vec(t=2, B=-1, EE=-1),
    '2t<=B+2nu': vec(t=2, B=-1, nu=-2),
    '2t<=B+2R': vec(t=2, B=-1, R=-2),
    'EE<=d': vec(EE=1, d=-1),
    'EE<=2R': vec(EE=1, R=-2),
    'B+R<=eps+sig': vec(B=1, R=1, eps=-1, sig=-1),
    'eps<=g+2d': vec(eps=1, g=-1, d=-2),
    'nu+sig<=g+2d': vec(nu=1, sig=1, g=-1, d=-2),
    'nu<=eps': vec(nu=1, eps=-1),
    't<=s': vec(t=1, s=-1),
    't<=n-B': vec(t=1, n=-1, B=1),
    'B<=n': vec(B=1, n=-1),
    'R<=d': vec(R=1, d=-1),
    'R43': vec(s=1, t=-1, kap=-3, nu=-4),
    'kap<=B': vec(kap=1, B=-1),
    'kap<=B+EE-2t': vec(kap=1, B=-1, EE=-1, t=2),
    'Q19': vec(B=1, R=1, g=-2, d=-4, nu=1),
    'LPQ': vec(n=5, B=-6, v=-5, nu=-4, h=-1, EE=-3, dT=-1),
    'dT<=h+v+B': vec(dT=1, h=-1, v=-1, B=-1),
    'dT<=2v+B': vec(dT=1, v=-2, B=-1),
    'dT<=2(n-B)': vec(dT=1, n=-2, B=2),
    'dO<=d': vec(dO=1, d=-1),
    'q<=g+d': vec(q=1, g=-1, d=-1),
    'nu<=ell0': vec(u=1, nu=1, g=-1, dO=-1, q=-1),
    'us<=u': vec(us=1, u=-1),
    'us<=d+q': vec(us=1, d=-1, q=-1),
    'sig<=us': vec(sig=1, us=-1),
    'eps-nu<=us': vec(eps=1, nu=-1, us=-1),
    'eps+sig<=DeltaA': vec(eps=1, sig=1, u=-1, g=-1, dO=-1, q=-1),
    'N1': vec(s=2, B=1, R=3, g=-3, us=-4, dO=-3, q=-3, nu=-3),
}

eq_w = {'DIM1': 106, 'DIM3': 10, 'v=n-s': 50}
le_w = {
    's<=t+B': 30, 'EE<=2R': 18, 'R43': 6, 'kap<=B+EE-2t': 18,
    'Q19': 41, 'dO<=d': 25, 'q<=g+d': 49, 'nu<=ell0': 4,
    'us<=u': 4, 'us<=d+q': 24, 'N1': 7,
}
assert all(w >= 0 for w in le_w.values())
lhs = [F(0)] * len(V); rhs = F(0)
for name, w in eq_w.items():
    r, b = eqs[name]
    lhs = [a + w * c for a, c in zip(lhs, r)]
    rhs += w * b
for name, w in le_w.items():
    lhs = [a - w * c for a, c in zip(lhs, les[name])]
rest = {k: -lhs[i] for i, k in enumerate(V) if k != 'x' and lhs[i] != 0}
assert lhs[idx['x']] == 136 and rhs == 30 and all(v > 0 for v in rest.values())
print("Teil 1 — Zertifikat (23): 136*x >=", rhs, "+", " + ".join(f"{v}*{k}" for k, v in rest.items()))
print("Teil 1 — (N2): 68*x >=", rhs / 2, "+", " + ".join(f"{v/2}*{k}" for k, v in rest.items()),
      "| Steigung:", (24 + F(15, 68)) / 5)

z340 = {
    'x': F(75, 340), 'g': F(3, 340), 'd': F(36, 340), 'n': F(198, 340), 's': F(198, 340),
    't': F(51, 340), 'B': F(147, 340), 'eps': F(75, 340), 'sig': F(72, 340), 'nu': F(3, 340),
    'kap': F(45, 340), 'dT': F(96, 340), 'u': F(75, 340), 'us': F(75, 340), 'dO': F(36, 340), 'q': F(39, 340),
}
zv = [z340.get(k, F(0)) for k in V]
assert all(v >= 0 for v in zv)
assert all(sum(a * c for a, c in zip(r, zv)) == b for r, b in eqs.values())
assert all(sum(a * c for a, c in zip(r, zv)) <= 0 for r in les.values())
print("Teil 1 — Primalpunkt m=340 (mit LPQ, dT=96/340): alle Zeilen exakt erfuellt.")
# Alte Ecke m=83 in (N1):
s83, B83, R83, d83 = 48, 36, 0, 9
print(f"Teil 1 — Alte Ecke m=83 in (22): LHS={2*s83+B83+3*R83}, RHS={14*d83}, Verstoss={2*s83+B83+3*R83-14*d83}")

# --- Teil 2: Punktweise Identitaetstests ueber GF(2^4) und GF(7) ---
class GF16:
    IRR = 0b10011
    def __init__(self, v): self.v = v & 0xF
    def __add__(self, o): return GF16(self.v ^ o.v)
    def __sub__(self, o): return GF16(self.v ^ o.v)
    def __neg__(self): return self
    def __mul__(self, o):
        a, b, r = self.v, o.v, 0
        for _ in range(4):
            if b & 1: r ^= a
            a <<= 1
            if a & 0x10: a ^= self.IRR
            b >>= 1
        return GF16(r)
    def inv(self):
        return next(GF16(i) for i in range(1, 16) if (self * GF16(i)).v == 1)
    def __eq__(self, o): return self.v == o.v
    @staticmethod
    def rand(rng): return GF16(rng.randrange(16))

class GF7:
    def __init__(self, v): self.v = v % 7
    def __add__(self, o): return GF7(self.v + o.v)
    def __sub__(self, o): return GF7(self.v - o.v)
    def __neg__(self): return GF7(-self.v)
    def __mul__(self, o): return GF7(self.v * o.v)
    def inv(self): return GF7(pow(self.v, 5, 7))
    def __eq__(self, o): return self.v == o.v
    @staticmethod
    def rand(rng): return GF7(rng.randrange(7))

def check_pointwise(Field, label, trials=500):
    rng = random.Random(42)
    bad = {k: 0 for k in ('eq4', 'eq4_dir', 'eq10_m', 'eq10_w', 'eq11', 'eq14', 'eq17')}
    for _ in range(trials):
        a0 = Field(1); a1, a2 = Field.rand(rng), Field.rand(rng)
        b0, b1, b2 = Field.rand(rng), Field.rand(rng), Field.rand(rng)
        c1, c2 = b1 - a1 * b0, b2 - a2 * b0
        j1, j2 = Field.rand(rng), Field.rand(rng); j0 = -(a1 * j1 + a2 * j2)
        pj0, pj1, pj2 = Field.rand(rng), Field.rand(rng), Field.rand(rng)
        theta = b0 * j0 + b1 * j1 + b2 * j2
        uB = a0 * pj0 + a1 * pj1 + a2 * pj2 - theta
        wB = b0 * pj0 + b1 * pj1 + b2 * pj2
        if b0 * uB - wB != -(c1 * (pj1 + b0 * j1) + c2 * (pj2 + b0 * j2)):
            bad['eq4'] += 1
        h, ph, pa1h, pa2h = [Field.rand(rng) for _ in range(4)]
        u1, u2 = pa1h - a1 * ph + c1 * h, pa2h - a2 * ph + c2 * h
        w1, w2 = b0 * pa1h - b1 * ph, b0 * pa2h - b2 * ph
        psi_h, psi_a1h = ph + b0 * h, pa1h + b0 * (a1 * h)
        if b0 * u1 - w1 != c1 * psi_h or b0 * u2 - w2 != c2 * psi_h:
            bad['eq4_dir'] += 1
        theta_m = b1 * (a2 * h) + b2 * (-(a1 * h))
        m_val = a1 * pa2h - a2 * pa1h - theta_m
        w_val = b1 * pa2h - b2 * pa1h
        if m_val != a1 * u2 - a2 * u1: bad['eq10_m'] += 1
        if w_val != b1 * u2 - b2 * u1 + (a2 * c1 - a1 * c2) * psi_h: bad['eq10_w'] += 1
        if b0 * m_val - w_val != c2 * u1 - c1 * u2 - (a2 * c1 - a1 * c2) * psi_h: bad['eq11'] += 1
        if b0 != Field(0):
            pa1h_0 = b0.inv() * (b1 * ph)
            u1_0 = pa1h_0 - a1 * ph + c1 * h
            m0 = a1 * u2 - a2 * u1_0
            w0 = b1 * u2 - b2 * u1_0 + (a2 * c1 - a1 * c2) * psi_h
            if b0 * m0 - w0 != c2 * u1_0 - c1 * u2 + b0 * m0 - a1 * w2:
                bad['eq14'] += 1
        if c1 * c1 * h != a1 * c1 * psi_h + c1 * u1 - c1 * psi_a1h: bad['eq17'] += 1
        if c1 * c2 * h != a1 * c2 * psi_h + c2 * u1 - c2 * psi_a1h: bad['eq17'] += 1
    assert all(v == 0 for v in bad.values())
    print(f"Teil 2 — {label} ({trials} Versuche): {bad}")

check_pointwise(GF16, "GF(2^4)")
check_pointwise(GF7, "GF(7)")

# --- Teil 3: Zusatzbefund exaktes D_S = u + d_Omega + q im LP (ohne LPQ) ---
def qrow(**kw): return [Q(kw.get(k, 0)) for k in V]
E_list = [(k, [Q(c.numerator, c.denominator) for c in r], Q(b.numerator, b.denominator)) for k, (r, b) in eqs.items()]
E_list.append(('dT=0', qrow(dT=1), Q(0)))
skip = {'LPQ', 'dT<=h+v+B', 'dT<=2v+B', 'dT<=2(n-B)', 'N1'}
A_list = [(k, [Q(c.numerator, c.denominator) for c in r], Q(0)) for k, r in les.items() if k not in skip]
A_list.append(('N1_exakt', qrow(s=2, B=1, R=3, u=-3, us=-1, dO=-3, q=-3, nu=-3), Q(0)))

c = qrow(x=1)
M = Matrix([r for _, r, _ in A_list]); b = Matrix([bv for _, _, bv in A_list])
G = Matrix([r for _, r, _ in E_list]); h = Matrix([bv for _, _, bv in E_list])
cc = Matrix(c)
val, z = linprog(c, M, b, G, h)
z = Matrix(z)
assert all(t >= 0 for t in z) and all(t >= 0 for t in b - M * z) and G * z == h and (cc.T * z)[0] == val
fp = float_lp(list(map(float, c)), A_ub=M.tolist(), b_ub=list(b),
              A_eq=G.tolist(), b_eq=list(h), bounds=(0, None), method='highs')
assert fp.success
cols = Matrix.hstack(G.T, -M.T, Matrix.eye(len(V)))
fw = list(fp.eqlin.marginals) + list(-fp.ineqlin.marginals) + list(fp.lower.marginals)
inds = [i for i, w in enumerate(fw) if abs(w) > 1e-8]
sol, params = cols[:, inds].gauss_jordan_solve(cc)
if params: sol = sol.subs({p: 0 for p in params})
wt = [Q(0)] * cols.cols
for i, w in zip(inds, sol): wt[i] = w
lam = Matrix(wt[:len(E_list)]); y = Matrix(wt[len(E_list):len(E_list)+len(A_list)])
rst = Matrix(wt[len(E_list)+len(A_list):])
assert all(t >= 0 for t in y) and all(t >= 0 for t in rst)
assert G.T * lam - M.T * y + rst == cc and (h.T * lam - b.T * y)[0] == val
print("Teil 3 — Zusatzbefund N1_exakt (D_S = u + dO + q, ohne LPQ): x =", val, "r/m =", (24 + val) / 5)
print("  primal:", {k: str(t) for k, t in zip(V, z) if t})
print("  dual eq:", {nm: str(t) for (nm, _, _), t in zip(E_list, lam) if t})
print("  dual le:", {nm: str(t) for (nm, _, _), t in zip(A_list, y) if t})
print("  rest:", {k: str(t) for k, t in zip(V, rst) if t})
```

**hergeleitet (Prosa)** — Rohausgabe (Python 3.12.16, Exitcode 0):

```text
Teil 1 — Zertifikat (23): 136*x >= 30 + 56*v + 262*e + 106*h + 26*R
Teil 1 — (N2): 68*x >= 15 + 28*v + 131*e + 53*h + 13*R | Steigung: 1647/340
Teil 1 — Primalpunkt m=340 (mit LPQ, dT=96/340): alle Zeilen exakt erfuellt.
Teil 1 — Alte Ecke m=83 in (22): LHS=132, RHS=126, Verstoss=6
Teil 2 — GF(2^4) (500 Versuche): {'eq4': 0, 'eq4_dir': 0, 'eq10_m': 0, 'eq10_w': 0, 'eq11': 0, 'eq14': 0, 'eq17': 0}
Teil 2 — GF(7) (500 Versuche): {'eq4': 0, 'eq4_dir': 0, 'eq10_m': 0, 'eq10_w': 0, 'eq11': 0, 'eq14': 0, 'eq17': 0}
Teil 3 — Zusatzbefund N1_exakt (D_S = u + dO + q, ohne LPQ): x = 27/122 r/m = 591/122
  primal: {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122'}
  dual eq: {'DIM1': '25/61', 'DIM2': '9/122'}
  dual le: {'s<=t+B': '25/122', 'EE<=2R': '15/122', 'R43': '5/122', 'kap<=B+EE-2t': '15/122', 'Q19': '65/244', 'dO<=d': '45/122', 'q<=g+d': '105/244', 'nu<=ell0': '45/244', 'us<=d+q': '15/244', 'N1_exakt': '15/244'}
  rest: {'v': '25/61', 'e': '235/122', 'h': '95/122', 'R': '25/122', 'nu': '25/244'}
```

---

## Anhang C — Konkrete bewegte Brent-Zerlegungen ($u_B \in S$, $D_S = u + d_\Omega + q$)

**hergeleitet (Prosa)** — Eigenes Python-Skript zur Prüfung von $u_B(j) \in S$, $w_B(j) \in K'$, $F^Y = K'_Y + b_0 S_Y$ und $D_S = u + d_\Omega + q \le g + u_S + d_\Omega + q$ an konkreten bewegten Brent-Zerlegungen von $\langle 3, 2, m \rangle$ (Strassen-Blöcke plus triviale Summanden, mit zufälligem Basiswechsel und optionalem redundantem Summandenpaar zur Erzeugung von $g = 1$) über $\mathbb{F}_{2^8}$ und $\mathbb{F}_{101}$:

```python
"""Pruefung konkreter bewegter Brent-Zerlegungen von <3,2,m> ueber GF(2^8) und GF(101).
Kontrolliert: u_B(j) in S (global), w_B(j) in K', F^Y = K'_Y + b_0 S_Y,
sowie D_S = u + d_Omega + q <= g + u_S + d_Omega + q (auch fuer g > 0).
"""
import random

class GF256:
    IRR = 0x11B
    def __init__(self, v): self.v = v & 0xFF
    def __add__(self, o): return GF256(self.v ^ o.v)
    def __sub__(self, o): return GF256(self.v ^ o.v)
    def __neg__(self): return self
    def __mul__(self, o):
        a, b, r = self.v, o.v, 0
        for _ in range(8):
            if b & 1: r ^= a
            a <<= 1
            if a & 0x100: a ^= self.IRR
            b >>= 1
        return GF256(r)
    def inv(self):
        assert self.v != 0
        res, base, e = GF256(1), self, 254
        while e:
            if e & 1: res = res * base
            base = base * base
            e >>= 1
        return res
    def __eq__(self, o): return self.v == o.v
    def __bool__(self): return self.v != 0
    @classmethod
    def zero(cls): return cls(0)
    @classmethod
    def one(cls): return cls(1)
    @classmethod
    def rand(cls, rng): return cls(rng.randrange(256))
    @classmethod
    def rand_nz(cls, rng): return cls(rng.randrange(1, 256))

class GF101:
    P = 101
    def __init__(self, v): self.v = v % self.P
    def __add__(self, o): return GF101(self.v + o.v)
    def __sub__(self, o): return GF101(self.v - o.v)
    def __neg__(self): return GF101(-self.v)
    def __mul__(self, o): return GF101(self.v * o.v)
    def inv(self):
        assert self.v != 0
        return GF101(pow(self.v, self.P - 2, self.P))
    def __eq__(self, o): return self.v == o.v
    def __bool__(self): return self.v != 0
    @classmethod
    def zero(cls): return cls(0)
    @classmethod
    def one(cls): return cls(1)
    @classmethod
    def rand(cls, rng): return cls(rng.randrange(cls.P))
    @classmethod
    def rand_nz(cls, rng): return cls(rng.randrange(1, cls.P))

def rref(rows, ncols, F):
    M = [list(r) for r in rows]
    pivots, row = [], 0
    for col in range(ncols):
        piv = next((r for r in range(row, len(M)) if M[r][col]), None)
        if piv is None: continue
        M[row], M[piv] = M[piv], M[row]
        inv = M[row][col].inv()
        M[row] = [x * inv for x in M[row]]
        for r in range(len(M)):
            if r != row and M[r][col]:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[row][c] for c in range(ncols)]
        pivots.append(col); row += 1
        if row == len(M): break
    return M[:row], pivots

def rank(rows, ncols, F): return len(rref(rows, ncols, F)[0])

def nullspace(rows, ncols, F):
    B, pivs = rref(rows, ncols, F)
    piv_set = set(pivs)
    basis = []
    for fc in (c for c in range(ncols) if c not in piv_set):
        v = [F.zero()] * ncols; v[fc] = F.one()
        for r, pc in enumerate(pivs): v[pc] = -B[r][fc]
        basis.append(v)
    return basis

def in_span(vec, basis, ncols, F):
    return rank(basis + [vec], ncols, F) == rank(basis, ncols, F)

def intersect(B1, B2, ncols, F):
    k1, k2 = len(B1), len(B2)
    if k1 == 0 or k2 == 0: return []
    eqs = [[B1[i][c] for i in range(k1)] + [-B2[j][c] for j in range(k2)] for c in range(ncols)]
    res = []
    for sol in nullspace(eqs, k1 + k2, F):
        v = [F.zero()] * ncols
        for i in range(k1):
            if sol[i]:
                for c in range(ncols): v[c] = v[c] + sol[i] * B1[i][c]
        res.append(v)
    return rref(res, ncols, F)[0]

def vmul(u, v): return [a * b for a, b in zip(u, v)]
def vadd(u, v): return [a + b for a, b in zip(u, v)]
def vsub(u, v): return [a - b for a, b in zip(u, v)]

def mat_mul(A, B, F):
    m, k, n = len(A), len(A[0]), len(B[0])
    C = [[F.zero() for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for t in range(k):
            if A[i][t]:
                for j in range(n): C[i][j] = C[i][j] + A[i][t] * B[t][j]
    return C

def rand_inv(n, F, rng):
    while True:
        M = [[F.rand(rng) for _ in range(n)] for _ in range(n)]
        if rank(M, n, F) == n: return M

def mat_inv(M, F):
    n = len(M)
    aug = [M[i] + [F.one() if i == j else F.zero() for j in range(n)] for i in range(n)]
    B, pivs = rref(aug, 2 * n, F)
    assert pivs == list(range(n))
    return [row[n:] for row in B]

def strassen_222(F):
    z, o, m1 = F.zero(), F.one(), -F.one()
    return [
        ([[o,z],[z,o]], [[o,z],[z,o]], [[o,z],[z,o]]),
        ([[z,z],[o,o]], [[o,z],[z,z]], [[z,z],[o,m1]]),
        ([[o,z],[z,z]], [[z,o],[z,m1]], [[z,o],[z,o]]),
        ([[z,z],[z,o]], [[m1,z],[o,z]], [[o,z],[o,z]]),
        ([[o,o],[z,z]], [[z,z],[z,o]], [[m1,o],[z,z]]),
        ([[m1,z],[o,z]], [[o,o],[z,z]], [[z,z],[z,o]]),
        ([[z,o],[z,m1]], [[z,z],[o,o]], [[o,z],[z,z]]),
    ]

def build_32m(m, F, rng, extra=0):
    z, o = F.zero(), F.one()
    prods, col = [], 0
    while col + 2 <= m:
        for A2, B2, C2 in strassen_222(F):
            A3 = [A2[0][:], A2[1][:], [z, z]]
            B3 = [[z]*m, [z]*m]; C3 = [[z]*m for _ in range(3)]
            for r in range(2):
                for c in range(2):
                    B3[r][col + c] = B2[r][c]; C3[r][col + c] = C2[r][c]
            prods.append((A3, B3, C3))
        for c in range(2):
            for k in range(2):
                A3 = [[z, z], [z, z], [o if k == 0 else z, o if k == 1 else z]]
                B3 = [[z]*m, [z]*m]; B3[k][col + c] = o
                C3 = [[z]*m for _ in range(3)]; C3[2][col + c] = o
                prods.append((A3, B3, C3))
        col += 2
    while col < m:
        for i in range(3):
            for k in range(2):
                A3 = [[z, z] for _ in range(3)]; A3[i][k] = o
                B3 = [[z]*m, [z]*m]; B3[k][col] = o
                C3 = [[z]*m for _ in range(3)]; C3[i][col] = o
                prods.append((A3, B3, C3))
        col += 1
    for _ in range(extra):
        Ar = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
        Br = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
        Cr = [[F.rand(rng) for _ in range(m)] for _ in range(3)]
        prods.append((Ar, Br, Cr))
        prods.append((Ar, Br, [[-x for x in row] for row in Cr]))
    U3, V2, Wm = rand_inv(3, F, rng), rand_inv(2, F, rng), rand_inv(m, F, rng)
    T = lambda M: [[M[r][c] for r in range(len(M))] for c in range(len(M[0]))]
    U3iT, V2iT, V2T, WmiT = T(mat_inv(U3, F)), T(mat_inv(V2, F)), T(V2), T(mat_inv(Wm, F))
    return [(mat_mul(mat_mul(U3iT, A, F), V2iT, F),
             mat_mul(mat_mul(V2T, B, F), WmiT, F),
             mat_mul(mat_mul(U3, C, F), Wm, F)) for A, B, C in prods]

def check_moving(prods, m, F, rng, label):
    r = len(prods)
    a_raw = None
    for _ in range(50):
        z = F.rand_nz(rng)
        cand = [[prods[l][0][i][0] - z * prods[l][0][i][1] for l in range(r)] for i in range(3)]
        if all(cand[0]):
            a_raw = cand
            break
    if a_raw is None:
        return False
    b_raw = [[prods[l][0][i][1] for l in range(r)] for i in range(3)]
    Q_raw = [[prods[l][1][1][j] + z * prods[l][1][0][j] for l in range(r)] for j in range(m)]
    p_raw = [[prods[l][1][0][j] for l in range(r)] for j in range(m)]
    inv_a0 = [x.inv() for x in a_raw[0]]
    a = [[a_raw[i][l] * inv_a0[l] for l in range(r)] for i in range(3)]
    b = [[b_raw[i][l] * inv_a0[l] for l in range(r)] for i in range(3)]
    Q = [[Q_raw[j][l] * a_raw[0][l] for l in range(r)] for j in range(m)]
    p = [[p_raw[j][l] * a_raw[0][l] for l in range(r)] for j in range(m)]
    Gamma = [[prods[l][2][i][j] for l in range(r)] for i in range(3) for j in range(m)]
    c1, c2 = vsub(b[1], vmul(a[1], b[0])), vsub(b[2], vmul(a[2], b[0]))
    Omega = [l for l in range(r) if c1[l] or c2[l]]
    Y = [l for l in range(r) if l not in Omega]

    Kp = nullspace(Gamma, r, F)
    S = rref(Q + [vmul(a[1], q) for q in Q] + [vmul(a[2], q) for q in Q], r, F)[0]
    C = rref(Kp + [vmul(a[1], v) for v in Kp] + [vmul(a[2], v) for v in Kp], r, F)[0]
    g, rho_J = len(Kp) - len(S), 3 * m - len(S)
    d = len(C) - len(Kp) - rho_J

    syz = [[a[i][l] * Q[k][l] for i in range(3) for k in range(m)] for l in range(r)]
    J30 = nullspace(syz, 3 * m, F)
    for sol in J30:
        j = [[sum((sol[i*m+k]*Q[k][l] for k in range(m)), F.zero()) for l in range(r)] for i in range(3)]
        pj = [[sum((sol[i*m+k]*p[k][l] for k in range(m)), F.zero()) for l in range(r)] for i in range(3)]
        theta = vadd(vadd(vmul(b[0], j[0]), vmul(b[1], j[1])), vmul(b[2], j[2]))
        uB = vsub(vadd(vadd(vmul(a[0], pj[0]), vmul(a[1], pj[1])), vmul(a[2], pj[2])), theta)
        wB = vadd(vadd(vmul(b[0], pj[0]), vmul(b[1], pj[1])), vmul(b[2], pj[2]))
        assert in_span(uB, S, r, F) and in_span(wB, Kp, r, F)

    F_Om = [[F.one() if l == om else F.zero() for l in range(r)] for om in Omega]
    u = len(intersect(Kp, F_Om, r, F)); uS = len(intersect(S, F_Om, r, F))
    C_Om = intersect(C, F_Om, r, F)
    dO, q = len(C_Om) - u - rho_J, len(Omega) - len(C_Om)
    ds_eqs = [[b[0][l] * S[i][l] for i in range(len(S))] + [-Kp[j][l] for j in range(len(Kp))] for l in Y]
    D_S = len(nullspace(ds_eqs, len(S) + len(Kp), F)) if Y else len(S) + len(Kp)
    rk_Y = rank([[Kp[j][l] for l in Y] for j in range(len(Kp))] + [[b[0][l] * S[i][l] for l in Y] for i in range(len(S))], len(Y), F) if Y else 0
    assert rk_Y == len(Y) and D_S == u + dO + q and D_S <= g + uS + dO + q
    print(f"{label}: r={r}, m={m}, g={g}, d={d}, u={u}, uS={uS}, dO={dO}, q={q}, D_S={D_S}, g+uS+dO+q={g+uS+dO+q} [OK]")
    return True

rng = random.Random(12345)
for F, nm in [(GF256, "GF(2^8)"), (GF101, "GF(101)")]:
    for m, extra in [(2, 0), (2, 1), (3, 0), (3, 1), (4, 0)]:
        while not check_moving(build_32m(m, F, rng, extra=extra), m, F, rng, f"{nm} <3,2,{m}> extra={extra}"):
            pass
```

**hergeleitet (Prosa)** — Rohausgabe (Python 3.12.16, Exitcode 0):

```text
GF(2^8) <3,2,2> extra=0: r=11, m=2, g=0, d=0, u=0, uS=0, dO=0, q=0, D_S=0, g+uS+dO+q=0 [OK]
GF(2^8) <3,2,2> extra=1: r=13, m=2, g=1, d=3, u=1, uS=1, dO=1, q=1, D_S=3, g+uS+dO+q=4 [OK]
GF(2^8) <3,2,3> extra=0: r=17, m=3, g=0, d=0, u=0, uS=0, dO=0, q=0, D_S=0, g+uS+dO+q=0 [OK]
GF(2^8) <3,2,3> extra=1: r=19, m=3, g=1, d=3, u=1, uS=1, dO=1, q=1, D_S=3, g+uS+dO+q=4 [OK]
GF(2^8) <3,2,4> extra=0: r=22, m=4, g=0, d=0, u=0, uS=0, dO=0, q=0, D_S=0, g+uS+dO+q=0 [OK]
GF(101) <3,2,2> extra=0: r=11, m=2, g=0, d=0, u=0, uS=0, dO=0, q=0, D_S=0, g+uS+dO+q=0 [OK]
GF(101) <3,2,2> extra=1: r=13, m=2, g=1, d=3, u=1, uS=1, dO=1, q=1, D_S=3, g+uS+dO+q=4 [OK]
GF(101) <3,2,3> extra=0: r=17, m=3, g=0, d=0, u=0, uS=0, dO=0, q=0, D_S=0, g+uS+dO+q=0 [OK]
GF(101) <3,2,3> extra=1: r=19, m=3, g=1, d=3, u=1, uS=1, dO=1, q=1, D_S=3, g+uS+dO+q=4 [OK]
GF(101) <3,2,4> extra=0: r=22, m=4, g=0, d=0, u=0, uS=0, dO=0, q=0, D_S=0, g+uS+dO+q=0 [OK]
```

