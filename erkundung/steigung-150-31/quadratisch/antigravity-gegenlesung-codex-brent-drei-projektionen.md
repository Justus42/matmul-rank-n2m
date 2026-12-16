Außerhalb der Stufen, ungeprüft, kein Status.

# Unabhängige Gegenlesung: „Drei Blockprojektionen koppeln die beiden Brent-Fehler“ ($3874r \ge 18807m$ bei $2 \ne 0$)

**Prüfinstanz:** Antigravity (Gemini 4 Neon, Reasoning hoch), 16.12.2026.  
**Lesestand (`main`):** Erster Commit auf `main`, der die Auftragsdatei enthält, ist `09e7089d194cbc3ed3c27e8d58c6374cec4c44a6` (Merge-Commit #1360; der die Auftragsdatei einführende Einzelcommit ist `6bf82eea43324cf3b811ad4b3c3c96d3dcb8f5a3`).  
**Gegenstand:** `erkundung/steigung-150-31/quadratisch/codex-brent-drei-projektionen.md` (Ausgangscommit dort: `171eda9a493df94dbead60111d94efcdfcc58c2b`).  
**Unabhängigkeit:** Weder die Opus-Gegenlesung noch Dateien mit dem Präfix `begleitchat-` wurden gelesen. Gelesen wurden ausschließlich `CLAUDE.md`, die Auftragsdatei, der zu prüfende Bericht, die im Bericht bzw. Auftrag genannten Quellen (`chatgpt-39-8-gerichteter-fehler.md`, `../astra-steigung-558-115.md`, `chatgpt-2-606-125.md`, `antigravity-rangschranke.md`, `../../steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md`, `../../steigung-fuenf/antigravity-gegenlesung-moonshot-v-rahmen.md`, `ergebnisse/schranken-32m.md`) sowie die zugehörige Lean-Kette von B-043 unter `lean/YangBounds/` (`SlopeFrame.lean`, `SlopeDimensions.lean`, `SlopeBrentFixed.lean`, `SlopeBrentMoving.lean`, `SlopeHasse.lean`, `SlopeBrentImage.lean`, `SlopeBrentLift.lean`, `SlopeQuadratic.lean`, `SlopeQuadraticBound.lean`, `Slope558.lean`).

---

## Gesamturteil

**Gesamturteil: trägt.**

In der Herleitung von $3874r \ge 18807m$ für $\langle 3,2,m\rangle$ bei $2 \ne 0$ wurde keine Beweislücke gefunden. Die generische Rahmenwahl schließt die früher am Moonshot-V-Rahmen beanstandete Nullstelle im Nenner ($B_0(t)$) sowie die überall benötigte Invertierbarkeit von $a_1$ und $b_0$ über jedem Grundkörper korrekt aus. Die drei getrennten Blockprojektionen $L_0, L_1, L_2$ umgehen das Maximalrang-Kontraktionslemma vollständig und liefern zusammen mit der $S_3$-Zeilensymmetrie der generischen Matrix $G$ und dem Sekanten-Tangenten-Schritt die neue Zeile (1) bzw. (2) charakteristikfrei. Die Verschärfung $Q_* \ge 0$ vor Astra (15) folgt unmittelbar aus den in Lean vorliegenden Sätzen `quadratic_dimension_budget` und `quadratic_target_bound` und ist die einzige Stelle, an der $2 \ne 0$ eingeht. Das lineare Programm aus $L, N, Q_* \ge 0$ hat exakt den Optimalwert $18807/3874$.

Es bleibt lediglich ein folgenloses Zitierversehen in §4 (Verweis auf „§2“ statt „§4“ von `chatgpt-2-606-125.md`) sowie die klare Abgrenzung der Reichweite des 151er-Beispiels in §5 (dort ist neben (9) auch der $\Omega$-Anteil von (8) trivial, und es wird ohne den $(T, \tau)$-Wechsel aus §2 gerechnet). Eine formelle Statusvergabe nach Protokoll ist nicht Gegenstand dieser Gegenlesung; eine Lean-Formalisierung steht aus.

| Prüfpunkt | Urteil | Erste Lücke |
|---|---|---|
| 1. Notation und Eingänge | **trägt** | keine (kleines Zitierversehen in §4, s. u.) |
| 2. Generische Rahmenwahl, Symmetrie, Sekantenschritt, (4)–(9) | **trägt** | keine |
| 3. Quadratik vor Astra (15) und Ausschluss von Charakteristik 2 | **trägt** | keine |
| 4. Schlussrechnung und LP-Optimalwert $18807/3874$ | **trägt** | keine |
| 5. Das 151er-Beispiel: Reichweite und Grenzen | **trägt** | keine (eingeschränkte Kontrolle, Reichweite unten präzisiert) |

---

## 1. Notation und Eingänge

**Urteil: trägt.** Erste Lücke: keine.

### Abgleich mit den Quellen und der Lean-Kette (B-043)

1. **Räume, Ränge und Defekte (§1):** Die Bezeichnungen $J = \operatorname{im} Q$, $\pi(Qx) = px$, $S = \sum a_i J \subseteq K'$, $K'' = \sum a_i K'$, $a_0 = 1$, $H$, $W$, $n = \dim H$, $s = \dim W$, $v = n - s$, $\Omega$, $Y$, $U = K' \cap V_\Omega$, $U_S = S \cap U$, $u = \dim U$, $b = \dim U_S$, $F_1 = u_B$, $F_2 = w_B$, $f = \operatorname{rk} F_1$, $q_Y = \operatorname{rk}(F_1|_Y)$, $B = \dim\psi(H)$, $E = \ker(\psi|_H)$, $T = \dim(u_1(E) + u_2(E))$ und $a_*$ stimmen exakt mit `chatgpt-39-8-gerichteter-fehler.md` §§1.1–1.4, `astra-steigung-558-115.md` §§2–5 sowie den Lean-Definitionen in `SlopeFrame.lean`, `SlopeBrentFixed.lean`, `SlopeBrentImage.lean`, `SlopeQuadratic.lean` und `SlopeDimensions.lean` überein.
2. **Defektgleichungen:** $h_* = \rho - 2n - v$ ist wegen $v = n - s$ identisch mit `hStar = ρ - 3n + s` (`SlopeDimensions.lean`, Z. 47). Da $\Theta$ auf den Syzygien injektiv ist (`decomp_gen`), gilt $\dim Z = \rho$, also $d = \dim K'' - \dim K' - \rho$. Die Nichtnegativität von $v, g, d, e, h_*$ (und damit $V_* = v + h_* \ge 0$) folgt aus `koszul_defects_nonneg` (`SlopeDimensions.lean`, Z. 65) unter `Scaled M`.
3. **Gerichtete Identitäten in §1:** Auf $j_2 = 0$ lautet die Syzygienbedingung $j_0 = -a_1 j_1$, sodass der Definitionsbereich genau $H_{(1,0)}$ ist. Nach `directional_factor` (`SlopeBrentFixed.lean`, Z. 377) gilt $(F_1, F_2)(-a_1 h, h, 0) = -(u_1(h), w_1(h))$. Rang-Nullität für die erste Projektion des Paarbildes gibt exakt $p_\lambda = \varepsilon_\lambda + \omega$, und Rang-Nullität für $\mathfrak b|_{E_\lambda}$ gibt $\varepsilon_\lambda = t_\lambda + \dim(E_\lambda \cap L_0)$ (beide Identitäten dienen im Bericht nur zur Einordnung, nicht als Eingang für (1)). Auf $H \subseteq H_{(1,0)}$ liefert $b_0 u_1 - w_1 = c_1 \psi$ (`directional_d2`, Z. 414) zusammen mit $c_1|_\Omega \ne 0$ unmittelbar $B = \dim(c_1 \psi(H)) \le \operatorname{rk}((u_1, w_1)|_H) \le p_\lambda$. Zur Bemerkung „Richtung 1 ist generisch“: Für $B \le p_\lambda$ wird nur $c_1|_\Omega \ne 0$ benötigt; dank der Zeilenvertauschungssymmetrie $(1 \leftrightarrow 2)$ der generischen Matrix $G$ (die Zeile 0, $D$, $b_0$, $\psi$, $H$ und $E$ festlässt und $u_1 \leftrightarrow u_2$ tauscht) sind die Ränge beider Standardrichtungen auf $H$ und $E$ gleich, sodass Richtung $(1,0)$ im generischen Rahmen sogar `GoodDirection M ![1, 0]` (`SlopeQuadratic.lean`, Z. 580) erfüllt.
4. **Voraussetzungen der übernommenen Sätze:** Die aus Astra übernommenen Zeilen (3), (5), (11), (12) — in Lean `brent_pair_mem`, `moving_brent_range`, `moving_second_brent_range'`, `first_budget`, `brent_row_eleven`/`brent_rows`, `slope_dimension_identities`, `koszul_defects_nonneg` — verlangen in `Slope558.lean` (Z. 49–80) genau `Moves alg M` und `Scaled M` (ohne zusätzliche `FiberProp`-Voraussetzung). Da `brent_rows` intern über dem unendlichen Körper $F = \operatorname{RatFunc} k$ selbst eine `GoodDirection` wählt und alle Größen in Astra (11) ($s, B, a_*, T, g, d$) richtungsunabhängig sind, passt der Rahmen aus §2 exakt auf alle übernommenen Eingänge.
5. **Prüfung von (3) und des Übergangs (1) $\Rightarrow$ (2):**
   - $p_{\rm all} = \dim\operatorname{im} F_1 + \dim F_2(\ker F_1) \le f + b$ folgt aus `moving_second_brent_range'` ($F_2(\ker F_1) \subseteq U_S$).
   - $\operatorname{rk} F_2 = \dim(\operatorname{im} F_2 \cap V_\Omega) + \dim(\operatorname{im} F_2|_Y) \le u + q_Y$ folgt aus $F_2(\mathcal J) \subseteq K'$ (also $\operatorname{im} F_2 \cap V_\Omega \subseteq U$) und $(F_2)_Y = (b_0 F_1)_Y$ (Multiplikation mit festem $b_0|_Y$ erhöht den Rang nicht).
   - Für (1) $\Rightarrow$ (2): Der Kern von $U \to K'/S$ ist $U \cap S = U_S$, also $u \le b + g$. Zusammen mit $f \le b + q_Y \le y$ (`first_budget`) folgt aus (1):
     $$18B + 13q_Y \le 18p_\lambda + 13q_Y \le 11(b+g) + 12b + 23q_Y + 8f + 20V_* = 23(b+q_Y) + 8f + 11g + 20V_* \le 31y + 11g + 20V_*.$$
6. **Geringfügiges Zitierversehen:** In §4 (Z. 137) wird für $Q_*$ auf „Q17–Q18 und §2“ von `chatgpt-2-606-125.md` verwiesen. In jener Datei stehen Q17–Q18 in §1 und Q12 ($\dim HP_2 \le n + 5v$) samt der Zusammenfassung $6(n - b_e) \le n + 5v + q_Y + 3\dim E_e$ in §4 (§2 ist dort Q19). Inhaltlich ist der Schritt über die Lean-Sätze in `SlopeQuadratic.lean` und `SlopeQuadraticBound.lean` vollständig abgedeckt (vgl. Prüfpunkt 3).

---

## 2. Generische Rahmenwahl, Symmetrie, Sekantenschritt und (4)–(9)

**Urteil: trägt.** Erste Lücke: keine.

### 2.1 Generische Rahmenwahl (§2, Z. 59–68)

Nach Entfernen aller Summanden mit $\alpha_t^{(0)} = 0$ sei $k_0$ der Grundkörper. Adjunktion von 13 unabhängigen Unbestimmten — den Einträgen von $T \in \mathrm{Mat}_{2\times 2}$ und $G \in \mathrm{Mat}_{3\times 3}$ — ergibt die rein transzendente Erweiterung $k_1 = k_0(T, G)$ mit $\det T \ne 0$ und $\det G \ne 0$.

- Für jedes verbliebene $t$ ist $\alpha_t^{(0)} \ne 0$, also die zweite Spalte von $\alpha_t^{(0)} T$ ein nicht identisch verschwindender Vektor über $k_0[T]$. Multiplikation von links mit $G$ liefert für **jede** Zeile $i \in \{0, 1, 2\}$ und jedes $t$ ein nichtnulliges Polynom $B_i(t) \in k_0[T, G] \setminus \{0\}$ (analog $A_i(t) \ne 0$).
- Für $t \in \Omega$ hat $\alpha_t^{(0)}$ Rang 2; Spezialisierung von $G$ auf eine geeignete Permutationsmatrix macht $\det((G\alpha_t^{(0)})_{\{0,1\}}) \ne 0$, also ist $\Delta_{01}(t) = A_0(t) B_1(t) - A_1(t) B_0(t) = (\det T)\det((G\alpha_t^{(0)})_{\{0,1\}}) \ne 0$ in $k_0[T, G]$.
- Über $k = k_1(\tau)$ (mit transzendentem $\tau$) erhält der innere Wechsel $T_\tau = \begin{pmatrix} 0 & 1 \\ 1 & \tau \end{pmatrix}$ ($\det T_\tau = -1$, $T_\tau^{-1} = \begin{pmatrix} -\tau & 1 \\ 1 & 0 \end{pmatrix}$) mit $(\widetilde A, \widetilde B, \widetilde p, \widetilde q) = (B, A + \tau B, q - \tau p, p)$ alle vier Brent-Blöcke exakt:
  $$\Gamma_0(\widetilde A \widetilde p) = \Gamma_0(Bq - \tau Bp) = I_{3m},\quad \Gamma_0(\widetilde B \widetilde q) = \Gamma_0((A+\tau B)p) = I_{3m},\quad \Gamma_0(\widetilde A \widetilde q) = 0,\quad \Gamma_0(\widetilde B \widetilde p) = \tau(I - I) = 0.$$
  Weiter gilt direkt
  $$\widetilde P(z) = (B + z(A+\tau B)) \otimes (p - z(q - \tau p)) = -z^2 P(\tau + 1/z),\qquad \widetilde P_2 = -\widetilde B \otimes \widetilde p = -P(\tau).$$
- Alle benötigten Nenner und Faktoren sind über $k = k_1(\tau)$ bzw. $F = k(z)$ automatisch und über **jedem** Grundkörper $k_0$ (ohne Auswertung in $k_0$) invertierbar:
  1. $\widetilde A_0(t) = B_0(t) \ne 0$ für alle $t$: Die optionale konstante Diagonalskalierung durch $B_0(t)^{-1} \in k_1^\times$ (mit inverser Ausgabeskalierung) existiert überall und stellt `Scaled` für den konstanten Basisalgorithmus her — genau der in `antigravity-gegenlesung-moonshot-v-rahmen.md` beanstandete Nenner ist damit sauber gesichert. Sie multipliziert alle Zeilen von $\widetilde P(z), \widetilde P_0, \widetilde P_1, \widetilde P_2$ mit derselben invertierbaren konstanten Diagonale $\Lambda = \operatorname{diag}(B_0(t)^{-1})$, verändert also weder $\mathcal K$, $\mathcal C$ noch $\ker \widetilde P_2$ und lässt $K' = (D^{\rm sc})^{-1} \ker\Gamma_0^{\rm sc} = D^{-1}\ker\Gamma_0$ unverändert.
  2. $D(t) = \widetilde A_0(t) + z\widetilde B_0(t) \ne 0$ überall wegen des konstanten Terms $\widetilde A_0(t) \ne 0$.
  3. $\widetilde B_0(t) = A_0(t) + \tau B_0(t) \ne 0$ in $k_1[\tau]$ (Grad 1 in $\tau$ mit Leitkoeffizient $B_0(t) \ne 0$), also $b_0(t) \ne 0$ überall, insbesondere auf ganz $Y$ (wesentlich für (9)).
  4. $\widetilde A_1(t) + z\widetilde B_1(t) = B_1(t) + z(A_1(t) + \tau B_1(t)) \ne 0$ wegen $B_1(t) \ne 0$, also $a_1(t) \ne 0$ überall (wesentlich für (7)).
  5. $\widetilde\Delta_{01}(t) = B_0(t)(A_1(t) + \tau B_1(t)) - B_1(t)(A_0(t) + \tau B_0(t)) = -\Delta_{01}(t) \ne 0$ auf $\Omega$, also $c_1|_\Omega \ne 0$.
  6. Auch die Faserbedingungen (FE) folgen korrekt aus dem Koeffizientenvergleich von $(A_s + z B_s) \wedge (A_t + z B_t) = 0$ auf $\Omega$.

### 2.2 Rohidentitäten (4) und gemeinsamer Kern $\mathcal C$

Für $j_i = Q\xi_i = (q - zp)\xi_i$ entspricht $\sum a_i j_i = 0$ wegen $D(t) \ne 0$ exakt $P(z)\xi = 0$. Ausmultiplizieren und die Produktregel liefern charakteristikfrei:
$$DF_1 = \sum_i \big((A_i + zB_i)p\xi_i - B_i(q-zp)\xi_i\big) = -P'(z)\xi = P(z)\xi',\qquad DF_2 = \sum_i B_i p\xi_i = -P_2\xi.$$
Verschwinden $F_1$ und $F_2$ auf $\xi \in \mathcal K$, so gilt $P_2\xi = 0$, $P'(z)\xi = (P_1 + 2zP_2)\xi = 0$ und $P(z)\xi = (P_0 + zP_1 + z^2 P_2)\xi = 0$. Aus $P_2\xi = 0$ folgt unmittelbar (ohne Division durch 2) $P_1\xi = 0$ und danach $P_0\xi = 0$. Der gemeinsame Kern ist also exakt der konstant erweiterte Raum $\mathcal C = \bigcap_{j=0}^2 \ker_F P_j = \mathcal C_k \otimes_k F$.

### 2.3 Symmetrie der drei Blöcke und (5)

Für jede Permutation $\sigma \in S_3$ definiert $g_{ij} \mapsto g_{\sigma(i), j}$ (bei festem $k_0, T, \tau, z$) einen wohldefinierten Körperautomorphismus $\Phi_\sigma \in \operatorname{Aut}_{k_0(T,\tau,z)}(F)$, der mit $\partial_z$ kommutiert. Auf den unskalierten Faktoren gilt $\Phi_\sigma(\widetilde A_i) = \widetilde A_{\sigma(i)}$ und $\Phi_\sigma(\widetilde B_i) = \widetilde B_{\sigma(i)}$, während $\widetilde p, \widetilde q$ frei von $G$ und damit $\Phi_\sigma$-invariant sind. Somit permutiert $\Phi_\sigma$ die drei Spaltenblöcke der unskalierten Matrizen $\widetilde P(z), \widetilde P_0, \widetilde P_1, \widetilde P_2$. Die semilineare Bijektion $(\Psi_\sigma\xi)_k = \Phi_\sigma(\xi_{\sigma^{-1}(k)})$ stabilisiert $\mathcal K$, $\mathcal C$ und $\ker \widetilde P_2$ (unabhängig von der optionalen Zeilenskalierung $\Lambda$, die alle drei Kerne unverändert lässt) und liefert
$$L_{\sigma(i)} = \Phi_\sigma(L_i),\qquad C_{\sigma(i)} = \Phi_\sigma(C_i),\qquad L_{\sigma(i)}^\infty = \Phi_\sigma(L_i^\infty).$$
Da $\Phi_\sigma$ ein Körperautomorphismus ist und mit $\partial_z$ kommutiert, stimmen alle drei $\dim_F L_i$, alle drei $\dim_F C_i$ sowie alle drei Ränge $\ell = \operatorname{rk}(\partial_{L_i} : L_i \to F^m/L_i)$ überein.

Für Block 2 ist $\ker(\mathrm{pr}_2|_{\mathcal K}) = \mathcal K \cap \{\xi_2 = 0\} \cong H_{(1,0)} \supseteq H$, also $\dim(\mathcal K \cap \{\xi_2 = 0\}) = n + t$ mit $t \ge 0$. Mit $\rho = 2n + V_*$ ergibt Rang-Nullität auf $\mathcal K$ und $\mathcal C$ exakt:
$$\dim L_2 = \rho - (n + t) = n + V_* - t,$$
$$\dim L_2 - \dim C_2 = (\dim\mathcal K - \dim\mathcal C) - \big(\dim(\mathcal K\cap\{\xi_2=0\}) - \dim(\mathcal C\cap\{\xi_2=0\})\big) = p_{\rm all} - p_\lambda =: \eta.$$
Mit der Blocksymmetrie gilt (5) für alle $i \in \{0, 1, 2\}$.

### 2.4 Sekanten-Tangenten-Schritt (Z. 85)

Vor dem $\tau$-Wechsel sei $L_i^{\rm old}(X) = \mathrm{pr}_i \ker_{k_1(X)} P_{\rm old}(X) \subseteq k_1(X)^m$ von Dimension $d_L$. Ein nicht identisch verschwindender $d_L \times d_L$-Basisminor über $k_1(X)$ schreibt $L_i^{\rm old}(X)$ nach Koordinatenpermutation als Graph einer rationalen Matrix $M(X) \in k_1(X)^{(m-d_L)\times d_L}$. Da $X = \tau + 1/z$ und $\tau$ über $k_1$ algebraisch unabhängig sind, bleibt derselbe Minor an beiden Argumenten invertierbar und kein Nenner verschwindet. Mit $L_i = L_i^{\rm old}(X)$ und $L_i^\infty = L_i^{\rm old}(\tau) \otimes_{k_1(\tau)} F$ folgt:

- $a := \dim L_i - \dim(L_i \cap L_i^\infty) = \operatorname{rk}_{k_1(X,\tau)}(M(X) - M(\tau))$.
- Jeder Eintrag des dividierten Differenzenquotienten $Q(X,\tau) = (M(\tau) - M(X))/(\tau - X)$ liegt im lokalen Ring $R = k_1(X)[\tau]_{(\tau-X)}$ und spezialisiert unter dem Ringhomomorphismus $\tau \mapsto X$ über jedem Körper beliebiger Charakteristik exakt zu $M'(X)$ (für $f/g$ teilt $\tau - X$ den Zähler $f(\tau)g(X) - f(X)g(\tau)$ in $k_1(X)[\tau]$ mit Wert $f'(X)g(X) - f(X)g'(X)$ bei $\tau = X$, während $g(X)g(\tau)$ zu $g(X)^2 \ne 0$ spezialisiert). Da jeder nichtverschwindende Minor von $M'(X) = Q(X,X)$ einen nichtverschwindenden Minor von $Q(X,\tau)$ erzwingt, gilt $a = \operatorname{rk} Q(X,\tau) \ge \operatorname{rk} M'(X)$ charakteristikfrei (auch bei inseparablen Anteilen in positiver Charakteristik fällt $\operatorname{rk} M'(X)$ nur weiter, was $a \ge \ell$ sogar verschärft).
- In der Graphenbasis von $L_i$ ergibt Differenzieren nach $z$ den Faktor $\partial_z X = -1/z^2 \ne 0$, sodass $\ell = \operatorname{rk}(\partial_{L_i}) = \operatorname{rk} M'(X) \le a$.
- Aus $\mathcal C \subseteq \mathcal K \cap \ker\widetilde P_2$ folgt unmittelbar $C_i \subseteq L_i \cap L_i^\infty$ (alternativ über die Übergangsmatrix der Koeffizientenmatrizen mit Determinante $+1$). Da $C_i$ über $k$ definiert ist, liegt $C_i$ im Kern der $F$-linearen Abbildung $\partial_{L_i} : L_i \to F^m / L_i$. Somit faktorisiert $\partial_{L_i}|_{L_i \cap L_i^\infty}$ über $(L_i \cap L_i^\infty)/C_i$, was
  $$\operatorname{rk}\big(\partial_{L_i}|_{L_i \cap L_i^\infty}\big) \le \dim(L_i \cap L_i^\infty) - \dim C_i = \eta - a \le \eta - \ell$$
  charakteristikfrei sichert.

