Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zum Sternquotienten

Geprüfte Quelle: `erkundung/steigung-fuenf/pappus/chatgpt-kernsatz-sternquotient.md`, Abschnitt 2.2 (Satz SQ und seine Herleitung, Schritte 1 bis 4), ausschließlich relativ zu den Definitionen in Abschnitt 2.1.

## Vorbemerkung zur Konstruktion von Φ (Abschnitt 2.2 vor Schritt 1)

Aus 2.1 gilt $N = \sum_c L_c = \operatorname{row}(R^+) \subseteq V = K^{2\ell}$ mit $d = \operatorname{rk} R^+ = \dim N \le 2\ell$ und $m = 2\ell - d \ge 0$. Damit hat $N^\perp = \ker R^+ \subseteq V^*$ die Dimension $2\ell - d = m$. Stellt man eine Basis $\varphi_1, \dots, \varphi_m$ von $N^\perp$ in der kanonischen Koordinatenidentifikation als Zeilen der $m \times 2\ell$-Matrix $\Phi$ auf, so hat $\Phi$ vollen Zeilenrang $m$. Die lineare Abbildung $v \mapsto \Phi v^T$ von $V$ nach $K^m$ ist daher surjektiv mit $\dim \ker(v \mapsto \Phi v^T) = 2\ell - m = d$. Da alle Zeilen von $\Phi$ in $N^\perp$ liegen, gilt $N \subseteq \ker(v \mapsto \Phi v^T)$, und aus der Dimensionsgleichheit folgt exakt $\ker(v \mapsto \Phi v^T) = N$.

Für die Spalten $\rho_t, s_t \in K^m$ von $\Phi$ (in den $r_t$- bzw. $s_t$-Koordinaten) ergibt dies direkt:
$$\Phi f_{t,A}^T = s_t, \qquad \Phi f_{t,B}^T = -\rho_t, \qquad \Phi f_{t,C}^T = \rho_t - s_t.$$

---

## Schritt 1 (Schlupf)

**Urteil: trägt**

**Begründung:**

1. **Vier Orthogonalitäten:** Die Eintragspaarung $\langle \Theta, M \rangle = \operatorname{tr}(\Theta^T M) = \sum_{i,j} \Theta_{ij} M_{ij}$ auf $\operatorname{Mat}(3, m, K)$ hat in der Standardbasis der Matrixeinheiten die Einheitsmatrix $I_{3m}$ als Gram-Matrix und ist daher über jedem Körper $K$ — auch in Charakteristik 2 — nichtentartet. Für jede Rang-eins-Matrix $u w^T$ ($u \in K^3$, $w \in K^m$) gilt $\langle \Theta, u w^T \rangle = u \cdot (\Theta w)$. Mit $\xi_t = \Theta \rho_t$ und $\upsilon_t = \Theta s_t$ sind die Orthogonalitäten $\langle \Theta, Q_t \rangle = 0$ und $\langle \Theta, W_t^k \rangle = 0$ ($k \in \{A, B, C\}$) genau:
   $$g_t \cdot \xi_t = 0, \qquad g_t \cdot \upsilon_t = 0, \qquad h_t \cdot \xi_t = 0, \qquad (g_t + h_t) \cdot (\xi_t - \upsilon_t) = 0.$$

