Außerhalb der Stufen, ungeprüft, kein Status.

# Dritter Restangriff ⟨4,2,8⟩, Länge 50: $\rho = 6$, $\Delta = 1$ (Antigravity)

## 0. Ergebnisübersicht und Lesestand

**übernommen (GitHub / Repo).** Auftrag: `erkundung/n2n/auftrag-antigravity-rest-4m-m8-rho6.md` auf Zweig `main`. Lesestand ist Commit `a469aee31c59aa6345b40a2f6ba23059781b4d5e` (Merge pull request #1326 from Justus42/begleitchat-rest-4m-runde3). Das ist der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält.

**übernommen (Eingänge).** Gelesen wurden `CLAUDE.md`, `versuche/` (einschließlich `V-R4M9-schlupf-eins-rho7.md`, `V-R4M8-konstant-nr2.md` und `V-R4M-runde2-scheibe.md`), `opus-rest-4m-runde2.md` sowie die eigenen Vorberichte `antigravity-rest-4m-m8.md` und `antigravity-rest-4m-m8-konstant.md`. Die noch nicht gegengelesenen Bausteine `SJ` und `PR` aus `opus-rest-4m-runde2.md` §3 werden in §1 eigenständig nachgerechnet, bevor sie verwendet werden. Aus `antigravity-rest-4m-m8.md` werden `SPEC-t` (bereits in `opus-rest-4m-runde2.md` §2 nachgerechnet), `TR8` + `Q20-hull` sowie die Restlagen §6 übernommen; aus `chatgpt-4m-paket-a8-2.md` (§§3, 5.1, 7) werden CS-Z, SLICE, `HROOT`, `HR`, `SV`, `STR`, `P7` und die `t = 2`-Ausschlussrechnung für `(6,10,15,0,2)` übernommen (gegengelesen in `opus-gegenlesung-4m-m8.md`).

**hergeleitet (Hauptergebnis, relativ zu den genannten Eingängen).** Alle fünf beauftragten $\rho = 6$, $\Delta = 1$-Zustände bleiben **offen** (kein vollständiger Ausschluss eines Profils); es ergeben sich jedoch drei neue, charakteristikfreie strukturelle Verschärfungen sowie eine präzise Antwort auf die Prüfungsfrage des Begleitchats zur Übertragbarkeit des Nr.-1-Schlusses:
1. **`(6,8,13,0,2)` ($q = 5, \gamma = 0$):** Die Inzidenzdimension auf `SJ` ($\mathbb P(J_0) = \mathbb P^1$) erzwingt **$X^* \otimes \beta_S \subseteq R^c \subseteq R_z$** (der bewegte $K_\Pi$-Fall entfällt vollständig). Auf $H = \beta_S^\perp$ ($\dim H = 7$) kommutieren $A_2, A_3$ auf $H/D$ ($\dim 5$), und $R^c_H \cap (S \otimes H^*) = 0$ erzwingt **$e = 2$** ($e = 1$ fällt).
2. **`(6,10,15,1,0)` ($q = 5$):** Einschränkung von `HROOT`, `WS`, `SV` und `STR` auf $Y_0 = J_0^\perp$ ($\dim Y_0 = 6$) schließt **$e = 1$ vollständig aus** (insbesondere fällt $\gamma = 1, \dim S = 2, b_* = 3$) und erzwingt bei $e = 2$ (insbesondere in ganz $\gamma = 0$) **$\rho^+_{Y_0} = 6$ (also $\rho^+ = 8$)**. Die Koszul-Bilanz $h_{Y_0} = 9 = 2\rho_0 + \delta_0$ erzwingt auf $Y_0 = V_4 \oplus N_1$ die Invarianz $A_2(e_0), A_3(e_0) \in F e_0$, kommutierende Sterne $[\bar A_2, \bar A_3] = 0$ auf $\bar V = V_4 / F e_0$ ($\dim 3$) und $N_x \subset W_3 = F e_0 \oplus N_1$ für alle $x$.
3. **`(6,10,15,1,1)` ($q = 5$):** Bei $e = 1$ erzwingt `HROOT` auf $Y_0$ eindeutig $\rho^+_{Y_0} = 5$, $\bar d = 5$, $\delta^+_{Y_0} = 0$, $s^+_{Y_0} = 1$ (konstanter Kern $D^+ = D$ mit $\dim(P^+_{Y_0}/P_*) = 1$). Die Koszul-Bilanz erzwingt die Abhängigkeit von $\lambda_2, \lambda_3 \in N_1^*$ und eine spezielle Richtung $x_3'$ mit $\dim \ker(f_{x_3'}|_{Y_0}) \ge 3$.
4. **Antwort zum Hinweis des Begleitchats:** Die Schritte 2–4 aus `antigravity-rest-4m-m8-konstant.md` §2 lassen sich auf `(6,10,15,1,s)` nicht übertragen, weil $R_{z, Y_0}$ nicht konstant ist: Die gemeinsamen Eigenwerte von $(\bar A_2, \bar A_3)$ beschränken nur den Rank-1-Ort von $R_{z, Y_0}$, während die Wurzelprodukte $p_t \otimes \bar d_t$ aus `HROOT` in der größeren Hülle $R^+_{Y_0}$ liegen (wo bei $s = 0, e = 2$ bereits $\rho^+_{Y_0} = 6$ gilt). Die gescheiterten Ausschlussansätze sind gemäß Regel 7 in `versuche/V-R4M8-rho6-runde3.md` abgelegt.

