Außerhalb der Stufen, ungeprüft, kein Status.

# Kritisches Gegenlesen der quadratischen Prosakette

Stand: `main` Commit `9b2f8c38182b15cf64fa872834b960985acf4b0e`, 03.12.2026. Modellangabe gemäß Auftrag: Gemini 4 Neon, Reasoning high. Keine Lean-Läufe, keine Änderungen an anderen Dateien.

Geprüfte Primärtexte:
- `erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md` (§1, §2, §3/D1e, §4: die $m=16$-Zeilen)
- `erkundung/steigung-150-31/quadratisch/chatgpt-13-m16-m10-restfaelle.md` (Teil A)
- `erkundung/steigung-150-31/quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md` (§1–§3)

Rahmen der gesamten Kette: ein gemeinsamer generischer Scherrahmen über $F_1 = F_0(z)$ mit SC, FE und $2 \neq 0$, erweitert durch einen bezüglich $\partial_z$ konstanten transzendenten Richtungsparameter $T$ auf $F = F_0(z, T) = F_0(T)(z)$ mit $\lambda = (1, T)$, $\ell = a_\lambda = a_1 + T a_2$. Alle Schlüsse sind bedingt auf die in §3 getrennt aufgelisteten Eingangssätze (insbesondere die als vorgegeben übernommene Restliste für $m = 16, r \le 78$).

---

## 1. Schritt-für-Schritt-Prüfung

