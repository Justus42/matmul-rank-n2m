Außerhalb der Stufen, ungeprüft, kein Status.

# Begleitoperator $T$, Paarzerlegung und direkte Summen bei Konik-Rahmen

## Urteil

**hergeleitet (Prosa)** —
Die Übersetzung der (KR)-Bedingung in einen diagonalisierbaren Begleitoperator $T$ mit quadratischem Büschel $Q(\lambda)$ liefert eine globale, $|Y|$-unabhängige Starrheitsgleichung auf den Konikräumen $W_z$ und erklärt scharf, warum der Dreipunktfall rein linear ist und die eigentliche Hürde erst ab vier benutzten Punkten im nichtkommutativen Anteil $[A, B] \neq 0$ liegt. Auf direkten Summen zweier exakter Kerne erhält $T$ die Summanden im Allgemeinen nicht, erzwingt aber das Verschwinden aller Mischblöcke auf jedem $W_{z,i}$, sodass die Blockkompression die Konik-Gleichung bewahrt und nur Diagonalisierbarkeit sowie $P_{x,i}$-Aufspannung verlieren kann. Für eine mit $m$ skalierende Schranke über $63/13$ hinaus (oder den Ausschluss von $m = 24, \ell = 25$) fehlt damit entweder eine Kontrolle des nichtkommutativen Anteils $[A, B] \neq 0$ gegen die reinen Spalten oder ein Entkopplungssatz für die Kompression $T_{11}$.

## Übersicht der drei Kandidaten

