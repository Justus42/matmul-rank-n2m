Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu $E_{11}$ ($\Delta_A = 1$) und zu Astras Rangtest für die $A$-Familie

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-gegenlesung-e11-astra.md`. Geprüfte Texte: `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` (Teil 1) und `erkundung/char2-allgemein/openrouter/astra-a-familie.md` (Teil 2), jeweils Repo `Justus42/matmul-rank-n2m`, Branch `main` bei SHA `cdecc732fddfeb8eb2b7325e7187972a659cb2bc`. Als Grundlage herangezogen: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, `erkundung/radar/methodentransfer-antigravity.md`, sowie zum Abgleich der Rahmenkonventionen `lean/YangBounds/S4BedingterAusschluss.lean`, `lean/YangBounds/K327Defs.lean` und `lean/YangBounds/Fam3K3.lean` (und als Testdaten `verfahren/3x2x6-r30-hk71.json`). Keine vorgelagerte Prüfanmerkung (`pruefung-a9-e11-astra.md`) geöffnet; unabhängige Gegenlesung.

## Gesamtergebnis

**hergeleitet (Prosa)** — Alle sechs geprüften Kontrollpunkte — vier in Teil 1 (`chatgpt-e11-deltaA-eins-gram.md`) und zwei in Teil 2 (`openrouter/astra-a-familie.md`) — **tragen**. Es wurde in keinem der sechs Punkte ein tragender Vorzeichen-, Index-, Transpositions-, Dimensions- oder Charakteristikfehler gefunden. An vier Stellen ergibt die Gegenlesung nützliche Präzisierungen oder Verschärfungen, ohne dass eine Korrektur an den Behauptungen oder Schlüssen nötig wird: (a) In Teil 1 Punkt 1 gilt $\ker Y_A \cong \mathscr{D}$ und damit $\dim \mathscr{D} = \Delta_A$ allgemein für jedes skalierte $\langle 3,2,m\rangle$-Verfahren, und (G10) folgt direkt aus dem Matrixvergleich (G8) = (G9), ohne $(u_B, w_B) \in \mathscr{D}$ vorauszusetzen; (b) in Teil 1 Punkt 4 genügt die Skalarerweiterung $F \to \bar{F}$ rein auf den endlichdimensionalen linearen Räumen $E \subseteq H \subseteq F^r$, $\mathscr{D}_0$ und $\Phi$, und ist für (G24) tatsächlich unverzichtbar (über $\mathbb{F}_2$ gibt es sogar dreidimensionale Räume invertierbarer $3\times 3$-Matrizen); (c) in Teil 2 Punkt 1 folgt $\operatorname{rk}(\pi_0|_{\mathcal{V}}) = m$ — und damit (A) und (B) insgesamt — bereits aus Schritt 1–2 von §3.3 (nämlich $a_{\omega,0}=1$, $z_\omega \in \mathcal{V}$ und der $\Theta$-Basisbedingung) ohne den Spektraltest aus Schritt 3; (d) in Teil 2 Punkt 2 ist der Ausschluss dreier kollinearer vierfach markierter Punkte leicht komprimiert formuliert, trägt aber sofort über die reduzible Kubik $(P_1\cdot X)(P_2\cdot X)(P_3\cdot X) = 0$ auf allen zehn Normalen.

| Teil / Kontrollpunkt | Gegenstand | Urteil | Präzisierung / Befund |
| --- | --- | --- | --- |
| 1.1: (G6)–(G10) | Gram-Faktorgerade $\mathbf{q} \in \ker Y_A \cong \mathscr{D}$, $\dim \mathscr{D} = 1$, Auswertung auf Syzygien | **trägt** | Gilt allgemein mit $\dim \mathscr{D} = \dim \ker Y_A = \Delta_A$; (G8)=(G9) erzwingt (G10) unmittelbar; exakt geprüft über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{Q}$ und $\mathrm{GF}(8), \mathrm{GF}(9), \mathbb{Q}$ |
| 1.2: (G11)–(G13) | Spurschluss im Zweig $(11,21,0,1,1,0)$ | **trägt** | Alle Vorzeichen in (G11)–(G12) exakt; $\alpha = 2\alpha \Rightarrow \alpha = 0$ gilt charakteristikfrei ohne Division durch 2 |
| 1.3: §5 mit §5.1 | Annullatorverbot für $k_H \in \{10, 11\}$, charakteristikfrei inkl. Reduktion mod $D$ | **trägt** | Vollständig charakteristikfrei; scharfes Gegenbeispiel für $j_H = 3$ ($k_H = 9$) über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{Q}$ bestätigt, warum $j_H \le 2$ genau die Grenze ist |
| 1.4: §6 | Diagonalkern in $(9,15,1,0,1,0)$, Char. 2, (G20) und (G22)–(G24) | **trägt** | Eine lineare Bedingung $\tau(j(x)) = 0$ beseitigt beide globalen Fehler gleichzeitig; $\bar{F}$ ist für (G24) wirklich nötig; §7-Abzählung stimmt exakt mit Restprofile §9 überein (8 bzw. 6 Tupel) |
| 2.1: (A) und (B) | $\operatorname{rk}(\pi_0) = m$, $\pi_i = \pi_0 A_i$, Formel $B(A_i - a_{\omega,i} I)z_\omega = (0, c_{\omega,i}q_\omega, -c_{\omega,i}p_\omega)$, $u_\Omega \le m-1$, $A_{n_\omega}z_\omega \in D$ | **trägt** | Alle Vorzeichen und Operatoren exakt; $\operatorname{rk}(\pi_0)=m$ folgt sogar schon ohne Spektraltest; geprüft über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{Q}$, $\mathrm{GF}(8), \mathrm{GF}(9)$ (HK323 mit $D=0$) und $\mathrm{GF}(7)$ (Anhang A: $u_\Omega = 11 > 9$) |
| 2.2: $A_9$, Char. 2 | Ausschluss der vollständigen Inzidenz (I) über Veronese-4, Ausnahmegeraden und vierfach markierte Punkte | **trägt** | Veronese-4-Rang $\min(5,k_L)$ und alle Fälle $e \ge 3, 2, 1, 0$ ($f \le 4$ und $f = 5$ als $K_5$) tragen; beim 3-kollinearen Ausschluss reduzible Kubik explizit ergänzen; geprüft auf $\mathbb{P}^1(\mathrm{GF}(4)), \mathbb{P}^1(\mathrm{GF}(8))$ und 5-Bogen in $\mathrm{PG}(2,4)$ |

**offen** — Diese Gegenlesung prüft die sechs im Auftrag genannten Kontrollpunkte unter den übernommenen Rahmenidentitäten (SC/FE, K35a, $\Theta$-Injektivität, $\dim \Delta(H^3) = 3n - s$, `Fam3K3.lean`). Ein Ausschluss von $E_{11}$ für $\Delta_A \ge 2$ sowie der nichtinzidente Fall $D \neq 0$ für $A_9$ in Charakteristik 2 bleiben offen. Kein Lean-Bau ausgeführt.

---

## Teil 1: Gegenlesung zu $E_{11}$, $\Delta_A = 1$ (`chatgpt-e11-deltaA-eins-gram.md`)

### 1.1 Kontrollpunkt 1: (G6)–(G10), Gram-Faktorgerade $\mathbf{q} \in \ker Y_A \cong \mathscr{D}$ und $\dim \mathscr{D} = 1$

**hergeleitet (Prosa)** — **Urteil: trägt.** Sowohl die Dimensionsaussage $\dim \mathscr{D} = 1$ als auch die kanonische Identifikation der rechten Gram-Faktorgeraden $\mathbf{q} \in \ker Y_A$ mit dem Paarraum $\mathscr{D} \subseteq K' \times K'$ sowie die gesamten Block- und Syzygienformeln (G6)–(G10) halten der unabhängigen Index-, Transpositions- und Vorzeichenprüfung stand.

**hergeleitet (Prosa)** — **Prüfung von (G1)–(G4) und $\dim \mathscr{D} = 1$:** Im skalierten Rahmen (`Scaled`, `S4BedingterAusschluss.lean:256–265`, `K327Defs.lean:55`) hat jedes $\alpha_t \in F^{3\times 2}$ erste Spalte $a(t) = (1, a_1(t), a_2(t))^T \neq 0$, also $\operatorname{rk}(\alpha_t) = 2$ auf $\Omega$ und $\operatorname{rk}(\alpha_t) = 1$ auf $Y$. Damit gilt $\Delta_A = \sum_{t=1}^r \operatorname{rk}(\alpha_t) - 6m = r + |\Omega| - 6m$. Aus $\dim(C \cap F^\Omega) = u + \rho_J + d_\Omega$ (mit $0 \le d_\Omega \le d$, da $(K' \oplus Z) \cap F^\Omega = U \oplus Z$ nach dem modularen Gesetz) und $q = \dim(F^\Omega / (C \cap F^\Omega))$ folgt $|\Omega| = \rho_J + u + d_\Omega + q$. Mit $\rho_J = 3m - \dim S = 6m - r + g$ ergibt sich exakt $\Delta_A = g + u + d_\Omega + q$ (G2). Für $E_{11}$ ($m = 11, r = 54, g = 0, d = 1, \dim K' = 21$) mit $\Delta_A = 1$ folgen $u + d_\Omega + q = 1$, $|\Omega| = 13$ und $|Y| = 41$. Die Surjektivität von $\Psi : K' \times K' \to F^Y$, $(f, w) \mapsto (b_0 f - w)|_Y$ (unabhängig in `Fam3K3.lean:149–186` für jedes skalierte $\langle 3,2,m\rangle$-Verfahren ohne Charakteristikannahme hergeleitet) liefert sofort
$$\dim \mathscr{D} = 2 \dim K' - |Y| = 2(r - 3m) - (r - |\Omega|) = r + |\Omega| - 6m = \Delta_A.$$
Gleichzeitig ist $\dim \mathscr{D} = 2u + \ell_0$ mit $\ell_0 = \dim M_{Y,0} = 2(\dim K' - u) - |Y| = \Delta_A - 2u = 1 - 2u \ge 0$ (G3), was $u = 0$, $d_\Omega + q = 1$, $\ell_0 = 1$ und $\dim \mathscr{D} = 1$ erzwingt. Wegen $U = K' \cap F^\Omega = 0$ ist die Projektion $(f, w) \mapsto f$ auf $\mathscr{D}$ injektiv ($f = 0 \Rightarrow w_Y = 0 \Rightarrow w \in U = 0$), und wegen $S = K'$ gilt $\mathcal{L} = \operatorname{pr}_1(\mathscr{D}) = Ff$ mit $f \neq 0$ und $f_Y \neq 0$.

**hergeleitet (Prosa)** — **Prüfung der Indexkonventionen, (G5) und (G6):** In der zyklischen Konvention (`S4BedingterAusschluss.lean:256–265`: Zeile 0 von $\beta_t \in F^{2\times m}$ ist $p(t)$, Zeile 1 ist $q(t)$; Spalte 0 von $\alpha_t \in F^{3\times 2}$ ist $a(t)$, Spalte 1 ist $b(t)$; $\gamma_t = W_t^T \in F^{m\times 3}$) lautet die Brent-Gleichung
$$\sum_{t=1}^r \alpha_t[i, j]\,\beta_t[j', k]\,\gamma_t[k', i'] = \delta_{i i'}\delta_{j j'}\delta_{k k'}.$$
Mit $L_t = \alpha_t, R_t = I_2$ ($t \in \Omega$) und $L_t = a(t), R_t = (1, b_0(t))^T$ ($t \in Y$) gilt $\alpha_t = L_t R_t^T$ für alle $t$. Die Blöcke $X_{A,t} = L_t \otimes \operatorname{vec}(\beta_t)$ (Zeilen $(i, j', k')$) und $Y_{A,t} = R_t \otimes \operatorname{vec}(\gamma_t)$ (Zeilen $(j, k'', i'')$) haben Größe $6m \times (6m + \Delta_A)$ (hier $66 \times 67$) und erfüllen exakt $(X_A Y_A^T)_{(i,j',k'),(j,k'',i'')} = \delta_{i i''}\delta_{j j'}\delta_{k' k''} = \mathcal{P}_{(i,j',k'),(j,k'',i'')}$. Mit $\mathcal{P}^{-1} = \mathcal{P}^T$ ergibt Ausmultiplizieren von $\mathcal{G} = Y_A^T \mathcal{P}^{-1} X_A$ für den Block $(t, s)$ der Größe $r_t \times r_s$:
$$(\mathcal{G}_{t, s})_{a, b} = \sum_{i, j, k} R_t[j, a]\,\gamma_t[k, i]\,L_s[i, b]\,\beta_s[j, k] = (R_t^T \beta_s \gamma_t L_s)_{a, b}.$$
Weil $\mathcal{P}$ invertierbar ist, haben $X_A$ und $Y_A$ vollen Zeilenrang $6m = 66$, also ist $\mathcal{G}^2 = \mathcal{G}$ vom Rang $66$ und $\Pi = I_{67} - \mathcal{G}$ ein Rang-1-Idempotent $\Pi = \mathbf{p}\mathbf{q}^T$ mit $\mathbf{q}^T \mathbf{p} = 1$. Aus $X_A \Pi = 0$ und $\Pi Y_A^T = 0$ folgen $X_A \mathbf{p} = 0$ und $Y_A \mathbf{q} = 0$ (jeweils eindeutige eindimensionale Kerne). Der $(\omega, s)$-Block von $\mathcal{G} = I - \Pi$ lautet wegen $R_\omega = I_2$ gerade $\beta_s \gamma_\omega L_s = \delta_{\omega s} I_2 - \mathbf{p}_\omega \mathbf{q}_s^T$. Rechtsmultiplikation mit $R_s^T$ liefert wegen $L_s R_s^T = \alpha_s$, $\delta_{\omega s} R_s^T = \delta_{\omega s} I_2$, $U_\omega := \mathbf{p}_\omega \in F^2$ und $m_s := R_s \mathbf{q}_s \in F^2$ exakt (G6):
$$\beta_s \gamma_\omega \alpha_s = \delta_{s \omega} I_2 - U_\omega m_s^T \qquad (\forall\,\omega \in \Omega,\; s \in [r]).$$

**hergeleitet (Prosa)** — **Prüfung der Zugehörigkeit von $\mathbf{q}$ zu $\mathscr{D}$ (G7):** Für einen beliebigen Blockvektor $\mathbf{q} = (\mathbf{q}_s)_{s=1}^r \in F^{6m + \Delta_A}$ gilt mit $m_s = R_s \mathbf{q}_s = (f_s, w_s)^T \in F^2$:
$$(Y_A \mathbf{q})_{(j, k, i)} = \sum_{s=1}^r \sum_{a=1}^{r_s} R_s[j, a]\,\gamma_s[k, i]\,(\mathbf{q}_s)_a = \sum_{s=1}^r m_{s, j}\,\gamma_s[k, i] \qquad (j \in \{0, 1\}).$$
Daher ist $Y_A \mathbf{q} = 0$ exakt äquivalent zu $f \in \ker \Gamma = K'$ und $w \in \ker \Gamma = K'$. Auf $Y$ erzwingt $R_s = (1, b_0(s))^T$ zugleich $m_s = \mathbf{q}_s(1, b_0(s))^T$, also $w_s = b_0(s) f_s$. Umgekehrt hebt sich jedes Paar $(f, w) \in \mathscr{D}$ eindeutig auf $\mathbf{q} \in \ker Y_A$ zurück ($\mathbf{q}_s = (f_s, w_s)^T$ für $s \in \Omega$, $\mathbf{q}_s = (f_s)$ für $s \in Y$). Damit ist $\ker Y_A \cong \mathscr{D}$ kanonisch isomorph — tatsächlich für jedes skalierte Verfahren mit beliebigem $\Delta_A \ge 0$, was nochmals unabhängig $\dim \mathscr{D} = \dim \ker Y_A = \Delta_A$ liefert. Insbesondere gehört tatsächlich die **rechte** Gram-Faktorgerade $F\mathbf{q} = \ker Y_A$ (und nicht $\ker X_A$) zu $\mathscr{D}$, und $m_s = (f_s, w_s)^T$ (G7) stimmt exakt.

**hergeleitet (Prosa)** — **Prüfung der Syzygienauswertung (G8)–(G10):** Für $j = (j_0, j_1, j_2) \in J^3_0$ mit $j_i = Q \xi_i$, $\pi(j_i) = p \xi_i$ und $\Xi \in F^{3\times m}$ ($\Xi_{i, k} = \xi_{i, k}$) liefert die Brent-Gleichung zum inneren Index $1$ (Spalte $b$ von $\alpha_s$, Zeile $q$ von $\beta_s$) exakt $\sum_s b_i(s) q_k(s) \gamma_s = E_{k, i} \in F^{m \times 3}$. Multiplikation mit $\xi_{i, k}$ und Summation ergibt $\Xi^T = \sum_{s=1}^r \Theta(j)_s \gamma_s = \sum_{\omega \in \Omega} \Theta(j)_\omega \gamma_\omega$, da $\Theta(j)|_Y = b_0 (\sum_i a_i j_i)|_Y = 0$. Direktes Ausmultiplizieren der $2\times 2$-Matrix $\beta_s \Xi^T \alpha_s$ mit $(\beta_s)_{0, \cdot} = p(s)$, $(\beta_s)_{1, \cdot} = q(s)$, $(\alpha_s)_{\cdot, 0} = a(s)$ und $(\alpha_s)_{\cdot, 1} = b(s)$ liefert Eintrag für Eintrag (G8):
$$\beta_s \Xi^T \alpha_s = \begin{pmatrix} \sum_i a_i(s)\pi(j_i)(s) & \sum_i b_i(s)\pi(j_i)(s) \\ \sum_i a_i(s) j_i(s) & \sum_i b_i(s) j_i(s) \end{pmatrix} = \begin{pmatrix} \Theta(j)_s + u_B(j)_s & w_B(j)_s \\ 0 & \Theta(j)_s \end{pmatrix}.$$
Andererseits ergibt Einsetzen von $\Xi^T = \sum_{\omega \in \Omega} \Theta(j)_\omega \gamma_\omega$ in (G6) exakt (G9):
$$\beta_s \Xi^T \alpha_s = \Theta(j)_s I_2 - \left(\sum_{\omega \in \Omega} \Theta(j)_\omega U_\omega\right) m_s^T \qquad (\forall\,s \in [r]),$$
weil $\sum_{\omega \in \Omega} \Theta(j)_\omega \delta_{s \omega} = \Theta(j)_s$ auch für $s \in Y$ gilt (beide Seiten sind null). Subtraktion von $\Theta(j)_s I_2$ vergleicht die Matrizen direkt:
$$\begin{pmatrix} u_B(j)_s & w_B(j)_s \\ 0 & 0 \end{pmatrix} = -\begin{pmatrix} v_0(j) \\ v_1(j) \end{pmatrix} (f_s, w_s), \qquad \begin{pmatrix} v_0(j) \\ v_1(j) \end{pmatrix} := \sum_{\omega \in \Omega} \Theta(j)_\omega U_\omega.$$
Weil $\mathbf{q} \neq 0$ und jedes $R_s$ vollen Spaltenrang besitzt, gibt es ein $s$ mit $m_s = (f_s, w_s)^T \neq 0$. Die zweite Zeile erzwingt $v_1(j) = 0$, und mit dem linearen Funktional $\tau(j) := -v_0(j)$ liefert die erste Zeile unmittelbar (G10): $(u_B(j), w_B(j)) = \tau(j)(f, w)$ und $\sum_\omega \Theta(j)_\omega U_\omega = -\tau(j)(1, 0)^T$ — sogar ohne dass $(u_B(j), w_B(j)) \in \mathscr{D}$ vorab benutzt werden muss. Auch die anschließende Bemerkung zu $\tau \neq 0$ bei $\nu = 1$ trägt: Für $h \in H_\lambda$ gehört $j_\lambda(h) = (-a_\lambda h, \lambda_1 h, \lambda_2 h)$ zu $J^3_0$ und erfüllt $(u_B(j_\lambda(h)), w_B(j_\lambda(h))) = -(u_\lambda(h), w_\lambda(h))$. Skript 1 bestätigt (G5)–(G10) exakt über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{Q}$ sowie mit nichtverschwindendem $\tau$, $u_B$ und $w_B$ auf einer $\Delta_A = 1$-Störung von $\mathrm{HK}(3,2,3)$ über $\mathrm{GF}(8)$, $\mathrm{GF}(9)$ und $\mathbb{Q}$.

---

### 1.2 Kontrollpunkt 2: (G11)–(G13), Spurschluss im Zweig $(11, 21, 0, 1, 1, 0)$

**hergeleitet (Prosa)** — **Urteil: trägt.** Jeder Rechenschritt, jedes Vorzeichen und die Unabhängigkeit von der Charakteristik (insbesondere Charakteristik 2) sind exakt.

**hergeleitet (Prosa)** — **Nachrechnung von (G11)–(G13):** Im Zweig $(k_H, L, B, R, \nu, u) = (11, 21, 0, 1, 1, 0)$ gilt wegen $B = 0$ sofort $E = \ker(\psi|_H) = H$. Für jedes $h \in H$ und $i \in \{1, 2\}$ liegt $j_1(h) = (-a_1 h, h, 0)$ bzw. $j_2(h) = (-a_2 h, 0, h)$ in $J^3_0$ mit $(u_i(h), w_i(h)) = -(u_B(j_i(h)), w_B(j_i(h))) \in \mathscr{D} = F(f, w)$ nach (G10). Somit existieren lineare Funktionale $\varphi_1, \varphi_2 \in H^*$ mit $u_i(h) = \varphi_i(h) f$ (die Gleichheit $A = \mathcal{L}$ ist dabei sogar verzichtbar). Wegen $\dim K_1(H) = 3 \cdot 4 - 11 = 1$ gibt es eine Nichtnullrelation $j = (e_0, e_1, e_2) \in H^3$ mit $e_0 + a_1 e_1 + a_2 e_2 = 0$.
1. Aus $b_k = c_k + a_k b_0$ ($c_0 = 0$) folgt $\Theta(j) = c_1 e_1 + c_2 e_2$. Aus $\psi(e_k) = 0$ und der Liftidentität $\psi_J(a_i h) = a_i \psi(h) + u_i(h)|_\Omega - c_i h$ (Restprofile (2)) ergibt Anwenden von $\psi_J$ auf $e_0 + a_1 e_1 + a_2 e_2 = 0$ exakt
   $$\Theta(j) = c_1 e_1 + c_2 e_2 = u_1(e_1)|_\Omega + u_2(e_2)|_\Omega = (\varphi_1(e_1) + \varphi_2(e_2)) f|_\Omega = \alpha f|_\Omega \qquad (\text{G11}).$$
   Da $j \neq 0$ und $\Theta|_{J^3_0}$ injektiv ist, folgt $\alpha \neq 0$ und $f|_\Omega \neq 0$.
2. Wegen $e_k \in H$ liegen $j, a_1 j, a_2 j$ in $J^3_0$. Eine nichttriviale Abhängigkeit $(\lambda_0 + \lambda_1 a_1 + \lambda_2 a_2) j = 0$ würde auf einer Nichtnullkomponente $e_k \in H \subseteq J$ K35a widersprechen. Durch die injektive Abbildung $\Theta$ sind daher $\Theta(j) = \alpha f|_\Omega$, $\Theta(a_1 j) = \alpha (a_1 f)|_\Omega$ und $\Theta(a_2 j) = \alpha (a_2 f)|_\Omega$ unabhängig; erst recht sind $f, a_1 f, a_2 f$ global linear unabhängig.
3. Wegen $\psi(e_k) = 0$ gilt $\pi(e_k)|_\Omega = -b_0 e_k|_\Omega$, also $(\sum_k a_k \pi(e_k))|_\Omega = -b_0 (\sum_k a_k e_k)|_\Omega = 0$ und damit $u_B(j)|_\Omega = -\Theta(j) = -\alpha f|_\Omega$. Aus $u_B(j) = \tau(j) f$ (G10) und $f|_\Omega \neq 0$ folgt $\tau(j) = -\alpha$, also global $u_B(j) = -\alpha f$.
4. Einsetzen von $\pi(a_i e_k) = a_i \pi(e_k) - c_i e_k + \varphi_i(e_k) f$ in $u_B(a_i j) = \sum_{k=0}^2 a_k \pi(a_i e_k) - a_i \Theta(j)$ liefert wegen $-c_i \sum_k a_k e_k = 0$ ohne jede Division durch 2 exakt (G12):
   $$u_B(a_i j) = a_i\left(\sum_{k=0}^2 a_k \pi(e_k) - \Theta(j)\right) + f \sum_{k=0}^2 a_k \varphi_i(e_k) = f\left(\varphi_i(e_0) + (\varphi_i(e_1) - \delta_{i,1}\alpha) a_1 + (\varphi_i(e_2) - \delta_{i,2}\alpha) a_2\right).$$
5. Nach (G10) liegt $u_B(a_i j)$ in $Ff$. Die lineare Unabhängigkeit von $f, a_1 f, a_2 f$ erzwingt das Verschwinden der Koeffizienten von $a_1 f$ und $a_2 f$ für $i = 1, 2$, also exakt (G13): $\varphi_1(e_1) = \alpha$, $\varphi_1(e_2) = 0$, $\varphi_2(e_1) = 0$, $\varphi_2(e_2) = \alpha$.
6. Einsetzen der beiden Diagonaleinträge in die Definition $\alpha = \varphi_1(e_1) + \varphi_2(e_2)$ liefert $\alpha = \alpha + \alpha = 2\alpha$, also $(2 - 1)\alpha = \alpha = 0$ über jedem Körper (in Charakteristik 2 direkt $\alpha = \alpha + \alpha = 0$), im Widerspruch zu $\alpha \neq 0$.

---

### 1.3 Kontrollpunkt 3: §5 mit §5.1, Annullatorverbot für $k_H \in \{10, 11\}$

**hergeleitet (Prosa)** — **Urteil: trägt.** Sowohl die Herleitung des affinen Annullators $D(a)f = 0$ in §5 ((G14)–(G16)) als auch die eigenständige charakteristikfreie Kontrolle des Annullatorverbots in §5.1 einschließlich der Reduktion modulo $D$ sind vollständig schlüssig.

**hergeleitet (Prosa)** — **Prüfung von §5 ((G14)–(G16)):** Bei $B = 1, R = 0$ ist $E = \ker(\psi|_H) = \ker \chi$ dreidimensional. Generisches $R = 0$ bedeutet $u_\lambda|_E = 0$ für unabhängige Richtungen, also $u_1|_E = u_2|_E = 0$. Aus $(u_i(h), w_i(h)) \in F(f, w)$ folgt $(u_i(h), w_i(h)) = \kappa_i \chi(h)(f, w)$ (G14). Wären $\kappa_1 = \kappa_2 = 0$, so verschwänden $u_1, u_2, w_1, w_2$ auf ganz $H$; aus $c_i \psi(h) = b_0 u_i(h) - w_i(h) = 0$ ($i = 1, 2$) und $(c_1(\omega), c_2(\omega)) \neq (0, 0)$ auf $\Omega$ folgte $\psi|_H = 0$ (sogar ohne gute Richtung), entgegen $B = 1$. Also ist $(\kappa_1, \kappa_2) \neq (0, 0)$. Für $h \in H$ mit $\chi(h) = 1$ liegt $j = (0, a_2 h, -a_1 h)$ in $J^3_0$, und direktes Ausmultiplizieren ergibt
$$a_1 \pi(a_2 h) - a_2 \pi(a_1 h) = (c_1 a_2 - c_2 a_1) h + a_1 u_2(h) - a_2 u_1(h) = \Theta(j) + (\kappa_2 a_1 - \kappa_1 a_2) f,$$
also exakt $u_B(j) = (\kappa_2 a_1 - \kappa_1 a_2) f$ (G15). Mit $u_B(j) = \tau(j) f =: \kappa_0 f$ folgt $D(a) f = 0$ für $D = \kappa_2 X_1 - \kappa_1 X_2 - \kappa_0 X_0 \neq 0$ und $0 \neq f \in K' = S$ (G16).

**hergeleitet (Prosa)** — **Prüfung von §5.1 (Präsentationen, Primitivität und Reduktion modulo $D$):** Mit $P = F[X_0, X_1, X_2]$, $j_H = 12 - k_H \in \{1, 2\}$ und $J = HP_1 \oplus G_0$ ($\dim G_0 = 11 - k_H = j_H - 1$) sind die Auswertungsabbildungen $\mathrm{ev}_2 : (H \otimes P_2) \oplus (G_0 \otimes P_1) \to S$ und $\mathrm{ev}_3 : (H \otimes P_3) \oplus (G_0 \otimes P_2) \to C$ wegen $S = JP_1 = K'$ und $C = SP_1$ surjektiv. Die Dimensionsrechnung ergibt exakt
$$\dim \ker \mathrm{ev}_2 = 24 + 3(j_H - 1) - 21 = 3 j_H, \qquad \dim \ker \mathrm{ev}_3 = 40 + 6(j_H - 1) - 34 = 6 j_H.$$
Für jede Nichtnullspalte $R \in \ker(\mathrm{ev}_1 : H \otimes P_1 \to HP_1) \subseteq P_1^4$ erzwingt K35a die Primitivität in $P$: Ein nichtkonstanter gemeinsamer Teiler müsste eine Linearform $L \in P_1 \setminus \{0\}$ sein, sodass $R = L \cdot c$ mit $0 \neq c \in F^4$ und $L(a)(\sum_\alpha c_\alpha h_\alpha) = 0$ entgegen K35a. Weil $P$ über jedem Körper faktoriell ist, sind bei $j_H = 2$ zwei über $F$ unabhängige primitive Spalten $R_1, R_2 \in P_1^4$ auch über $\operatorname{Frac}(P)$ unabhängig (aus $A R_1 + B R_2 = 0$ mit $\gcd(A, B) = 1$ folgt $B \mid \gcd(R_1) = 1$ und $A \mid \gcd(R_2) = 1$, also $A, B \in F^\times$). Folglich sind die Multiplikationsabbildungen $P_1^{j_H} \to \ker \mathrm{ev}_2$ und $P_2^{j_H} \to \ker \mathrm{ev}_3$ injektiv; Dimensionsvergleich erzwingt Gleichheit, insbesondere verschwindet die $G_0$-Komponente auf beiden Kernen.

**hergeleitet (Prosa)** — **Sorgfältige Kontrolle der Reduktion modulo $D$:** Für $D \in P_1 \setminus \{0\}$ ist $P/(D) \cong F[Y_1, Y_2]$ ein Integritätsbereich (sogar faktoriell), über jedem Körper. Sei $\bar{R}_i := R_i \bmod D \in (P/(D))^4$. Für $j_H = 1$ ist $\bar{R}_1 \neq 0$ unmittelbar Primitivität. Für $j_H = 2$ gilt zunächst $\bar{R}_1, \bar{R}_2 \neq 0$ (Primitivität). Wären $\bar{R}_1, \bar{R}_2$ über $\operatorname{Frac}(P/(D))$ abhängig, verschwänden alle $2\times 2$-Minoren von $[\bar{R}_1 \mid \bar{R}_2]$ in $P/(D)$. Wähle eine Zeile $\alpha$ mit $\bar{R}_{1, \alpha} \neq 0$ und setze $A := R_{2, \alpha} \in P_1$, $B := -R_{1, \alpha} \in P_1$. Dann ist $B \not\equiv 0 \pmod D$, und für jede Zeile $\beta$ gilt $A \bar{R}_{1,\beta} + B \bar{R}_{2,\beta} = \bar{R}_{2,\alpha}\bar{R}_{1,\beta} - \bar{R}_{1,\alpha}\bar{R}_{2,\beta} = 0$ in $P/(D)$. Daher ist $A R_1 + B R_2 \in D \cdot P_1^4$, und $R := (A R_1 + B R_2)/D \in P_1^4$ ist wohldefiniert. Seine Auswertung $v := \mathrm{ev}_1(R) \in HP_1 \subseteq J$ erfüllt $D(a) v = \mathrm{ev}_2(D R) = A(a)\mathrm{ev}_1(R_1) + B(a)\mathrm{ev}_1(R_2) = 0$. K35a erzwingt $v = 0$, also $R = c_1 R_1 + c_2 R_2$ ($c_i \in F$). Wegen der $\operatorname{Frac}(P)$-Unabhängigkeit von $R_1, R_2$ folgt $A = c_1 D$ und $B = c_2 D$, im Widerspruch zu $B \not\equiv 0 \pmod D$. Für $x = \mathrm{ev}_2(Q, Q_0) \in S$ mit $D(a) x = 0$ liegt $(DQ, DQ_0)$ in $\ker \mathrm{ev}_3$, also $D Q_0 = 0 \Rightarrow Q_0 = 0$ und $D Q = \sum_i P_i R_i$ ($P_i \in P_2$). Reduktion modulo $D$ gibt $\sum_i \bar{P}_i \bar{R}_i = 0$, also $\bar{P}_i = 0$ (d. h. $D \mid P_i$) für alle $i$, mithin $Q = \sum_i (P_i/D) R_i$ und $x = 0$.

**hergeleitet (Prosa)** — **Schärfetest an $j_H = 3$ ($k_H = 9$):** Skript 2 (Teil A) prüft diese Reduktion über $\mathbb{F}_2$, $\mathbb{F}_3$ und $\mathbb{Q}$ auf allen projektiven Linearformen $D$ (bzw. 10 Testformen über $\mathbb{Q}$) und liefert zugleich ein scharfes Gegenbeispiel für $j_H = 3$: Die drei primitiven, über $\operatorname{Frac}(P)$ unabhängigen Spalten $R_1 = (X_1, 0, X_0, 0)^T$, $R_2 = (X_2, X_1, 0, X_0)^T$, $R_3 = (0, X_2, 0, X_0)^T$ besitzen über $\mathbb{F}_2$, $\mathbb{F}_3$ und $\mathbb{Q}$ für **keine** Linearform $D$ eine Grad-1-Syzygie modulo $D$ (K35a-verträglich), weisen aber bei $D = X_0$ die Grad-2-Syzygie $X_2^2 \bar{R}_1 - X_1 X_2 \bar{R}_2 + X_1^2 \bar{R}_3 = 0$ und damit das nichtnullige annullierte Element $Q = (0, 0, X_2^2, X_1^2 - X_1 X_2)^T \in P_2^4 \setminus P_1 R$ mit $X_0 Q \in P_2 R$ auf. Die Einschränkung auf $k_H \in \{10, 11\}$ in §5.1 ist also exakt scharf.

---

### 1.4 Kontrollpunkt 4: §6, Diagonalkern im Zweig $(9, 15, 1, 0, 1, 0)$ in Charakteristik 2

**hergeleitet (Prosa)** — **Urteil: trägt.** Sowohl das gleichzeitige Entfernen beider globalen Fehler durch eine einzige lineare Bedingung (G20) als auch das Diagonalkernargument (G22)–(G24) mit Körpererweiterung auf $\bar{F}$ tragen vollständig.

**hergeleitet (Prosa)** — **Prüfung von (G17)–(G21) und der Ein-Bedingungs-Elimination (G20):** Mit $\dim E = 3$, $EE = 0$, $W = 0$ und $L = 15$ gilt $\dim K_2(E) \ge 6\cdot 3 - 15 = 3$ (G17). Für $x \in K_2(E)$ liegen $j(x) = T_x a$ und $G(x) = (T_x + T_x^T) a$ in $J^3_0$ (weil $a^T T_x a = 0$ und $a^T(T_x + T_x^T)a = 2 a^T T_x a = 0$). Auf $E$ gelten $\psi = 0$ und $u_1 = u_2 = 0$, also $\pi(a_i e)|_\Omega = -b_i e|_\Omega$ für $i = 0, 1, 2$ und $e \in E$. Einsetzen in $u_B(j(x))|_\Omega = (a^T \pi(T_x a) - b^T T_x a)|_\Omega = (-a^T T_x b - b^T T_x a)|_\Omega = -b^T(T_x^T + T_x) a|_\Omega$ liefert exakt $u_B(j(x))|_\Omega = -\Theta(G(x))$ (G19).
Der zentrale Schritt (G20) lautet $\mathscr{D}_0 := \ker(\tau \circ j : K_2(E) \to F)$ mit $\dim \mathscr{D}_0 \ge \dim K_2(E) - 1 \ge 2$. Hier hängt die gleichzeitige Fehlerfreiheit **nicht** an $f|_\Omega \neq 0$ und **nicht** an $k_H \ge 10$: Nach (G10) (oder direkt aus $(u_B(j), w_B(j)) \in \mathscr{D}$ mit $\dim \mathscr{D} = \Delta_A = 1$) steuert dasselbe skalare Funktional $\tau$ beide Komponenten $(u_B(j), w_B(j)) = \tau(j)(f, w)$. Somit erzwingt die **einzige** lineare Gleichung $\tau(j(x)) = 0$ auf ganz $V = F^r$ gleichzeitig $u_B(j(x)) = 0$ **und** $w_B(j(x)) = 0$ (vgl. auch Skript 1: `ker(tau)_kills_both=True` bei gleichzeitig nichtverschwindenden $u_B, w_B$). Aus $u_B(j(x)) = 0$, (G19) und $\Theta$-Injektivität folgt $G(x) = 0$. In Charakteristik 2 hat $T_x + T_x^T$ Nulldiagonale, sodass Zeilen 2 und 3 von $G(x) = 0$ gerade $x_1 = a_2 x_4$ und $x_2 = a_1 x_4$ geben; wegen $x_1, x_2, x_4 \in E \subseteq H$ liegt $x_4 \in W = 0$, also $x_1 = x_2 = x_4 = 0$. Damit ist $x$ rein diagonal $(e_0, e_1, e_2) = (x_0, x_3, x_5) \in E^3$ mit $j(x) = (e_0, a_1 e_1, a_2 e_2)$, $\sum_i a_i^2 e_i = 0$ global (aus $x \in K_2(E)$) und $\sum_i b_i^2 e_i|_\Omega = \sum_i b_i \pi(a_i e_i)|_\Omega = w_B(j(x))|_\Omega = 0$ (G21).

**hergeleitet (Prosa)** — **Prüfung von (G22)–(G24) und der Körpererweiterung auf $\bar{F}$:** Auf $\Omega$ sind $a_\omega, b_\omega$ unabhängig, also auch $a_\omega^{[2]}, b_\omega^{[2]}$ (Frobenius erhält das Nichtverschwinden der $2\times 2$-Minoren in Charakteristik 2), mit Kreuzprodukt $n_\omega^{[2]} = (a_\omega \times b_\omega)^{[2]} \neq 0$. Aus (G21) folgt punktweise $(e_0, e_1, e_2)(\omega) = \lambda_\omega n_\omega^{[2]}$ (G22). Die $F$-lineare Abbildung $\Phi : H^3 \to F^\Omega$, $(h_0, h_1, h_2) \mapsto \sum_{i=0}^2 n_i h_i$, erfüllt in Charakteristik 2 exakt $\Theta(\Delta(f, g, k)) = n_2 f + n_1 g + n_0 k = \Phi(k, g, f)$ (nachgeprüft über $n = a \times b = (a_1 b_2 + a_2 b_1, c_2, c_1)$). Wegen $\dim \Delta(H^3) = 3n - s = 12 = \dim H^3$ und $\Theta$-Injektivität ist $\Phi$ injektiv über $F$.
Präzisierung zur Skalarerweiterung: Man muss für (G23)–(G24) nicht die gesamte bewegte SC/FE-Struktur neu prüfen; es genügt das exakte Tensorieren $-\otimes_F \bar{F}$ der endlichdimensionalen $F$-Vektorräume $E \subseteq H \subseteq F^r$ und $\mathscr{D}_0 \subseteq E^3$. Dabei bleiben $\dim_{\bar{F}} E_{\bar{F}} = 3$, $\dim_{\bar{F}} \mathscr{D}_{0,\bar{F}} = \dim_F \mathscr{D}_0 \ge 2$, die linearen Gleichungen (G21) (samt Folge (G22) mit $\lambda_\omega \in \bar{F}$) und die Injektivität von $\Phi_{\bar{F}} : H_{\bar{F}}^3 \to \bar{F}^\Omega$ exakt erhalten. Hat $0 \neq (e_0, e_1, e_2) \in \mathscr{D}_{0,\bar{F}}$ eine nichttriviale Abhängigkeit $\sum_{i=0}^2 l_i e_i = 0$ ($l \in \bar{F}^3 \setminus \{0\}$), wähle $\sqrt{l_i} \in \bar{F}$ und eine global nichtnullige Komponente $e_j \in E_{\bar{F}} \setminus \{0\}$. An jedem $\omega \in \Omega$ gilt entweder $\lambda_\omega = 0$ (dann $e_j(\omega) = 0$) oder $\lambda_\omega \neq 0$ (dann $(\sum_i \sqrt{l_i} n_i(\omega))^2 = \sum_i l_i n_i(\omega)^2 = 0 \Rightarrow \sum_i \sqrt{l_i} n_i(\omega) = 0$). In beiden Fällen verschwindet $\sum_i n_i (\sqrt{l_i} e_j)$ auf ganz $\Omega$ (G23), also liegt $(\sqrt{l_0} e_j, \sqrt{l_1} e_j, \sqrt{l_2} e_j) \in \ker \Phi_{\bar{F}} = 0$ — entgegen $e_j \neq 0$ und $l \neq 0$ (insbesondere kann $e_j$ auch nicht rein auf $Y$ getragen sein, da $\ker \Phi_{\bar{F}} = 0$ bereits $H_{\bar{F}} \cap \bar{F}^Y = 0$ impliziert). Folglich entspricht in einer Basis von $E_{\bar{F}}$ jedes Nichtnulltripel in $\mathscr{D}_{0,\bar{F}}$ einer invertierbaren $3\times 3$-Matrix über $\bar{F}$. Zwei unabhängige Matrizen $A, B \in \mathscr{D}_{0,\bar{F}}$ lieferten ein Polynom $\det(A + t B) \in \bar{F}[t]$ vom Grad $3$ mit Leitkoeffizient $\det B \neq 0$, das über $\bar{F}$ eine Nullstelle $t_0$ hat — Widerspruch zu $A + t_0 B \neq 0$. Also $\dim_F \mathscr{D}_0 = \dim_{\bar{F}} \mathscr{D}_{0,\bar{F}} \le 1$ (G24), im Widerspruch zu (G20).

**hergeleitet (Prosa)** — **Unverzichtbarkeit von $\bar{F}$ und Abgleich von §7:** Wie Skript 2 (Teil B) zeigt, existiert über dem nicht algebraisch abgeschlossenen Körper $\mathbb{F}_2$ sogar ein dreidimensionaler Unterraum $\operatorname{span}(I, C, C^2) \subset M_3(\mathbb{F}_2)$ (Multiplikation in $\mathrm{GF}(8)$), dessen sämtliche $7$ Nichtnullmatrizen über $\mathbb{F}_2$ invertierbar sind und erst über $\mathrm{GF}(8)$ singuläre Kombinationen besitzen. Die Skalarerweiterung in (G23)–(G24) ist daher nicht bloß bequem, sondern wesentlich. Ferner bestätigt Skript 2 (Teil C) den exakten Abgleich zwischen der reduzierten Schleife in §7 von `chatgpt-e11-deltaA-eins-gram.md` und der vollständigen Aufzählung in §9 von `chatgpt-restprofile-9-11.md` eingeschränkt auf $E_{11}, \Delta_A = 1$: exakt dieselben 8 Tupel (Char. 2) bzw. 6 Tupel (Char. $\neq 2$).

---

## Teil 2: Gegenlesung zu Astras Rangtest (`openrouter/astra-a-familie.md`)

### 2.1 Kontrollpunkt 1: Herleitung von (A) $u_\Omega \le m - 1$ und (B)

**hergeleitet (Prosa)** — **Urteil: trägt.** Alle drei im Auftrag ausdrücklich gestellten Teilfragen — $\operatorname{rk}(\pi_0) = m$, $\pi_i = \pi_0 A_i$ und die Formel $B(A_i - a_{\omega,i} I) z_\omega = (0, c_{\omega,i} q_\omega, -c_{\omega,i} p_\omega)$ — sowie die Folgerungen (A) und (B) sind über jedem Körper vollständig richtig. Darüber hinaus lässt sich die Begründung für $\operatorname{rk}(\pi_0) = m$ verschärfen, sodass (A) und (B) nicht einmal den Spektraltest (Schritt 3 von §3.3 in `chatgpt-a-familie-9-11.md`) benötigen.

**hergeleitet (Prosa)** — **1. Hat $\pi_0 : \mathcal{V} \to F^m$ Rang $m$?** Ja. Für $v = \sum_{i=0}^2 e_i \otimes v_i \in \mathcal{V} \subset E_{\mathrm{out}} = F^3 \otimes F^m$ ist $\pi_i(v) = v_i \in F^m$, also $\pi_i(a \otimes q) = a_i q$.
- *Astras Begründung (für ein vollständiges Blocksystem aus §3.3):* Für jedes $t \in Y \cup \Omega$ liegt $z_t = a_t \otimes q_t \in \mathcal{V}$ mit $a_{t,0} = 1$, also $q_t = \pi_0(z_t) \in \operatorname{im}(\pi_0|_{\mathcal{V}})$. Rekonstruiert man aus den Eigenbasen der Begleitmatrizen $\mathcal{C}_P$ (Schritt 3 von §3.3) ein bilineares Verfahren für $\langle 3, 2, m\rangle$, so darf kein $\xi \in F^m \setminus \{0\}$ alle $q_t$ annihilieren, da sonst das Produkt $E_{01} \cdot \binom{0}{\xi^T} \neq 0$ verschwände. Das trägt vollständig.
- *Verschärfung ohne Spektraltest (nur Schritt 1 von §3.3):* Sei $\xi \in F^m$ mit $\pi_0(v)\cdot \xi = 0$ für alle $v \in \mathcal{V}$. Dann liegt $e_0 \otimes \xi$ in $\mathcal{V}^\perp = \mathcal{X}$. Insbesondere gilt für jedes $\omega \in \Omega$ wegen $z_\omega = a_\omega \otimes q_\omega \in \mathcal{V}$ und $a_{\omega, 0} = 1$ sofort $q_\omega \cdot \xi = \pi_0(z_\omega) \cdot \xi = 0$, und daher auch $\langle e_0 \otimes \xi,\, b_\omega \otimes q_\omega \rangle = b_{\omega, 0}(q_\omega \cdot \xi) = 0$. Nach der $\Theta$-Basisbedingung aus §3.3 Schritt 1 spannen $\mathcal{V}$ und $\{b_\omega \otimes q_\omega\}_{\omega \in \Omega}$ aber den gesamten Raum $E_{\mathrm{out}}$ auf. Also annihiliert $e_0 \otimes \xi$ ganz $E_{\mathrm{out}}$, was $\xi = 0$ erzwingt.
In beiden Fällen gilt $\operatorname{rk}(\pi_0|_{\mathcal{V}}) = m$. Wegen $\dim \mathcal{V} = k_s = 2m - 1$ folgt $\dim \ker(\pi_0|_{\mathcal{V}}) = (2m - 1) - m = m - 1$.

**hergeleitet (Prosa)** — **2. Gilt $\pi_i = \pi_0 A_i$?** Ja. In der direkten Blockzerlegung $\mathcal{V} = \bigoplus_P X_P$ gilt für jeden $Y$-Punkt $P$ die Normierung $P_0 = 1$ und die Inklusion $X_P \subseteq \mathcal{V}_P \subseteq P \otimes F^m$ (`chatgpt-a-familie-9-11.md` (21)). Zerlegt man $v = \sum_P v_P$ mit $v_P = \operatorname{pr}_P v = P \otimes u_P \in X_P$, so gilt $\pi_0(v_P) = P_0 u_P = u_P$ und damit $\pi_i(v_P) = P_i u_P = P_i \pi_0(v_P) = \pi_0(P_i v_P)$ für $i = 0, 1, 2$. Summation über $P$ liefert exakt $\pi_i(v) = \pi_0(\sum_P P_i \operatorname{pr}_P v) = \pi_0(A_i v)$ mit $A_i = \sum_P P_i \operatorname{pr}_P$ (insbesondere $A_0 = I_{\mathcal{V}}$). Da $T = \bigoplus_P T_P$ und $N = \bigoplus_P N_P$ jedes $X_P$ erhalten und $A_i$ auf jedem $X_P$ skalar als Multiplikation mit $P_i$ wirkt, kommutieren $A_i$ mit $T$ und mit $N$, ohne dass $[T, N] = 0$ gelten müsste.

**hergeleitet (Prosa)** — **3. Ist die Formel $B(A_i - a_{\omega, i} I) z_\omega = (0, c_{\omega, i} q_\omega, -c_{\omega, i} p_\omega)$ richtig?** Ja, bis auf jedes Vorzeichen exakt. Mit $Bv = (\pi_0 v, \pi_0 Tv, \pi_0 Nv)$, $T z_\omega = l_\omega = b_\omega \otimes q_\omega - a_\omega \otimes p_\omega$, $N z_\omega = n_\omega^{\mathrm{row}} = -b_\omega \otimes p_\omega$, $a_{\omega, 0} = 1$, $c_{\omega, i} = b_{\omega, i} - a_{\omega, i} b_{\omega, 0}$ sowie $[A_i, T] = [A_i, N] = 0$ und $\pi_0 A_i = \pi_i$ berechnen sich die drei Komponenten für $i = 1, 2$ zu:
1. $\pi_0((A_i - a_{\omega,i} I) z_\omega) = \pi_i(z_\omega) - a_{\omega,i} \pi_0(z_\omega) = a_{\omega,i} q_\omega - a_{\omega,i} q_\omega = 0$ (insbesondere $(A_i - a_{\omega,i} I) z_\omega \in \ker \pi_0$).
2. $\pi_0(T(A_i - a_{\omega,i} I) z_\omega) = \pi_i(l_\omega) - a_{\omega,i}\pi_0(l_\omega) = (b_{\omega,i} q_\omega - a_{\omega,i} p_\omega) - a_{\omega,i}(b_{\omega,0} q_\omega - p_\omega) = (b_{\omega,i} - a_{\omega,i} b_{\omega,0}) q_\omega = c_{\omega,i} q_\omega$.
3. $\pi_0(N(A_i - a_{\omega,i} I) z_\omega) = \pi_i(n_\omega^{\mathrm{row}}) - a_{\omega,i}\pi_0(n_\omega^{\mathrm{row}}) = -b_{\omega,i} p_\omega + a_{\omega,i} b_{\omega,0} p_\omega = -c_{\omega,i} p_\omega$.

**hergeleitet (Prosa)** — **4. Herleitung von (A) und (B):** Weil $a_\omega \times b_\omega \neq 0$ und $a_{\omega, 0} = 1$, ist mindestens eines der beiden $c_{\omega, 1}, c_{\omega, 2}$ ungleich null. Division durch dieses $c_{\omega, i}$ zeigt $(0, q_\omega, -p_\omega) \in B(\ker \pi_0)$ für alle $\omega \in \Omega$. Da $D := \ker B$ in $\ker \pi_0$ liegt ($Bv = 0 \Rightarrow \pi_0 v = 0$), liefert der Dimensionssatz für $B|_{\ker \pi_0}$:
$$u_\Omega = \operatorname{rk}\big[(q_\omega, -p_\omega)\big]_{\omega \in \Omega} \le \dim B(\ker \pi_0) = \dim \ker \pi_0 - \dim D = m - 1 - \dim D,$$
also gleichzeitig $u_\Omega \le m - 1$ (A) und $\dim D \le m - 1 - u_\Omega$ (B). Für $A_{n_\omega} = \sum_{i=0}^2 n_{\omega, i} A_i$ mit $n_\omega = a_\omega \times b_\omega$ verschwinden alle drei Komponenten von $B(A_{n_\omega} z_\omega)$ wegen $n_\omega \cdot a_\omega = n_\omega \cdot b_\omega = 0$:
$$\pi_0(A_{n_\omega} z_\omega) = (n_\omega \cdot a_\omega) q_\omega = 0, \quad \pi_0(A_{n_\omega} l_\omega) = (n_\omega \cdot b_\omega) q_\omega - (n_\omega \cdot a_\omega) p_\omega = 0, \quad \pi_0(A_{n_\omega} n_\omega^{\mathrm{row}}) = -(n_\omega \cdot b_\omega) p_\omega = 0.$$
Damit gilt $A_{n_\omega} z_\omega \in D$. Bei $D = 0$ folgt $0 = \operatorname{pr}_P(A_{n_\omega} z_\omega) = n_\omega(P) \operatorname{pr}_P z_\omega$ für jeden $Y$-Punkt $P$, und Blockinvarianz überträgt das Verschwinden für $P \notin L_\omega$ sofort auf $T z_\omega = l_\omega$ und $N z_\omega = n_\omega^{\mathrm{row}}$. Skript 3 (Teile 1a–1c) bestätigt alle Formeln direkt über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{Q}$ (synthetisch mit $\dim \mathcal{V} = 2m - 1 = 5$), auf dem realen gescherten $\mathrm{HK}(3,2,3)$-Verfahren über $\mathrm{GF}(8), \mathrm{GF}(9), \mathbb{Q}$ (dort mit $\dim \mathcal{V} = 2m = 6$, $u_\Omega = 3 = \dim \ker \pi_0$, $D = 0$ und exakter Inzidenz!) sowie die $\mathrm{GF}(7)$-Verwerfung von Anhang A aus `chatgpt-a-familie-9-11.md` ($u_\Omega = 11 > 9$, Astras 10-Zeilen-$H$-Block hat Rang $10 > 9$).

---

### 2.2 Kontrollpunkt 2: $A_9$, Charakteristik 2 — Ausschluss der vollständigen Inzidenz (I)

**hergeleitet (Prosa)** — **Urteil: trägt.** Der Ausschluss von (I) über die Projektion modulo $F n^{[2]}$, den Veronese-4-Rang $\min(5, k_L)$, die Ausnahmegeraden und die Markierungszählung mit vierfach markierten Punkten ist in allen Fällen schlüssig und benötigt den Spektraltest tatsächlich nicht.

**hergeleitet (Prosa)** — **Voraussetzungen und Kubikbedingung:** Für $A_9$ in Charakteristik 2 gilt $m = 9$, $|\Omega| = 10$, $\dim \mathcal{V} = 17$, $L = 17$, $j = 0$, $h_\omega = \lambda_\omega n_\omega^{[2]}$ mit $\lambda_\omega \neq 0$, und $\operatorname{span}\{z_\omega, l_\omega, n_\omega^{\mathrm{row}}\} = \langle a_\omega^2, a_\omega \otimes b_\omega + b_\omega \otimes a_\omega, b_\omega^2 \rangle \otimes F n_\omega^{[2]} =: U_{L_\omega}$ hat Dimension $3$ (in Charakteristik 2 bleiben $e_{00}, e_{01}+e_{10}, e_{11}$ unabhängig). Die zehn Spalten der $\Theta$-Matrix sind $\lambda_\omega n_i n_j^2$ ($9$ Monome) und $\lambda_\omega n_0 n_1 n_2$ ($1$ Monom), zusammen exakt alle $\binom{3+2}{2} = 10$ ternären Kubikmonome. Voller Rang $10$ bedeutet: (i) alle zehn Normalen $[n_\omega]$ und damit alle zehn Geraden $L_\omega$ sind projektiv verschieden; (ii) keine nichtnullige ternäre Kubik verschwindet auf allen zehn Normalen; (iii) insbesondere sind höchstens vier der zehn Geraden durch einen Punkt $P$ konkurrent (fünf kollineare Normalen auf $P^\perp$ wären auf dem vierdimensionalen Raum binärer Kubiken linear abhängig). Jeder $Y$-Block $X_P \subseteq \mathcal{V}_P = P^2 \otimes (P^{[2]})^\perp$ hat Dimension $1$ oder $2$, und $\sum_P \dim X_P = 17$.

**hergeleitet (Prosa)** — **Projektion modulo $F n^{[2]}$ und Veronese-4-Rang $\min(5, k_L)$:** Fixiere eine der zehn Geraden $L$ mit Normaler $n$, und setze $W_L := \bigoplus_{P \in L} X_P$. Für jedes $P \in L$ gilt $P^{[2]} \cdot n^{[2]} = (P \cdot n)^2 = 0$, also $F n^{[2]} \subset (P^{[2]})^\perp$, und $\dim((P^{[2]})^\perp / F n^{[2]}) = 1$. Betrachte die Projektion $\mathrm{pr}_L$ im dritten Tensorfaktor modulo $F n^{[2]}$. Jeder Block $X_P$ ($P \in L$) hat Bilddimension $0$ (genau für den markierten 1-Block $X_P = F(P^2 \otimes n^{[2]})$) oder $1$ (für jeden 2-Block und jeden unmarkierten 1-Block). Wählt man Koordinaten $g \in \mathrm{GL}_3(F)$ mit $L = \{X_2 = 0\}$, $n' = (0, 0, 1)$, so transformiert sich $P' = gP = (s, t, 0)$ und der Frobenius-Faktor über $(g^{[2]})^{-T}$, da Frobenius ein Ringhomomorphismus ist. Dann ist $((P')^{[2]})^\perp / F n'^{[2]}$ eindimensional und von $(t^2, s^2)$ aufgespannt. Die Koordinaten von $(P')^2 \otimes (t^2, s^2)$ sind bis auf Wiederholung exakt die fünf binären Grad-4-Monome $(s^4, s^3 t, s^2 t^2, s t^3, t^4)$. Da ein nichtnulliges homogenes binäres Polynom vom Grad $4$ über jedem Körper (einschließlich Charakteristik 2) höchstens vier verschiedene Nullstellen in $\mathbb{P}^1$ hat, haben die Auswertungsvektoren an $k_L$ verschiedenen Punkten von $L$ exakt Rang $\min(5, k_L)$ (erschöpfend bestätigt in Skript 3 Teil 2a für alle 5- und 6-Tupel auf $\mathbb{P}^1(\mathrm{GF}(4))$ und $\mathbb{P}^1(\mathrm{GF}(8))$).

**hergeleitet (Prosa)** — **Markierte Punkte und Ausnahmegeraden:** Weil $W_L \subseteq \operatorname{Sym}^2(L) \otimes F^3$ gilt, liegt $\ker(\mathrm{pr}_L|_{W_L})$ stets in $U_L$, und unter (I) ($U_L \subseteq W_L$) gilt Gleichheit $\ker(\mathrm{pr}_L|_{W_L}) = U_L$ (Dimension $3$). Damit ist $\dim W_L = 3 + \min(5, k_L)$.
- Für $k_L \le 5$ sind die $k_L$ eindimensionalen Bilder $\mathrm{pr}_L(X_P)$ linear unabhängig, also zerfällt der Kern direkt in $U_L = \bigoplus_{P \in L} \ker(\mathrm{pr}_L|_{X_P})$. Da jeder lokale Kern Dimension $0$ oder $1$ hat, besitzt $L$ **exakt drei** verschiedene markierte Punkte $P \in L$ mit $P^2 \otimes n^{[2]} \in X_P$.
- Für $k_L > 5$ (Ausnahmegerade) gilt exakt $\dim W_L = 3 + 5 = 8$.
- Ein 1-Block kann für höchstens eine Gerade markiert sein (in Charakteristik 2 sind $n_L^{[2]}$ projektiv verschieden, weil $n_L$ projektiv verschieden sind). Ein 2-Block ist genau für die durch ihn laufenden Geraden markiert, nach der Kubikbedingung also für höchstens $4$ Geraden.

**hergeleitet (Prosa)** — **Vollständige Prüfung der Fallunterscheidung nach der Zahl $e$ der Ausnahmegeraden:**
1. *$e \ge 3$:* Drei verschiedene Ausnahmegeraden $L_1, L_2, L_3$ haben paarweise höchstens je einen Schnittpunkt (mit Blockdimension $\le 2$). Inklusion–Exklusion liefert in der direkten Summe $\mathcal{V} = \bigoplus_P X_P$:
   $$\dim \bigoplus_{P \in L_1 \cup L_2 \cup L_3} X_P \ge \sum_{i=1}^3 \dim W_{L_i} - \sum_{i < j} \dim X_{L_i \cap L_j} \ge 3 \cdot 8 - 3 \cdot 2 = 18 > 17.$$
   Unmöglich.
2. *$e = 2$:* Zwei Ausnahmegeraden $L_1, L_2$ verbrauchen mindestens $8 + 8 - 2 = 14$ Dimensionen; außerhalb verbleiben höchstens $17 - 14 = 3$ Dimensionen. Jede der $8$ übrigen Geraden schneidet $L_1 \cup L_2$ in höchstens $2$ Punkten und benötigt daher mindestens $3 - 2 = 1$ Markierung außerhalb (insgesamt $\ge 8$). Auf höchstens $3$ Dimensionen tragen die Blöcke aber höchstens $\max(4\cdot 1 + 1,\; 3\cdot 1) = 5 < 8$ Markierungen. Unmöglich.
3. *$e = 1$:* Außerhalb der einen Ausnahmegeraden $L_1$ verbleiben exakt $17 - 8 = 9$ Dimensionen. Jede der $9$ übrigen Geraden schneidet $L_1$ in einem Punkt und benötigt daher mindestens $3 - 1 = 2$ Markierungen außerhalb (insgesamt $\ge 18$). Auf $9$ Dimensionen tragen $b_2 \le 4$ Zweierblöcke und $9 - 2 b_2$ Einerblöcke höchstens $4 b_2 + (9 - 2 b_2) = 9 + 2 b_2 \le 17 < 18$ Markierungen. Unmöglich.
4. *$e = 0$:* Alle zehn Geraden sind regulär und verlangen $10 \cdot 3 = 30$ Markierungen. Mit $b \le 8$ Zweierblöcken ($17 - 2b$ Einerblöcken) und $f \le b$ vierfach markierten Punkten beträgt die Kapazität höchstens $(17 - 2b)\cdot 1 + (b - f)\cdot 3 + f\cdot 4 = 17 + b + f$.
   - *Je zwei vierfach markierte Punkte $P, Q$ liegen auf einer der zehn Geraden:* Sonst sind ihre beiden Viererbüschel disjunkt (zusammen $8$ Geraden), die verbleibenden $2$ Geraden schneiden sich in einem Punkt $R \in \mathbb{P}^2$, und die nichtnullige reduzible Kubik $(P \cdot X)(Q \cdot X)(R \cdot X)$ verschwindet auf allen zehn Normalen — Widerspruch zur Kubikbedingung.
   - *Keine drei vierfach markierten Punkte $P_1, P_2, P_3$ liegen auf derselben der zehn Geraden $L_0$:* (Präzisierung zu Astras komprimierter Formulierung:) Ihre drei Büschel teilen nur $L_0$ und enthalten je drei weitere paarweise verschiedene Geraden, decken also zusammen $1 + 3 \cdot 3 = 10$, d. h. **alle** zehn Geraden ab; somit verschwindet die nichtnullige Kubik $(P_1 \cdot X)(P_2 \cdot X)(P_3 \cdot X)$ auf sämtlichen zehn Normalen — erneut Widerspruch zur Kubikbedingung.
   - *Folgerung $f \le 5$:* Von einem festen vierfach markierten Punkt $P$ aus liegt jeder weitere vierfach markierte Punkt auf einer der vier Geraden durch $P$, und auf jeder dieser vier Geraden höchstens einer, also $f \le 1 + 4 = 5$.
   - *Für $f \le 4$:* Kapazität $\le 17 + 8 + 4 = 29 < 30$. Unmöglich.
   - *Für $f = 5$:* Die zehn Geraden sind genau die $\binom{5}{2} = 10$ Verbindungsgeraden der fünf Punkte $S_4 = \{P_1, \dots, P_5\}$ (keine drei kollinear, also ein vollständiges $K_5$ in allgemeiner Lage; Skript 3 Teil 2b bestätigt an einem 5-Bogen in $\mathrm{PG}(2,4)$, dass diese Lage tatsächlich Kubikrang $10$ erreicht). Durch jeden Punkt $Q \notin S_4$ können höchstens zwei der zehn Verbindungsgeraden laufen, da zwei solche Geraden durch $Q$ keine gemeinsame Ecke $P_i$ haben dürfen und ein Matching in $K_5$ höchstens Größe $\lfloor 5/2 \rfloor = 2$ hat. Daher trägt außerhalb von $S_4$ jeder Zweierblock höchstens $2$ Markierungen und jeder Einerblock höchstens $1$ Markierung — also höchstens $1$ Markierung je Dimension. Mit $10$ Dimensionen auf $S_4$ ($20$ Markierungen) und $7$ Dimensionen außerhalb ($\le 7$ Markierungen) ist die Gesamtkapazität höchstens $20 + 7 = 27 < 30$. Unmöglich.

**hergeleitet (Prosa)** — **Folgerung (C):** Damit ist (I) vollständig ausgeschlossen. Zusammen mit (A) und (B) für $m = 9$ folgt $D \neq 0$, also $1 \le \dim D \le 8 - u_\Omega$ und damit $u_\Omega \le 7$. Bei Gleichheit $u_\Omega = 7$ ist $\dim D = 1$ ($D = Fk$), und $A_{n_\omega} z_\omega \in Fk$ ergibt exakt $n_\omega(P) \operatorname{pr}_P z_\omega = s_\omega \operatorname{pr}_P k$ für alle $P$.

---

## Anhang: Verifikationsskripte (Code und Rohausgaben)

### Skript 1: Gram-Form (G5)–(G10), $\dim \mathscr{D} = \Delta_A = 1$ und $\ker \tau$ (G20)

**hergeleitet (Prosa)** — Eigenständiges Python-3-Skript (Standardbibliothek, exakte Arithmetik über $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{Q}$, $\mathrm{GF}(8)$ und $\mathrm{GF}(9)$). Prüft die vollständigen Brent-Gleichungen, (G5)–(G10), $\ker Y_A \cong \mathscr{D}$ und (bei $\dim J^3_0 = 2$ mit $u_B \neq 0, w_B \neq 0$) das gleichzeitige Verschwinden von $u_B$ und $w_B$ auf $\ker \tau$.

```python
"""
Skript 1: Exakte Kontrolle zu Teil 1, Kontrollpunkt 1 ((G5)-(G10), dim D = Delta_A = 1)
und Kontrollpunkt 4 ((G20): gleichzeitiges Verschwinden von u_B und w_B auf ker tau).
Laeuft auf:
  (1) Direkt ueber F_2, F_3, Q: skaliertes <3,2,1>-Schema mit r=7, |Om|=0, Delta_A=1;
  (2) Ueber GF(8) [Char 2], GF(9) [Char 3], Q [Char 0]: skaliertes <3,2,3>-Schema
      (HK323 + Rang-1-Omega-Stoerung) mit r=16, |Om|=3, Delta_A=1, dim J^3_0=2,
      u_B != 0 und w_B != 0.
"""
import json
from fractions import Fraction
from itertools import product