| Schritt | Urteil | Begründung in eigenen Worten |
|---|---|---|
| `D1b` (`chatgpt-12` §2) | **hält** | Aus L3a ($\dim E \le 2g+3$ bei $d=1$) und $\dim(E_\lambda \cap U) = \varepsilon - \nu$ folgt $q_Y \le 2g + 3 - \varepsilon + \nu$. Zusammen mit Q18, (E-e) ($\dim E_e \le 2r_e$), L5/L4/Q19 ($b_e+r_e \le 2\varepsilon - \nu$) und Q20 ($q_Y \le 4\nu + h_*$) ergibt sich $6n - \dim HP_2 \le \min(12\varepsilon + h_* - 2\nu,\; 11\varepsilon + 2g + 3 - 5\nu)$; mit $\varepsilon \le g+2$ (L3b bzw. Astra (4)/(4c)) liefert das genau $\min(12(g+2)+h_*-2\nu,\; 13g+25-5\nu)$. Links liefert $HP_2 \subseteq S$ den Term $6n-(k-g)$ und die Symmetrisierung von $3\times 3$-Matrizen mit Zeilen in $\mathcal{R}_H$ (Kern $V_0$ bei $2 \neq 0$) liefert $\dim K_2(H) \ge 3\rho_H - s = 5s + 3\Delta_H$. *(Redaktioneller Hinweis: `Q46` in Zeile 55 ist ein Verweisversehen für `(E-e)`/`T-46`, rechnerisch korrekt.)* |
| `D1c` (`chatgpt-12` §2) | **hält** | Für $s \ge 4$ folgt $\Delta_H \ge 3$ per Fallunterscheidung: Ist $\dim V_1 \le 1$, ergibt K33 sofort $\Delta_H \ge s - \dim V_1 \ge 3$; ist $\dim V_1 \ge 2$, liefert Wachstumslemma II für $V_1 \subseteq H$ die Abschätzung $\dim(V_1 P_1) \ge \dim V_1 + 3$, und wegen $V_1 P_1 \subseteq V_0$ erneut $s - \dim V_1 \ge 3$. Einsetzen in D1b gibt $5s + 9 \le 13g + 25 - 5\nu \le 13g + 25$, also $s \le \max(3, \lfloor (13g+16)/5 \rfloor)$, insbesondere $s \le 3$ bei $g=0$ und $s \le 5$ bei $g=1$. |
| `D1e` (`chatgpt-12` §3) | **hält** | Für unabhängige $h, h' \in V_1$ liegen $hP_2, h'P_2 \subseteq H$ und $hP_3, h'P_3 \subseteq J$, sodass K35 bis Grad $D=4$ greift. Aus einer Basis $h f_j(a) = h' g_j(a)$ von $hP_2 \cap h'P_2$ ($\deg = 2$) folgt durch Elimination und K35 ($D=4$) die Polynomidentität $f_i g_j = f_j g_i$. Kürzen durch $\gcd(f_1, g_1)$ liefert teilerfremde $p, q$ gleichen Grades und $(f_j, g_j) = (p r_j, q r_j)$. Grad $0$ für $p, q$ gäbe $(p h - q h') r_1(a) = 0$ mit $p h - q h' \in H \setminus \{0\}$, im Widerspruch zu K35b ($D=2$). Also $\deg p \ge 1$, $\deg r_j \le 1$ und $\dim(hP_2 \cap h'P_2) \le 3$, womit $n \ge 6+6-3 = 9$ wäre. Folglich $n \le 8 \implies \dim V_1 \le 1 \implies \Delta_H \ge s-1$ (K33). *(Redaktioneller Hinweis: Für $n < 6 \implies V_1 = 0$ wird K37 statt K36 zitiert — bei $m=16$ mit $n \in \{7,8\}$ unbenutzt und in `chatgpt-13` S. 1 bereits korrigiert.)* |
| `A0` (`chatgpt-13` Teil A) | **hält** | Die Tupeldaten für $(4,0,1,0,0,7,3)$ bei $m=16, r=78$ ($k=\dim S = 30$, $\dim Z = 18$, $\dim K'' = 49$, $\dim L_0 = 1$) stimmen exakt. Wegen $h_* = 0$ surjektiviert die Koszul-Abbildung $\operatorname{Skew}_3(H) \to J_0^3$ (Rang $3n-s = 18 = \dim Z$), sodass Subtraktion einer schiefsymmetrischen Matrix jede Relation in $K_2(H)$ auf zeilenweise lineare Relationen zurückführt und Gleichheit $6n - \dim HP_2 = 3\rho_H - s = 15 + 3\Delta_H$ (bei $2 \neq 0$) ergibt. Q17, Q18, (E-e), L5/L4 sowie die eigenständige L3a-Herleitung ($\dim E \le 3$, $q_Y \le \min(4\nu, 3-\varepsilon+\nu)$) und $\varepsilon \le d_\Omega + t_\lambda$, $\omega \le d_\Omega + t_W$ sind konsistent und algebraisch sauber. |
| `A1` (`chatgpt-13` Teil A) | **hält** | Mit $\Delta_H \ge 2$ (aus D1e) verlangt A0 mindestens $15 + 3\Delta_H \ge 21 \le 6(b_e+r_e) + q_Y \le 6(\varepsilon+\omega)+q_Y$. Die vollständige Fallprüfung über $(\varepsilon, \omega, \nu, q_Y)$ erzwingt $\varepsilon = \omega = 2$, $\nu = q_Y = 0$, $b_e+r_e = 4$, $d_\Omega = d_C = 1$, $g_\lambda = 0$, $t_\lambda = t_W = 1$, $E_\lambda = W_\lambda \subseteq U$, $E \subseteq U$ und $\Delta_H \in \{2,3\}$ ($\dim HP_2 \in \{18,21\}$). Wegen $t_{\rm all} \ge t_\lambda = 1 > 0$ liefert D1a den Zweig $R = 1$; wegen $d = d_\Omega = 1$ gilt zudem $d_Y = 0$ (Astra (3)), also $K'' = (K' \oplus Z) + M$ und $F^\Omega/M \hookrightarrow F^r/K''$. Dadurch liegen $P(a_1 K'')$ und $P(a_2 K'')$ tatsächlich in derselben eindimensionalen Geraden (Bild der $T_i$), was $\dim B(E) \le 1$, $t_{\rm all} = 1$, $\dim E \le 1 + \dim L_0 = 2$ und somit $E = E_\lambda = W_\lambda$ erzwingt. |
| `A2/(A-K)` (`chatgpt-13` Teil A) | **hält** | Aus $g = 0$ ($S = K'$), $\dim L_0 = 1$, $\dim E = 2$ und $\dim B(E) = 1$ folgt $L_0 = F v_0 \subset E$ ($v_0 \neq 0$). Wegen $R = 1 \neq 0$ und $\dim(M/N) = 1$ gilt $N = \{x \in M : a_1 x, a_2 x \in M\}$. Für $\mu \in F_0(z)^2 \setminus \{0\}$ mit $T_\mu = 0$ ($\ell_0 = a_\mu$) folgt $\ell_0 N \subseteq N$ (D1a), $\ell_0 M \subseteq M$, mittels T17 $P(c_\mu S) \subseteq P(\ell_0 M) = 0$ und über P2 ($B(u_\mu(h)) = -P(c_\mu \kappa(h))$) direkt $u_\mu(H) \subseteq L_0$. Da $\operatorname{rk}(F_\lambda|_H) = b_e + r_e = 4$ (L5) und beide Teilbilder in $E$ ($\dim E = 2$) liegen, folgen $u_\lambda(H) = E$ und $w_\lambda(\ker(u_\lambda|_H)) = E$. Faktorisiert $u_\mu$ auf $H$ nicht durch $u_\lambda$, existiert $x \in H$ mit $u_\lambda(x)=0, u_\mu(x) \in F^\times v_0$; die dritte Koszul-Familie $\ell_0 u_\lambda - a_\lambda u_\mu \in E$ ergibt erst $a_\lambda v_0 \in E$ (an $x$) und dann $\ell_0 v_0 \in E$ (an $y \in H$ mit $u_\lambda(y) = v_0$, da $u_\mu(y) \in F v_0$). Wegen der Unabhängigkeit von $\lambda = (1, T)$ und $\mu \in F_0(z)^2 \setminus \{0\}$ über $F = F_0(z, T)$ folgt $v_0 P_1 \subseteq E$. |
| `A3` (`chatgpt-13` Teil A) | **hält** | Bei $V_1 = 0$ erzwingt K33 $\Delta_H \ge s = 3$, also $\Delta_H = 3$, $\rho_H = 9$, $\dim HP_1 = 12$, $\dim HP_2 = 18$, $\dim K_2(H) = 24$. Mit $b_e+r_e = 4$ und $r_e \le \dim E = 2$ entfallen $r_e = 2, b_e = 2$ ($30 \le 18+6$) und $r_e = 1, b_e = 3$ (entweder wie im Text über das Rang-1-Büschel $u_1 = \alpha p, u_2 = \alpha q$ auf $H_e$, das nur fünf unabhängige Skalar-Einträge in $A(M)$ zulässt und $\dim K_2(H_e) \le 5 < 24-18 = 6$ liefert, oder noch kürzer über $\dim E_e \le d = 1$). Es bleibt $b_e = 4, r_e = 0$, also $\dim H_e = 3$, $u_1(H_e) = u_2(H_e) = 0$, $K_2(H_e) = 0$ und $H_e P_2 = HP_2$. Die Folgerungen $K_2(H) \cong (H/H_e) \otimes P_2$, $\dim H_e P_1 = 9$ und $\dim(H \cap H_e P_1) \ge 4$ sind korrekt. |
| `A4` (`chatgpt-13` Teil A) | **hält** | Für $0 \neq h \in V_1$ liefert K35 ($D \le 4$, da $hP_3 \subseteq J$) die Dimensionen $3, 6, 10, 15$ für $hP_1, hP_2, hP_3, hP_4$; wegen $s=3, n=7$ folgen $V_0 = hP_1$ und $H = hP_2 \oplus F h'$. Zwei unabhängige Schnittrelationen $h' L_i = h Q_i$ in $hP_3 \cap h'P_1$ ergeben über Elimination $h(L_2 Q_1 - L_1 Q_2)(a) = 0$, mittels K35 ($D=4$) und eindeutiger Faktorisierung $Q_i = L_i Q$ und damit $(h' - hQ(a)) L_1(a) = 0$, was wegen $h' \notin hP_2$ der Aussage K35a widerspricht. Folglich $\dim(hP_3 \cap h'P_1) \le 1$, $\dim HP_1 \in \{12, 13\}$, $\Delta_H \in \{3, 2\}$, $\dim HP_2 \in \{18, 21\}$. Auch die Hilfsformeln für $u_\lambda(hf)$, $w_\lambda(hf)$ und die Kommutatoridentität auf $hP_1$ stimmen exakt. |
| `A4.1` (`chatgpt-13` Teil A) | **hält** | Bei $\Delta_H = 3$ ist $\dim HP_2 = 18$; die reine Rangrechnung aus A3 (die $V_1 = 0$ nicht benutzt) liefert wieder $\dim H_e = 3$ und $K_2(H_e) = 0$. Aus $\dim H = 7$ und $\dim hP_2 = 6$ folgt $\dim(H_e \cap hP_2) \ge 2$. Zwei unabhängige Elemente $e_1 = hf(a), e_2 = hg(a) \in H_e \cap hP_2$ liefern über die symmetrischen Koeffizientenmatrizen $G, F$ von $g, f$ (bei $2 \neq 0$) die nichttriviale symmetrische Relation $M_{ij} = G_{ij} e_1 - F_{ij} e_2 \in K_2(H_e) \setminus \{0\}$, im Widerspruch zu $K_2(H_e) = 0$. |
| `A4.2` (`chatgpt-13` Teil A) | **hält** | Bei $\Delta_H = 2$ ist $\dim HP_2 = 21$ und $HP_1 = hP_3 \oplus h'P_1$. Wieder entfallen $r_e=2, b_e=2$ ($30 \le 27$) und $r_e=0, b_e=4$ (wie A4.1), sodass $r_e = 1, b_e = 3, \dim H_e = 4$. Auf $G = H_e \cap \ker u_1 \cap \ker u_2$ verschwinden $\psi, u_1, u_2$ und $q_Y$, also $K_2(G) = 0$ und daher $\dim G \le 2$ (sonst $\dim(G \cap hP_2) \ge 2$). Folglich hat $(u_1, u_2)|_{H_e}$ Rang $2$, während beide Einzelränge $\le r_e = 1$ sind; wegen des generischen Büschelrangs $1$ stimmen die Bildgeraden überein ($\dim E_e = 1$) und die Funktionale auf $H_e$ sind unabhängig. Damit faktorisiert $u_\mu$ nicht durch $u_\lambda$, und (A-K) gibt $v_0 P_1 \subseteq E \subseteq K'$. Die Direktsumme $HP_1 = hP_3 \oplus h'P_1$ plus K35 ($D=1,3$) erzwingt $D_\ell(H) = V_0$ für jede nichttriviale Richtung $\ell$; Koszul-Sättigung ($h_* = e = 0$) hebt dies auf $D_\ell(J) = H$ und $D_\ell(K') = J$. Somit $v_0 \in J$, und K35a widerspricht $\dim(v_0 P_1) \le \dim E = 2$. |
| `chatgpt-14 §1` | **hält** | Unter der Faktorisierungsannahme $u_\mu = A u_\lambda$ auf $H$ ist $C = \ker(u_\lambda|_H) = \ker(u_1|_H) \cap \ker(u_2|_H)$ fünfdimensional mit $H_e \subseteq C$ und $\dim \psi(C) = 2$. Gemeinsame Ableitung (R1/L4) liefert für $x \in C$ den Vektor $x' \in H$ mit $2w_i(x) = -u_i(x')$ und (ohne Ableitung von $\mu$) $w_\mu(x) = A w_\lambda(x)$. Mit D2* und $w_\lambda(C) = E$ wirkt $A$ als Multiplikation mit $f = c_\mu/c_\lambda$ auf $\Omega$; die dritte Koszul-Familie stabilisiert $E$ zudem unter $\ell_0 - \ell f$. Beide Diagonalmultiplikatoren mit Einträgen in $F$ sind auf $E$ simultan über $F$ diagonalisierbar und liefern eine Basis $p_1, p_2$ von $\psi(C)$ mit $(\ell_0 - f_j \ell - t_j) p_j = 0$. Auf $K_2(C)$ gilt exakt $A_i(M) = \sum_j a_j \psi(x_{ij})$; die injektive Q17-Abbildung ($q_Y = 0$) faktorisiert über $\Phi : \operatorname{Sym}_3(\psi(C)) \to (F^\Omega)^3$ (Quelldimension $12$), deren Kern die beiden unabhängigen symmetrischen Matrizen $p_j l_j l_j^t$ enthält. Das ergibt $12 = 6 \cdot 5 - 18 \le \dim K_2(C) \le 10$, Widerspruch. (Details in §2.1.) |
| `chatgpt-14 §2.1` | **hält** | Aus $\dim(V_0 P_1) \le 6$ mit $\dim V_0 = 3$ folgen drei unabhängige Linearrelationen $R(a) w = 0$. K35 ($D=3$, da $w_i P_2 \subseteq J$) erzwingt $\det R(X) = 0$ im Polynomring. Rang $1$ über $F(X)$ entfällt (Grad $1$ verletzt Zeilenunabhängigkeit, Grad $0$ verletzt K35a). Bei Rang $2$ schreibt man das Kreuzprodukt zweier über $F(X)$ unabhängiger Zeilen als $G p$ ($p$ primitiv, Grad $D \le 2$): $D = 2$ macht $r_3$ zu einer konstanten Linearkombination von $r_1, r_2$ (Widerspruch). Für $D \in \{0, 1\}$ liefert die Kreuzprodukt-Tripelidentität $G(a)(p_i(a) w_j - p_j(a) w_i) = 0$; K35 ($D=2$ bzw. $D=1$) eliminiert $G(a)$. $D=0$ macht die $w_i$ abhängig; bei $D=1$ erzwingt K35a die Unabhängigkeit der drei Linearformen $p_i$, sodass ein Basiswechsel in $W = V_0$ einen Vektor $0 \neq w_* \in W$ mit $a_1 w_*, a_2 w_* \in W = V_0$ erzeugt, entgegen $V_1 = 0$. Also $\dim(V_0 P_1) = 7$. (Details in §2.2.) |
| `chatgpt-14 §2.2` | **hält** | Der Büschelrangsatz R3, $\operatorname{rk}(M_1, M_2) + \dim(\operatorname{im} M_1 + \operatorname{im} M_2) \le 3r$, folgt charakteristikfrei über Normalisierung einer generischen Kombination auf $\operatorname{diag}(I_r, 0)$ und das Verschwinden des formalen Schurkomplements $\Sigma(S) = S D - S^2 C(I_r + S A)^{-1} B$ in $F((S))$, was $D = 0$ und $CB = 0$ und damit $(r + \operatorname{rk} B) + (r + \operatorname{rk} C) \le 3r$ erzwingt. Für $M_i : V_0 \to V_0 P_1 / V_0$ ist $\operatorname{rk}(M_1, M_2) = 3$ ($V_1 = 0$) und $\dim(\operatorname{im} M_1 + \operatorname{im} M_2) = 7 - 3 = 4$ (§2.1), also $7 \le 3r \implies r = 3$, d. h. $D_\ell(V_0) = 0$ in der generischen Richtung $\ell$. (Details in §2.3.) |
| `chatgpt-14 §2.3` | **hält** | Aus A3 gilt $\dim(H/V_0) = 4$ und $\dim(HP_1/H) = 5$, sodass der Kern der surjektiven Abbildung $(x,y) \mapsto M_1^H(y) - M_2^H(x)$ Dimension $2 \cdot 4 - 5 = 3$ besitzt. Die wegen $V_1 = 0$ injektive K33-Abbildung $V_0 \to (H/V_0)^2$, $w \mapsto ([a_1 w], [a_2 w])$, bildet $V_0$ isomorph auf diesen Kern ab. Für jedes nichttriviale $\ell = \lambda_1 a_1 + \lambda_2 a_2$ liegt $(-\lambda_2[x], \lambda_1[x])$ genau dann im Kern, wenn $x \in D_\ell(H)$, und liefert exakt $D_\ell(H)/V_0 \cong D_\ell(V_0)$. Mit §2.2 folgt $D_\ell(H) = V_0$ generisch. |
| `chatgpt-14 §3` | **hält** | Wegen $h_* = 0$ und $e = 0$ sind die Koszul-Abbildungen $\operatorname{Skew}_3(H) \to J_0^3$ (Rang $3n-s = 18 = \dim Z$) und $\operatorname{Skew}_3(J) \to \mathcal{R}_{K'}$ (Rang $3m-n = 41 = 3k - \dim K''$) surjektiv. Unter dem Basiswechsel $(1, a_1, a_2) \mapsto (1, \ell, \ell_\perp)$ über $F = F_0(z, T)$ bleibt die Schiefsymmetrie erhalten ($\tilde S = (M^{-1})^t S M^{-1}$), was aus $D_\ell(H) = V_0$ nacheinander $D_\ell(J) = H$ und $D_\ell(K') = J$ liefert. §1 liefert die Voraussetzung für (A-K), also $v_0 P_1 \subseteq E \subseteq K'$, insbesondere $v_0 \in D_\ell(K') = J$. K35a gibt $3 = \dim(v_0 P_1) \le \dim E = 2$, Widerspruch. (Details in §2.4.) |