**offen.** Alle fünf Zustände bleiben offen. Alle neuen Herleitungen dieses Berichts sind Prosa ohne unabhängige Gegenlesung und ohne Lean-Formalisierung.

---

## 1. Eigenständige Prüfung von `SJ` und `PR` (`opus-rest-4m-runde2.md` §3)

**hergeleitet (nachgerechnet, charakteristikfrei).**
1. **Prüfung von `SJ`:** Vorausgesetzt sind CS-Z mit konstanter Zweierscheibe $Z \subset X$, Scheibenrang $q$, freier Scheibenrückkehr $Y_0 = N_v + N_w \cong Z \otimes D_q$ ($\dim Y_0 = 2(m-q)$, $\dim J_0 = 2q - m$, übernommen aus A8-2 §3) und $l - \rho = 2t$. Wähle eine generische konstante Zweierscheibe $\Pi \subset X$ mit $\Pi \cap Z = 0$ (möglich, da $k$ unendlich und beide Bedingungen Zariski-offen sind). Nach `SPEC-t` im Gleichheitsfall gilt $G_\Pi = R_z \cap (\Pi^\perp \otimes Y^*) = \Pi^\perp \otimes K_\Pi$ mit $\dim K_\Pi = t$. Sei $Q := R_z|_{Z \otimes Y} = R^c|_{Z \otimes Y} = \mathcal L_Z^\perp$ ($\mathcal L_Z = \ker M_z \cap (Z \otimes Y)$). Wegen $\Pi \cap Z = 0$ ist die Restriktion $\Pi^\perp \to Z^*$ ein Isomorphismus, also $Z^* \otimes K_\Pi \subseteq Q$. Für eine Basis $v, w$ von $Z$ gilt $v \otimes y_1 + w \otimes y_2 \in \mathcal L_Z \iff p_z(w, y_2) = -p_z(v, y_1)$, was genau $y_2 \in N_v$ und $y_1 \in N_w$ (mit wechselseitiger Ergänzbarkeit) bedeutet. Daher ist $\{\beta \in Y^* : Z^* \otimes \beta \subseteq Q\} = (N_v + N_w)^\perp = Y_0^\perp = J_0$. Also $K_\Pi \subseteq J_0$ und $t \le \dim J_0 = 2q - m$. *Urteil: trägt vollständig, auch in Charakteristik 2.*
2. **Prüfung von `PR`:** Gelte $X^* \otimes J \subseteq R_z$ für einen Teilraum $J \subseteq Y^*$, und setze $H := J^\perp \subseteq Y$. Dann liegt $\ker M_z$ in $X \otimes H$. Für generisches $v \in X$ ist $L_H := (p_z(X \otimes H) + p_z(v, Y)) / p_z(v, Y) \subseteq L$ wohlbestimmt, und wegen $\ker M_z \subseteq X \otimes H$ gilt kanonisch $L / L_H \cong (X \otimes Y) / (X \otimes H + v \otimes Y) \cong (X / Fv) \otimes (Y / H)$, Dimension $3 \dim J$, also $\dim L_H = l - 3 \dim J$. Für generisches $x \in X \setminus Fv$ wirkt $F_x$ modulo $L_H$ als $y \mapsto \bar x \otimes \bar y$ mit Kern genau $H$ und Bilddimension $\dim J$. Daher $F_x(Y) \cap L_H = F_x(H)$ und $\rho = \dim J + \operatorname{rk}(F_x|_H) \le \dim J + (l - 3\dim J) = l - 2 \dim J$, also $2\dim J \le l - \rho$, mit Surjektivität von $F_x|_H : H \to L_H$ bei Gleichheit. *Urteil: trägt vollständig, auch in Charakteristik 2.*

---

## 2. Neues gemeinsames Hilfslemma: `HROOT` + `WS` + `SV` + `STR` auf einem Faser-Unterraum $H = J^\perp$