class Field:
    def __init__(self, p, mod=None, name=None):
        self.p = p  # 0 for Q, prime p for F_p or GF(p^d)
        self.mod = mod
        self.deg = (len(mod) - 1) if mod else 1
        self.name = name or ("Q" if p == 0 else f"F_{p}")

    def _trim(self, a):
        a = [x % self.p for x in a]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return tuple(a)

    def c(self, x):
        if self.p == 0: return Fraction(x)
        if self.mod is None: return int(x) % self.p
        return self._trim(list(x)) if isinstance(x, (tuple, list)) else (int(x) % self.p,)

    def zero(self): return self.c(0)
    def one(self): return self.c(1)
    def is_zero(self, a): return a == (0,) if self.mod else (a == 0)

    def add(self, a, b):
        if self.p == 0: return a + b
        if self.mod is None: return (a + b) % self.p
        n = max(len(a), len(b))
        return self._trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % self.p for i in range(n)])

    def sub(self, a, b):
        if self.p == 0: return a - b
        if self.mod is None: return (a - b) % self.p
        n = max(len(a), len(b))
        return self._trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % self.p for i in range(n)])

    def neg(self, a):
        if self.p == 0: return -a
        if self.mod is None: return (-a) % self.p
        return self._trim([(-x) % self.p for x in a])

    def mul(self, a, b):
        if self.p == 0: return a * b
        if self.mod is None: return (a * b) % self.p
        res = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    res[i + j] = (res[i + j] + x * y) % self.p
        for i in range(len(res) - 1, self.deg - 1, -1):
            coef = res[i]
            if coef:
                for k in range(self.deg + 1):
                    res[i - self.deg + k] = (res[i - self.deg + k] - coef * self.mod[k]) % self.p
        return self._trim(res[:self.deg])

    def inv(self, a):
        assert not self.is_zero(a)
        if self.p == 0: return Fraction(1) / a
        if self.mod is None: return pow(a % self.p, -1, self.p)
        def divmod_p(u, v):
            u, v = list(u), list(v)
            while len(v) > 1 and v[-1] == 0: v.pop()
            inv_lc = pow(v[-1], -1, self.p)
            q = [0] * max(1, len(u) - len(v) + 1)
            while len(u) >= len(v) and not (len(u) == 1 and u[0] == 0):
                d = len(u) - len(v); c = (u[-1] * inv_lc) % self.p; q[d] = c
                for k in range(len(v)): u[d + k] = (u[d + k] - c * v[k]) % self.p
                while len(u) > 1 and u[-1] == 0: u.pop()
            return self._trim(q), self._trim(u)
        r0, r1, s0, s1 = list(self.mod), list(a), (0,), (1,)
        while not self.is_zero(tuple(r1)):
            q, r2 = divmod_p(r0, r1)
            qs = [0] * (len(q) + len(s1) - 1)
            for i, x in enumerate(q):
                for j, y in enumerate(s1): qs[i + j] = (qs[i + j] + x * y) % self.p
            r0, r1, s0, s1 = r1, list(r2), s1, self.sub(s0, self._trim(qs))
        inv_lc = pow(r0[0], -1, self.p)
        _, rem = divmod_p(self._trim([(x * inv_lc) % self.p for x in s0]), self.mod)
        return rem

    def elements(self):
        if self.mod is None:
            return [self.c(x) for x in (range(self.p) if self.p else (1, 2, 3, 5, -1))]
        return [self._trim(list(t)) for t in product(range(self.p), repeat=self.deg)]