**Ergänzende Prüfung von `D1a` (`chatgpt-12` §1) und den $m=16$-Zeilen in `chatgpt-12` §4:**
- `D1a` (**hält**): Für $d = 1$ ist $d_\Omega \in \{0, 1\}$. Bei $d_\Omega = 0$ schließt Astra (4a) alle $m=16$-Tupel aus ($6n \le k-g$ und $s=0$). Bei $d_\Omega = 1$ liefern Kommutativität, FE-Interpolation auf $\Omega$, T7 und Astra (4a) für $R = 2$ die Ungleichungen $1 + \tau \le g$ ($\tau \ge 2 \implies g \ge 3$) und $t_{\rm all} = 0$; für $R = 0$ gelten $t_{\rm all} = 0$ und $\tau \le g$. Bei $t_{\rm all} > 0$ bleiben zwingend $d_\Omega = 1$ und $R = 1$, und die Kommutativitätsrechnung gibt für $\mu_1 T_1 + \mu_2 T_2 = 0$ tatsächlich $\ell_0 N \subseteq N$.
- `chatgpt-12` §4, die drei $m=16$-Zeilen (**hält**): Bei $m = 16, r = 78$ ($x = 6, k = 30$) stimmen sämtliche Tabelleneinträge exakt:
  - `(3,0,1,0,1,7,4)`: $6n-(k-g)=12$, $5s+3\Delta_H \ge 29 > 25$ (auch schon $s=4 > 3$ nach D1c).
  - `(3,1,1,0,0,8,5)`: $6n-(k-g)=19$, $5s+3\Delta_H \ge 37 > 36$ (mit $\Delta_H \ge 4$ nach D1e).
  - `(4,0,1,0,0,7,3)`: $6n-(k-g)=12$, $5s+3\Delta_H \ge 21 \le 24$; $t_\lambda = 0$ gäbe höchstens $12 < 21$, also zwingend $d_\Omega = 1, R = 1, t_\lambda = 1$ und $\Delta_H \in \{2, 3\}$.

---

## 2. Vertiefte Prüfung der vier Schwerpunkte

### 2.1 Zeilenfehlerformel und Zählung $12 \le 10$ (`chatgpt-14` §1)

1. **Direkte Herleitung der Zeilenfehlerformel auf $K_2(C)$.** Für eine symmetrische Matrix $M = (x_{ij}) \in K_2(H)$ mit Zeilenkontraktion $j_i = \sum_{l=0}^2 a_l x_{il}$ ist der $i$-te Zeilenfehler definiert durch $A_i(M) = (\pi(j_i) + \sum_{l=0}^2 b_l x_{il})|_\Omega$. Aus $u_l(h) = \pi(a_l h) - a_l \pi(h) + c_l h$ und $b_l = a_l b_0 + c_l$ ($l = 1, 2$) folgt
   $$\pi(j_i) + \sum_{l=0}^2 b_l x_{il} = \pi(x_{i0}) + b_0 x_{i0} + \sum_{l=1}^2 \bigl(a_l \pi(x_{il}) - c_l x_{il} + u_l(x_{il}) + (a_l b_0 + c_l) x_{il}\bigr).$$
   Die Terme $\pm c_l x_{il}$ heben sich exakt auf; Einschränkung auf $\Omega$ mit $\psi(h) = (\pi(h) + b_0 h)|_\Omega$ ergibt allgemein auf $K_2(H)$:
   $$A_i(M) = \sum_{l=0}^2 a_l \psi(x_{il}) + \bigl(u_1(x_{i1}) + u_2(x_{i2})\bigr)\big|_\Omega.$$
   Auf $H_e = \ker \psi$ fällt der erste Term weg (wie in A0); auf $C = \ker(u_1|_H) \cap \ker(u_2|_H)$ fällt der zweite Term weg, sodass exakt $A_i(M) = \sum_{l=0}^2 a_l \psi(x_{il})$ verbleibt.