**hergeleitet (charakteristikfrei, einschließlich Charakteristik 2).** Sei $J \subseteq Y_k^*$ ein konstanter Unterraum der Dimension $r$ mit $X^* \otimes J \subseteq R^c \subseteq R_z \subseteq R^+$, und setze $H := J^\perp \subseteq Y$ ($\dim H = 8 - r$). Definiere $R^+_H := R^+ / (X^* \otimes J) \subseteq X^* \otimes H^*$ und $\bar P^+_H := (X \otimes H) / \mathcal L^+$. Dann gilt:
1. $\mathcal L^+ \subseteq X \otimes H$, $\dim R^+_H = 8 + l + e - 4r$, und $\dim \mathcal L^+ = 4(8 - r) - \dim R^+_H = 24 - l - e$.
2. Für den generischen Sternrang $\rho^+_H$ der konstanten Hüllenauswertung $p^+_H : X \otimes H \to \bar P^+_H$ gilt $\rho^+ = r + \rho^+_H$ und $\rho_H \le \rho^+_H \le \rho_H + e$ (mit $\rho_H = \rho - r$).
3. Sei $\bar J^+ := \operatorname{span}\{\bar d_t : t \text{ aktiv für } R^+\} \subseteq H^*$ ($\bar d_t := d_t|_H$, aktiv heißt $g_t^+ = C_t \otimes B_t \bmod R^+ \ne 0$) und $\bar d := \dim \bar J^+$. Dann gelten:
   $$3(8 - r - \rho^+_H) \le \bar d \le \rho^+_H - \delta^+_H,\qquad 24 - l - e < 3 \bar d.\tag{HROOT-H}$$

**Beweis (hergeleitet).**
*Zu (1)–(2):* Aus $X^* \otimes J \subseteq R^+$ folgt $\mathcal L^+ = (R^+)^\perp \subseteq X \otimes H$. Die Dimensionsformeln folgen unmittelbar. Anwendung von `PR` auf $R^+$ ergibt $\rho^+ = r + \rho^+_H$; zusammen mit `HR` ($\rho \le \rho^+ \le \rho + e$, A8-2 §5.1) und $\rho = r + \rho_H$ folgt $\rho_H \le \rho^+_H \le \rho_H + e$.

*Zu (3):* Wähle eine generische konstante Richtung $v \in X_k$ mit $a_t(v) \ne 0$ für alle 50 Zeilen, $C_t(v) \ne 0$ für alle aktiven Zeilen von $R^+$ und paarweise verschiedenen Schnittgeraden $L_t \cap v^\perp$ für verschiedene linke Pencilebenen $L_t = \operatorname{span}\{A_t, C_t\}$. Wie in `HROOT` (A8-2 §5.1) gilt für jede aktive Zeile $t$: $p_t \otimes d_t \in R^+$, $g_t^+ = C_t \otimes d_t \bmod R^+ \ne 0$, und die $g_t^+$ spannen $(\mathcal L^+)^*$ auf. Wäre $\bar d_t = d_t|_H = 0$, so läge $d_t$ in $H^\perp = J$, also $C_t \otimes d_t \in X^* \otimes J \subseteq R^+$, im Widerspruch zu $g_t^+ \ne 0$. Somit $\bar d_t \ne 0$, $p_t \otimes \bar d_t \in R^+_H$ und $(X \otimes H)^* = R^+_H + X^* \otimes \bar J^+$. Für $\bar T := (\bar J^+)^\perp \subseteq H$ ($\dim \bar T = 8 - r - \bar d$) ist $p^+_H|_{X \otimes \bar T}$ injektiv. Für generisches $x$ gilt $N_x^+ = \ker(F_x^+|_{H}) \subseteq \bar T$ (Dimension $8 - r - \rho^+_H$). Der Raum $K_{\bar T}^+ = \{\xi \in X \otimes \bar T : p^+_H(\xi) \in p^+_H(v, H)\}$ hat Dimension $\le 8 - r$ und enthält $v \otimes \bar T \oplus \bigoplus_{i=1}^3 x_i \otimes N_{x_i}^+$, also $(8 - r - \bar d) + 3(8 - r - \rho^+_H) \le 8 - r$, mithin $3(8 - r - \rho^+_H) \le \bar d$. Die obere Schranke $\bar d \le \rho^+_H - \delta^+_H$ folgt exakt wie `SV` in `chatgpt-4210-gesaettigt.md` §2.3 (formale Variation $f_1^+ + T f_i^+$ auf $H/D^+$, charakteristikfrei). Schließlich gilt $\dim \mathcal L^+ = 4\bar d - \dim(R^+_H \cap (X^* \otimes \bar J^+)) \le 3\bar d$, und Gleichheit ist wegen $\dim \mathcal L^+ = 24 - l - e > 0$ nach demselben Gruppierungsschluss wie `STR` (`chatgpt-4210-gesaettigt.md` §2.3, generische Wahl von $v$) unmöglich. $\square$