def mat_mul(F, A, B):
    m, k, n = len(A), len(B), len(B[0])
    C = [[F.zero()] * n for _ in range(m)]
    for i in range(m):
        for t in range(k):
            a = A[i][t]
            if not F.is_zero(a):
                for j in range(n): C[i][j] = F.add(C[i][j], F.mul(a, B[t][j]))
    return C

def transpose(A): return [list(r) for r in zip(*A)]

def rref(F, M):
    A = [list(r) for r in M]
    rows, cols = len(A), len(A[0]) if A else 0
    pivs, r = [], 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if not F.is_zero(A[i][c])), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv_p = F.inv(A[r][c]); A[r] = [F.mul(inv_p, x) for x in A[r]]
        for i in range(rows):
            if i != r and not F.is_zero(A[i][c]):
                fac = A[i][c]; A[i] = [F.sub(x, F.mul(fac, y)) for x, y in zip(A[i], A[r])]
        pivs.append(c); r += 1
        if r == rows: break
    return A, pivs

def rank(F, M): return len(rref(F, M)[1]) if M and M[0] else 0

def nullspace(F, M):
    R, pivs = rref(F, M); cols = len(M[0]); ps = set(pivs); out = []
    for c in range(cols):
        if c not in ps:
            v = [F.zero()] * cols; v[c] = F.one()
            for idx, pc in enumerate(pivs): v[pc] = F.neg(R[idx][c])
            out.append(v)
    return out