2. **Folgerung $\xi_t = x_t \eta_t$, $\upsilon_t = y_t \eta_t$ (einschließlich Charakteristik 2):** Ausmultiplizieren der vierten Gleichung ergibt
   $$0 = (g_t + h_t) \cdot (\xi_t - \upsilon_t) = g_t \cdot \xi_t - g_t \cdot \upsilon_t + h_t \cdot \xi_t - h_t \cdot \upsilon_t = - h_t \cdot \upsilon_t,$$
   also $h_t \cdot \upsilon_t = 0$. Hier wird nirgends durch $2$ geteilt; der Schluss gilt in jeder Charakteristik (in Charakteristik 2 unmittelbar mit $+1 = -1$).

   Aus $\eta_t = g_t \times h_t \neq 0$ folgt, dass mindestens ein $2 \times 2$-Minor der $2 \times 3$-Matrix $M_t = \binom{g_t^T}{h_t^T}$ von null verschieden ist; somit gilt $\operatorname{rk}(M_t) = 2$ (über jedem Körper $K$, auch in Charakteristik 2), d. h. $g_t, h_t$ sind linear unabhängig. Der gemeinsame Orthogonalraum $\{w \in K^3 : g_t \cdot w = 0,\; h_t \cdot w = 0\} = \ker(M_t)$ hat nach dem Rangsatz Dimension $3 - 2 = 1$. Ferner gelten die Polynomidentitäten
   $$g_t \cdot (g_t \times h_t) = g_1(g_2 h_3 - g_3 h_2) + g_2(g_3 h_1 - g_1 h_3) + g_3(g_1 h_2 - g_2 h_1) = 0$$
   und analog $h_t \cdot (g_t \times h_t) = 0$ bereits über $\mathbb{Z}$, mithin über jedem Körper $K$ einschließlich Charakteristik 2. Da $\eta_t \neq 0$ und $\eta_t \in \ker(M_t)$, folgt $\ker(M_t) = K \eta_t$. Es wird weder $\operatorname{char} K \neq 2$ noch $\eta_t \cdot \eta_t \neq 0$ (und keine direkte Zerlegung $K^3 = \operatorname{span}(g_t, h_t) \oplus K \eta_t$) benötigt. Folglich existieren eindeutige Skalare $x_t, y_t \in K$ mit $\xi_t = x_t \eta_t$ und $\upsilon_t = y_t \eta_t$. Umgekehrt implizieren $\xi_t = x_t \eta_t$, $\upsilon_t = y_t \eta_t$ wegen $g_t \cdot \eta_t = h_t \cdot \eta_t = 0$ alle vier Orthogonalitäten.

3. **Äquivalenz zu $\Psi^+(x, y) = 0$ und Formel (1):** Da die $m$ Zeilen von $\Phi$ eine Basis von $N^\perp = \ker R^+$ bilden, bildet $\Theta \mapsto \Xi = \Theta \Phi$ den Raum $\operatorname{Mat}(3, m, K)$ linear und bijektiv auf die Menge aller $3 \times 2\ell$-Matrizen $\Xi$ ab, deren drei Zeilen in $N^\perp$ liegen. Eine $3 \times 2\ell$-Matrix $\Xi$ mit den Spalten $(\xi_t, \upsilon_t)_{t \in T}$ hat genau dann alle drei Zeilen in $N^\perp = \ker R^+$, wenn für jede Zeile $v = (v_{r,t}, v_{s,t})_{t \in T}$ von $R^+$ und jede Komponente $j \in \{1, 2, 3\}$ gilt:
   $$\sum_{t \in T} \bigl(v_{r,t} \xi_t[j] + v_{s,t} \upsilon_t[j]\bigr) = 0,$$
   also äquivalent als Vektorgleichung in $K^3$: $\sum_{t \in T} (v_{r,t} \xi_t + v_{s,t} \upsilon_t) = 0$.

   Wegen $\eta_t \neq 0$ ist $(x, y) \mapsto \Xi(x, y)$ (mit Spalten $x_t \eta_t$ und $y_t \eta_t$) ein linearer Isomorphismus von $K^{2\ell}$ auf den Unterraum der Matrizen $\Xi$, deren Spalten die vier Orthogonalitäten erfüllen. Auf diesem Unterraum lautet die Zeilenbedingung für jedes $v$ aus $R^+$ und $j \in \{1, 2, 3\}$:
   $$\sum_{t \in T} \bigl(v_{r,t} \eta_t[j] x_t + v_{s,t} \eta_t[j] y_t\bigr) = \Bigl(\sum_{t \in T} (v_{r,t} x_t + v_{s,t} y_t) \eta_t\Bigr)[j] = 0.$$
   Nach der Definition von $\Psi_{v,j}$ und $\Psi^+$ in 2.1 ist dies exakt $\Psi^+(x, y) = 0$. Die Zusammensetzung $\Theta \mapsto \Theta \Phi \mapsto (x, y)$ und ihre Umkehrung sind daher zueinander inverse lineare Isomorphismen $U^\perp \cong \ker \Psi^+$. Da $\Psi^+$ genau $2\ell$ Spalten und Rang $p$ hat, folgt $\dim U^\perp = \dim \ker \Psi^+ = 2\ell - p$ und wegen der Nichtentartung der Paarung auf $\operatorname{Mat}(3, m, K)$:
   $$\dim U = 3m - \dim U^\perp = 3m - 2\ell + p.$$
   Die Randfälle $\ell = 0$, $d = 0$ und $m = 0$ (wobei $N = V$ und $\eta_t \neq 0$ sofort $p = 2\ell$ erzwingen) fügen sich ohne Ausnahme ein.