---

## 3. Die fünf Zustände mit $\rho = 6$, $\Delta = 1$

### 3.1 Zustand `(6, 8, 13, 0, 2)`, $q = 5$, $\gamma = 0$ — **offen, stark eingeschränkt**

**übernommen (A8-2 §7.1, `antigravity-rest-4m-m8.md` §4, `opus-rest-4m-runde2.md` §5.1).** Es gelten $\dim S = 2$, $Z = S^\perp$, $t = 1$, $l - \rho = 2 = 2t$, $\dim J_0 = 2$, $G^c = S \otimes \beta_S \subset S \otimes J_0$ ($\beta_S \in J_0 \setminus \{0\}$ konstant), $G_z = (S \otimes \beta_S) \oplus F(a_*(z)\otimes b_*(z))$, $D(v) = N_v \cap \ker b_*(z)$ bewegt mit $\dim D^c(v) = 3$. Nach `SJ` existiert für jede generische konstante Zweierscheibe $\Pi \subset X$ eine Gerade $K_\Pi \subseteq J_0$ mit $\Pi^\perp \otimes K_\Pi \subseteq R_z$.

**hergeleitet (Ansatz 1: Inzidenzdimension erzwingt $X^* \otimes \beta_S \subseteq R^c$, $[A_2, A_3] = 0$ auf $H/D$ und $e = 2$).**
1. *Ausschluss bewegter $K_\Pi$:* Betrachte über $\overline F$ die abgeschlossene projektive Inzidenzvarietät
   $$\mathcal I := \big\{(W, [\beta]) \in \operatorname{Gr}(2, X_{\overline F}^*) \times \mathbb P(J_{0, \overline F}) : W \otimes \beta \subseteq R_{z, \overline F}\big\}.$$
   Nach `SJ` dominiert die erste Projektion $\pi_1 : \mathcal I \to \operatorname{Gr}(2, X_{\overline F}^*)$, ist also surjektiv. Eine dominierende irreduzible Komponente $\mathcal I' \subseteq \mathcal I$ hat Dimension $\ge 4$. Für die zweite Projektion nach $\mathbb P(J_{0, \overline F}) \cong \mathbb P^1$ (Dimension 1) ergibt der Faserdimensionssatz mit $L(\beta) := \{\alpha \in X_{\overline F}^* : \alpha \otimes \beta \in R_{z, \overline F}\}$:
   $$4 \le \dim \mathcal I' \le 1 + \dim \operatorname{Gr}(2, L(\beta)) \implies \dim \operatorname{Gr}(2, L(\beta)) \ge 3.$$
   Da $\dim \operatorname{Gr}(2, 2) = 0$ und $\dim \operatorname{Gr}(2, 3) = 2$, muss $\dim L(\beta_0) = 4$ für ein $\beta_0 \in J_{0, \overline F} \setminus \{0\}$ gelten, also $X_{\overline F}^* \otimes \beta_0 \subseteq R_{z, \overline F}$. Einschränkung auf $S_{\overline F} \otimes Y_{\overline F}^*$ liefert $S_{\overline F} \otimes \beta_0 \subseteq G_{z, \overline F} \cap (S_{\overline F} \otimes J_{0, \overline F}) = G^c_{\overline F} = S_{\overline F} \otimes \beta_S$ (denn $b_*(z) \notin J_0$, weil $(B_*, J_*)$ auf $N_v$ Rang 2 hat). Folglich $\beta_0 \in \overline F \beta_S$, also gilt bereits über $k$:
   $$X^* \otimes \beta_S \subseteq R^c \subseteq R_z.$$