def mat_inv(F, A):
    n = len(A)
    R, pivs = rref(F, [list(A[i]) + [F.one() if i == j else F.zero() for j in range(n)] for i in range(n)])
    assert len(pivs) == n
    return [row[n:] for row in R]

def det2(F, M): return F.sub(F.mul(M[0][0], M[1][1]), F.mul(M[0][1], M[1][0]))

def det3(F, M):
    a,b,c = M[0]; d,e,f = M[1]; g,h,i = M[2]
    return F.add(F.sub(F.mul(a, F.sub(F.mul(e,i), F.mul(f,h))),
                       F.mul(b, F.sub(F.mul(d,i), F.mul(f,g)))),
                 F.mul(c, F.sub(F.mul(d,h), F.mul(e,g))))

def shear_and_scale(F, raw_terms, P, Q):
    Pi, Qi = mat_inv(F, P), mat_inv(F, Q)
    out = []
    for al, be, ga in raw_terms:
        al2 = mat_mul(F, mat_mul(F, P, [[F.c(x) for x in r] for r in al]), Q)
        be2 = mat_mul(F, Qi, [[F.c(x) for x in r] for r in be])
        ga2 = mat_mul(F, [[F.c(x) for x in r] for r in ga], Pi)
        s = al2[0][0]
        if F.is_zero(s): return None
        si = F.inv(s)
        out.append(([[F.mul(si, x) for x in r] for r in al2], be2, [[F.mul(s, x) for x in r] for r in ga2]))
    return out