---

## Schritt 2 (Sternabschätzung)

**Urteil: trägt**

**Begründung:**

1. **Nichtverschwinden der Ecken und Spann des Sternraums:** Aus $\eta_t = g_t \times h_t \neq 0$ folgt die lineare Unabhängigkeit von $g_t$ und $h_t$, insbesondere $g_t \neq 0$, $h_t \neq 0$ und $g_t + h_t \neq 0$ (auch in Charakteristik 2, da sonst $g_t = -h_t = h_t$ wäre). Für einen nichtleeren Stern $c = (k, \text{mark})$ sind nach 2.1 alle Ecken $p_{t,k}$ ($t \in T_c$) proportional und nach dem eben Gezeigten von null verschieden. Wählt man einen Vertreter $p_c \neq 0$ dieser Richtung, so existiert für jedes $t \in T_c$ ein Skalar $\lambda_t \in K^\times$ mit $p_{t,k} = \lambda_t p_c$.

   Mit $\varepsilon_A = \varepsilon_C = 1$ und $\varepsilon_B = -1$ gilt für jedes $t \in T_c$:
   $$W_t^k = p_{t,k} \bigl(\varepsilon_k \Phi f_{t,k}^T\bigr)^T = (\varepsilon_k \lambda_t)\,\bigl(p_c \otimes \Phi(f_{t,k})\bigr),$$
   wobei $p_c \otimes b := p_c b^T \in \operatorname{Mat}(3, m, K)$ und $\Phi(v) := \Phi v^T$. Da jeder einzelne Faktor $\varepsilon_k \lambda_t \in K^\times$ von null verschieden ist (selbst wenn $\lambda_t$ mit $t$ variiert), ändert die Skalierung der einzelnen Erzeuger deren linearen Spann nicht:
   $$\operatorname{span}\{W_t^k : t \in T_c\} = \operatorname{span}\{p_c \otimes \Phi(f_{t,k}) : t \in T_c\} = p_c \otimes \Phi\bigl(\operatorname{span}\{f_{t,k} : t \in T_c\}\bigr) = p_c \otimes \Phi(F_c).$$

2. **Exakte Dimension $|T_c| - \dim(N \cap F_c)$:** Wegen $p_c \neq 0$ hat $p_c$ mindestens eine nichtverschwindende Koordinate $p_c[i] \neq 0$. Aus $p_c b^T = 0$ folgt in der $i$-ten Zeile $p_c[i] b^T = 0$, also $b = 0$. Die lineare Abbildung $b \mapsto p_c \otimes b$ ist daher injektiv, sodass
   $$\dim\bigl(\operatorname{span}\{W_t^k : t \in T_c\}\bigr) = \dim\bigl(p_c \otimes \Phi(F_c)\bigr) = \dim \Phi(F_c).$$
   Wendet man den Rangsatz auf die Einschränkung $\Phi|_{F_c} : F_c \to K^m$ an und verwendet $\ker \Phi = N$ sowie $\dim F_c = |T_c|$ (aus 2.1: die Vektoren $f_{t,k}$ für $t \in T_c$ liegen in paarweise disjunkten Koordinatenpaaren $(r_t, s_t)$ und sind jeweils von null verschieden, also linear unabhängig über jedem Körper $K$), so folgt exakt:
   $$\dim\bigl(\operatorname{span}\{W_t^k : t \in T_c\}\bigr) = \dim F_c - \dim(\ker \Phi \cap F_c) = |T_c| - \dim(N \cap F_c).$$
   Für einen leeren Stern ($T_c = \emptyset$) sind beide Seiten gleich $0$.