**hergeleitet (Prosa)** —
- **Kandidat 1 (Mischungsdefekt $\delta(E)$):** Die Faktorisierung der (KR)-Projektoren als $\Pi_y = L_y \circ \kappa_y$ definiert für jeden Unterraum $E \subset X$ den Defekt $\delta(E) = \sum_{y \in Y} \operatorname{rank}(L_y|_E) - 2\dim E = 2\operatorname{codim}_X(E) - \sum_{y \in Y} \dim D_y(E) \ge 0$, der über $\sum_{y \in Y}(\omega_y(H) + \gamma_y(H)) = \delta(X_H) + (N(H) - 2m)$ an jede Hyperebene $H \subset K^3$ gekoppelt ist. Er ist mit $\ell = m$ verträglich und begrenzt am Kern $m = 24, \ell = 25$ die Kopplung der vier Sechserblöcke über $E = \bigoplus_{i=1}^4 W_{0,i}$ auf das Budget $\delta(E) \le 6$ (bzw. $6k = m/4$ auf $k$-fachen direkten Summen).
- **Kandidat 2 (Begleitoperator $T$ und Fluchtrang $\rho_z(H)$):** Nach Wahl eines unbenutzten Bezugspunkts $z = \infty$ (nötigenfalls über einer Erweiterung $K'/K$) codiert ein diagonalisierbarer Begleitoperator $T = \left(\begin{smallmatrix} 0 & A \\ I_X & B \end{smallmatrix}\right)$ die gesamte (KR)-Bedingung und fixiert $(A, B)$ rahmenunabhängig auf ganz $W_z$ via $Q(\lambda)(-A_t E_{12} B_t) = p_t(\lambda)$. Der zugehörige Fluchtrang $\rho_z(H) = \operatorname{rank}((\bar{A}_H, \bar{B}_H)|_{W_z \cap X_H}) \le N(H) - 2m$ bleibt bei $\ell = m$ wegen $\dim W_z \le m = \operatorname{codim}_X(X_H)$ harmlos, wird ab $\ell > m$ für jedes $H$ auf $W_z \cap X_H \neq 0$ aktiv und ist am Kern $m = 24, \ell = 25$ über $\mathbb{F}_{16}$ direkt testbar.
- **Kandidat 3 (Kronecker-Überschuss und reiner Spaltenrang $\operatorname{rk}_P(K(J))$):** Bei vollem Zeilenspann koppelt die Kronecker-Identität $\sum_i (\varepsilon_i - 2) + 4s_1 + e = 6(\ell - m)$ den Überschuss $\ell > m$ direkt an die Dimension der (KR)-Schnitte $K(J) = \bigcap_{y \in J} Z_y$ für $|J| \ge 3$, die über $\operatorname{rk}_P(K(J)) + \sum_{y \in J} f_y \le 6m - 2\ell$ durch den nichtlinearen reinen Spaltenrang begrenzt werden. Bei $\ell = m$ verschwindet der Überschuss ($6(\ell - m) = 0$), während am Kern $m = 24, \ell = 25$ über $\mathbb{F}_4$ nichttriviale erzwungene Teile $K_y$ erzwungen werden, deren Spalten-Exzess $\varepsilon_P(K_y) = \operatorname{rk}_P(K_y) - \dim K_y$ das Dimensionsbudget verschärft.

---

## 1. Ausarbeitung von Kandidat 2: Der Begleitoperator $T$

**übernommen (Quelle)** —
Für einen exakten Blockkern $(A_t, B_t, C_t)_{t \in \Omega}$ sei $X = S^\perp \subset K^{3 \times m}$ ($\dim X = 3m - \ell$), $V = K^2 \otimes X$ ($\dim V = n = 6m - 2\ell$) und $W_y = \operatorname{span}\{A_t w_y y B_t : t \in \Omega\} \subset W_0 \subset X$ für projektive Punkte $[y] \in \mathbb{P}^1(K)$. Ein Konik-Rahmen mit benutzter Punktmenge $Y \subset \mathbb{P}^1(K)$ entspricht einer direkten Zerlegung $V = \bigoplus_{y \in Y} U_y$ in von reinen Spalten $P_x$ aufgespannte Unterräume mit der (KR)-Bedingung: $\kappa_y|_{U_y}$ ist injektiv ($\dim G_y = \dim U_y$), $X = X_y \oplus G_y$ und $W_y \subset X_y = \kappa_y(\bigoplus_{y' \neq y} U_{y'})$ für alle $y \in Y$.

**hergeleitet (Prosa)** —
**Konstruktion von $T$ und Körpererweiterung:** Wähle einen unbenutzten Punkt $z \in \mathbb{P}^1(K') \setminus Y$ über einer geeigneten Erweiterung $K'/K$ mit $|K'| + 1 > |Y|$ (z. B. $K' = \mathbb{F}_{16}$ für $K = \mathbb{F}_4$ mit $|Y| = 5$; jeder $K$-Rahmen bleibt ein $K'$-Rahmen). In einer affinen Karte mit $z = \infty = [0 : 1]$ hat jeder benutzte Punkt die eindeutige Normierung $y_i = (1, \lambda_i)$ mit paarweise verschiedenen $\lambda_1, \dots, \lambda_r \in K'$. Die (KR)-Blockprojektoren $\Pi_i : V \to U_{y_i}$ faktorisieren eindeutig als $\Pi_i = L_i \circ \kappa_{y_i}$ mit $L_i = \binom{L_{i,0}}{L_{i,1}} : X \to X \oplus X$ und $\ker L_i = X_{y_i}$. Definiert man den **Begleitoperator**
$$T := \sum_{i=1}^r \lambda_i \Pi_i \in \operatorname{End}(V),$$
so liefern $\sum_i L_{i,0} = I_X$, $\sum_i \lambda_i L_{i,0} = 0$, $\sum_i L_{i,1} = 0$ und $\sum_i \lambda_i L_{i,1} = I_X$ unmittelbar die Block-Begleitform
$$T = \begin{pmatrix} 0 & A \\ I_X & B \end{pmatrix}, \qquad A := \sum_{i=1}^r \lambda_i^2 L_{i,0}, \quad B := \sum_{i=1}^r \lambda_i^2 L_{i,1} \in \operatorname{End}(X),$$
mit zugehörigem quadratischem Büschel $Q(\lambda) := \lambda^2 I_X - \lambda B - A$. Die lineare (KR)-Bedingung über $K'$ ist genau dann erfüllt, wenn $T$ mit Eigenwerten in $\{\lambda_1, \dots, \lambda_r\}$ diagonalisierbar ist ($U_{y_i} = \ker(T - \lambda_i I_V)$) und $W_{y_i} \subset X_{y_i} = \operatorname{im} Q(\lambda_i)$ für alle $i = 1, \dots, r$ gilt. Für einen vollen Konik-Rahmen über $K$ treten $K$-Rationalität und Aufspannung jedes $U_{y_i}$ durch reine Spalten $P_x$ hinzu.

**hergeleitet (Prosa)** —
**Rahmenunabhängige Starrheit auf $W_z$:** Für $y = (1, \lambda)$ sei $w_y = \binom{-\lambda}{1}$, sodass das quadratische Konik-Polynom für $t \in \Omega$ die Form
$$p_t(\lambda) := A_t w_y y B_t = -\lambda^2 A_t E_{12} B_t + \lambda A_t(E_{22} - E_{11}) B_t + A_t E_{21} B_t \in W_0[\lambda]$$
hat. In der Partialbruchzerlegung $Q(\lambda)^{-1} p_t(\lambda) = \sum_{i=1}^r \frac{L_{i,1}(p_t(\lambda))}{\lambda - \lambda_i}$ heben sich alle Pole $\lambda = \lambda_i$ weg, weil $p_t(\lambda_i) \in W_{y_i} \subset X_{y_i} = \ker L_{i,1}$ gilt. Ein Gradvergleich (beide Seiten haben Grad $\le 0$ bzw. der Quotient ist konstant in $\lambda$) erzwingt in jeder Charakteristik die rahmenunabhängige Identität
$$Q(\lambda)(-A_t E_{12} B_t) = p_t(\lambda),$$
also explizit für alle $t \in \Omega$:
$$B(A_t E_{12} B_t) = A_t(E_{22} - E_{11}) B_t, \qquad A(A_t E_{12} B_t) = A_t E_{21} B_t.$$
Die Operatoren $A$ und $B$ sind damit auf dem gesamten Raum $W_z = \operatorname{span}\{A_t E_{12} B_t : t \in \Omega\}$ vollständig durch den Blockkern festgelegt, unabhängig vom gewählten Rahmen und von der Punktmenge $Y \subset \mathbb{P}^1(K') \setminus \{z\}$.

**hergeleitet (Prosa)** —
**Fluchtrang $\rho_z(H)$ gegen reine Spalten:** Für jede Hyperebene $H = \ker\alpha \subset K^3$ ($0 \neq \alpha \in K^{1 \times 3}$) hat $X_H := \{N \in X : \alpha N = 0\}$ exakt Dimension $2m - \ell$ (jedes $0 \neq C \in S$ hat wegen $B_u C A_u = \lambda_u I_2$ Rang $\ge 2$, sodass $S \cap \{w\alpha\} = 0$). Der von den in $H$ liegenden Rahmenspalten aufgespannte Unterraum $U^{\text{in}}(H) := \operatorname{span}\{c_s : x_s \in H\} \subset K^2 \otimes X_H$ ist $T$-invariant und hat in $K^2 \otimes X_H$ die Kodimension $N(H) - 2m$ (mit $N(H) = \#\{s : x_s \notin H\} \ge 2m$). Induzieren $A, B$ die Abbildungen $\bar{A}_H, \bar{B}_H : X_H \to X/X_H \cong K^{1 \times m}$, so folgt für den allein durch den Blockkern bestimmten **Fluchtrang**
$$\rho_z(H) := \operatorname{rank}\!\big((\bar{A}_H, \bar{B}_H)\big|_{W_z \cap X_H}\big) \le \operatorname{rank}(\bar{A}_H, \bar{B}_H) \le N(H) - 2m.$$
Bei $\ell = m$ gilt $\dim W_z \le m = \operatorname{codim}_X(X_H)$, sodass $W_z \cap X_H$ generisch trivial sein kann; ab $\ell > m$ (mit $\dim W_z > m$) gilt dagegen für jede Hyperebene $H$ zwingend $\dim(W_z \cap X_H) \ge \dim W_z - m > 0$.

---

## 2. Frage 1: Die Paarzerlegung in Begriffen von $T$

**hergeleitet (Prosa)** —
**Einzelne Rang-1-$B_s$-Spalten:** Eine reine Spalte $c_s \in P_{x_s}$ hat genau dann $\operatorname{rank}(B_s) = 1$, wenn sie ein reiner Tensor $c_s = u_s \otimes v_s \in K^2 \otimes X$ mit $0 \neq u_s = \binom{u_{s,0}}{u_{s,1}} \in K^2$ und einer Rang-1-Matrix $0 \neq v_s = x_s b_s^T \in X$ ist. Aus $T c_s = \lambda_i c_s$ folgen $u_{s,1} A v_s = \lambda_i u_{s,0} v_s$ und $u_{s,0} v_s + u_{s,1} B v_s = \lambda_i u_{s,1} v_s$. Wegen $u_{s,1} \neq 0$ skaliert man $u_s = \binom{-\mu_s}{1}$; dann wird dies zu
$$B v_s = (\lambda_i + \mu_s) v_s, \qquad A v_s = -\lambda_i \mu_s v_s, \qquad Q(\lambda) v_s = (\lambda - \lambda_i)(\lambda - \mu_s) v_s.$$
Damit ist $w_{y_i} \otimes v_s$ ein Eigenvektor von $T$ zum Eigenwert $\mu_s \neq \lambda_i$, weshalb ein eindeutiges benutztes $y_k \in Y \setminus \{y_i\}$ mit $\mu_s = \lambda_k$ existiert.

**hergeleitet (Prosa)** —
**Charakterisierung der Paarzerlegung über $T$:** Für jedes ungeordnete Paar $\{i, k\}$ ($1 \le i < k \le r$) definiere den gemeinsamen Rechts-Eigenraum
$$Y_{ik} := \ker(A + \lambda_i \lambda_k I_X) \cap \ker(B - (\lambda_i + \lambda_k) I_X) = \ker Q(\lambda_i) \cap \ker Q(\lambda_k).$$
Da $\{\lambda_i, \lambda_k\}$ in jeder Charakteristik eindeutig durch $(-\lambda_i \lambda_k, \lambda_i + \lambda_k)$ bestimmt ist, stehen die $Y_{ik}$ stets in direkter Summe.
1. Die Basis $(c_s)$ besteht genau dann aus reinen Tensoren in $K^2 \otimes X$, wenn **$A$ und $B$ kommutieren ($AB = BA$) und simultan diagonalisierbar sind** mit gemeinsamem Spektrum in $\{(-\lambda_i \lambda_k, \lambda_i + \lambda_k) : i < k\}$, also $X = \bigoplus_{i < k} Y_{ik}$. Dann zerfallen $T$ und $Q(\lambda)$ simultan in $2 \times 2$- bzw. $1 \times 1$-Blöcke mit $U_{y_i} = \bigoplus_{k \neq i}(K w_{y_k} \otimes Y_{ik})$ und $X_{y_j} = \operatorname{im} Q(\lambda_j) = \bigoplus_{\{i,k\} \not\ni j} Y_{ik}$. Koordinatenfrei über $K$ gilt $Y_{ik} = \kappa_{y_i}(U_{y_i} \cap \ker\kappa_{y_k})$.
2. Ein Konik-Rahmen hat genau dann ausschließlich Rang-1-$B_s$, wenn zusätzlich jedes $Y_{ik}$ von Rang-1-Matrizen $x b^T \in X$ aufgespannt wird.
3. Zerlegt man $-A_t E_{12} B_t = \sum_{i < k} v_{t,ik}$ ($v_{t,ik} \in Y_{ik}$), so erzwingt die Starrheitsgleichung für jedes $t \in \Omega$ die identische Zerlegung $p_t(\lambda) = \sum_{i < k} (\lambda - \lambda_i)(\lambda - \lambda_k) v_{t,ik}$.

**hergeleitet (Prosa)** —
**Dreipunktfall ($|Y| = 3$) — Prüfung der früheren Korrektur:** Bei $|Y| = 3$ folgt aus $p(T) = T^3 - e_1 T^2 + e_2 T - e_3 I_V = 0$ im $(2,1)$-Block automatisch $A = -B^2 + e_1 B - e_2 I_X$ (also stets $AB = BA$) und im $(1,1)$-Block
$$(B - (\lambda_1 + \lambda_2) I_X)(B - (\lambda_1 + \lambda_3) I_X)(B - (\lambda_2 + \lambda_3) I_X) = 0,$$
sodass $X = Y_{12} \oplus Y_{13} \oplus Y_{23}$ **immer** gilt, ohne jede Annahme an $\operatorname{rank}(B_s)$. Die lineare (KR)-Bedingung ist äquivalent zum Zeilenspanntest $W_{y_1} \oplus W_{y_2} \oplus W_{y_3} \subset X$.
*Rücknahme der früheren Korrektur zum Spaltenspanntest:* Die frühere Korrektur, dass zusätzlich jedes $U_{y_i}$ einzeln auf reine Spalten getestet werden müsse, ist **nicht nötig**. Denn jedes $W_{y_i}$ wird bereits von den Rang-1-Matrizen $A_t w_{y_i} y_i B_t \in X$ aufgespannt, und der globale Spaltenspanntest $\sum_x P_x = V$ ist äquivalent dazu, dass $X$ von Rang-1-Matrizen $x b^T \in X$ aufgespannt wird. Erfüllt der Kern beide linearen Spanntests, lässt sich eine Basis von $W_{y_1} \oplus W_{y_2} \oplus W_{y_3}$ (aus Rang-1-Matrizen) stets durch weitere Rang-1-Matrizen aus $X$ zu einer Basis von $X$ ergänzen. Schlägt man diesen Ergänzungsraum $R$ beliebig zu einem der Summanden (etwa $Y_{23} = W_{y_1} \oplus R$, $Y_{13} = W_{y_2}$, $Y_{12} = W_{y_3}$), so ist jedes $Y_{ik}$ von Rang-1-Matrizen aufgespannt, und alle drei $U_{y_i}$ werden automatisch von reinen Rang-1-$B_s$-Spalten aufgespannt. Die Meldung des anderen Modells zum Dreipunktfall trifft also vollständig zu.

**hergeleitet (Prosa)** —
**Ab vier Punkten ($|Y| \ge 4$) und Paarsummen $W_{y_i} + W_{y_k}$:** Für jeden Rahmen ist der Annihilator
$$(X_{y_i} + X_{y_k})^\perp = \{\xi \in X^* : \xi A = -\lambda_i \lambda_k \xi \text{ und } \xi B = (\lambda_i + \lambda_k)\xi\}$$
der Links-Simultaneigenraum von $(A, B)$ zu $(-\lambda_i \lambda_k, \lambda_i + \lambda_k)$. Im Rang-1-$B_s$-Fall ($AB = BA$ simultan diagonalisierbar) hat dieser dieselbe Dimension wie $Y_{ik}$, woraus
$$\sum_{1 \le i < k \le r} \operatorname{codim}_X(W_{y_i} + W_{y_k}) \ge \sum_{1 \le i < k \le r} \dim Y_{ik} = \dim X = 3m - \ell$$
folgt (die Schwelle für $W_{y_i} + W_{y_k} = X$ bei vollen $W_y$ liegt genau bei $2\ell = 3m - \ell \iff \ell = m$). Bei allgemeinen Rahmen mit Rang-2-$B_s$ und $|Y| \ge 4$ bricht die Kommutativität dagegen zusammen: Schon für $\dim X = 2$ gibt es diagonalisierbare $4 \times 4$-Begleitoperatoren $T$ mit vier verschiedenen Eigenwerten und $[A, B] \neq 0$, bei denen $Y_{ik} = 0$ und $(X_{y_i} + X_{y_k})^\perp = 0$ für alle Paare $\{i, k\}$ gelten. Ab $|Y| \ge 4$ erfassen die Paarsummen $W_{y_i} + W_{y_k}$ also nur den kommutativen Anteil von $(A, B)$, nicht den nichtkommutativen Anteil $[A, B] \neq 0$.

---

## 3. Frage 2: Erhält $T$ die Summanden einer direkten Summe?

**übernommen (Quelle)** —
Für zwei exakte Blockkerne in getrennten Spaltengruppen ($m = m_1 + m_2$, $\ell = \ell_1 + \ell_2$) zerfallen $X = X_1 \oplus X_2$, $W_0 = W_{0,1} \oplus W_{0,2}$, $W_y = W_{y,1} \oplus W_{y,2}$, $V = V_1 \oplus V_2$, $P_x = P_{x,1} \oplus P_{x,2}$ und $R_y = R_{y,1} \oplus R_{y,2}$ direkt; $Q_1, Q_2$ seien die kanonischen Projektoren auf $V_1, V_2$.

**hergeleitet (Prosa)** —
**Auf dem Gesamtraum $V = V_1 \oplus V_2$: Nein.** Da die Projektoren $\Pi_i$ Polynome in $T$ sind, gilt $[T, Q_1] = 0$ (also $T(V_i) \subset V_i$ für $i = 1, 2$) genau dann, wenn der Rahmen lokal ist ($U_{y_i} = (U_{y_i} \cap V_1) \oplus (U_{y_i} \cap V_2)$). Ein explizites Gegenbeispiel mit echtem Rang-1-$B_s$-Konik-Rahmen entsteht schon bei $|Y| = 3$ ($\lambda_1 = 0, \lambda_2 = 1, \lambda_3 = -1$ in $\operatorname{char} K \neq 2$; analog über $\mathbb{F}_4$ in $\operatorname{char} K = 2$) für zwei triviale Kerne $m_1 = m_2 = 1, \ell_1 = \ell_2 = 0$: Mit $v_1 = (e_1, 0) \in X_1$ und $v_2 = (0, e_1) \in X_2$ liegt $K^2 \otimes \operatorname{span}(v_1, v_2)$ ganz in $P_{e_1}$; die Wahl $w_1 = v_1 + v_2 \in Y_{12}$ und $w_2 = v_1 - v_2 \in Y_{13}$ (und trivialer 2-Punkte-Rahmen auf dem Komplement) liefert $B(v_1) = v_2 \notin X_1$, also $[T, Q_1] \neq 0$. Dasselbe gelingt auf zwei nichttrivialen Kernen $m_1 = m_2 = 2, \ell_1 = \ell_2 = 1$ über die $W_0$-freien Zeilenkomplemente in $P_{e_3}$. Die naive Blockkompression $T_{11} := Q_1 T|_{V_1}$ erzeugt im Beispiel auf $K^2 \otimes K v_1$ den nicht-diagonalisierbaren Jordan-Block $\left(\begin{smallmatrix} 0 & 0 \\ 1 & 0 \end{smallmatrix}\right)$ (entsprechend dem Verlust der $\kappa_{y_1}$-Injektivität nach Projektion aus §5 der Begleitdatei).

**hergeleitet (Prosa)** —
**Erhaltung auf $W_{z,i}$ (immer) und auf $W_{0,i}$ (Grenze zwischen $|Y| = 3$ und $|Y| \ge 4$):** Schreibt man $A = (A_{ij})$ und $B = (B_{ij})$ in Blöcken bezüglich $X_1 \oplus X_2$, so erzwingt die Starrheitsgleichung für alle $t \in \Omega_1$ bzw. $t \in \Omega_2$ stets
$$A_{21}|_{W_{z,1}} = B_{21}|_{W_{z,1}} = 0, \qquad A_{12}|_{W_{z,2}} = B_{12}|_{W_{z,2}} = 0.$$
Die Blockkompression $T_{11} = \left(\begin{smallmatrix} 0 & A_{11} \\ I_{X_1} & B_{11} \end{smallmatrix}\right)$ erfüllt daher auf $V_1$ automatisch noch dieselbe Konik-Gleichung $Q_{11}(\lambda)(-A_t E_{12} B_t) = p_t(\lambda)$ für alle $t \in \Omega_1$ und verliert nur Diagonalisierbarkeit, Spektrum in $Y$ oder $P_{x,1}$-Aufspannung.
- Bei **$|Y| = 3$** wirken $A$ und $B$ auf jedem $W_{y_k, i} \subset X_{y_k}$ skalar; da $W_{0,i} = W_{y_1,i} + W_{y_2,i} + W_{y_3,i}$ gilt, ist $K^2 \otimes W_{0,i}$ für $|Y| = 3$ **immer $T$-invariant**.
- Ab **$|Y| = 4$** geht diese Invarianz auf der linearen (KR)-Ebene verloren: Für $\dim X = 6$, $\lambda = (0, 1, -1, 2)$ ($\operatorname{char} K \neq 2, 3$), $X = \bigoplus_{j < k} K e_{jk}$ und $p_1(\lambda) = \sum_{j < k} q_{jk}(\lambda) e_{jk}$, $p_2(\lambda) = \sum_{j < k} q_{jk}(\lambda) \beta_{jk} e_{jk}$ (generische $\beta_{jk}$) stehen $W_{0,1}$ und $W_{0,2}$ in direkter Summe, erfüllen $p_i(\lambda_r) \in X_{y_r}$, aber $B(W_{0,1}) \not\subset W_{0,1}$.

**offen** —
Es bleibt offen, ob die zusätzliche reine Spaltenbedingung $P_x = P_{x,1} \oplus P_{x,2}$ ab $|Y| \ge 4$ eine Mischung zwischen $W_{0,1}$ und $W_{0,2}$ unter $T$ ausschließt oder zulässt.

---

## 4. Fehlende Sätze

**offen** —
Für den weiteren Ausbau über Kandidat 2 und direkte Summen fehlen die folgenden Sätze:

1. **Kontrolle des nichtkommutativen Anteils $[A, B] \neq 0$:** Eine mit $m$ skalierende Ungleichung, die den kommutativen Ausfall $\dim X - \sum_{i < k} \dim(X_{y_i} + X_{y_k})^\perp$ über die $T$-Stabilität von $U^{\text{in}}(H)$ und den Fluchtrang $\rho_z(H)$ gegen den Beitrag von Rang-2-$B_s$-Spalten abschätzt (oder eine nichtkommutative Ersatzgröße aus $Q(\lambda)(-A_t E_{12} B_t) = p_t(\lambda)$ liefert, die auch bei $W_{y_i} + W_{y_k} = X$ nicht trivial wird).
2. **Rang-1-$B_s$-Ausschluss bei Degeneration:** Selbst unter der Annahme $AB = BA$ (also $X = \bigoplus_{i < k} Y_{ik}$ mit Rang-1-aufgespannten $Y_{ik}$) fehlt der Nachweis, dass kein exakter Blockkern mit $\ell > m$ (etwa durch gezielte Überlappungen $W_{y_i} \cap W_{y_k} \neq 0$) dennoch $\sum_{i < k} \dim Y_{ik} = 3m - \ell$ und $p_t(\lambda) = \sum_{i < k} (\lambda - \lambda_i)(\lambda - \lambda_k) v_{t,ik}$ realisieren kann.
3. **Entkopplungssatz für Begleitoperatoren ($T$-Form von Lemma (LR)):** Existiert auf $X = X_1 \oplus X_2$ ein diagonalisierbarer Begleitoperator $T$ mit $P_x$-aufgespannten Eigenräumen und $Q(\lambda)(-A_t E_{12} B_t) = p_t(\lambda)$, so lässt sich die Kompression $T_{11}$ (die die Konik-Gleichung bereits erfüllt) durch Modifikation auf einem Komplement von $W_{z,1}$ — gegebenenfalls mit neuer Eigenwertmenge $Y_1$ — in einen diagonalisierbaren Begleitoperator $\tilde{T}_1$ auf $V_1$ mit $P_{x,1}$-aufgespannten Eigenräumen überführen (analog für $V_2$).
4. **Alternativer Umgehungssatz ohne Lokalisierung:** Selbst bei $[T, Q_1] \neq 0$ verhindert das Verschwinden der Mischblöcke $(A_{ij}, B_{ij})_{i \neq j}$ auf jedem $W_{z,j}$, dass die Mischung auf $k$-fachen direkten Summen die Fluchtrang-Schranke $\rho_z(H) \le N(H) - 2m$ für eine Familie von Hyperebenen $H$ subadditiv unterläuft.