def verify_gram(F, terms, m, label):
    r = len(terms)
    for i in range(3):
        for j in range(2):
            for jp in range(2):
                for k in range(m):
                    for kp in range(m):
                        for ip in range(3):
                            s = F.zero()
                            for al, be, ga in terms:
                                s = F.add(s, F.mul(F.mul(al[i][j], be[jp][k]), ga[kp][ip]))
                            assert s == (F.one() if (i==ip and j==jp and k==kp) else F.zero())
    Om, Y, L_list, R_list = [], [], [], []
    for idx, (al, be, ga) in enumerate(terms):
        assert al[0][0] == F.one()
        if rank(F, al) == 2:
            Om.append(idx); L_list.append(al); R_list.append([[F.one(), F.zero()], [F.zero(), F.one()]])
        else:
            Y.append(idx); L_list.append([[al[0][0]], [al[1][0]], [al[2][0]]]); R_list.append([[F.one()], [al[0][1]]])
        assert mat_mul(F, L_list[-1], transpose(R_list[-1])) == al
    delta_A = r + len(Om) - 6 * m
    assert delta_A == 1

    N = 6 * m; Mcols = N + delta_A
    x_row = lambda i, jp, kp: (i * 2 + jp) * m + kp
    y_row = lambda j, kpp, ipp: (j * m + kpp) * 3 + ipp
    XA = [[F.zero()] * Mcols for _ in range(N)]
    YA = [[F.zero()] * Mcols for _ in range(N)]
    offs, off = [], 0
    for t, (al, be, ga) in enumerate(terms):
        rt = len(L_list[t][0]); offs.append((off, rt))
        for b in range(rt):
            for i in range(3):
                for jp in range(2):
                    for kp in range(m):
                        XA[x_row(i, jp, kp)][off + b] = F.mul(L_list[t][i][b], be[jp][kp])
            for j in range(2):
                for kpp in range(m):
                    for ipp in range(3):
                        YA[y_row(j, kpp, ipp)][off + b] = F.mul(R_list[t][j][b], ga[kpp][ipp])
        off += rt
    Pmat = [[F.zero()] * N for _ in range(N)]
    for i in range(3):
        for j in range(2):
            for k in range(m): Pmat[x_row(i, j, k)][y_row(j, k, i)] = F.one()
    assert mat_mul(F, XA, transpose(YA)) == Pmat
    G = mat_mul(F, mat_mul(F, transpose(YA), transpose(Pmat)), XA)
    assert mat_mul(F, G, G) == G and rank(F, G) == N
    Pi = [[F.sub(F.one() if a == b else F.zero(), G[a][b]) for b in range(Mcols)] for a in range(Mcols)]
    assert rank(F, Pi) == 1 and mat_mul(F, Pi, Pi) == Pi

    p_vec = nullspace(F, XA)[0]; q_vec = nullspace(F, YA)[0]
    qp = F.zero()
    for a, b in zip(q_vec, p_vec): qp = F.add(qp, F.mul(a, b))
    qpi = F.inv(qp); p_vec = [F.mul(qpi, x) for x in p_vec]
    for a in range(Mcols):
        for b in range(Mcols): assert Pi[a][b] == F.mul(p_vec[a], q_vec[b])

    m_vecs = [[mat_mul(F, R_list[s], [[q_vec[offs[s][0] + a]] for a in range(offs[s][1])])[j][0]
               for j in range(2)] for s in range(r)]
    U_vecs = {om: [p_vec[offs[om][0]], p_vec[offs[om][0] + 1]] for om in Om}
    for om in Om:
        for s in range(r):
            lhs = mat_mul(F, mat_mul(F, terms[s][1], terms[om][2]), terms[s][0])
            for a in range(2):
                for b in range(2):
                    rhs = F.sub(F.one() if (s == om and a == b) else F.zero(), F.mul(U_vecs[om][a], m_vecs[s][b]))
                    assert lhs[a][b] == rhs

    # Pair space D = {(f,w) in K' x K' : w_Y = b0 f_Y}
    Gam = [[terms[s][2][k][i] for s in range(r)] for k in range(m) for i in range(3)]
    D_mat = [row + [F.zero()]*r for row in Gam] + [[F.zero()]*r + row for row in Gam]
    for s in Y:
        row = [F.zero()]*(2*r); row[s] = F.neg(terms[s][0][0][1]); row[r+s] = F.one()
        D_mat.append(row)
    assert len(nullspace(F, D_mat)) == 1
    f_g = [m_vecs[s][0] for s in range(r)]; w_g = [m_vecs[s][1] for s in range(r)]
    assert any(not F.is_zero(x) for x in f_g + w_g)
    for row in D_mat:
        val = F.zero()
        for a, b in zip(row, f_g + w_g): val = F.add(val, F.mul(a, b))
        assert F.is_zero(val)

    # Check (G8)-(G10) on J^3_0 and simultaneous vanishing on ker(tau)
    Syz = [[F.mul(terms[s][0][i][0], terms[s][1][1][k]) for i in range(3) for k in range(m)] for s in range(r)]
    J30 = nullspace(F, Syz)
    taus, uB_list, wB_list = [], [], []
    for xi in J30:
        Xi = [[xi[i*m + k] for k in range(m)] for i in range(3)]
        XiT = transpose(Xi)
        Th, uB, wB = [], [], []
        for s in range(r):
            th = F.zero(); ap = F.zero(); bp = F.zero()
            for i in range(3):
                ji = F.zero(); pi_ = F.zero()
                for k in range(m):
                    ji = F.add(ji, F.mul(terms[s][1][1][k], Xi[i][k]))
                    pi_ = F.add(pi_, F.mul(terms[s][1][0][k], Xi[i][k]))
                th = F.add(th, F.mul(terms[s][0][i][1], ji))
                ap = F.add(ap, F.mul(terms[s][0][i][0], pi_))
                bp = F.add(bp, F.mul(terms[s][0][i][1], pi_))
            Th.append(th); uB.append(F.sub(ap, th)); wB.append(bp)
        v0, v1 = F.zero(), F.zero()
        for om in Om:
            v0 = F.add(v0, F.mul(Th[om], U_vecs[om][0]))
            v1 = F.add(v1, F.mul(Th[om], U_vecs[om][1]))
        assert F.is_zero(v1)
        tau_j = F.neg(v0)
        taus.append(tau_j); uB_list.append(uB); wB_list.append(wB)
        for s in range(r):
            sand = mat_mul(F, mat_mul(F, terms[s][1], XiT), terms[s][0])
            assert sand == [[F.add(Th[s], uB[s]), wB[s]], [F.zero(), Th[s]]]
            assert uB[s] == F.mul(tau_j, f_g[s]) and wB[s] == F.mul(tau_j, w_g[s])
    ker_tau_checked = False
    if len(J30) >= 2 and any(not F.is_zero(t) for t in taus):
        kt = nullspace(F, [taus])
        assert len(kt) == len(J30) - 1
        for comb in kt:
            for s in range(r):
                u_c = F.zero(); w_c = F.zero()
                for coeff, uB, wB in zip(comb, uB_list, wB_list):
                    u_c = F.add(u_c, F.mul(coeff, uB[s]))
                    w_c = F.add(w_c, F.mul(coeff, wB[s]))
                assert F.is_zero(u_c) and F.is_zero(w_c)
        ker_tau_checked = True
    nz_t = sum(1 for t in taus if not F.is_zero(t))
    nz_u = sum(1 for u in uB_list if any(not F.is_zero(x) for x in u))
    nz_w = sum(1 for w in wB_list if any(not F.is_zero(x) for x in w))
    print(f"[{F.name}] {label}: m={m}, r={r}, |Om|={len(Om)}, Delta_A={delta_A}, "
          f"dim(ker Y_A)=dim(D)=1, dim(J30)={len(J30)}, tau!=0:{nz_t}, uB!=0:{nz_u}, wB!=0:{nz_w}, "
          f"ker(tau)_kills_both={ker_tau_checked} -> OK")