### 2.5 Gemeinsames Bild $I$ und Abschätzungen (6)–(9) sowie (1)

1. **Zu (6):** Wegen $L_i = \mathrm{pr}_i \mathcal K$ gilt tautologisch $\mathcal K \subseteq L_0 \oplus L_1 \oplus L_2$, also $\ker(P(z)|_{L_0 \oplus L_1 \oplus L_2}) = \mathcal K$. Mit (5) und $\rho = 2n + V_*$ folgt exakt
   $$\dim I = 3(n + V_* - t) - (2n + V_*) = n + 2V_* - 3t.$$
   Für jedes $h \in H$ ist $(-Q^{-1}(a_1 h), Q^{-1}h, 0) \in \mathcal K$, also $Q^{-1}h \in L_1$; Anwenden von $P(z)$ auf $(0, Q^{-1}h, 0)$ gibt $(A_1 + zB_1)h = D a_1 h \in I$. Dieser Trick ersetzt die Maximalrang-Kontraktion aus Moonshot V vollständig.
2. **Zu (7):** Weil $D$ und $a_1$ überall invertierbar sind, ist $\dim D a_1 H = n$ und exakt $a_1 H \cap U = a_1(H \cap U)$: Für $h \in H$ mit $a_1 h \in U \subseteq V_\Omega$ erzwingt $a_1|_Y \ne 0$ nämlich $h|_Y = 0$, und $h \in H \subseteq J \subseteq K'$ liefert $h \in U$; umgekehrt gilt für $h \in H \cap U$ wegen $a_1 h \in J \subseteq K'$ auch $a_1 h \in U$. Damit $\dim(D a_1 H \cap DU) = h_\Omega$.
   Für $2h_\Omega \le u$: $DU = (\ker_k \Gamma_0 \cap k^\Omega) \otimes_k F$ ist konstant, also erhält das $k$-lineare $\nabla x = D^{-1}(Dx)'$ den Raum $U$. Wegen $a_1' = c_1$ gilt für $h \in H \cap U$ die Identität $c_1 h = \nabla(a_1 h) - a_1\nabla h \in U + a_1 U$. Die $F$-lineare Abbildung $h \mapsto c_1 h \bmod U$ auf $H \cap U$ ist injektiv, denn $D c_1 h = B_0 Q(-Q^{-1}(a_1 h)) + B_1 Q(Q^{-1}h)$ hat $\Gamma_0(D c_1 h) = (-Q^{-1}(a_1 h), Q^{-1}h, 0)$, sodass $c_1 h \in U \subseteq K'$ direkt $h = 0$ erzwingt (`c_comb_Kprime`). Dagegen hat die surjektive $F$-lineare Abbildung $U \to (U + a_1 U)/U$, $x \mapsto a_1 x \bmod U$, mindestens $H \cap U$ im Kern, also $h_\Omega \le \dim((U+a_1U)/U) \le u - h_\Omega$, d. h. $2h_\Omega \le u$. Da $\dim I - \dim D a_1 H = 2V_* - 3t \le 2V_*$ (wegen $t \ge 0$), folgt $\dim(I \cap DU) \le h_\Omega + 2V_* \le u/2 + 2V_* =: M$.