2. **Injektivität von Q17 auf ganz $K_2(C)$ (nicht nur auf $K_2(H_e)$).** Aus $\sum_i a_i A_i(M) = u(j)|_\Omega + 2\Theta(j)$ und $A(M) = 0$, $u(j)|_Y = 0$ (hier sogar $q_Y = 0$) folgt global $u(j) = -2\Theta(j) \in K' \cap Z = 0$, also wegen $2 \neq 0$ und $\Theta$-Injektivität zunächst $j = 0$. Für jede Zeile $x_i = (x_{i0}, x_{i1}, x_{i2})$ ist dann $j_i = \sum_l a_l x_{il} = 0$, also $x_i \in J_0^3$ und $\pi(j_i) = 0$; damit reduziert sich $A_i(M) = 0$ auf $\Theta(x_i)|_\Omega = \Theta(x_i) = 0$, was zeilenweise $x_i = 0$ erzwingt. Q17 ist daher auf ganz $K_2(C)$ injektiv.

3. **Wohldefiniertheit der Ableitung ohne Differenzieren von $\mu$ und simultane Diagonalisierbarkeit über $F$.** Da $\lambda = (1, T)$ und $\mu \in F_0(z)^2 \setminus \{0\}$ über $F = F_0(z, T)$ linear unabhängig sind, erzwingt $u_\mu = A u_\lambda$ die Gleichheit $C = \ker(u_\lambda|_H) = \ker(u_1|_H) \cap \ker(u_2|_H)$. Nach R1/L4 ergibt simultanes Differenzieren der beiden Koordinatenrelationen (mit $\partial_z T = 0$) für $x = q_z \xi \in C$ den Vektor $x' = q_z \dot\xi \in H$ mit $2w_i(x) = -u_i(x')$ ($i=1,2$). Erst nach dem Differenzieren wird mit $\mu$ bzw. $\lambda$ kombiniert; da $x' \in H$, gilt $u_\mu(x') = A u_\lambda(x')$, also $w_\mu(x) = A w_\lambda(x)$ bei $2 \neq 0$. Mit D2* ($w_i(x) = -c_i \psi(x)$ auf $C$) und $w_\lambda(C) = E$ wirkt $A$ als Diagonalmultiplikator $f = c_\mu / c_\lambda$ auf $E \subseteq F^\Omega$. Die dritte Koszul-Familie liefert $(\ell_0 - \ell f)e \in E$ für alle $e \in E$. Da beide Diagonaloperatoren auf $F^\Omega$ Einträge in $F$ haben, zerfallen ihre Minimalpolynome auf $F^\Omega$ (und folglich auf jedem invarianten Unterraum $E$) in paarweise verschiedene Linearfaktoren über $F$; dies gilt in jeder Charakteristik. Somit existiert eine gemeinsame Eigenbasis $e_1, e_2$ von $E$ über $F$ mit Eigenwerten $f_j, t_j \in F$, und für $p_j = e_j / c_\lambda$ (Basis von $\psi(C)$) gilt
   $$(\ell_0 - f_j \ell - t_j) p_j = c_\lambda^{-1}\bigl((\ell_0 - \ell f) e_j - t_j e_j\bigr) = 0.$$
   Wegen der Unabhängigkeit von $\lambda$ und $\mu$ ist der Koeffizientenvektor $l_j = (-t_j, \mu_1 - f_j \lambda_1, \mu_2 - f_j \lambda_2) \in F^3$ in jedem Fall von Null verschieden (selbst wenn $f_1 = f_2 = 0$ und $t_1 = t_2$).

4. **Zählung $12 \le 10$.** Wegen $\dim C = 7 - 2 = 5$ und $CP_2 \subseteq HP_2$ ($\dim HP_2 = 18$ aus A3/A5) gilt bei $2 \neq 0$:
   $$\dim K_2(C) = 6 \dim C - \dim CP_2 \ge 30 - 18 = 12.$$
   Andererseits faktorisiert die injektive Abbildung $A|_{K_2(C)}$ über $\Phi : \operatorname{Sym}_3(\psi(C)) \to (F^\Omega)^3$, $(m_{ij}) \mapsto (\sum_j a_j m_{ij})_i$, mit Quelldimension $6 \cdot \dim \psi(C) = 12$. Für $j \in \{1, 2\}$ liegt $N^{(j)} := p_j \cdot l_j l_j^t \in \operatorname{Sym}_3(\psi(C))$ im Kern von $\Phi$:
   $$\Phi(N^{(j)})_r = \sum_{s=0}^2 a_s l_{j,r} l_{j,s} p_j = l_{j,r}(\ell_0 - f_j \ell - t_j) p_j = 0.$$
   Da $l_j \neq 0$, gibt es ein $r$ mit $l_{j,r}^2 \neq 0$; wegen der linearen Unabhängigkeit von $p_1, p_2$ sind $N^{(1)}$ und $N^{(2)}$ linear unabhängig (unabhängig davon, ob $l_1$ und $l_2$ übereinstimmen). Somit $\dim \ker \Phi \ge 2$, $\operatorname{rk} \Phi \le 10$ und $12 \le \dim K_2(C) \le 10$.

### 2.2 Determinantenlemma (`chatgpt-14` §2.1)

Alle Teilschritte wurden nachgerechnet und greifen lückenlos ineinander:
- Aus $\dim(V_0 P_1) \le 6$ bei $\dim V_0 = 3$ ergeben sich drei über $F$ linear unabhängige Relationen als Zeilen einer $3\times 3$-Matrix $R(X)$ aus homogenen Linearformen in $(X_0, X_1, X_2)$ mit $R(a) w = 0$.
- Multiplikation mit der Adjunkten gibt $\det R(a) \cdot w_i = 0$. Da $w_i \in V_0 \implies w_i P_2 \subseteq J$, erzwingt K35 ($D = 3$) die Polynomidentität $\det R(X) = 0$, also $\operatorname{rk}_{F(X)} R \in \{1, 2\}$.
- Rang $1$ führt über einen primitiven homogenen Zeilenvektor $r(X)$ vom Grad $0$ oder $1$ im faktoriellen Ring $F[X_0, X_1, X_2]$ auf $R_i = q_i r$: Grad $1$ macht alle $q_i$ konstant (widerspricht Zeilenunabhängigkeit), Grad $0$ annulliert $0 \neq r \cdot w \in J$ durch eine lineare Form (widerspricht K35a).
- Bei Rang $2$ seien $r_1, r_2$ zwei über $F(X)$ unabhängige Zeilen und $r_1 \times r_2 = G p$ ($p$ primitiv, homogen vom Grad $D \in \{0, 1, 2\}$, $\deg G = 2 - D$). Schreibt man $r_3 = u_1 r_1 + u_2 r_2$ ($u_i \in F(X)$), so sind $r_1 \times r_3 = (u_2 G) p$ und $r_3 \times r_2 = (u_1 G) p$ Polynomvektoren vom Grad $2$ (oder $0$). Primitivität von $p$ erzwingt $u_1 G, u_2 G \in F[X_0, X_1, X_2]$ vom Grad $\le 2 - D$. Bei $D = 2$ sind $G \in F^\times$ und $u_1 G, u_2 G \in F$ konstant, also $u_1, u_2 \in F$, im Widerspruch zur $F$-Unabhängigkeit der drei Zeilen.
- Für $D \in \{0, 1\}$ gilt koordinatenweise die Vektortripel-Identität $(r_1(a) \times r_2(a)) \times w = (r_1(a) \cdot w) r_2(a) - (r_2(a) \cdot w) r_1(a) = 0$, also $G(a)(p_i(a) w_j - p_j(a) w_i) = 0$. Für $D=0$ liegt die Klammer in $W \subseteq H$ und $\deg G = 2$, sodass K35 ($D=2$) ihr Verschwinden erzwingt (lineare Abhängigkeit der $w_i$). Für $D=1$ liegt die Klammer in $WP_1 \subseteq H \subseteq J$ und $\deg G = 1$, sodass K35a ($D=1$) ihr Verschwinden erzwingt: $p_i(a) w_j = p_j(a) w_i$.
- Eine nichttriviale konstante Relation $\sum c_i p_i = 0$ gäbe nach Multiplikation mit $w_j$ (für ein $p_j \neq 0$) die Relation $p_j(a) (\sum c_i w_i) = 0$, entgegen K35a. Also ist $(p_1, p_2, p_3)$ eine Basis von $P_1$. Schreibt man $X_k = \sum_{i=1}^3 C_{ki} p_i$ ($C \in GL_3(F)$) und definiert $w_* = \sum_j C_{0j} w_j \in W \setminus \{0\}$ sowie $w'_k = \sum_i C_{ki} w_i \in W$, so ergibt die direkte Rechnung:
  $$a_k w_* = \sum_{i,j=1}^3 C_{ki} C_{0j} p_i(a) w_j = \sum_{i,j=1}^3 C_{ki} C_{0j} p_j(a) w_i = \left(\sum_{j=1}^3 C_{0j} p_j(a)\right)\left(\sum_{i=1}^3 C_{ki} w_i\right) = 1 \cdot w'_k = w'_k \in W = V_0$$
  für $k = 1, 2$. Also $0 \neq w_* \in V_1$, Widerspruch.

### 2.3 Büschellemma (`chatgpt-14` §2.2, R3)

Die Ungleichung $\operatorname{rk}(M_1, M_2) + \dim(\operatorname{im} M_1 + \operatorname{im} M_2) \le 3r$ für zwei lineare Abbildungen $M_1, M_2 : U \to V$ über $F_0$ mit generischem Büschelrang $r = \operatorname{rk}_{F_0(T)}(M_1 + T M_2)$ hält charakteristikfrei:
- Für $r = 0$ verschwinden $M_1, M_2$ trivialerweise.
- Für $r \ge 1$ setze über $F = F_0(T)$ die Basisformen $P_0 = M_1 + T M_2$ und $P_1 = M_2$. Für eine weitere Unbestimmte $S$ über $F$ ist $T + S$ transzendent über $F_0$, sodass $P_0 + S P_1 = M_1 + (T + S) M_2$ über $F(S)$ — und damit auch über $F((S))$ — ebenfalls Rang $r$ besitzt.
- In geeigneten Basen über $F$ gilt $P_0 = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$ und $P_1 = \begin{pmatrix} A & B \\ C & D \end{pmatrix}$. Über $F[[S]]$ ist $I_r + S A$ invertierbar mit $(I_r + S A)^{-1} = \sum_{k \ge 0} (-S A)^k$. Blockelimination über $F[[S]]$ überführt $P_0 + S P_1$ in $\operatorname{diag}(I_r + S A,\; \Sigma(S))$ mit dem Schurkomplement
  $$\Sigma(S) = S D - S^2 C (I_r + S A)^{-1} B = S D - S^2 C B + S^3 C A B - \cdots.$$
- Rang $r$ über $F((S))$ erzwingt $\Sigma(S) = 0$, also koeffizientenweise $D = 0$ und $C B = 0$.
- Da $(P_0, P_1)$ ein invertierbarer Basiswechsel von $(M_1, M_2)$ über $F$ ist, bleiben gemeinsamer Kern und Bildsumme unverändert: $\ker P_0 \cap \ker P_1 = \{0\} \times \ker B$ gibt $\operatorname{rk}(M_1, M_2) = r + \operatorname{rk} B$, und $\operatorname{im} P_0 + \operatorname{im} P_1 = (F^r \times \{0\}) + \operatorname{im} P_1$ gibt $\dim(\operatorname{im} M_1 + \operatorname{im} M_2) = r + \operatorname{rk} C$. Aus $C B = 0$ folgt $\operatorname{im} B \subseteq \ker C \subseteq F^r$, also $\operatorname{rk} B + \operatorname{rk} C \le r$, und insgesamt $(r + \operatorname{rk} B) + (r + \operatorname{rk} C) \le 3r$.
- Eingesetzt für $M_i : V_0 \to V_0 P_1 / V_0$: $\operatorname{rk}(M_1, M_2) = 3$ ($V_1 = 0$) und $\dim(\operatorname{im} M_1 + \operatorname{im} M_2) = 7 - 3 = 4$ (§2.1) erzwingen $7 \le 3r \implies r = 3$, also $D_\ell(V_0) = 0$ für $\ell = a_1 + T a_2$.

### 2.4 Schluss $D_\ell(K') = J$ und Abschlusswiderspruch (`chatgpt-14` §3)

1. **Koszul-Surjektivität.**
   - Auf $H^3 \cong \operatorname{Skew}_3(H)$ hat $\delta_H(S) = S a \in J_0^3$ den Kern $V_0$ ($\dim = s = 3$), also Bilddimension $3n - s = 21 - 3 = 18 = \dim Z = \dim J_0^3$ (wegen $h_* = 0$).
   - Auf $J^3 \cong \operatorname{Skew}_3(J)$ landet $\delta_J(S) = S a$ in $\mathcal{R}_{K'} = \ker((K')^3 \to K'')$ (da $J P_1 = S \subseteq K'$). Der Kern von $\delta_J$ ist exakt $H$ ($\dim = n = 7$), denn $S a = 0 \iff j_1 = a_2 j_3,\; j_2 = -a_1 j_3 \in J \iff j_3 \in H$. Damit hat das Bild Dimension $3m - n = 48 - 7 = 41$. Gleichzeitig ist $\dim \mathcal{R}_{K'} = 3k - \dim K'' = 90 - 49 = 41$, wegen $e = 3k - 3m + n - \dim K'' = 0$. Beide Koszul-Abbildungen sind also surjektiv (bei $\delta_J$ wird $S = K'$ dafür nicht einmal benötigt).

2. **Koordinatenwechsel auf $(1, \ell, \ell_\perp)$ über $F = F_0(z, T)$.**
   Zu $\ell = a_1 + T a_2$ wähle $\ell_\perp = a_2$, sodass $\tilde a = (1, \ell, \ell_\perp)^t = M a$ mit $M = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & T \\ 0 & 0 & 1 \end{pmatrix} \in GL_3(F)$. Eine Syzygie $j^t a = 0$ transformiert sich zu $\tilde j = (M^{-1})^t j$ mit $\tilde j^t \tilde a = 0$, und die Koszul-Abbildung wird zu $\tilde j = \tilde S \tilde a$ mit $\tilde S = (M^{-1})^t S M^{-1}$. Da $M \in GL_3(F)$ konstante Einträge in $F$ hat, bleibt $\tilde S$ schiefsymmetrisch mit Einträgen in $H$ (bzw. $J$), und $S \mapsto \tilde S$ ist ein Automorphismus von $\operatorname{Skew}_3(H)$ (bzw. $\operatorname{Skew}_3(J)$).
   - Für $x \in D_\ell(J)$ liefert $(-\ell x, x, 0)^t = \tilde S \tilde a$ mit $\tilde S = \begin{pmatrix} 0 & h_1 & h_2 \\ -h_1 & 0 & h_3 \\ -h_2 & -h_3 & 0 \end{pmatrix} \in \operatorname{Skew}_3(H)$ die Zeilen $x = -h_1 + \ell_\perp h_3$ und $-h_2 - \ell h_3 = 0$. Aus $\ell h_3 = -h_2 \in H$ folgt $h_3 \in D_\ell(H) = V_0$ (§2.3), damit $\ell_\perp h_3 \in H$ und $x \in H$; also $D_\ell(J) = H$.
   - Identisch liefert $x \in D_\ell(K')$ über $\tilde S \in \operatorname{Skew}_3(J)$ die Gleichungen $x = -j_1 + \ell_\perp j_3$ und $\ell j_3 = -j_2 \in J$, also $j_3 \in D_\ell(J) = H$, damit $\ell_\perp j_3 \in J$ und $x \in J$. Umgekehrt gilt $J \subseteq D_\ell(K')$ wegen $J P_1 = S \subseteq K'$. Somit exakt $D_\ell(K') = J$.