2. *Kommutierende Sterne auf $H/D$:* Setze $H := \beta_S^\perp \subset Y$ ($\dim H = 7$, konstant). Das ist der Gleichheitsfall von `PR` ($2 \cdot 1 = 2 = l - \rho$): $\dim L_H = 8 - 3 = 5$, $\operatorname{rk}(F_x|_H) = 5 = \dim L_H$. Da $D \subseteq H$ Dimension $s = 2$ hat, sind $f_1, f_2, f_3 : H/D \xrightarrow{\sim} L_H$ Isomorphismen fünfdimensionaler Räume. Auf $(Y/H)^3$ ($\dim 3$) hat die projizierte Koszul-Abbildung nach $(L/L_H)^3$ Rang 3 (auch in Charakteristik 2), also $\operatorname{rk}(\operatorname{Kos}|_{(H/D)^3}) = h - 3 = 10$ und $\dim \ker(\operatorname{Kos}|_{(H/D)^3}) = 15 - 10 = 5 = \dim(H/D)$. Für $A_i := f_1^{-1} f_i$ ($i = 2, 3$) folgt $[A_2, A_3] = 0$ auf $H/D$.
3. *Erzwingung von $e = 2$:* In $R_{z, H} := R_z / (X^* \otimes \beta_S) = R^c_H \oplus F(a_*(z) \otimes \bar b_*(z))$ gilt $R^c_H \cap (S \otimes H^*) = G^c / (S \otimes \beta_S) = 0$. Da $a_*(z) \in S$ (wegen $\dim S = 2$) und $\bar b_*(z) \in H^*$ (wegen bewegtem $D(v)$, sonst `TR8` + `Q20-hull`) beide projektiv bewegt sind, sind die drei Koeffizienten $A_* \otimes \bar B_*$, $A_* \otimes \bar J_* + C_* \otimes \bar B_*$, $C_* \otimes \bar J_* \in S \otimes H^*$ linear unabhängig und schneiden $R^c_H$ in $0$. Also $\dim R^+_H = \dim R^c_H + 3 = 11 + 3 = 14$, d. h. $e = 2$ ($e = 1$ ist ausgeschlossen).

**hergeleitet / offen (Ansatz 2: gemeinsame Eigenwerte von $(A_2, A_3)$ und `HROOT-H`).** Ein gemeinsamer Eigenwert $(\lambda_2, \lambda_3)$ liefert zwar eine 3-Scheibe $Z_\lambda$ über $\overline F$ mit 3-dimensionalem Rückkehrkern $D(Z_\lambda) \supseteq D_{\overline F} \oplus \overline F y_w$, doch ist $Z_\lambda$ nicht konstant, sodass 3-Scheiben-Quadriken (wie bei Nr. 1) und `RH` nicht anwendbar sind. `HROOT-H` bei $r = 1, e = 2$ liefert $3(7 - \rho^+_H) \le \bar d \le \rho^+_H$ und $14 < 3 \bar d$ (also $\rho^+_H \in \{6, 7\}$, $\bar d \in \{5, 6, 7\}$), keinen Widerspruch. Abgelegt in `versuche/V-R4M8-rho6-runde3.md`. Zustand bleibt offen.

---

### 3.2 Zustand `(6, 9, 14, 0, 2)`, $q \in \{4, 5\}$, $\gamma = 0$ — **offen**

**hergeleitet (Ansatz 1: Prüfung auf `SJ`-Transfer und `HROOT`).** Hier ist $t = 2$, $l - \rho = 3 < 4 = 2t$, also kein Gleichheitsfall von `SPEC-t`. Die Bedingung $\dim(Q \cap (Z^* \otimes K_\Pi)) \ge 3$ liefert bei $q = 4$ die Struktur $K_\Pi = Z^* \otimes \ell_\Pi$ (`opus-rest-4m-runde2.md` §5.2), was mit $B^c = Z^* \otimes T^c$ (`antigravity-rest-4m-m8.md` §4) verträglich ist. Bei $q = 5$ liegt $B^c \subseteq J_0$ ($\dim G^c = 3$ in $S \otimes J_0$), ohne dass $X^* \otimes \beta_0 \subseteq R_z$ erzwungen wäre. Da $D(v)$ bewegt ist ($\dim D^c(v) = 3$), greift `TR8` + `Q20-hull` nicht. Abgelegt in `versuche/V-R4M8-rho6-runde3.md`. Zustand bleibt offen.

---

### 3.3 Zustand `(6, 10, 15, 0, 2)`, $q = 5$, $\gamma = 0$ — **offen**

**übernommen / hergeleitet (Klärung von $t = 3$ und Abbruch).** Zu `opus-rest-4m-runde2.md` §5.5: Aus `SPEC-t` (1) folgt $t \in \{2, 3\}$. In `chatgpt-4m-paket-a8-2.md` §7.2 (nachgerechnet in `opus-gegenlesung-4m-m8.md` Prüfpunkt 10) wurde $t = 2$ bereits durch `P7` ausgeschlossen: Bei $t = 2$ gilt $r_{\rm rel} = 2\cdot 2 - 4 = 0$, sodass ganz $D$ (Dimension 2) in $\pi^{-1}(M_*)$ (Dimension $8 - 2 = 6$) landet, im Widerspruch zu $\dim Ab(D) \ge 7$ (`P7`). Folglich ist $t = 3$ erzwungen ($l - \rho = 4 < 6 = 2t$), und `SJ` greift nicht. Im verbleibenden Splitter $G^c = S \otimes J_0$, $b_* = 3$, $e = 2$, $t = 3$ ist $\dim R^+ = 20$ exakt auf der Grenze von `Q20-hull` und $D(v)$ ist bewegt. Zustand bleibt offen.