naive321_split = []
for i in range(3):
    for j in range(2):
        al = [[1 if (a==i and b==j) else 0 for b in range(2)] for a in range(3)]
        be = [[1 if b==j else 0] for b in range(2)]
        ga = [[1 if a==i else 0 for a in range(3)]]
        if (i, j) == (0, 0):
            naive321_split.append((al, [[1], [1]], ga))
            naive321_split.append((al, [[0], [-1]], ga))
        else:
            naive321_split.append((al, be, ga))

for p in (2, 3, 0):
    F = Field(p)
    P = [[F.c(1), F.c(1), F.c(1)], [F.c(0), F.c(1), F.c(0)], [F.c(0), F.c(0), F.c(1)]]
    Q = [[F.c(1), F.c(1)], [F.c(1), F.c(0)]]
    sc = shear_and_scale(F, naive321_split, P, Q)
    verify_gram(F, sc, 1, "Naive321+split")

src = json.load(open("verfahren/3x2x6-r30-hk71.json"))
hk323 = []
for item in src["products"]:
    v3 = [[int(x) for x in r[:3]] for r in item["v"]]
    if all(x == 0 for r in v3 for x in r): continue
    al = [[int(x) for x in r] for r in item["u"]]
    w3 = [[int(x) for x in r[:3]] for r in item["w"]]
    ga = [[w3[i][k] for i in range(3)] for k in range(3)]
    hk323.append((al, v3, ga))
om_i = next(i for i, (al, _, _) in enumerate(hk323) if rank(Field(0), [[Fraction(x) for x in r] for r in al]) == 2)
al0, be0, ga0 = hk323[om_i]
uv = [[1, 0], [1, 0], [1, 0]]
al1 = [[al0[i][j] + uv[i][j] for j in range(2)] for i in range(3)]
hk323_pert = hk323[:om_i] + [(al1, be0, ga0), (uv, be0, [[-x for x in r] for r in ga0])] + hk323[om_i+1:]

F8 = Field(2, [1, 1, 0, 1], "GF(8) [char 2]")
F9 = Field(3, [1, 0, 1], "GF(9) [char 3]")
FQ = Field(0, None, "Q [char 0]")
for F in (F8, F9, FQ):
    elems = F.elements()
    sc = None
    for u0, u1, u2 in product(elems, repeat=3):
        if F.is_zero(u0) and F.is_zero(u1) and F.is_zero(u2): continue
        for v0, v1 in product(elems, repeat=2):
            if F.is_zero(v0) and F.is_zero(v1): continue
            ok = True
            for al, _, _ in hk323_pert:
                s = F.zero()
                for i, ui in enumerate((u0, u1, u2)):
                    for j, vj in enumerate((v0, v1)):
                        s = F.add(s, F.mul(F.mul(ui, F.c(al[i][j])), vj))
                if F.is_zero(s): ok = False; break
            if not ok: continue
            P = [[u0, u1, u2], [F.zero(), F.one(), F.zero()], [F.zero(), F.zero(), F.one()]]
            if F.is_zero(det3(F, P)):
                P = [[u0, u1, u2], [F.one(), F.zero(), F.zero()], [F.zero(), F.zero(), F.one()]]
            for c0, c1 in ((F.one(), F.one()), (F.one(), F.zero()), (F.zero(), F.one())):
                Qmat = [[v0, c0], [v1, c1]]
                if not F.is_zero(det2(F, Qmat)):
                    sc = shear_and_scale(F, hk323_pert, P, Qmat)
                    if sc is not None: break
            if sc is not None: break
        if sc is not None: break
    assert sc is not None
    verify_gram(F, sc, 3, "HK323+OmPert")
```

**hergeleitet (Prosa)** — Rohausgabe von Skript 1:

```text
[F_2] Naive321+split: m=1, r=7, |Om|=0, Delta_A=1, dim(ker Y_A)=dim(D)=1, dim(J30)=0, tau!=0:0, uB!=0:0, wB!=0:0, ker(tau)_kills_both=False -> OK
[F_3] Naive321+split: m=1, r=7, |Om|=0, Delta_A=1, dim(ker Y_A)=dim(D)=1, dim(J30)=0, tau!=0:0, uB!=0:0, wB!=0:0, ker(tau)_kills_both=False -> OK
[Q] Naive321+split: m=1, r=7, |Om|=0, Delta_A=1, dim(ker Y_A)=dim(D)=1, dim(J30)=0, tau!=0:0, uB!=0:0, wB!=0:0, ker(tau)_kills_both=False -> OK
[GF(8) [char 2]] HK323+OmPert: m=3, r=16, |Om|=3, Delta_A=1, dim(ker Y_A)=dim(D)=1, dim(J30)=2, tau!=0:2, uB!=0:2, wB!=0:2, ker(tau)_kills_both=True -> OK
[GF(9) [char 3]] HK323+OmPert: m=3, r=16, |Om|=3, Delta_A=1, dim(ker Y_A)=dim(D)=1, dim(J30)=2, tau!=0:2, uB!=0:2, wB!=0:2, ker(tau)_kills_both=True -> OK
[Q [char 0]] HK323+OmPert: m=3, r=16, |Om|=3, Delta_A=1, dim(ker Y_A)=dim(D)=1, dim(J30)=2, tau!=0:2, uB!=0:2, wB!=0:2, ker(tau)_kills_both=True -> OK
exitcode=0
```

### Skript 2: §5.1 Annullatorverbot, $j_H = 3$-Gegenbeispiel, (G24)-$\mathbb{F}_2$-Beispiel und §7-Abgleich

**hergeleitet (Prosa)** — Eigenständiges Python-3-Skript (Standardbibliothek, exakte Arithmetik über $\mathbb{F}_2$, $\mathbb{F}_3$ und $\mathbb{Q}$).

```python
"""
Skript 2: Exakte Kontrolle zu Teil 1, Kontrollpunkte 3 und 4:
  (A) §5.1 Annullatorverbot fuer j_H in {1, 2} und scharfes Gegenbeispiel j_H = 3
      ueber F_2, F_3 und Q.
  (B) §6 (G24): Beispiel eines 3D-Raums invertierbarer 3x3-Matrizen ueber F_2,
      der erst ueber GF(8) singulaere Nichtnullmatrizen erhaelt (Notwendigkeit von F_bar).
  (C) Abgleich der §7-Abzaehlung gegen Restprofile §9 fuer E_11, Delta_A = 1.
"""
from fractions import Fraction
from itertools import product

class Field:
    def __init__(self, p):
        self.p = p; self.name = "Q" if p == 0 else f"F_{p}"
    def c(self, x): return Fraction(x) if self.p == 0 else int(x) % self.p
    def zero(self): return self.c(0)
    def one(self): return self.c(1)
    def is_zero(self, a): return a == 0
    def add(self, a, b): return a + b if self.p == 0 else (a + b) % self.p
    def sub(self, a, b): return a - b if self.p == 0 else (a - b) % self.p
    def neg(self, a): return -a if self.p == 0 else (-a) % self.p
    def mul(self, a, b): return a * b if self.p == 0 else (a * b) % self.p
    def inv(self, a): return Fraction(1) / a if self.p == 0 else pow(a % self.p, -1, self.p)

def rref(F, M):
    A = [list(r) for r in M]
    rows, cols = len(A), len(A[0]) if A else 0
    pivs, r = [], 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if not F.is_zero(A[i][c])), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv_p = F.inv(A[r][c]); A[r] = [F.mul(inv_p, x) for x in A[r]]
        for i in range(rows):
            if i != r and not F.is_zero(A[i][c]):
                fac = A[i][c]; A[i] = [F.sub(x, F.mul(fac, y)) for x, y in zip(A[i], A[r])]
        pivs.append(c); r += 1
        if r == rows: break
    return A, pivs

def rank(F, M): return len(rref(F, M)[1]) if M and M[0] else 0
def nullity(F, M): return len(M[0]) - rank(F, M)

def mons(d):
    return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]
M1, M2, M3 = mons(1), mons(2), mons(3)
I1 = {m: i for i, m in enumerate(M1)}
I2 = {m: i for i, m in enumerate(M2)}
I3 = {m: i for i, m in enumerate(M3)}

def mul_poly_col(F, poly_d, m_in, col_lin, m_out_idx):
    n_out = len(m_out_idx); out = [F.zero()] * (4 * n_out)
    for ip, cp in enumerate(poly_d):
        if F.is_zero(cp): continue
        e0, e1, e2 = m_in[ip]
        for row in range(4):
            for il, cl in enumerate(col_lin[row]):
                if F.is_zero(cl): continue
                l0, l1, l2 = M1[il]
                t = m_out_idx[(e0+l0, e1+l1, e2+l2)]
                out[row*n_out + t] = F.add(out[row*n_out + t], F.mul(cp, cl))
    return out

def check_mod_D(F, R_cols, D_list, label):
    j = len(R_cols)
    P1R = [mul_poly_col(F, [F.one() if i==b else F.zero() for i in range(3)], M1, R_cols[k], I2)
           for k in range(j) for b in range(3)]
    P2R = [mul_poly_col(F, [F.one() if i==b else F.zero() for i in range(6)], M2, R_cols[k], I3)
           for k in range(j) for b in range(6)]
    rk1 = rank(F, list(zip(*P1R))); rk2 = rank(F, list(zip(*P2R)))
    drops1, ann2, ex = 0, 0, None
    for D in D_list:
        DL = []
        for idx in range(12):
            row, mi = divmod(idx, 3); e0, e1, e2 = M1[mi]; vec = [F.zero()]*24
            for idd, cd in enumerate(D):
                if not F.is_zero(cd):
                    d0, d1, d2 = M1[idd]; vec[row*6 + I2[(e0+d0, e1+d1, e2+d2)]] = cd
            DL.append(vec)
        M_d1 = [[DL[c][r] for c in range(12)] + [F.neg(P1R[c][r]) for c in range(3*j)] for r in range(24)]
        ex1 = nullity(F, M_d1) - j
        if ex1 > 0: drops1 += 1
        DQ = []
        for idx in range(24):
            row, qi = divmod(idx, 6); q0, q1, q2 = M2[qi]; vec = [F.zero()]*40
            for idd, cd in enumerate(D):
                if not F.is_zero(cd):
                    d0, d1, d2 = M1[idd]; vec[row*10 + I3[(q0+d0, q1+d1, q2+d2)]] = cd
            DQ.append(vec)
        M_d2 = [[DQ[c][r] for c in range(24)] + [F.neg(P2R[c][r]) for c in range(6*j)] for r in range(40)]
        ex2 = nullity(F, M_d2) - rk1
        if ex2 > 0:
            ann2 += 1
            if ex is None: ex = ([str(x) for x in D], ex1, ex2)
    print(f"[{F.name}] {label} (j_H={j}): rk(P1*R)={rk1}/{3*j}, rk(P2*R)={rk2}/{6*j}, "
          f"D_count={len(D_list)} -> deg1_drops={drops1}, deg2_ann={ann2}" + (f", ex={ex}" if ex else ""))

def D_forms(F):
    if F.p == 0:
        return [[F.c(x) for x in v] for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(0,1,1),(1,1,1),(1,2,3),(2,-1,5)]]
    return [[F.c(a), F.c(b), F.c(c)] for a,b,c in product(range(F.p), repeat=3)
            if (a,b,c) != (0,0,0) and next(x for x in (a,b,c) if x) == 1]

print("=== (A) §5.1 Annullatorverbot (j_H=1,2) & Gegenbeispiel (j_H=3) ===")
for p in (2, 3, 0):
    F = Field(p); Ds = D_forms(F); col = lambda rows: [[F.c(x) for x in r] for r in rows]
    check_mod_D(F, [col([[1,0,0],[0,1,0],[0,0,1],[1,1,0]])], Ds, "j_H=1 primitiv")
    check_mod_D(F, [col([[1,0,0],[0,1,0],[0,0,1],[0,0,0]]), col([[0,0,0],[1,0,0],[0,1,0],[0,0,1]])], Ds, "j_H=2 K35a-konform")
    check_mod_D(F, [col([[0,1,0],[0,0,0],[1,0,0],[0,0,0]]), col([[0,0,1],[0,0,0],[0,0,0],[1,0,0]])], Ds, "j_H=2 K35a-verletzend")
    check_mod_D(F, [col([[0,1,0],[0,0,0],[1,0,0],[0,0,0]]),
                    col([[0,0,1],[0,1,0],[0,0,0],[1,0,0]]),
                    col([[0,0,0],[0,0,1],[0,0,0],[1,0,0]])], Ds, "j_H=3 Gegenbeispiel")

print("\n=== (B) §6 (G24): 3D-Raum invertierbarer 3x3-Matrizen ueber F_2 (Multiplikation in GF(8)) ===")
I3m = [[1,0,0],[0,1,0],[0,0,1]]
C = [[0,0,1],[1,0,1],[0,1,0]]
C2 = [[sum(C[i][k]*C[k][j] for k in range(3)) % 2 for j in range(3)] for i in range(3)]
def det3_f2(M):
    a,b,c = M[0]; d,e,f = M[1]; g,h,i = M[2]
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % 2
nz_mats = 0; inv_mats = 0
for c0, c1, c2 in product((0,1), repeat=3):
    if (c0, c1, c2) == (0, 0, 0): continue
    nz_mats += 1
    M = [[(c0*I3m[i][j] + c1*C[i][j] + c2*C2[i][j]) % 2 for j in range(3)] for i in range(3)]
    if det3_f2(M) == 1: inv_mats += 1
print(f"[F_2] span(I, C, C^2) in M_3(F_2): {inv_mats}/{nz_mats} Nichtnullmatrizen invertierbar ueber F_2; "
      "ueber GF(8) ist det(C + t*I) = t^3 + t + 1 = 0 fuer t = alpha in GF(8) -> singulaer.")