3. **Zu (8):** Die Abbildung $\Phi : L_0 \oplus L_1 \oplus L_2 \to \bigoplus_{i=0}^2 (F^m/L_i)$, $(x_i) \mapsto (x_i' \bmod L_i)$, ist nach Leibniz $F$-linear vom Rang $3\ell$. Wegen $I = P(z)(L_0 \oplus L_1 \oplus L_2)$ induziert $P(z)$ eine wohldefinierte $F$-lineare Abbildung $\overline{P(z)} : \bigoplus_{i=0}^2 (F^m/L_i) \to V/I$, und für alle $\xi \in \mathcal K$ gilt $DF_1(\xi) \bmod I = P(z)\xi' \bmod I = \overline{P(z)}(\Phi(\xi))$. Folglich hat $DF_1(\mathcal K)$ modulo $I$ Rang höchstens $3\ell$. Der $\Omega$-getragene Teil $D(\mathcal F \cap U) \subseteq DU$ hat Dimension $f - q_Y$ (Kern der $Y$-Restriktion auf $\mathcal F \subseteq K'$). Mit $p_\lambda + \eta = p_{\rm all} \le f + b$ aus (3) und (5) folgt exakt (8):
   $$p_\lambda + \eta - b - q_Y \le f - q_Y \le \dim(I \cap DU) + 3\ell \le M + 3\ell.$$
4. **Zu (9):** Sei $\mathscr P_\lambda$ das Paarbild von $(F_1, F_2)$ auf $\mathcal K_2 = \mathcal K \cap \{\xi_2 = 0\}$, $\dim\mathscr P_\lambda = p_\lambda$. Auf dem Kern der zweiten Projektion $\mathscr P_\lambda \to \operatorname{im} F_2$ gilt $F_2 = 0$, also $(b_0 F_1)|_Y = (F_2)_Y = 0$. Da $b_0$ überall (insbesondere auf $Y$) ungleich null ist, folgt $F_1|_Y = 0$, also $F_1 \in U$. Daher ist dieser Kern genau $\mathscr P_\lambda \cap (U \times 0)$ und hat nach (3) Dimension mindestens $p_\lambda - \operatorname{rk} F_2 \ge p_\lambda - u - q_Y$. Die erste Projektion ist auf $U \times 0$ injektiv. Auf dem zugehörigen Urbild $\mathcal K_{\lambda,0} = \{\xi \in \mathcal K_2 : F_2(\xi) = 0\}$ gilt $P_2\xi = -DF_2(\xi) = 0$ nach (4), also $\xi_0 \in L_0 \cap L_0^\infty$, $\xi_1 \in L_1 \cap L_1^\infty$ und $\xi_2 = 0$ (also $\xi_2' = 0$). Im selben Quotienten $V/I$ landet $\overline{P(z)}(\Phi(\mathcal K_{\lambda,0}))$ im Bild von $\partial_{L_0}(L_0 \cap L_0^\infty) \oplus \partial_{L_1}(L_1 \cap L_1^\infty) \oplus 0$, was Dimension höchstens $2(\eta - \ell)$ hat. Folglich gilt (9):
   $$p_\lambda - u - q_Y \le \dim(I \cap DU) + 2(\eta - \ell) \le M + 2(\eta - \ell).$$
5. **Kombination zu (1):** Bildet man $2 \cdot (8) + 3 \cdot (9)$ (reine Addition zweier gültiger Skalarungleichungen, keine Direktsummenannahme für die Bildteile), hebt sich $6\ell - 6\ell$ exakt weg:
   $$5p_\lambda + 2\eta - 2b - 3u - 5q_Y \le 5M + 6\eta \iff 5p_\lambda \le \tfrac{11}{2}u + 2b + 5q_Y + 4\eta + 10V_*.$$
   Einsetzen von $\eta = p_{\rm all} - p_\lambda \le f + b - p_\lambda$ und Multiplikation mit 2 ergibt exakt (1):
   $$18p_\lambda \le 11u + 12b + 10q_Y + 8f + 20V_*.$$

---

## 3. Die Quadratik vor Astra (15) und Ausschluss von Charakteristik 2

**Urteil: trägt.** Erste Lücke: keine.

1. **Herleitung von $Q_* \ge 0$:** Aus den in Lean formalisierten Sätzen `quadratic_dimension_budget` (`SlopeQuadraticBound.lean`, Z. 20–22; setzt `Scaled M` und `(2 : K) ≠ 0` voraus) und `quadratic_target_bound` (`SlopeQuadratic.lean`, Z. 148–149; charakteristikfrei) gilt unmittelbar:
   $$6(n - B) \le \dim HP_2 + q_Y + 3T \le (n + 5v) + q_Y + 3T.$$
   Umstellen ergibt $5n - 5v \le 6B + q_Y + 3T$. Mit $v = n - s$ ist $5(n - v) = 5s$, also exakt
   $$5s \le 6B + q_Y + 3T \quad\Longleftrightarrow\quad Q_* := 6B + q_Y + 3T - 5s \ge 0.$$
   Der zusätzliche Summand $+6v$ in Astra (15) (`astra-steigung-558-115.md`, Z. 363; `Slope558.lean`, Z. 72) war eine entbehrliche Abschwächung ($v \ge 0$). Der im Bericht gegebene Kurzbeweis für $\dim HP_2 \le n + 5v$ (zwei lineare Multiplikate modulo $H$ kosten je $\le v$, drei quadratische modulo $H + a_1 H + a_2 H$ kosten je $\le v$, da $W$ jeweils im Kern verschwindet) stimmt exakt mit `quadratic_target_bound` überein.
2. **Stelle des Ausschlusses von Charakteristik 2:** Im gesamten Argument wird $2 \ne 0$ **ausschließlich** in `quadratic_dimension_budget` verwendet, und dort konkret in `quadratic_witness_injective` (`SlopeQuadratic.lean`, Z. 357–423) an zwei Stellen:
   - Z. 388: Aus der globalen Kopplung $F_1(j) = -2\Theta(j)$ zusammen mit $K' \cap Z = 0$ folgt $-2\Theta(j) = 0$; der Schluss auf $\Theta(j) = 0$ nutzt $2 \ne 0$.
   - Z. 417, 420, 422: Nach zeilenweiser $\Theta$-Injektivität verschwindet die symmetrische Matrix `symmSix`; der Schluss von $2h_0 = 2h_3 = 2h_5 = 0$ auf $h_0 = h_3 = h_5 = 0$ nutzt erneut $2 \ne 0$.
   
   Alle übrigen Bausteine — Rahmenwahl (§2), (3)–(9), (1)–(2), $L \ge 0$, $N \ge 0$ (`brent_row_eleven`), die zweite Hasse-Rückkehr (`moving_second_brent_range'`) sowie die DIM-Identitäten (`slope_dimension_identities`) — sind charakteristikfrei. Die Charakteristik $2 \ne 0$ überträgt sich unverändert vom Grundkörper $k_0$ auf die rein transzendente Erweiterung $F = k_0(T, G, \tau, z)$.
3. **Zitierhinweis:** Wie unter Prüfpunkt 1 vermerkt, verweist §4 (Z. 137) irrig auf „Q17–Q18 und §2“ statt „Q17–Q18 und §4“ von `chatgpt-2-606-125.md`.

---

## 4. Schlussrechnung und lineares Programm

**Urteil: trägt.** Erste Lücke: keine.

### 4.1 Exakte symbolische Prüfung der Zertifikate über $\mathbb Q$

Mit $x = 5r - 24m$, $y = g + 2d = x - v - 2e - h_*$ und $10s = 6m - x + 5g - 15v - 5h_*$ (äquivalent zu `slope_dimension_identities` aus `SlopeDimensions.lean`, Z. 56–58; exakt nachgerechnet auf allen Einheitsvektoren über $\mathbb Q$) sind die drei Ungleichungen:
$$L = 31y + 11g + 20(v + h_*) - 18B - 13q_Y \ge 0,$$
$$N = 6y - 2s - B - a_* - 2T \ge 0,$$
$$Q_* = 6B + q_Y + 3T - 5s \ge 0.$$

Die exakte symbolische Auswertung über $\mathbb Q$ bestätigt sämtliche Identitäten aus §4:

1. **Zwischenkontrolle (Z. 148):**
   $$21L + 138N + 86Q_* = 1479y + 231g + 420(v + h_*) - 706s - 187q_Y - 138a_* - 18T.$$
2. **Hauptzertifikat (Z. 143–144):**
   $$77480r - 376140m = 10(21L + 138N + 86Q_*) + 29580e + 1220g + 7060h_* + 1870q_Y + 1380a_* + 180T.$$
   Der Koeffizient von $v$ ist exakt $0$; alle übrigen Koeffizienten rechts sind strikt positiv. Division durch $20$ gibt
   $$3874r \ge 18807m \qquad (\gcd(3874, 18807) = 1).$$
   Die Vergleichsbrüche stimmen exakt:
   $$\frac{18807}{3874} - \frac{1626}{335} = \frac{1221}{1297790},\qquad \frac{39}{8} - \frac{18807}{3874} = \frac{315}{15496}.$$
3. **Schwächeres Zertifikat mit $Q_{15} = Q_* + 6v$ (Z. 155–156):**
   $$125840r - 610860m = 10(9L + 354N + 86Q_{15}) + 48060e + 4700g + 16540h_* + 3540a_* + 4500T + 310q_Y.$$
   Division durch $20$ gibt $6292r \ge 30543m$ ($\gcd(6292, 30543) = 1$, Gewinn $+1113/2107820$ gegenüber $1626/335$).

### 4.2 Unabhängige Lösung des linearen Programms

Für das LP „minimiere $r/m$ unter den DIM-Identitäten, den Nichtnegativitäten $g, d, e, h_*, v, s, B, q_Y, a_*, T \ge 0$ sowie $L, N, Q_* \ge 0$“ liefert das Hauptzertifikat die duale Untergrenze $r/m \ge 18807/3874$. Zur Prüfung der Optimalität wurde der exakte primale Scheitelpunkt (durch $g = e = h_* = q_Y = a_* = T = 0$ und $L = N = Q_* = 0$) über $\mathbb Q$ bestimmt. Auf $m = 3874$ skaliert lautet er:

| Größe | $m$ | $r$ | $x$ | $y$ | $d$ | $v$ | $s$ | $n$ | $B$ | $N = n - B$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Wert | $3874$ | $18807$ | $1059$ | $1020$ | $510$ | $39$ | $2160$ | $2199$ | $1800$ | $399$ |

Prüfung aller Nebenbedingungen an diesem Punkt:
- $L = 31\cdot 1020 + 20\cdot 39 - 18\cdot 1800 = 32400 - 32400 = 0$;
- $N = 6\cdot 1020 - 2\cdot 2160 - 1800 = 6120 - 6120 = 0$;
- $Q_* = 6\cdot 1800 - 5\cdot 2160 = 10800 - 10800 = 0$;
- Alle Nichtnegativitäten sind erfüllt ($d = 510 > 0$, $v = 39 > 0$, $s = 2160 > 0$, $n - B = 399 > 0$).
- Auch die im LP nicht aktiv genutzte Zeile Astra (7) hat positiven Schlupf: $2y - B - q_Y - T = 2040 - 1800 = 240 > 0$. Selbst wenn man (1) direkt mit freien Variablen $u, b, f, p_\lambda$ (unter $u \le b + g$, $f \le b + q_Y \le y$, $B \le p_\lambda$) einbezieht, bleibt dieser Scheitelpunkt mit $u = b = f = y = 1020$ und $p_\lambda = B = 1800$ zulässig und scharf.

Damit ist **$18807/3874$ exakt der Optimalwert** des LP (und analog **$30543/6292$** der exakte Optimalwert bei Ersetzung von $Q_*$ durch $Q_{15}$, angenommen am primalen Scheitelpunkt $m = 6292, r = 30543, x = 1707, y = 1668, d = 834, v = 39, s = 3546, n = 3585, B = 2916, N = 669$, ebenfalls mit positivem Astra-(7)-Schlupf $420$).

Auch die Profilkontrollen in §5 wurden nachgerechnet und bestätigt: Am 335er-Profil ist $L = 31\cdot 90 - 18\cdot 156 - 13\cdot 24 = 2790 - 3120 = -330$, die $\ell_1$-Norm der sechs Koeffizienten von $(y, g, v, h_*, B, q_Y)$ in $L$ beträgt $31 + 11 + 20 + 20 + 18 + 13 = 113$, und $113/120 < 330/335 = 66/67$; am 432er-Profil aus Moonshot V ist $L = 31\cdot 116 + 20 - 18\cdot 204 = -56$. Der Rückschluss auf die Ausgangslänge (Körpererweiterung und Basiswechsel erhalten die Länge, Entfernen von Nullsummanden kann sie nur senken, $m = 0$ trivial) ist korrekt.

---

## 5. Das 151er-Beispiel: Was es zeigt, und was es nicht zeigt

**Urteil: trägt** (als begrenzte Konsistenz- und Aktivitätskontrolle; die Grenzen sind überwiegend, aber nicht ganz vollständig im Bericht benannt). Erste Lücke: keine.

### Unabhängige Reproduktion

Skript 2 Teil B aus `antigravity-rangschranke.md` (`seed=2026`, `frame_seed=19`, $m = 15, r = 151$) wurde über $\mathbb F_{101}$ und $\mathbb F_{1000000007}$ samt vollständiger Brent-Prüfung unabhängig nachgerechnet. Alle vom Bericht gemeldeten Werte werden exakt reproduziert:

- $t_\lambda = 1$, $\dim H_\lambda = 1$, $\varepsilon_\lambda = p_\lambda = 1$, $\omega = 0$;
- $\rho = 3$, $(\dim L_i)_i = (2, 2, 2)$, $\dim I = 3$, $f = p_{\rm all} = q_Y = 3$, $u = 25$, $b = 0$, $\dim((I + DF_1)/I) = 3$;
- im System $P\xi = 0,\ P\dot\xi = -P'\xi$ beträgt $\operatorname{rk}(\dot\xi_i) - \dim L_i = \dim((L_i + L_i')/L_i) = 2$ für alle drei Blöcke $i \in \{0, 1, 2\}$.

Ergänzend wurden gemessen: $n = 1$, $s = 0$, $v = 1$, $h_* = 0$, $V_* = 1$, $t = 0$, $B = 1$, $\dim\mathcal C = 0$, $\eta = p_{\rm all} - p_\lambda = 2$, $\ell = 2$ und $\dim(\mathcal K \cap \ker P_2) = 0$.

Zusätzlich wurde derselbe Algorithmus über $\mathbb F_{1000000007}$ im vollständigen §2-Rahmen (mit zufälligem innerem Wechsel $T$, linkem Wechsel $G$ und $\tau$-Wechsel) getestet: Während im unveränderten Rahmen aus `antigravity-rangschranke.md` $B_0$ (und ebenso $A_0$) noch genau $27$ Nullstellen besitzt (aus den $54$ Schulbuch-Summanden), verschwinden nach dem $(T, G, \tau)$-Wechsel alle Nullstellen in $\widetilde A_0$, $\widetilde B_0$, $D$ und $a_1$, und es ergeben sich $\rho = \dim\ker P_2 = 3$, $\dim L_i = \dim L_i^\infty = 2$ sowie $\dim(L_i \cap L_i^\infty) = 0$ für alle $i = 0, 1, 2$.

### Was das Beispiel zeigt

1. **Aktive nichttriviale Fehler- und Ableitungsstruktur:** Es handelt sich um ein echtes Bilinearverfahren mit $t_\lambda = 1 > 0$, nichttrivialem vollem Fehlerquotienten $\dim((I + DF_1)/I) = 3 > 0$ und aktivem Tangentenrang $\ell = 2 > 0$.
2. **Konsistenz der Dimensionsformeln (5) und (6):** Die exakten Formeln $\dim L_i = n + V_* - t = 1 + 1 - 0 = 2$ (einschließlich der Gleichheit aller drei Blöcke) und $\dim I = n + 2V_* - 3t = 1 + 2 - 0 = 3$ sowie $\ell \le \eta = 2$ sind konkret bestätigt.
3. **Konkrete Illustration der Rahmenanforderung aus §2:** Die $27$ Nullstellen von $B_0$ im unveränderten Rahmen zeigen an realen Daten, warum der generische innere Basiswechsel $T$ aus §2 vor dem $\tau$-Wechsel tatsächlich notwendig ist.

### Was das Beispiel nicht zeigt

1. **Keine generische Rangrechnung und kein §2-Rahmen im Bericht:** Der Bericht wertet im unveränderten Rahmen von `antigravity-rangschranke.md` (ohne inneren Wechsel $T$ und ohne $\tau$-Wechsel) an einzelnen endlichen Werten $z \in \mathbb F_p$ aus — wie der Bericht selbst anmerkt, ersetzt das keine symbolische Rangrechnung über $k(z)$.
2. **Beide Kernungleichungen (8) und (9) sind hier trivial:** Der Bericht weist zutreffend darauf hin, dass der gerichtete Schnitt mit $F_2 = 0$ in (9) trivial ist ($p_\lambda - u - q_Y = 1 - 25 - 3 = -27 < 0$, $\mathcal K \cap \ker P_2 = 0$, und auch nach $\tau$-Wechsel gilt $L_i \cap L_i^\infty = 0$ sowie $\eta - \ell = 0$, sodass der Sekantenschritt nicht aktiv geprüft wird). Zu ergänzen ist, dass auch der für (8) maßgebliche **$\Omega$-getragene** Anteil von $DF_1$ in diesem Beispiel trivial null ist ($f - q_Y = 3 - 3 = 0$, $b = 0$); aktiv ist nur der uneingeschränkte Quotient $\dim((I + DF_1)/I) = 3$ (auf $Y$-Anteilen).
3. **Triviale Trägerschranke und große Distanz zur Steigungsgrenze:** Wegen $b = 0$ ist $h_\Omega = 0$ (also $2h_\Omega \le u$ trivial: $0 \le 25$). Mit $r/m = 151/15 \approx 10{,}07$ liegt das Beispiel weit oberhalb von $18807/3874 \approx 4{,}855$, und (1) ($18 \le 349$) sowie (2) ($57 \le 4692$) haben riesige Schlupfe. Das Beispiel prüft also weder Schärfe noch das Zusammenspiel der beiden gegenläufigen $\ell$-Kosten in $2\cdot(8) + 3\cdot(9)$.