---

### 3.4 Zustand `(6, 10, 15, 1, 0)`, $q = 5$ — **offen, stark eingeschränkt**

**übernommen (`opus-rest-4m-runde2.md` §5.3, geprüft in §1).** Es gelten $t = 2$, $l - \rho = 4 = 2t$, $\dim J_0 = 2$ und $X^* \otimes J_0 \subseteq R^c \subseteq R_z \subseteq R^+$. Für $Y_0 = J_0^\perp$ ($\dim Y_0 = 6$) ist $\dim P_{Y_0} = 10$, $\dim L_{Y_0} = 4$ und $\rho_0 := \operatorname{rk}(F_x|_{Y_0}) = 4 = \dim L_{Y_0}$.

**hergeleitet (Ansatz 1: `HROOT-H` auf $Y_0$ schließt $e = 1$ aus und erzwingt $\rho^+ = 8$ bei $e = 2$).** Wende Lemma 2 (`HROOT-H`) mit $J = J_0$ ($r = 2$, $H = Y_0$) an:
$$3(6 - \rho^+_{Y_0}) \le \bar d \le \rho^+_{Y_0} - \delta^+_{Y_0},\qquad 14 - e < 3 \bar d.$$
Aus $3(6 - \rho^+_{Y_0}) \le \rho^+_{Y_0}$ folgt $\rho^+_{Y_0} \ge 5$. Andererseits gilt $D^+(v) \subseteq D(v) = 0$, also $s^+_{Y_0} = 0$.
- Wäre $\rho^+_{Y_0} = 5$, so hätte der generische Sternkern auf $Y_0$ Dimension $j^+_{Y_0} = 6 - 0 - 5 = 1 > 0$. Da $s^+_{Y_0} = 0$ ist, kann $\ker(f_1^+|_{Y_0})$ nicht zugleich von $f_2^+$ und $f_3^+$ annulliert werden, also gilt $\delta^+_{Y_0} \ge 1$. Dann gibt `HROOT-H` $\bar d \le 5 - 1 = 4$ und $14 - e < 3 \cdot 4 = 12$, also $e \ge 3$.
- Folglich ist **$e = 1$ vollständig ausgeschlossen** (denn $e = 1$ erzwingt $\rho^+_{Y_0} \le 4 + 1 = 5$, Widerspruch $13 < 12$). Insbesondere fällt im Zweig $\gamma = 1, \dim S = 2$ (wo RP $B_z$ konstant macht) der Fall $b_* = 3$ (dort wäre $G_z \subseteq S \otimes B_z$ von Dimension 6, also $e \le 6 - 5 = 1$).
- Bei **$e = 2$** (insbesondere im gesamten stabilen Zweig $\gamma = 0$) ist $\rho^+_{Y_0} = 5$ ebenfalls ausgeschlossen ($12 < 12$), sodass **$\rho^+_{Y_0} = 6$, also $\rho^+ = 8$**, erzwungen ist.

**hergeleitet (Ansatz 2: Koszul-Struktur auf $Y_0$, kommutierende Sterne auf $\bar V = V_4 / F e_0$, und Scheitern der Nr.-1-Übertragung).**
1. In der Koszul-Abbildung $\operatorname{Kos} : Y^3 \to L^3$ hat die Projektion auf $(L / L_{Y_0})^3 \cong ((X/Fv) \otimes (Y/Y_0))^3$ auf $(Y/Y_0)^3$ ($\dim 6$) vollen Rang 6 (auch in Charakteristik 2: $(e_2 \otimes c_3 - e_3 \otimes c_2,\, e_3 \otimes c_1 - e_1 \otimes c_3,\, e_1 \otimes c_2 - e_2 \otimes c_1) = 0 \implies c_1 = c_2 = c_3 = 0$). Daher gilt $\ker(\operatorname{Kos}) \subseteq Y_0^3$ und $h_{Y_0} := \operatorname{rk}(\operatorname{Kos}|_{Y_0^3}) = h - 6 = 9$.
2. Wähle eine Zerlegung $Y_0 = V_4 \oplus N_1$ mit $N_1 = \ker(f_1|_{Y_0})$ ($\dim N_1 = 2$) und identifiziere $V_4 \xrightarrow{\sim} L_{Y_0}$ über $f_1$, sodass $f_1 = (I_4 \mid 0)$, $f_2 = (A_2 \mid B_2)$, $f_3 = (A_3 \mid B_3)$. Es gilt $\dim(B_2(N_1) + B_3(N_1)) = \delta = 1$; wähle einen Erzeuger $e_0 \in V_4 \setminus \{0\}$ mit $B_2(N_1) + B_3(N_1) = F e_0$ und schreibe $B_i(n) = \lambda_i(n) e_0$ ($\lambda_2, \lambda_3 \in N_1^*$).
3. $\operatorname{Kos}(0, Y_0, Y_0)$ hat bereits Dimension $2\rho_0 + \delta = 8 + 1 = 9 = h_{Y_0}$. Folglich liegt $\operatorname{Kos}(u_1, 0, 0) = (0, f_3(u_1), -f_2(u_1))$ für jedes $u_1 \in Y_0$ in $\operatorname{Kos}(0, Y_0, Y_0)$. Einsetzen von $u_2 = -f_2(u_1) + n_2$, $u_3 = -f_3(u_1) + n_3$ ($n_2, n_3 \in N_1$) ergibt für jedes $u_1 \in Y_0$:
   $$(A_3 f_2 - A_2 f_3)(u_1) \in F e_0.$$