3. **Ungleichung (2):** Da die Sternmarkierung in 2.1 jedem Term $t \in T$ je Farbe $k$ eine Marke zuordnet, zerlegen die Mengen $T_c$ ($c = (k, \text{mark})$) die Termmenge $T$ mit $\sum_{c=(k,\text{mark})} |T_c| = \ell$, und es gilt $P_k = \sum_{c=(k,\text{mark})} \operatorname{span}\{W_t^k : t \in T_c\}$. Subadditivität der Dimension liefert ohne jede Direktheitsannahme:
   $$\dim P_k \le \sum_{c=(k,\text{mark})} \bigl(|T_c| - \dim(N \cap F_c)\bigr) = \ell - \sum_{c=(k,\text{mark})} \dim(N \cap F_c).$$
   Summation über die drei Farben $k \in \{A, B, C\}$ ergibt $\sum_k \dim P_k \le 3\ell - D_{\mathrm{sat}}$. Da für jeden Stern $L_c \subseteq N$ und $L_c \subseteq F_c$, also $L_c \subseteq N \cap F_c$ gilt, folgt $D_{\mathrm{loc}} \le D_{\mathrm{sat}}$ und somit
   $$\sum_k \dim P_k \le 3\ell - D_{\mathrm{sat}} \le 3\ell - D_{\mathrm{loc}}.$$

---

## Schritt 3 (Dimensionskette)

**Urteil: trägt**

**Begründung:**

1. **Ungleichung $p + D \le 3d$:** Nach Definition gilt $U = Q + \sum_{k \in \{A,B,C\}} P_k$ mit $Q = \operatorname{span}\{Q_t : t \in T\}$, wobei $\dim Q \le |T| = \ell$. Kombiniert man (1) aus Schritt 1, die Grassmann-Formel bzw. Subadditivität der Dimension und (2) aus Schritt 2, so erhält man für $D \in \{D_{\mathrm{sat}}, D_{\mathrm{loc}}\}$:
   $$3m - 2\ell + p = \dim U \le \dim Q + \dim\Bigl(\sum_k P_k\Bigr) \le \ell + \sum_k \dim P_k \le 4\ell - D.$$
   Einsetzen von $m = 2\ell - d$ liefert $3(2\ell - d) - 2\ell + p = 4\ell - 3d + p \le 4\ell - D$, also exakt $p + D \le 3d$. (Insbesondere folgt für $p + D_{\mathrm{loc}} = 3d$ aus $3d = p + D_{\mathrm{loc}} \le p + D_{\mathrm{sat}} \le 3d$ sofort $D_{\mathrm{loc}} = D_{\mathrm{sat}}$ und wegen $L_c \subseteq N \cap F_c$ an jedem Stern $L_c = N \cap F_c$, wie in 2.2 behauptet.)

2. **Folgerung von Z1 und Z2 aus (*):** Gilt $p + D = 3d$, so sind linkes und rechtes Ende der obigen Kette gleich ($4\ell - 3d + p = 4\ell - D$). Folglich muss an jeder einzelnen Stelle Gleichheit stehen:
   - Aus $\dim U = \dim Q + \dim(\sum_k P_k)$ und $U = Q + \sum_k P_k$ folgt nach der Grassmann-Formel $\dim(Q \cap \sum_k P_k) = 0$, also $Q \cap (\sum_k P_k) = \{0\}$.
   - Aus $\dim Q + \dim(\sum_k P_k) = \ell + \sum_k \dim P_k$ folgt wegen $\dim Q \le \ell$ und $\dim(\sum_k P_k) \le \sum_k \dim P_k$, dass beide Teilungleichungen Gleichungen sein müssen:
     $$\dim Q = \ell \qquad \text{und} \qquad \dim\Bigl(\sum_k P_k\Bigr) = \sum_k \dim P_k.$$
   - Aus $\dim Q = \ell$ folgt, dass die $\ell$ Erzeuger $\{Q_t : t \in T\}$ linear unabhängig sind; zusammen mit $Q \cap (\sum_k P_k) = \{0\}$ sind sie linear unabhängig modulo $\sum_k P_k$, und die Summe $P_A + P_B + P_C$ ist direkt ($U = Q \oplus P_A \oplus P_B \oplus P_C$).
   - Ferner gilt $\ell = \dim Q \le \dim U \le \dim \operatorname{Mat}(3, m, K) = 3m$, also $\ell \le 3m$.