print("\n=== (C) Abgleich §7-Abzaehlung vs Restprofile §9 (E_11, Delta_A = 1) ===")
def enum_rp9(char2):
    v,g,d,e,h,n,s = 4,0,1,0,0,4,0; m=11; S=21; rho=12; cap=2; char=2 if char2 else 0; res=[]
    for k in range(7, 12):
        L = 3*k - 12
        for q, p, eps, sig in product(range(2), range(2), range(3), range(3)):
            if p > min(q,sig) or sig > d+p: continue
            for nu, B, R in product(range(eps+1), range(5), range(min(eps,1)+1)):
                if B+R > min(4, eps+sig) or nu+sig > cap: continue
                if char != 2 and sig > eps - nu: continue
                N = 4 - B; Lrel = 12 - k; extra = 0 if Lrel <= 2 else Lrel // 2
                if eps + sig > B + R + extra: continue
                for u, us, aU, ab, eo, eta, dO in product(range(2+q), range(2+q), range(2), range(2), range(2), range(2), range(2)):
                    if u + dO + q != 1: continue
                    if not (u <= us <= u and aU <= min(1,us) and ab <= min(u,aU)): continue
                    ell = 1+q-u; ell0 = dO+q-u
                    if ell0 < 0 or 1-aU > ell or nu > ell0 or sig > us or eps-nu > us or p > us-aU: continue
                    if not max(0, sig+aU-us) <= sig-p <= aU: continue
                    if eo > min(1, 2*R) or eta > eo or (R==1 and aU==1 and eo!=1) or (aU==1 and eta!=0): continue
                    if R==1 and 1-aU > ell0: continue
                    if nu==0 and (B > 2*u-ab or R > ab): continue
                    if 6*N > L + 3*B + 3*eta: continue
                    qY = min(ell0, 4*nu)
                    if nu > qY or eps+sig > 2*u+ell0 or 3*N-eta > k: continue
                    if k >= 10 and nu == 0 and us == u and ((u==1 and B+R==2) or (u==2 and B==4 and R==0)): continue
                    delta = (0 if k==11 else min(8+B, 2*N, 4+B)) if char2 else 0
                    if 6*N > L + qY + 3*eo + delta: continue
                    res.append((k,L,B,R,nu,u,dO,q,eps,eo,eta,qY))
    return sorted(res)

def enum_sec7(char2):
    out = []
    for k, u, dO, q, nu, eps, B, R, eo, eta in product(range(7,12), *([range(2)]*9)):
        L = 3*k-12
        if u+dO+q != 1 or dO+q-u < 0 or u != 0 or eps != nu or nu > dO+q-u: continue
        if B+R > eps or (R and dO+q-u < 1) or eo > min(1,2*R) or eta > eo: continue
        N = 4-B
        if 3*N-eta > k or 6*N > L+3*B+3*eta: continue
        qY = min(dO+q-u, 4*nu)
        delta = min(8+B, 2*N, 4+B) if char2 and k != 11 else 0
        if 6*N > L+qY+3*eo+delta: continue
        out.append((k,L,B,R,nu,u,dO,q,eps,eo,eta,qY))
    return sorted(out)

for ch2 in (True, False):
    a, b = enum_rp9(ch2), enum_sec7(ch2)
    assert a == b
    print(f"char2={ch2}: count={len(a)}, Restprofile §9 == Gram §7 -> OK")
```

**hergeleitet (Prosa)** — Rohausgabe von Skript 2:

```text
=== (A) §5.1 Annullatorverbot (j_H=1,2) & Gegenbeispiel (j_H=3) ===
[F_2] j_H=1 primitiv (j_H=1): rk(P1*R)=3/3, rk(P2*R)=6/6, D_count=7 -> deg1_drops=0, deg2_ann=0
[F_2] j_H=2 K35a-konform (j_H=2): rk(P1*R)=6/6, rk(P2*R)=12/12, D_count=7 -> deg1_drops=0, deg2_ann=0
[F_2] j_H=2 K35a-verletzend (j_H=2): rk(P1*R)=6/6, rk(P2*R)=12/12, D_count=7 -> deg1_drops=1, deg2_ann=1, ex=(['1', '0', '0'], 1, 2)
[F_2] j_H=3 Gegenbeispiel (j_H=3): rk(P1*R)=9/9, rk(P2*R)=18/18, D_count=7 -> deg1_drops=0, deg2_ann=1, ex=(['1', '0', '0'], 0, 1)
[F_3] j_H=1 primitiv (j_H=1): rk(P1*R)=3/3, rk(P2*R)=6/6, D_count=13 -> deg1_drops=0, deg2_ann=0
[F_3] j_H=2 K35a-konform (j_H=2): rk(P1*R)=6/6, rk(P2*R)=12/12, D_count=13 -> deg1_drops=0, deg2_ann=0
[F_3] j_H=2 K35a-verletzend (j_H=2): rk(P1*R)=6/6, rk(P2*R)=12/12, D_count=13 -> deg1_drops=1, deg2_ann=1, ex=(['1', '0', '0'], 1, 2)
[F_3] j_H=3 Gegenbeispiel (j_H=3): rk(P1*R)=9/9, rk(P2*R)=18/18, D_count=13 -> deg1_drops=0, deg2_ann=1, ex=(['1', '0', '0'], 0, 1)
[Q] j_H=1 primitiv (j_H=1): rk(P1*R)=3/3, rk(P2*R)=6/6, D_count=10 -> deg1_drops=0, deg2_ann=0
[Q] j_H=2 K35a-konform (j_H=2): rk(P1*R)=6/6, rk(P2*R)=12/12, D_count=10 -> deg1_drops=0, deg2_ann=0
[Q] j_H=2 K35a-verletzend (j_H=2): rk(P1*R)=6/6, rk(P2*R)=12/12, D_count=10 -> deg1_drops=1, deg2_ann=1, ex=(['1', '0', '0'], 1, 2)
[Q] j_H=3 Gegenbeispiel (j_H=3): rk(P1*R)=9/9, rk(P2*R)=18/18, D_count=10 -> deg1_drops=0, deg2_ann=1, ex=(['1', '0', '0'], 0, 1)

=== (B) §6 (G24): 3D-Raum invertierbarer 3x3-Matrizen ueber F_2 (Multiplikation in GF(8)) ===
[F_2] span(I, C, C^2) in M_3(F_2): 7/7 Nichtnullmatrizen invertierbar ueber F_2; ueber GF(8) ist det(C + t*I) = t^3 + t + 1 = 0 fuer t = alpha in GF(8) -> singulaer.

=== (C) Abgleich §7-Abzaehlung vs Restprofile §9 (E_11, Delta_A = 1) ===
char2=True: count=8, Restprofile §9 == Gram §7 -> OK
char2=False: count=6, Restprofile §9 == Gram §7 -> OK
exitcode=0
```

### Skript 3: Astras Rangtest (A)/(B), $\mathrm{GF}(7)$-Kontrolle und $A_9$-Ausschluss von (I)

**hergeleitet (Prosa)** — Eigenständiges Python-3-Skript (Standardbibliothek, exakte Arithmetik über $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{Q}$, $\mathrm{GF}(4)$, $\mathrm{GF}(7)$, $\mathrm{GF}(8)$ und $\mathrm{GF}(9)$).

```python
"""
Skript 3: Exakte Kontrolle zu Teil 2 (Astras Rangtest (A)/(B) und A_9 Char. 2 Ausschluss von (I)):
  (1a) Synthetische Blocksysteme mit dim V = 2m - 1 = 5 (m = 3) direkt ueber F_2, F_3, Q;
  (1b) Reales geschertes HK(3,2,3) (m = 3, r = 15, dim V = 6, D = 0, exakte Inzidenz)
       ueber GF(8) [Char 2], GF(9) [Char 3], Q [Char 0];
  (1c) GF(7)-Kontrolle zu Anhang A von chatgpt-a-familie-9-11.md (u_Omega = 11 > 9);
  (2a) Veronese-4-Rang min(5, k_L) in Char. 2 erschoepfend auf P^1(GF(4)) und P^1(GF(8));
  (2b) K_5 (5-Bogen) in PG(2,4): Kubikrang 10, Aussenvielfachheit <= 2, Markierungszaehlung e >= 0.
"""
import json
from fractions import Fraction
from itertools import combinations, product

class Field:
    def __init__(self, p, mod=None, name=None):
        self.p = p; self.mod = mod; self.deg = (len(mod) - 1) if mod else 1
        self.name = name or ("Q" if p == 0 else f"F_{p}")
    def _trim(self, a):
        a = [x % self.p for x in a]
        while len(a) > 1 and a[-1] == 0: a.pop()
        return tuple(a)
    def c(self, x):
        if self.p == 0: return Fraction(x)
        if self.mod is None: return int(x) % self.p
        return self._trim(list(x)) if isinstance(x, (tuple, list)) else (int(x) % self.p,)
    def zero(self): return self.c(0)
    def one(self): return self.c(1)
    def is_zero(self, a): return a == (0,) if self.mod else (a == 0)
    def add(self, a, b):
        if self.p == 0: return a + b
        if self.mod is None: return (a + b) % self.p
        n = max(len(a), len(b))
        return self._trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % self.p for i in range(n)])
    def sub(self, a, b):
        if self.p == 0: return a - b
        if self.mod is None: return (a - b) % self.p
        n = max(len(a), len(b))
        return self._trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % self.p for i in range(n)])
    def neg(self, a):
        if self.p == 0: return -a
        if self.mod is None: return (-a) % self.p
        return self._trim([(-x) % self.p for x in a])
    def mul(self, a, b):
        if self.p == 0: return a * b
        if self.mod is None: return (a * b) % self.p
        res = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b): res[i+j] = (res[i+j] + x*y) % self.p
        for i in range(len(res)-1, self.deg-1, -1):
            coef = res[i]
            if coef:
                for k in range(self.deg+1): res[i-self.deg+k] = (res[i-self.deg+k] - coef*self.mod[k]) % self.p
        return self._trim(res[:self.deg])
    def inv(self, a):
        assert not self.is_zero(a)
        if self.p == 0: return Fraction(1) / a
        if self.mod is None: return pow(a % self.p, -1, self.p)
        def divmod_p(u, v):
            u, v = list(u), list(v)
            while len(v) > 1 and v[-1] == 0: v.pop()
            inv_lc = pow(v[-1], -1, self.p); q = [0] * max(1, len(u)-len(v)+1)
            while len(u) >= len(v) and not (len(u)==1 and u[0]==0):
                d = len(u)-len(v); c = (u[-1]*inv_lc)%self.p; q[d] = c
                for k in range(len(v)): u[d+k] = (u[d+k] - c*v[k]) % self.p
                while len(u) > 1 and u[-1] == 0: u.pop()
            return self._trim(q), self._trim(u)
        r0, r1, s0, s1 = list(self.mod), list(a), (0,), (1,)
        while not self.is_zero(tuple(r1)):
            q, r2 = divmod_p(r0, r1)
            qs = [0] * (len(q)+len(s1)-1)
            for i, x in enumerate(q):
                for j, y in enumerate(s1): qs[i+j] = (qs[i+j] + x*y) % self.p
            r0, r1, s0, s1 = r1, list(r2), s1, self.sub(s0, self._trim(qs))
        inv_lc = pow(r0[0], -1, self.p)
        _, rem = divmod_p(self._trim([(x*inv_lc)%self.p for x in s0]), self.mod)
        return rem
    def elements(self):
        if self.mod is None:
            return [self.c(x) for x in (range(self.p) if self.p else (1, 2, 3, 5, -1))]
        return [self._trim(list(t)) for t in product(range(self.p), repeat=self.deg)]

def mat_mul(F, A, B):
    m, k, n = len(A), len(B), len(B[0])
    C = [[F.zero()]*n for _ in range(m)]
    for i in range(m):
        for t in range(k):
            a = A[i][t]
            if not F.is_zero(a):
                for j in range(n): C[i][j] = F.add(C[i][j], F.mul(a, B[t][j]))
    return C

def rref(F, M):
    A = [list(r) for r in M]
    rows, cols = len(A), len(A[0]) if A else 0
    pivs, r = [], 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if not F.is_zero(A[i][c])), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv_p = F.inv(A[r][c]); A[r] = [F.mul(inv_p, x) for x in A[r]]
        for i in range(rows):
            if i != r and not F.is_zero(A[i][c]):
                fac = A[i][c]; A[i] = [F.sub(x, F.mul(fac, y)) for x, y in zip(A[i], A[r])]
        pivs.append(c); r += 1
        if r == rows: break
    return A, pivs

def rank(F, M): return len(rref(F, M)[1]) if M and M[0] else 0
def nullspace(F, M):
    R, pivs = rref(F, M); cols = len(M[0]); ps = set(pivs); out = []
    for c in range(cols):
        if c not in ps:
            v = [F.zero()]*cols; v[c] = F.one()
            for idx, pc in enumerate(pivs): v[pc] = F.neg(R[idx][c])
            out.append(v)
    return out
def mat_inv(F, A):
    n = len(A)
    R, pivs = rref(F, [list(A[i]) + [F.one() if i==j else F.zero() for j in range(n)] for i in range(n)])
    assert len(pivs) == n
    return [row[n:] for row in R]
def det2(F, M): return F.sub(F.mul(M[0][0], M[1][1]), F.mul(M[0][1], M[1][0]))
def det3(F, M):
    a,b,c = M[0]; d,e,f = M[1]; g,h,i = M[2]
    return F.add(F.sub(F.mul(a, F.sub(F.mul(e,i), F.mul(f,h))), F.mul(b, F.sub(F.mul(d,i), F.mul(f,g)))),
                 F.mul(c, F.sub(F.mul(d,h), F.mul(e,g))))
def tensor_vec(F, a, q): return [F.mul(ai, qk) for ai in a for qk in q]
def vec_add(F, u, v): return [F.add(x, y) for x, y in zip(u, v)]
def vec_sub(F, u, v): return [F.sub(x, y) for x, y in zip(u, v)]
def vec_scale(F, s, u): return [F.mul(s, x) for x in u]
def cross3(F, a, b):
    return [F.sub(F.mul(a[1], b[2]), F.mul(a[2], b[1])),
            F.sub(F.mul(a[2], b[0]), F.mul(a[0], b[2])),
            F.sub(F.mul(a[0], b[1]), F.mul(a[1], b[0]))]