3. **Kompatibilität mit K35a über $F = F_0(z, T)$.**
   Nach §1 und (A-K) gilt $v_0 P_1 \subseteq E \subseteq K'$, insbesondere $\ell v_0 \in K'$, also $v_0 \in D_\ell(K') = J$. Da $F = F_0(z, T) = (F_0(T))(z)$ mit $\partial_z T = 0$ einfach die Scherung über dem erweiterten Konstantenkörper $F_0(T)$ ist, gilt K35a unverändert über $F$ (zudem sind $L_0$ und $J$ bereits über $F_0(z)$ definiert, sodass $v_0 \in L_0(F_0(z)) \cap J_F = J_{F_0(z)}$). Damit folgt $3 = \dim(v_0 P_1) \le \dim E = 2$, Widerspruch.

---

## 3. Getrennte Liste aller Eingangssätze

Die $m=16$-Kette (`chatgpt-12` §1–§4, `chatgpt-13` Teil A, `chatgpt-14` §1–§3) nimmt folgende Bausteine als gegeben:

| Eingangssatz / Baustein | Inhalt (Kurzform) | Fundstelle im Repository | Verwendet in |
|---|---|---|---|
| Gemeinsamer generischer Scherrahmen (`SC`, `FE`, `2 ≠ 0`, Parameter $z, T$ mit $\partial_z T = 0$) | Existenz eines skalierten Ausgangsrahmens mit `FE` und Erhalt unter Scherung; Rangmonotonie unter Körpererweiterung | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §5.1; `erkundung/steigung-150-31/quadratisch/chatgpt-5-m9.md` §A.0 (`R328Frame.lean`, `frame_b0`) | gesamte Kette |
| Brent-Gruppen, T7, T8, T17, K1 | $F^r = K' \oplus \Theta(J^3)$, $\Theta$ injektiv auf $J^3$, $F^r = K'' + b_0 K'$, $(a_l b_i - a_i b_l)J \subseteq K''$, $K' \oplus Z \subseteq K''$, $a_i Z \subseteq K''$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §1.1 (`FamBrent.lean`, `Fam3K1.lean`) | D1a, A0, A1, A2, `chatgpt-14` §1, §3 |
| DIM1, DIM2, DIM3 und Defekt-Nichtnegativität | $x = v+g+2d+2e+h_*$, $5s = 3m - 8x + 10g + 15d + 15e + 5h_*$, $5n = 3m - 3x + 5(g+d+e)$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §1.2 (`SlopeDimensionsIntegrated.lean`) | `chatgpt-12` §4, A0, Restliste |
| D2* | $b_0 u_\lambda(h) - w_\lambda(h) = c_\lambda(\pi(h) + b_0 h)$ auf $H_\lambda$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §2.2 | A0, A2, A4, `chatgpt-14` §1 |
| P1, P2 | $B(u(j)) = \sum_i P(c_i \kappa(j_i))$, $B(u_\lambda(h)) = -P(c_\lambda \kappa(h))$, $\dim P(c_\lambda K') \le g+d$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §4.1–§4.2 | A0, A1, A2 |
| L1 | $\dim(S \cap L_0) = d$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §4.3 | D1d, A0, A1, A2 |
| L2 | $u(J_0^3) \subseteq S$ im generischen Scherrahmen | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §5.2 | D1b, A0, A1 |
| L3a, L3b | $\dim E \le 2g + 3d$, $\varepsilon_\lambda \le g + 2d$ (L3a in A0 für `(4,0,1,0,0,7,3)` zusätzlich eigenständig hergeleitet) | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §5.3 | D1b, A0 |
| L4 | $W_\lambda = w_\lambda(\ker u_\lambda|_{H_\lambda}) \subseteq E_\lambda \cap U$ über $2w_\lambda(h) = -u_\lambda(q_z \dot\xi)$ bei $2 \neq 0$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §5.4 | D1b, A0, `chatgpt-14` §1 |
| L5 | $\ker(F_\lambda|_H) = \ker(u_\lambda|_{H_e})$, $b_e + r_e = \operatorname{rk}(F_\lambda|_H) \le \varepsilon_\lambda + \omega_\lambda$ | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §6.1 | D1b, A0, A2 |
| (E-e) / T-46 *(in `chatgpt-12` als „Q46“ zitiert)* | $\dim E_e \le 2r_e$ (und $\dim E_e \le d$; ersteres in A0 eigenständig hergeleitet) | `erkundung/steigung-150-31/uebergabe-chatgpt.md` §6 (Zeile 427) | D1b, A0, A3 |
| Q14, Q22 | $\dim K_2(H) = 3\rho_H - s + \chi$ ($0 \le \chi \le h_*$), $\dim HP_2 = n + 5v - 3\Delta_H - \chi$ (untere Schranke in D1b und $h_*=0$-Gleichheit in A0 eigenständig hergeleitet) | `erkundung/steigung-150-31/quadratisch/chatgpt-1-339-70.md` §6; `chatgpt-2-606-125.md` §5; `chatgpt-6-m10.md` §4.3 | D1b, A0, A3 |
| Q17, Q18 | Injektivität von $M \mapsto (A(M), u(j(M))|_Y)$ auf $K_2(H)$ bei $2 \neq 0$ (in A0 eigenständig hergeleitet); $\dim K_2(H_e) \le q_Y + 3\dim E_e$ | `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md` §1 | D1b, A0, A3, A4.1, A4.2, `chatgpt-14` §1 |
| Q19, Q20 | $\omega_\lambda \le \varepsilon_\lambda - \nu_\lambda$, $b_e + r_e \le 2\varepsilon_\lambda - \nu_\lambda$; $q_Y \le 4\nu_\lambda + h_*$ über die drei Koszul-Familien | `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md` §2–§3 | D1b, A0, A2, `chatgpt-14` §1 |
| R1 | Simultane Ableitung beider Koordinatenrelationen auf $K_c = \ker(u_1, u_2)|_H$: $x' = q_z \dot\xi \in H$, $2w_i(x) = -u_i(x')$ bei $2 \neq 0$ | `erkundung/steigung-150-31/quadratisch/chatgpt-3-ausrichtung.md` §3 | `chatgpt-14` §1 |
| R3 | Büschelrangsatz $\operatorname{rk}(M_1, M_2) + \dim(\operatorname{im} M_1 + \operatorname{im} M_2) \le 3r$ (in `chatgpt-14` §2.2 mittels Schurkomplement nochmals begründet) | `erkundung/steigung-150-31/quadratisch/chatgpt-3-ausrichtung.md` §4 | `chatgpt-14` §2.2 |
| K30, K33, K35 (inkl. K35a/b), K36 | $L_j = \{h \in H : hP_j \subseteq H\}$; $\dim(V_0/V_1) \le \Delta_H$; Polynomwachstum $hP_{D-1} \subseteq J \implies \dim hP_D = \binom{D+2}{2}$ für $D = 1, 2, 3, 4$; $V_1 \neq 0 \implies n \ge 6$ | `erkundung/steigung-150-31/quadratisch/chatgpt-4-kette.md` §§1–4 | D1c, D1e, A3, A4, A4.2, `chatgpt-14` §2.1, §2.3, §3 |
| Wachstumslemma II | $W \subseteq H, \dim W \ge 2 \implies \dim(WP_1) \ge \dim W + 3$ | `erkundung/steigung-150-31/quadratisch/chatgpt-5-m9.md` §A.1 | D1c |
| Astra (2), (3), (4), (4a), (4c), (5) | $d = d_\Omega + d_Y$, $d_\Omega = \dim(A \cap L_0) = \dim M_\Omega - \dim(U \oplus Z)$, $\varepsilon_\lambda \le d_\Omega + t_\lambda$, $B(E) = P(b_0 Z)$ und $d_\Omega = 0 \implies$ K52, $t_\lambda \le d_C + g_\lambda$ mit $d_C \le d_\Omega, g_\lambda \le g$ | `erkundung/astra-lage-3/antwort.md` | D1a, D1b, A0, A1 |
| FP3–FP5 und $\omega \le d_\Omega + t_W$ | Stabilisatorblöcke von $M_\Omega$, kollinearer Ausnahmeblock, Gradreduktion; projizierter zweiter Fehler $t_W = \dim B(W_\lambda)$ | `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` §§B.3–B.5 | D1a, A0, A1, A2 |
| Koszul-Sättigungsargument | Übergang $D_\ell(H) = V_0 \implies D_\ell(J) = H \implies D_\ell(K') = J$ bei $h_* = e = 0$ (in A4.2 und `chatgpt-14` §3 jeweils ausgeführt) | `erkundung/steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md` §2 | A4.2, `chatgpt-14` §3 |
| Starrheitslemma bei $d_\Omega = 1$ | $T_1, T_2$ unabhängig $\implies a_1 N, a_2 N \subseteq N$ (in `chatgpt-12` §1 nochmals ausgeführt) | `erkundung/steigung-150-31/quadratisch/chatgpt-11-m10-starrheit.md` §1 | D1a |
| Vorgegebene Restliste für $m = 16, r \le 78$ | Ausschluss von $r \le 77$ durch Q21 ($606 \cdot 16 > 125 \cdot 77$), Ausschluss der fünf $d = 0$-Tupel bei $r = 78$ durch K45/K46/E2 und Ausschluss von $d \ge 2$ durch DIM1–DIM3, Q21, K39 | `erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md` §4 (übernommen); Q21 in `chatgpt-2-606-125.md` §4; K39 in `chatgpt-4-kette.md` §5; K45/K46 in `chatgpt-6-m10.md` §2 | Schlussfolgerung $R_K(\langle 3,2,16\rangle) \ge 79$ in `chatgpt-14` §3 |

---

## 4. Python-Prüfskript (nur Standardbibliothek) und Ausgabe

Das folgende Skript prüft:
1. die vollständige Defekt-Enumeration für $m = 16, r \le 78$ sowie alle Kennzahlen der $m=16$-Zeilen aus `chatgpt-12` §4,
2. die erschöpfende Budget-Fallprüfung für `A1` beim Resttupel `(4,0,1,0,0,7,3)`,
3. die Zeilenfehler-Identität sowie Rang und Kern von $\Phi : \operatorname{Sym}_3(\psi(C)) \to (F^\Omega)^3$ aus `chatgpt-14` §1 über $\mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_{101}$ (einschließlich entarteter Eigenwerte),
4. das Büschellemma R3 aus `chatgpt-14` §2.2 an 400 konstruierten Niedrigrang-Büscheln über $\mathbb{F}_{17}$ samt scharfem Beispiel,
5. die algebraischen Identitäten aus `chatgpt-14` §2.1 (Vektortripelprodukt und Basiswechsel) sowie §3 (schiefsymmetrischer Koszul-Basiswechsel).

### Skript

```python
from fractions import Fraction
import random


def rank_mod(mat, p):
    A = [[x % p for x in row] for row in mat]
    nrows, ncols = len(A), len(A[0])
    rk = 0
    for c in range(ncols):
        piv = next((r for r in range(rk, nrows) if A[r][c] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for r in range(nrows):
            if r != rk and A[r][c] != 0:
                f = A[r][c]
                A[r] = [(A[r][j] - f * A[rk][j]) % p for j in range(ncols)]
        rk += 1
    return rk


def matmul(A, B, p):
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(B))) % p for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def trans(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


print("=== 1. Defekt-Enumeration m=16, r<=78 und chatgpt-12 §4 ===")
m = 16
assert 606 * m > 125 * 77 and 606 * m <= 125 * 78
print(f"Q21: 606*{m} = {606*m} > 125*77 = {125*77}; 125*78 = {125*78}")

r = 78
x = 5 * r - 24 * m
k = r - 3 * m
d1_tuples, d0_tuples = [], []
for v in range(x + 1):
    for g in range(x + 1):
        for d in range(x // 2 + 1):
            for e in range(x // 2 + 1):
                h = x - (v + g + 2 * d + 2 * e)
                if h < 0:
                    continue
                if (3 * m - 3 * x + 5 * (g + d + e)) % 5 != 0:
                    continue
                n = (3 * m - 3 * x + 5 * (g + d + e)) // 5
                s = n - v
                if s < 0:
                    continue
                if 6 * m + 9 * v + 5 * g + 48 * e + 17 * h > 25 * x:
                    continue
                if (v == 0 and n > 0) or (s > 0 and v < 2) or (s >= 2 and v < 3):
                    continue
                if d == 1:
                    d1_tuples.append((v, g, d, e, h, n, s))
                elif d == 0:
                    d0_tuples.append((v, g, d, e, h, n, s))
                else:
                    raise AssertionError(f"Unerwartetes d>=2-Tupel: {(v,g,d,e,h,n,s)}")

print(
    f"m={m}, r={r}, x={x}, k={k}: {len(d1_tuples)} Tupel mit d=1, "
    f"{len(d0_tuples)} mit d=0, 0 mit d>=2"
)
for t in d1_tuples:
    v, g, d, e, h, n, s = t
    dimS = k - g
    dimZ = 3 * m - dimS
    dimKpp = k + dimZ + d
    delta_lb = s - 1  # D1e: n <= 8 => dim V1 <= 1
    budget = min(12 * (g + 2) + h, 13 * g + 25)
    print(
        f"  d=1 {t}: dimS={dimS}, dimZ={dimZ}, dimK''={dimKpp}, "
        f"6n-dimS={6*n-dimS}, 5s+3(s-1)={5*s+3*delta_lb}, Budget={budget}"
    )
for t in d0_tuples:
    v, g, d, e, h, n, s = t
    dimS = k - g
    assert 6 * n > dimS + 7 * g
    print(f"  d=0 {t}: 6n={6*n} > dimS+7g={dimS+7*g} (K46/E2)")

print("\n=== 2. Erschoepfende Budget-Pruefung fuer A1 bei (4,0,1,0,0,7,3) ===")
solutions_A1 = []
for eps in range(3):
    for nu in range(eps + 1):
        for omega in range(eps - nu + 1):
            for qY in range(min(4 * nu, 3 - eps + nu) + 1):
                for br in range(eps + omega + 1):
                    for delta_H in (2, 3, 4):
                        if 15 + 3 * delta_H <= 6 * br + qY:
                            solutions_A1.append((eps, omega, nu, qY, br, delta_H))
print("Zulaessige (eps, omega, nu, qY, b_e+r_e, Delta_H):", solutions_A1)
assert all(s[:5] == (2, 2, 0, 0, 4) and s[5] in (2, 3) for s in solutions_A1)

print("\n=== 3. chatgpt-14 §1: Zeilenfehler-Identitaet und Rang von Phi ===")
rng = random.Random(42)
p_id = 101
# Pruefe koordinatenweise die Identitaet:
# pi(x0 + a1*x1 + a2*x2) + b0*x0 + b1*x1 + b2*x2
#   == (pi(x0)+b0*x0) + a1*(pi(x1)+b0*x1) + a2*(pi(x2)+b0*x2) + u1(x1) + u2(x2)
for _ in range(50):
    a1, a2 = rng.randrange(p_id), rng.randrange(p_id)
    b0, b1, b2 = rng.randrange(p_id), rng.randrange(p_id), rng.randrange(p_id)
    c1, c2 = (b1 - a1 * b0) % p_id, (b2 - a2 * b0) % p_id
    x0, x1, x2 = rng.randrange(p_id), rng.randrange(p_id), rng.randrange(p_id)
    pix0, pix1, pix2 = rng.randrange(p_id), rng.randrange(p_id), rng.randrange(p_id)
    pia1x1, pia2x2 = rng.randrange(p_id), rng.randrange(p_id)
    u1_x1 = (pia1x1 - a1 * pix1 + c1 * x1) % p_id
    u2_x2 = (pia2x2 - a2 * pix2 + c2 * x2) % p_id
    lhs = (pix0 + pia1x1 + pia2x2 + b0 * x0 + b1 * x1 + b2 * x2) % p_id
    psi0 = (pix0 + b0 * x0) % p_id
    psi1 = (pix1 + b0 * x1) % p_id
    psi2 = (pix2 + b0 * x2) % p_id
    rhs = (psi0 + a1 * psi1 + a2 * psi2 + u1_x1 + u2_x2) % p_id
    assert lhs == rhs
print("  Zeilenfehler-Identitaet punktweise verifiziert (50 Proben mod 101).")

sym_pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
for p in (3, 5, 101):
    for name, (f1, t1, f2, t2) in [
        ("verschieden", (0, 1, 2 % p, 1)),
        ("beide f=0, t gleich", (0, 1, 0, 1)),
        ("alle f=t=0", (0, 0, 0, 0)),
    ]:
        lam = (1, 2 % p)
        mu = (1, 0)
        l_vecs = [
            ((-t1) % p, (mu[0] - f1 * lam[0]) % p, (mu[1] - f1 * lam[1]) % p),
            ((-t2) % p, (mu[0] - f2 * lam[0]) % p, (mu[1] - f2 * lam[1]) % p),
        ]
        pts = []
        for lv in l_vecs:
            found = [
                (1, a1, a2)
                for a1 in range(p)
                for a2 in range(p)
                if (lv[0] + lv[1] * a1 + lv[2] * a2) % p == 0
            ]
            pts.extend(found[:4])
        n1 = len(pts) // 2
        p_basis = [
            [1 if i < n1 else 0 for i in range(len(pts))],
            [0 if i < n1 else 1 for i in range(len(pts))],
        ]
        cols = []
        for b_idx in range(2):
            pv = p_basis[b_idx]
            for r0, c0 in sym_pairs:
                col = [0] * (3 * len(pts))
                for t_idx, a in enumerate(pts):
                    if pv[t_idx] == 0:
                        continue
                    col[r0 * len(pts) + t_idx] = (
                        col[r0 * len(pts) + t_idx] + a[c0] * pv[t_idx]
                    ) % p
                    if r0 != c0:
                        col[c0 * len(pts) + t_idx] = (
                            col[c0 * len(pts) + t_idx] + a[r0] * pv[t_idx]
                        ) % p
                cols.append(col)
        mat = [[cols[c][r_i] for c in range(12)] for r_i in range(len(cols[0]))]
        rk = rank_mod(mat, p)
        ker_vecs = []
        for j in range(2):
            lv = l_vecs[j]
            vec = [0] * 12
            for s_idx, (r0, c0) in enumerate(sym_pairs):
                vec[j * 6 + s_idx] = (lv[r0] * lv[c0]) % p
            assert any(v != 0 for v in vec)
            for row in mat:
                assert sum(row[c] * vec[c] for c in range(12)) % p == 0
            ker_vecs.append(vec)
        assert rank_mod(ker_vecs, p) == 2 and rk <= 10
        print(f"  F_{p} ({name}): rk(Phi) = {rk} <= 10, dim span(N^(1),N^(2)) = 2")

print("\n=== 4. chatgpt-14 §2.2: Bueschellemma R3 ===")
def generic_pencil_rank_mod(M1, M2, p):
    best = 0
    for T in range(p):
        comb = [
            [(M1[i][j] + T * M2[i][j]) % p for j in range(len(M1[0]))]
            for i in range(len(M1))
        ]
        best = max(best, rank_mod(comb, p))
    return best


def check_R3(M1, M2, p):
    r_gen = generic_pencil_rank_mod(M1, M2, p)
    rk_joint = rank_mod(M1 + M2, p)
    dim_im = rank_mod([M1[i] + M2[i] for i in range(len(M1))], p)
    assert rk_joint + dim_im <= 3 * r_gen, (rk_joint, dim_im, r_gen)
    return rk_joint, dim_im, r_gen


p_test = 17
max_ratio = Fraction(0)
tested = 0
for rows, cols in [(3, 3), (4, 3), (4, 4), (5, 4), (6, 5)]:
    for _ in range(80):
        r_blk = rng.randint(1, min(rows, cols) - 1)
        split = rng.randint(0, r_blk)
        P0 = [[1 if (i == j and i < r_blk) else 0 for j in range(cols)] for i in range(rows)]
        P1 = [[0] * cols for _ in range(rows)]
        for i in range(r_blk):
            for j in range(r_blk):
                P1[i][j] = rng.randrange(p_test)
            for j in range(cols - r_blk):
                P1[i][r_blk + j] = rng.randrange(p_test) if i < split else 0
        for i in range(rows - r_blk):
            for j in range(r_blk):
                P1[r_blk + i][j] = rng.randrange(p_test) if j >= split else 0
        rk_j, dim_i, r_g = check_R3(P0, P1, p_test)
        if r_g > 0:
            max_ratio = max(max_ratio, Fraction(rk_j + dim_i, r_g))
        tested += 1

M1_sharp = [[1, 0, 0], [0, 1, 0], [0, 0, 0]]
M2_sharp = [[0, 0, 1], [0, 0, 0], [0, 1, 0]]
print(f"  {tested} Bueschel geprueft (F_{p_test}), max (rk_joint+dim_im)/r = {max_ratio}")
print("  Scharfes Beispiel (3x3, r=2):", check_R3(M1_sharp, M2_sharp, p_test))

print("\n=== 5. chatgpt-14 §2.1, §2.3 und §3: Algebraische Stichproben ===")
p_chk = 101
# §2.1: Kreuzprodukt-Tripelidentitaet und Basiswechsel X_k w_* = X_0 w'_k
for _ in range(20):
    u = [rng.randrange(p_chk) for _ in range(3)]
    v = [rng.randrange(p_chk) for _ in range(3)]
    c = [
        (u[1] * v[2] - u[2] * v[1]) % p_chk,
        (u[2] * v[0] - u[0] * v[2]) % p_chk,
        (u[0] * v[1] - u[1] * v[0]) % p_chk,
    ]
    gamma = rng.randrange(1, p_chk)
    x_vec = [(gamma * val) % p_chk for val in c]
    assert sum(u[i] * x_vec[i] for i in range(3)) % p_chk == 0
    assert sum(v[i] * x_vec[i] for i in range(3)) % p_chk == 0
    for i in range(3):
        for j in range(3):
            assert (c[i] * x_vec[j] - c[j] * x_vec[i]) % p_chk == 0
    C = [[rng.randrange(p_chk) for _ in range(3)] for _ in range(3)]
    Xv = [sum(C[k_i][i] * c[i] for i in range(3)) % p_chk for k_i in range(3)]
    w_new = [sum(C[k_i][i] * x_vec[i] for i in range(3)) % p_chk for k_i in range(3)]
    for k_i in (1, 2):
        assert (Xv[k_i] * w_new[0] - Xv[0] * w_new[k_i]) % p_chk == 0
print("  §2.1 Tripelprodukt- und Basiswechsel-Identitaeten verifiziert (20 Proben).")

# §3: Koszul-Basiswechsel S_tilde = (M^-1)^T S M^-1
l1, l2, n1, n2 = 1, 7, 0, 1
M = [[1, 0, 0], [0, l1, l2], [0, n1, n2]]
Minv = [[1, 0, 0], [0, n2, (-l2) % p_chk], [0, (-n1) % p_chk, l1]]
assert matmul(M, Minv, p_chk) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
h1, h2, h3 = 13, 29, 41
S = [[0, h1, h2], [(-h1) % p_chk, 0, h3], [(-h2) % p_chk, (-h3) % p_chk, 0]]
Stilde = matmul(matmul(trans(Minv), S, p_chk), Minv, p_chk)
for i in range(3):
    assert Stilde[i][i] == 0
    for j in range(3):
        assert (Stilde[i][j] + Stilde[j][i]) % p_chk == 0
a_vec = [[1], [19], [37]]
assert matmul(Stilde, matmul(M, a_vec, p_chk), p_chk) == matmul(
    trans(Minv), matmul(S, a_vec, p_chk), p_chk
)
print("  §3 Koszul-Basiswechsel S_tilde*(Ma) = (M^-1)^T*(Sa) und Schiefsymmetrie verifiziert.")
```

### Ausgabe

```text
=== 1. Defekt-Enumeration m=16, r<=78 und chatgpt-12 §4 ===
Q21: 606*16 = 9696 > 125*77 = 9625; 125*78 = 9750
m=16, r=78, x=6, k=30: 3 Tupel mit d=1, 5 mit d=0, 0 mit d>=2
  d=1 (3, 0, 1, 0, 1, 7, 4): dimS=30, dimZ=18, dimK''=49, 6n-dimS=12, 5s+3(s-1)=29, Budget=25
  d=1 (3, 1, 1, 0, 0, 8, 5): dimS=29, dimZ=19, dimK''=50, 6n-dimS=19, 5s+3(s-1)=37, Budget=36
  d=1 (4, 0, 1, 0, 0, 7, 3): dimS=30, dimZ=18, dimK''=49, 6n-dimS=12, 5s+3(s-1)=21, Budget=24
  d=0 (3, 2, 0, 0, 1, 8, 5): 6n=48 > dimS+7g=42 (K46/E2)
  d=0 (3, 3, 0, 0, 0, 9, 6): 6n=54 > dimS+7g=48 (K46/E2)
  d=0 (4, 2, 0, 0, 0, 8, 4): 6n=48 > dimS+7g=42 (K46/E2)
  d=0 (5, 1, 0, 0, 0, 7, 2): 6n=42 > dimS+7g=36 (K46/E2)
  d=0 (6, 0, 0, 0, 0, 6, 0): 6n=36 > dimS+7g=30 (K46/E2)

=== 2. Erschoepfende Budget-Pruefung fuer A1 bei (4,0,1,0,0,7,3) ===
Zulaessige (eps, omega, nu, qY, b_e+r_e, Delta_H): [(2, 2, 0, 0, 4, 2), (2, 2, 0, 0, 4, 3)]

=== 3. chatgpt-14 §1: Zeilenfehler-Identitaet und Rang von Phi ===
  Zeilenfehler-Identitaet punktweise verifiziert (50 Proben mod 101).
  F_3 (verschieden): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_3 (beide f=0, t gleich): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_3 (alle f=t=0): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_5 (verschieden): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_5 (beide f=0, t gleich): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_5 (alle f=t=0): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_101 (verschieden): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_101 (beide f=0, t gleich): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2
  F_101 (alle f=t=0): rk(Phi) = 10 <= 10, dim span(N^(1),N^(2)) = 2

=== 4. chatgpt-14 §2.2: Bueschellemma R3 ===
  400 Bueschel geprueft (F_17), max (rk_joint+dim_im)/r = 3
  Scharfes Beispiel (3x3, r=2): (3, 3, 2)

=== 5. chatgpt-14 §2.1, §2.3 und §3: Algebraische Stichproben ===
  §2.1 Tripelprodukt- und Basiswechsel-Identitaeten verifiziert (20 Proben).
  §3 Koszul-Basiswechsel S_tilde*(Ma) = (M^-1)^T*(Sa) und Schiefsymmetrie verifiziert.
```