*Hinweis zur Textabgrenzung:* Die drei hergeleiteten Bedingungen ($\dim Q = \ell$, $\dim(\sum_k P_k) = \sum_k \dim P_k$, $Q \cap (\sum_k P_k) = \{0\}$) folgen vollständig und eigenständig aus 2.1 und den Schritten 1–2. Lediglich die Zuordnung der Bezeichnungen „(Z1) und (Z2) aus Satz A′ der Prosa“ ist ein externer Etikettenverweis, da Z1 und Z2 in 2.1 nicht eigens benannt werden.

---

## Schritt 4 (Ergänzung und Produktzahl)

**Urteil: trägt** *(mit Vermerk zur externen Referenz auf Satz A)*

**Begründung:**

1. **Basiswahl und Ergänzung (direkt aus Schritt 3):** Jeder nichtverschwindende Erzeuger $W_t^k$ ist ein äußeres Produkt eines Vektors aus $K^3$ mit einem Vektor aus $K^m$ und hat daher Rang $1$. Aus dem endlichen Erzeugendensystem $\{W_t^k : t \in T\}$ von $P_k$ lässt sich für jede Farbe $k \in \{A, B, C\}$ eine Basis $\mathcal{B}_k$ von $P_k$ aus nichtverschwindenden Rang-eins-Matrizen $W_t^k$ auswählen (kleiner sprachlicher Tippfehler im Ausgangstext: „Basis P_k“ statt „Basis von P_k“).

   Nach Schritt 3 gilt $U = Q \oplus P_A \oplus P_B \oplus P_C$ mit der Basis $\{Q_t : t \in T\}$ von $Q$. Daher ist die Vereinigung
   $$\{Q_t : t \in T\} \;\sqcup\; \mathcal{B}_A \;\sqcup\; \mathcal{B}_B \;\sqcup\; \mathcal{B}_C$$
   linear unabhängig in $\operatorname{Mat}(3, m, K)$. Da die $3m$ Matrixeinheiten $E_{ij}$ Rang $1$ haben und $\operatorname{Mat}(3, m, K)$ erzeugen, lässt sich diese Familie durch eine Teilmenge $\mathcal{E}$ von Matrixeinheiten zu einer Basis von $\operatorname{Mat}(3, m, K)$ der Länge $3m$ ergänzen. Die Anzahl der übrigen Basisglieder (außer den $\ell$ Matrizen $Q_t$) ist exakt $3m - \ell$ (wegen $\ell \le 3m$ aus Schritt 3). Jedes $W_t^k \in P_k$ liegt bereits in $\operatorname{span}(\mathcal{B}_k)$; die ergänzenden Matrixeinheiten $\mathcal{E}$ und die anderen Farben werden in seiner Entwicklung nicht benötigt.