4. Da $s = 0$ ist, müssen $\lambda_2, \lambda_3 \in N_1^*$ linear unabhängig sein (sonst läge ein gemeinsamer Kernvektor in $D = 0$). Auswertung auf $N_1$ liefert sofort $A_2(e_0) \in F e_0$ und $A_3(e_0) \in F e_0$. Auswertung auf $V_4$ liefert $[A_2, A_3](V_4) \subseteq F e_0$. Somit induzieren $A_2, A_3$ ein **kommutierendes Paar** $[\bar A_2, \bar A_3] = 0$ auf dem dreidimensionalen Quotienten $\bar V := V_4 / F e_0$, und für $W_3 := F e_0 \oplus N_1 \subset Y_0$ gilt $F_x(W_3) \subseteq F e_0$, also $N_x = \ker(F_x|_{W_3}) \subset W_3$ für alle $x \in X$.
5. *Warum der Nr.-1-Schluss (Schritt 3–4 aus `antigravity-rest-4m-m8-konstant.md`) nicht übertragbar ist:* Zwar liegen die Rank-1-Tensoren $\alpha \otimes \gamma \in R_{z, Y_0} \cap (v^\perp \otimes Y_0^*)$ ausschließlich über den höchstens drei gemeinsamen Eigenwerten von $(\bar A_2, \bar A_3)$, doch ist $R_{z, Y_0}$ **nicht konstant**. Die Wurzelprodukte $p_t \otimes \bar d_t$ aus `HROOT-H` liegen in der Hülle $R^+_{Y_0}$ (Dimension $10 + e \ge 12$), nicht in $R_{z, Y_0}$ (Dimension 10), und in $R^+_{Y_0}$ gilt bei $e = 2$ bereits $\rho^+_{Y_0} = 6$, sodass dort weder $F_x^+(W_3) \subseteq F e_0$ noch die Kommutativität von $(\bar A_2, \bar A_3)$ gilt. Abgelegt in `versuche/V-R4M8-rho6-runde3.md`. Zustand bleibt offen.

---

### 3.5 Zustand `(6, 10, 15, 1, 1)`, $q = 5$ — **offen, eingeschränkt**

**hergeleitet (Ansatz 1: `HROOT-H` auf $Y_0$).** Wie in §3.4 gilt $X^* \otimes J_0 \subseteq R^c \subseteq R^+$, und `HROOT-H` liefert $3(6 - \rho^+_{Y_0}) \le \bar d \le \rho^+_{Y_0} - \delta^+_{Y_0}$ sowie $14 - e < 3 \bar d$. Bei **$e = 1$** folgt $\rho^+_{Y_0} = 5$, $13 < 3\bar d \implies \bar d = 5$ und $\delta^+_{Y_0} = 0$, also $s^+_{Y_0} = 1$ (konstanter Kern $D^+ = D$ mit $Y_* = E(X \otimes D^+) \subset Y_0$ von Dimension 4 und nach Q10 auf der Hülle $\dim(P^+_{Y_0}/P_*) = 11 - 10 = 1$). Dies liefert jedoch keinen unmittelbaren Widerspruch (B5 auf einem äußeren Vektor ergäbe nur $\ge 25 \le 30$). Bei $e \ge 2$ bleibt $\rho^+_{Y_0} \in \{5, 6\}$ offen.