def verify_astra_AB(F, m, blocks, T_blocks, N_blocks, om_data, label):
    V_cols, slices, off = [], [], 0
    for P, bvecs in blocks:
        assert P[0] == F.one()
        slices.append((P, off, len(bvecs)))
        for v in bvecs:
            assert v == tensor_vec(F, P, v[:m])
            V_cols.append(v)
        off += len(bvecs)
    dimV = len(V_cols)
    M_V = [[V_cols[c][r] for c in range(dimV)] for r in range(3*m)]
    assert rank(F, M_V) == dimV
    def to_V(v):
        R, pv = rref(F, [M_V[r] + [v[r]] for r in range(3*m)])
        assert len(pv) == dimV and pv[-1] < dimV
        return [R[i][dimV] for i in range(dimV)]
    pi_mats = [[[V_cols[c][i*m + k] for c in range(dimV)] for k in range(m)] for i in range(3)]
    rk_pi0 = rank(F, pi_mats[0])
    A_mats = []
    for i in range(3):
        Ai = [[F.zero()]*dimV for _ in range(dimV)]
        for P, o, dP in slices:
            for t in range(dP): Ai[o+t][o+t] = P[i]
        A_mats.append(Ai)
    T_mat = [[F.zero()]*dimV for _ in range(dimV)]
    N_mat = [[F.zero()]*dimV for _ in range(dimV)]
    for (P, o, dP), Tb, Nb in zip(slices, T_blocks, N_blocks):
        for r_ in range(dP):
            for c_ in range(dP): T_mat[o+r_][o+c_] = Tb[r_][c_]; N_mat[o+r_][o+c_] = Nb[r_][c_]
    for i in range(3):
        assert pi_mats[i] == mat_mul(F, pi_mats[0], A_mats[i])
        assert mat_mul(F, A_mats[i], T_mat) == mat_mul(F, T_mat, A_mats[i])
        assert mat_mul(F, A_mats[i], N_mat) == mat_mul(F, N_mat, A_mats[i])
    B_mat = pi_mats[0] + mat_mul(F, pi_mats[0], T_mat) + mat_mul(F, pi_mats[0], N_mat)
    dimD = len(nullspace(F, B_mat))
    paired = []
    for a, b, q, p in om_data:
        assert a[0] == F.one()
        n_om = cross3(F, a, b)
        cz = to_V(tensor_vec(F, a, q))
        cl = to_V(vec_sub(F, tensor_vec(F, b, q), tensor_vec(F, a, p)))
        cn = to_V([F.neg(x) for x in tensor_vec(F, b, p)])
        assert [r[0] for r in mat_mul(F, T_mat, [[x] for x in cz])] == cl
        assert [r[0] for r in mat_mul(F, N_mat, [[x] for x in cz])] == cn
        for i in (1, 2):
            c_i = F.sub(b[i], F.mul(a[i], b[0]))
            w = [F.sub(r[0], F.mul(a[i], cz[idx])) for idx, r in enumerate(mat_mul(F, A_mats[i], [[x] for x in cz]))]
            Bw = [r[0] for r in mat_mul(F, B_mat, [[x] for x in w])]
            assert Bw == [F.zero()]*m + vec_scale(F, c_i, q) + vec_scale(F, F.neg(c_i), p)
        An_cz = [F.zero()]*dimV
        for i in range(3):
            An_cz = vec_add(F, An_cz, vec_scale(F, n_om[i], [r[0] for r in mat_mul(F, A_mats[i], [[x] for x in cz])]))
        assert all(F.is_zero(r[0]) for r in mat_mul(F, B_mat, [[x] for x in An_cz]))
        if dimD == 0:
            for P, o, dP in slices:
                nP = F.zero()
                for i in range(3): nP = F.add(nP, F.mul(n_om[i], P[i]))
                if not F.is_zero(nP):
                    assert all(F.is_zero(cz[o+t]) for t in range(dP))
        paired.append(q + [F.neg(x) for x in p])
    u_Om = rank(F, paired); kp0 = dimV - rk_pi0
    assert u_Om <= kp0 and dimD <= kp0 - u_Om
    print(f"[{F.name}] {label}: m={m}, dimV={dimV}, rk(pi_0)={rk_pi0}, dim(ker pi_0)={kp0}, "
          f"u_Om={u_Om}, dim(D)={dimD} (<= {kp0-u_Om}) -> OK")

print("=== (1a) Synthetisches A-Familien-Blocksystem (m=3, dimV=2m-1=5) ueber F_2, F_3, Q ===")
for p in (2, 3, 0):
    F = Field(p)
    P0, P1, P2, P3 = [F.c(1),F.c(0),F.c(0)], [F.c(1),F.c(1),F.c(0)], [F.c(1),F.c(0),F.c(1)], [F.c(1),F.c(1),F.c(1)]
    e0, e1, e2 = [F.c(1),F.c(0),F.c(0)], [F.c(0),F.c(1),F.c(0)], [F.c(0),F.c(0),F.c(1)]
    blocks = [(P0, [tensor_vec(F, P0, e0), tensor_vec(F, P0, e1)]),
              (P1, [tensor_vec(F, P1, e0)]), (P2, [tensor_vec(F, P2, e0)]), (P3, [tensor_vec(F, P3, e2)])]
    Tb = [[[F.c(0),F.c(0)],[F.c(0),F.c(1)]], [[F.c(0)]], [[F.c(-1)]], [[F.c(1)]]]
    Nb = [[[F.c(-1),F.c(0)],[F.c(0),F.c(0)]], [[F.c(-1)]], [[F.c(0)]], [[F.c(0)]]]
    verify_astra_AB(F, 3, blocks, Tb, Nb, [(P3, [F.c(0),F.c(1),F.c(0)], e0, e0)], "Synth dimV=5")

print("\n=== (1b) Reales geschertes HK(3,2,3) (m=3, r=15, dimV=6, D=0, exakte Inzidenz) ===")
src = json.load(open("verfahren/3x2x6-r30-hk71.json"))
hk323 = []
for it in src["products"]:
    v3 = [[int(x) for x in r[:3]] for r in it["v"]]
    if all(x == 0 for r in v3 for x in r): continue
    w3 = [[int(x) for x in r[:3]] for r in it["w"]]
    hk323.append(([[int(x) for x in r] for r in it["u"]], v3, [[w3[i][k] for i in range(3)] for k in range(3)]))

for F in (Field(2, [1,1,0,1], "GF(8) [char 2]"), Field(3, [1,0,1], "GF(9) [char 3]"), Field(0, None, "Q [char 0]")):
    elems = F.elements(); sc = None
    for u0, u1, u2 in product(elems, repeat=3):
        if F.is_zero(u0) and F.is_zero(u1) and F.is_zero(u2): continue
        for v0, v1 in product(elems, repeat=2):
            if F.is_zero(v0) and F.is_zero(v1): continue
            ok = True
            for al, _, _ in hk323:
                acc = F.zero()
                for i, ui in enumerate((u0,u1,u2)):
                    for j, vj in enumerate((v0,v1)): acc = F.add(acc, F.mul(F.mul(ui, F.c(al[i][j])), vj))
                if F.is_zero(acc): ok = False; break
            if ok:
                P = [[u0,u1,u2],[F.zero(),F.one(),F.zero()],[F.zero(),F.zero(),F.one()]]
                if F.is_zero(det3(F, P)): P = [[u0,u1,u2],[F.one(),F.zero(),F.zero()],[F.zero(),F.zero(),F.one()]]
                Qm = [[v0,F.zero()],[v1,F.one()]]
                if F.is_zero(det2(F, Qm)): Qm = [[v0,F.one()],[v1,F.zero()]]
                Pi, Qi = mat_inv(F, P), mat_inv(F, Qm)
                sc = []
                for al, be, ga in hk323:
                    al2 = mat_mul(F, mat_mul(F, P, [[F.c(x) for x in r] for r in al]), Qm)
                    be2 = mat_mul(F, Qi, [[F.c(x) for x in r] for r in be])
                    ga2 = mat_mul(F, [[F.c(x) for x in r] for r in ga], Pi)
                    s = al2[0][0]; si = F.inv(s)
                    sc.append(([[F.mul(si, x) for x in r] for r in al2], be2, [[F.mul(s, x) for x in r] for r in ga2]))
                break
        if sc is not None: break
    Om = [i for i, (al, _, _) in enumerate(sc) if rank(F, al) == 2]
    Y = [i for i in range(len(sc)) if i not in Om]
    fibs = {}
    for t in Y: fibs.setdefault(tuple(sc[t][0][i][0] for i in range(3)), []).append(t)
    blocks, Tb_all, Nb_all = [], [], []
    for Pt, ts in fibs.items():
        zs, ls, nrs = [], [], []
        for t in ts:
            al, be, _ = sc[t]; a = [al[i][0] for i in range(3)]; b = [al[i][1] for i in range(3)]
            zs.append(tensor_vec(F, a, be[1]))
            ls.append(vec_sub(F, tensor_vec(F, b, be[1]), tensor_vec(F, a, be[0])))
            nrs.append([F.neg(x) for x in tensor_vec(F, b, be[0])])
        _, pv = rref(F, list(zip(*zs))); bvecs = [zs[i] for i in pv]; dP = len(bvecs)
        Mb = [[bvecs[c][r_] for c in range(dP)] for r_ in range(9)]
        def crd(v):
            R, p2 = rref(F, [Mb[r_] + [v[r_]] for r_ in range(9)])
            return [R[i][dP] for i in range(dP)]
        Tc = [crd(ls[i]) for i in pv]; Nc = [crd(nrs[i]) for i in pv]
        blocks.append((list(Pt), bvecs))
        Tb_all.append([[Tc[c][r_] for c in range(dP)] for r_ in range(dP)])
        Nb_all.append([[Nc[c][r_] for c in range(dP)] for r_ in range(dP)])
    om_data = [([sc[t][0][i][0] for i in range(3)], [sc[t][0][i][1] for i in range(3)], sc[t][1][1], sc[t][1][0]) for t in Om]
    verify_astra_AB(F, 3, blocks, Tb_all, Nb_all, om_data, "HK(3,2,3) D=0")

print("\n=== (1c) GF(7)-Kontrolle zu Anhang A (A_10, m=10, m-1=9) ===")
F7 = Field(7)
anhangA = [
    ((1,0,0),(0,1,0),(0,0,1,0,0),2), ((1,0,0),(0,1,6),(5,3,3,3,1),6),
    ((1,0,0),(0,1,5),(5,0,5,1,0),3), ((1,0,0),(0,1,5),(4,0,3,0,1),5),
    ((1,0,0),(0,1,4),(0,3,0,5,1),3), ((1,0,0),(0,1,3),(5,4,3,1,0),4),
    ((1,0,6),(0,1,6),(0,6,0,6,1),6), ((1,0,4),(0,1,5),(1,0,0,2,1),4),
    ((1,0,4),(0,1,1),(5,3,3,3,1),1), ((1,0,3),(0,1,1),(0,0,3,4,1),1),
    ((1,0,2),(0,1,6),(3,0,6,2,1),3),
]
p_full, p_H10 = [], []
for idx, (a, b, sol, ts) in enumerate(anhangA, 1):
    h = [v % 7 for v in sol[:3]]; x, y = sol[3] % 7, sol[4] % 7
    ash = [(a[i] + ts*b[i]) % 7 for i in range(3)]; xsh = (x - ts*y) % 7
    p_full.append(tensor_vec(F7, ash, h) + [xsh] + tensor_vec(F7, list(b), h) + [(-y) % 7])
    if idx != 9: p_H10.append(tensor_vec(F7, ash, h) + tensor_vec(F7, list(b), h))
print(f"[GF(7)] Anhang A verschoben: rk[(q,-p)] = {rank(F7, p_full)}, Astras 10-Zeilen-H-Block = {rank(F7, p_H10)} (> 9)")

print("\n=== (2a) A_9 Char. 2: Veronese-4-Rang min(5, k_L) auf P^1(GF(4)) und P^1(GF(8)) ===")
F4 = Field(2, [1,1,1], "GF(4)")
F8 = Field(2, [1,1,0,1], "GF(8)")
for F in (F4, F8):
    pts = [(F.one(), t) for t in F.elements()] + [(F.zero(), F.one())]
    vecs = [[F.mul(u, v) for u in [F.mul(x, y) for x in (s,t,F.zero()) for y in (s,t,F.zero())]
             for v in (F.mul(t,t), F.mul(s,s))] for s, t in pts]
    r5 = {rank(F, [vecs[i] for i in sub]) for sub in combinations(range(len(pts)), 5)}
    r6 = {rank(F, [vecs[i] for i in sub]) for sub in combinations(range(len(pts)), 6)} if len(pts)>=6 else set()
    assert r5 == {5} and (not r6 or r6 == {5})
    print(f"[{F.name}] |P^1|={len(pts)}: alle 5-Tupel Rang {r5}" + (f", alle 6-Tupel Rang {r6}" if r6 else ""))

print("\n=== (2b) A_9 Char. 2: K_5 (5-Bogen) in PG(2,4) und Markierungszaehlung ===")
w = (0,1); w2 = F4.mul(w, w)
arc5 = [[F4.one(),F4.zero(),F4.zero()], [F4.zero(),F4.one(),F4.zero()],
        [F4.zero(),F4.zero(),F4.one()], [F4.one(),F4.one(),F4.one()], [F4.one(),w,w2]]
normals10 = [cross3(F4, arc5[i], arc5[j]) for i, j in combinations(range(5), 2)]
mons3 = [(a,b,3-a-b) for a in range(4) for b in range(4-a)]
def ev3(n, e):
    r = F4.one()
    for c, k in zip(n, e):
        for _ in range(k): r = F4.mul(r, c)
    return r
rk_cub = rank(F4, [[ev3(n, e) for e in mons3] for n in normals10])
assert rk_cub == 10
pg2 = ([[F4.one(), a, b] for a in F4.elements() for b in F4.elements()] +
       [[F4.zero(), F4.one(), b] for b in F4.elements()] + [[F4.zero(), F4.zero(), F4.one()]])
def dot3(u, v):
    s = F4.zero()
    for x, y in zip(u, v): s = F4.add(s, F4.mul(x, y))
    return s
def peq(u, v):
    idx = next(i for i in range(3) if not F4.is_zero(u[i]))
    if F4.is_zero(v[idx]): return False
    lam = F4.mul(v[idx], F4.inv(u[idx]))
    return all(F4.mul(lam, u[i]) == v[i] for i in range(3))
out_m = [sum(1 for n in normals10 if F4.is_zero(dot3(P, n))) for P in pg2 if not any(peq(P, Q) for Q in arc5)]
in_m = [sum(1 for n in normals10 if F4.is_zero(dot3(P, n))) for P in arc5]
assert in_m == [4]*5 and max(out_m) == 2
print(f"[PG(2,4)] 5-Bogen: Kubikrang(10 Sekanten)={rk_cub}, Mult. auf Bogen={in_m}, ausserhalb max={max(out_m)}")
print(f"Markierungsbilanz (dim V=17, 10 Geraden): e>=3 -> >=18>17; e=2 -> max 5<8; e=1 -> max 17<18; "
      f"e=0,f<=4 -> max 29<30; e=0,f=5(K_5) -> max 27<30 -> (I) unmoeglich.")
```

**hergeleitet (Prosa)** — Rohausgabe von Skript 3:

```text
=== (1a) Synthetisches A-Familien-Blocksystem (m=3, dimV=2m-1=5) ueber F_2, F_3, Q ===
[F_2] Synth dimV=5: m=3, dimV=5, rk(pi_0)=3, dim(ker pi_0)=2, u_Om=1, dim(D)=1 (<= 1) -> OK
[F_3] Synth dimV=5: m=3, dimV=5, rk(pi_0)=3, dim(ker pi_0)=2, u_Om=1, dim(D)=1 (<= 1) -> OK
[Q] Synth dimV=5: m=3, dimV=5, rk(pi_0)=3, dim(ker pi_0)=2, u_Om=1, dim(D)=1 (<= 1) -> OK

=== (1b) Reales geschertes HK(3,2,3) (m=3, r=15, dimV=6, D=0, exakte Inzidenz) ===
[GF(8) [char 2]] HK(3,2,3) D=0: m=3, dimV=6, rk(pi_0)=3, dim(ker pi_0)=3, u_Om=3, dim(D)=0 (<= 0) -> OK
[GF(9) [char 3]] HK(3,2,3) D=0: m=3, dimV=6, rk(pi_0)=3, dim(ker pi_0)=3, u_Om=3, dim(D)=0 (<= 0) -> OK
[Q [char 0]] HK(3,2,3) D=0: m=3, dimV=6, rk(pi_0)=3, dim(ker pi_0)=3, u_Om=3, dim(D)=0 (<= 0) -> OK

=== (1c) GF(7)-Kontrolle zu Anhang A (A_10, m=10, m-1=9) ===
[GF(7)] Anhang A verschoben: rk[(q,-p)] = 11, Astras 10-Zeilen-H-Block = 10 (> 9)

=== (2a) A_9 Char. 2: Veronese-4-Rang min(5, k_L) auf P^1(GF(4)) und P^1(GF(8)) ===
[GF(4)] |P^1|=5: alle 5-Tupel Rang {5}
[GF(8)] |P^1|=9: alle 5-Tupel Rang {5}, alle 6-Tupel Rang {5}

=== (2b) A_9 Char. 2: K_5 (5-Bogen) in PG(2,4) und Markierungszaehlung ===
[PG(2,4)] 5-Bogen: Kubikrang(10 Sekanten)=10, Mult. auf Bogen=[4, 4, 4, 4, 4], ausserhalb max=2
Markierungsbilanz (dim V=17, 10 Geraden): e>=3 -> >=18>17; e=2 -> max 5<8; e=1 -> max 17<18; e=0,f<=4 -> max 29<30; e=0,f=5(K_5) -> max 27<30 -> (I) unmoeglich.
exitcode=0
```