2. **Schlitzidentität, Rekonstruktion und Produktzahl:** Im Text von 2.1/2.2 werden die genauen Definitionen von `A1`, `A2` (Satz A), `tensorRank` sowie die expliziten Ausdrücke für $\pi_t$, $\sigma_j$, $\tau_j$ und $\tau^A, \tau^B, \tau^C$ nicht ausgeschrieben, sondern per Verweis aus Satz A übernommen. Rein algebraisch lässt sich die zitierte Schlitzidentität jedoch unmittelbar aus den Definitionen von $Q_t, W_t^A, W_t^B, W_t^C$ in 2.2 über jedem Körper $K$ (einschließlich Charakteristik 2) verifizieren:

   Schreibt man für $A = [a_1 \mid a_2] \in \operatorname{Mat}(3, 2, K)$ und $B = \binom{b_1^T}{b_2^T} \in \operatorname{Mat}(2, m, K)$ die Rang-eins-Projektoren
   $$E_A = \begin{pmatrix} 0 & -1 \\ 0 & 1 \end{pmatrix}, \qquad E_B = \begin{pmatrix} 0 & 0 \\ 1 & 1 \end{pmatrix}, \qquad E_C = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$$
   und definiert die in $X \in \operatorname{Mat}(3, m, K)$ linearen Funktionale $\tau^k(X) := \langle X, A E_k B \rangle$ sowie $\sigma^k(X) := \langle X, A(I_2 - E_k)B \rangle$, so sind $E_k$ und $I_2 - E_k$ für jedes $k \in \{A, B, C\}$ von Rang $1$. Damit sind $\sigma^k(X)$ und $\tau^k(X)$ für jede Rang-eins-Matrix $X$ einzelne bilineare Rang-eins-Produkte in $(A, B)$ mit $\sigma^k(X) + \tau^k(X) = \langle X, AB \rangle$. Einsetzen von $Q_t = g_t \rho_t^T$, $W_t^A = g_t s_t^T$, $W_t^B = h_t \rho_t^T$, $W_t^C = (g_t + h_t)(\rho_t - s_t)^T$ ergibt über $\mathbb{Z}$ (und damit über jedem Körper $K$, einschließlich Charakteristik 2):
   $$\langle Q_t, AB \rangle - \tau^A(W_t^A) + \tau^B(W_t^B) - \tau^C(W_t^C) = \bigl(g_t^T a_1 + h_t^T a_2\bigr)\bigl(b_1^T \rho_t + b_2^T s_t\bigr) =: \pi_t,$$
   also genau ein einzelnes Rang-eins-Produkt pro $t \in T$.

   Da jedes $W_t^k$ eine Linearkombination der Basisglieder $X_j \in \mathcal{B}_k$ ist und $\tau^k$ linear in $X$ ist, ist $\tau^k(W_t^k)$ eine Linearkombination der zugehörigen Produkte $\tau_j = \tau^k(X_j)$. Somit lassen sich alle $\ell$ Koordinaten $\langle Q_t, AB \rangle$ als Linearkombinationen von $\pi_t$ und den $\tau_j$ gewinnen, und alle $3m - \ell$ übrigen Koordinaten $\langle X_j, AB \rangle$ als $\sigma_j + \tau_j$. Über die duale Basis zur nichtentarteten Paarung auf $\operatorname{Mat}(3, m, K)$ rekonstruiert dies $AB$ aus insgesamt
   $$\ell + 2(3m - \ell) = 6m - \ell$$
   bilinearen Rang-eins-Produkten.

*Hinweis zur Textabgrenzung:* Streng genommen nutzt Schritt 4 im Wortlaut von 2.2 die nicht in 2.1 definierten Kürzel `A1`, `A2` sowie die zitierte Schlitzidentität aus Satz A. Da sich die Schlitzidentität aber wie oben direkt aus den Objekten in 2.2 ablesen lässt, liegt kein logischer Fehler vor, sondern nur eine durch Verweis abgekürzte Darstellung.

---

## Gesamturteil

Alle vier Schritte der Herleitung von Satz SQ in Abschnitt 2.2 **tragen** über beliebigen Körpern $K$ (einschließlich Charakteristik 2); es wurde keine Stelle gefunden, die nicht folgt. Einzige formale Unvollständigkeit innerhalb von 2.1/2.2 ist, dass die Etiketten `(Z1)`, `(Z2)` (Schritt 3) sowie `A1`, `A2` und die expliziten Ausdrücke für $\pi_t, \sigma_j, \tau^k$ (Schritt 4) extern aus Satz A′ bzw. Satz A zitiert statt in 2.1 ausgeschrieben werden — die zugehörigen mathematischen Aussagen selbst sind jedoch aus 2.1 und 2.2 heraus direkt gültig.