**hergeleitet (Ansatz 2: Koszul-Struktur auf $Y_0$).** Dieselbe Rechnung wie in §3.4 ergibt $h_{Y_0} = 9$ und $(A_3 f_2 - A_2 f_3)(Y_0) \subseteq F e_0$. Wären $\lambda_2, \lambda_3 \in N_1^*$ linear unabhängig, so folgte wie in §3.4 $N_x = \ker(F_x|_{W_3})$ und $D = \bigcap_x N_x = 0$, im Widerspruch zu $s = 1$. Folglich sind $\lambda_2, \lambda_3$ linear abhängig; nach Basiswahl in $\operatorname{span}\{x_2, x_3\}$ und $N_1 = D \oplus F n_0$ gilt $f_1(n_0) = f_3(n_0) = 0$, $f_2(n_0) = e_0$, und Auswertung an $n_0$ erzwingt $A_3(e_0) = \mu_3 e_0$, sodass für $x_3' := x_3 - \mu_3 x_1$ gilt $\dim \ker(f_{x_3'}|_{Y_0}) \ge 3$. Wie bei §3.4 trägt die Übertragung von Nr. 1 wegen der Nichtkonstanz von $R_{z, Y_0}$ nicht. Abgelegt in `versuche/V-R4M8-rho6-runde3.md`. Zustand bleibt offen.

---

## 4. Prüfpflichten

**offen (zu prüfen bei einer Gegenlesung).**
1. **Lemma 2 (`HROOT-H`):** Anwendung von `PR` auf $R^+$, Nichtverschwinden von $\bar d_t = d_t|_H$ wegen $X^* \otimes J \subseteq R^+$, und `SV`/`STR` auf $H$ (einschließlich Charakteristik 2).
2. **§3.1 (`(6,8,13,0,2)`):** Inzidenzschluss $4 \le 1 + \dim \operatorname{Gr}(2, L(\beta)) \implies X^* \otimes \beta_S \subseteq R^c$, sowie $R^c_H \cap (S \otimes H^*) = 0 \implies e = 2$.
3. **§3.4 (`(6,10,15,1,0)`):** $s^+_{Y_0} = 0, \rho^+_{Y_0} = 5 \implies \delta^+_{Y_0} \ge 1 \implies e \ge 3$ (Ausschluss von $e = 1$ und Erzwingung von $\rho^+ = 8$ bei $e = 2$); Koszul-Rang $h_{Y_0} = 9$ und $[\bar A_2, \bar A_3] = 0$ auf $V_4 / F e_0$.

---

## 5. Tabelle der Zustände, die danach noch offen sind

Alle fünf beauftragten Zustände mit $\rho = 6$, $\Delta = 1$ bleiben offen, davon drei mit verschärfter Restlage:

| Profil $(\rho,l,h,\delta,s)$ | offen | Verbleibende Restlage nach diesem Bericht |
|---|---|---|
| `(6,8,13,0,2)` | $q = 5, \gamma = 0$ | neu: $X^* \otimes \beta_S \subseteq R^c$, auf $H = \beta_S^\perp$ ($\dim 7$) kommutieren $A_2, A_3$ auf $H/D$ ($\dim 5$), und $e = 2$ erzwungen ($e = 1$ fällt); $D(v)$ bewegt ($\dim D^c(v) = 3$) |
| `(6,9,14,0,2)` | $q = 4, 5;\; \gamma = 0$ | unverändert ($t = 2$, bei $q=4$: $K_\Pi = Z^*\otimes \ell_\Pi$, $B^c = Z^*\otimes T^c$; bei $q=5$: $B^c \subseteq J_0$; $D(v)$ bewegt) |
| `(6,10,15,0,2)` | $q = 5, \gamma = 0$ | unverändert ($t = 3$ geklärt über A8-2 §7.2/`P7`; $G^c = S \otimes J_0$, $b_* = 3$, $e = 2$, $D(v)$ bewegt) |
| `(6,10,15,1,0)` | $q = 5$ | $X^* \otimes J_0 \subseteq R^c$; neu: **$e = 1$ fällt** (inkl. $\gamma = 1, \dim S = 2, b_* = 3$), bei $e = 2$ gilt $\rho^+ = 8$; auf $Y_0 = V_4 \oplus N_1$ gilt $A_2(e_0), A_3(e_0) \in F e_0$, $[\bar A_2, \bar A_3] = 0$ auf $V_4 / F e_0$ ($\dim 3$) und $N_x \subset W_3$ |
| `(6,10,15,1,1)` | $q = 5$ | $X^* \otimes J_0 \subseteq R^c$; neu: bei $e = 1$ gilt $\rho^+_{Y_0} = 5, \bar d = 5, \delta^+_{Y_0} = 0, s^+_{Y_0} = 1$ ($\dim(P^+_{Y_0}/P_*) = 1$); auf $Y_0$ sind $\lambda_2, \lambda_3 \in N_1^*$ abhängig mit spezieller Richtung $\dim \ker(f_{x_3'}|_{Y_0}) \ge 3$ |

Keine weiteren Dateien geändert außer `versuche/V-R4M8-rho6-runde3.md`. Keine Mails, keine Posts, keine Einreichung.
