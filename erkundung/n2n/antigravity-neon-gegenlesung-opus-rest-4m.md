Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung (Antigravity Neon) der Opus-Restberichte zu ⟨4,2,8⟩ und ⟨4,2,9⟩

Auftrag: `erkundung/n2n/auftrag-antigravity-gegenlesung-opus-rest-4m.md` (mit abweichendem Zieldateinamen `erkundung/n2n/antigravity-neon-gegenlesung-opus-rest-4m.md` und Lesestand am aktuellen Kopf von `main`).
Lesestand (`main`): `5ab3f85cda1bc4b9b586f93b143049c5d4eb701f`.

Gegenstand: die drei Restberichte von Claude Code (Opus) unter `erkundung/n2n/`:

- `opus-rest-4m-m9.md`
- `opus-rest-4m-runde2.md`
- `opus-rest-4m-runde3.md`

Die dort als übernommen und gegengelesen gekennzeichneten Eingänge (Normalform, SN, B4, Familie, 4210–4215, Pakete A8 und A9 samt Gegenlesungen) sowie die bereits nachgerechneten Lemmata `SJ` und `PR` aus `antigravity-rest-4m-m8-rho6.md` §1 werden als Eingänge vorausgesetzt und nicht neu geprüft.

---

## 0. Gesamturteil

**Gesamturteil: trägt.** Alle sechs Prüfpunkte und sämtliche in den drei Berichten beanspruchten Ausschlüsse tragen über jedem Körper (einschließlich Charakteristik 2), relativ zu den benannten Eingängen. Kein Ausschluss hat eine Lücke, die eine Reparatur der Schlusskette erfordert.

Vier kleinere Präzisierungs- bzw. Korrekturpunkte im Begleittext sind festzuhalten; keiner davon gefährdet einen der neuen Hilfssätze oder Ausschlüsse:

1. In `opus-rest-4m-m9.md` §4.7 (Prüfpunkt 3) bleibt der Übergang von $F = k(z)$ zum algebraischen Abschluss $\overline F$ in den Schritten 1–3 unausgesprochen (ist aber in §4.3 bereits vorbereitet).
2. In `opus-rest-4m-runde2.md` §5.1 (Prüfpunkt 5, nur Struktur im offenen Zweig $q = 5$) verlangt der Schluss $X^* \otimes K \subseteq R^c$ aus konstantem $K_\Pi = K$ den einzeiligen Abstieg $S \otimes K \subseteq G_z \cap (S \otimes J_0) = S \otimes \beta_S \implies K = F\beta_S$ über $k$.
3. In `opus-rest-4m-runde3.md` §2 (Prüfpunkt 6, Bemerkung zu Antigravitys Schritt 3) ist Opus' Kritik am fehlenden Faktor 2 in der polaren Identität unzutreffend; die Identität gilt direkt ohne Faktor 2 in jeder Charakteristik (einschließlich Charakteristik 2). Auf `WZ` und §3 hat dies keinen Einfluss.
4. In `opus-rest-4m-runde3.md` §3.1 (Prüfpunkt 6, `BT`) sollte „mindestens eins von beiden“ statt „genau eins von beiden“ stehen, und in §3.3 wird $e \le 1$ für $\gamma = 1, \dim S = 2$ direkt aus `opus-rest-4m-m9.md` zitiert, obwohl dort in §5.5 Punkt 3 nur $B_z \subseteq J_0$ steht; die Folgerung $e \le 1$ ergibt sich jedoch sofort in einer Zeile aus $B_z \subseteq J_0$ und `(CT)` (§2.3).

| Prüfpunkt | Gegenstand | Urteil | Erste Lücke |
|---|---|---|---|
| 1 | `opus-rest-4m-m9.md` §2: **HH9** und `(CT)` | **trägt** | keine |
| 2 | `opus-rest-4m-m9.md` §3: **GL** | **trägt** | keine |
| 3 | `opus-rest-4m-m9.md` §4: **KZ** (inkl. $l = 10, d = 19$) | **trägt** | keine (Skalarerweiterung $F \to \overline F$ in §4.7 implizit) |
| 4 | `opus-rest-4m-m9.md` §5.1: **AG9** (sowie Ausschlüsse §§5.2–5.5) | **trägt** | keine |
| 5 | `opus-rest-4m-runde2.md` §§4–5: Einsatz von **SJ** und **PR** | **trägt** | keine (Präzisierung im offenen Fall §5.1 $q = 5$) |
| 6 | `opus-rest-4m-runde3.md` §§2–3: **WZ**, **BT**, Hüllen-PR, Ausschluss $\gamma = 0$ und $\gamma = 1, \dim S = 2$ | **trägt** | keine (Faktor-2-Bemerkung in §2 unzutreffend; Formulierung in §3.1; 1-Zeilen-Brücke $B_z \subseteq J_0 \implies e \le 1$ in §3.3) |

Aus den geschlossenen Zuständen folgen weiterhin weder $R_K(\langle 4,2,9\rangle) \ge 57$ noch $R_K(\langle 4,2,8\rangle) \ge 51$.

---

## 1. Prüfpunkt 1: `opus-rest-4m-m9.md` §2 — **HH9** und Container `(CT)`

**Urteil: trägt.** Erste Lücke: keine.

### 1.1 Hülle $R^+$ (§1.3)
Die Definition von $R^+$ als kleinstem über $k$ definierten Unterraum von $X_k^* \otimes Y_k^*$ mit $R_z \subseteq R^+ \otimes_k F$ ist wohldefiniert. Weil die Originalzeilen $r_t(z) = a_t(z) \otimes b_t(z) = (A_t \otimes B_t) + z(A_t \otimes J_t + C_t \otimes B_t) + z^2(C_t \otimes J_t)$ den Raum $R_z$ über $F = k(z)$ aufspannen und ein konstantes Funktional $\phi \in (X_k^* \otimes Y_k^*)^*$ genau dann auf $r_t(z)$ identisch verschwindet, wenn es alle drei $z$-Koeffizienten annulliert, stimmt $R^+$ exakt mit dem $k$-Spann aller Koeffizienten $A_t \otimes B_t$, $A_t \otimes J_t + C_t \otimes B_t$ und $C_t \otimes J_t$ überein. Mit $e = \dim_k R^+ - \dim_F R_z$ gilt $\mathcal L^+ = (R^+)^\perp \subseteq \ker M$ und $\dim_F(\ker M / \mathcal L^+) = e$.

### 1.2 Teil 1: $\rho \le \rho^+ \le \rho + e$ (`HR`)
Die kanonische Surjektion $P^+ = (X \otimes Y)/\mathcal L^+ \to \bar P = (X \otimes Y)/\ker M$ hat den Kern $K = \ker M / \mathcal L^+$ der Dimension $e$. Für jedes $v \ne 0$ hat $p(v, Y)$ nach SN Dimension 9, und da $p^+(v, Y)$ surjektiv darauf abbildet und höchstens Dimension $\dim Y = 9$ hat, gilt $\dim p^+(v, Y) = 9$ und $K \cap p^+(v, Y) = 0$. Der induzierte Quotient $\bar \pi : P^+/p^+(v, Y) \to \bar P/p(v, Y)$ hat somit den Kern $\bar K \cong K$ der Dimension $e$. Aus $F_x^v = \bar \pi \circ F_x^{+,v}$ folgt punktweise für jedes Paar $(v, x)$ mit $v \ne 0$:
$$\operatorname{rk} F_x^v = \operatorname{rk} F_x^{+,v} - \dim(\operatorname{im} F_x^{+,v} \cap \bar K).$$
Da beide generischen Paarränge $\rho$ und $\rho^+$ auf nichtleeren Zariski-offenen Teilmengen von $X_k \times X_k$ angenommen werden ($k$ ist unendlich), ist ihr Schnitt nichtleer, und Auswertung auf einem gemeinsamen generischen Paar $(v, x)$ liefert $\rho \le \rho^+ \le \rho + e$.

### 1.3 Teil 2: $\rho^+ \ge 7$
`HROOT` (A8-2 §5.1) benutzt nur $W(CB) = I$, die Konstanz von $R^+$ und das Kürzen skalarer Faktoren an statischen Zeilen; die Dimension $m = 9$ geht darin nicht ein. Sind keine aktiven Zeilen vorhanden, ist $\mathcal L^+ = 0$ und $\rho^+ = 9 \ge 7$. Andernfalls liefert ein generischer konstanter Anker $v \in X_k$ (mit $C_t(v) \ne 0$ für alle aktiven $t$, $a_t(v) \ne 0$ für alle $t$, generischem $\rho^+$ und generischem $s = \dim D(v)$; endlicher Schnitt nichtleerer Zariski-offener Mengen in $X_k$) die Wurzeldaten $p_t \otimes d_t \in R^+$ mit $p_t(v) = 0$ und $(X \otimes Y)^* = R^+ + X^* \otimes J$, wobei $J = \operatorname{span}_k\{d_t : t \text{ aktiv}\}$, $d = \dim J$, $T = J^\perp$ ($\dim T = 9 - d$). Daher ist $p^+|_{X \otimes T}$ injektiv.

Für generisches $x \in X_k$ (insbesondere $p_t(x) \ne 0$ für alle aktiven $t$ und $\operatorname{rk} F_x^{+,v} = \rho^+$) folgt aus $x \otimes y - v \otimes y' \in \mathcal L^+$ durch Anwenden von $p_t \otimes d_t$ sofort $p_t(x) d_t(y) = 0$, also $N_x^+ \subseteq T$. Mit $\dim N_x^+ = 9 - \rho^+$ folgt $d \le \rho^+$. Für eine Basis $v, x_1, x_2, x_3$ von $X_k$ aus solchen generischen $x_i$ liegt $v \otimes T \oplus \bigoplus_{i=1}^3 x_i \otimes N_{x_i}^+$ in $K_T := \{\xi \in X_k \otimes T : p^+(\xi) \in p^+(v, Y_k)\}$. Injektivität von $p^+|_{X \otimes T}$ gibt $\dim K_T \le \dim p^+(v, Y_k) = 9$, also
$$(9 - d) + 3(9 - \rho^+) \le 9 \implies 27 \le d + 3\rho^+ \le 4\rho^+ \implies \rho^+ \ge 7.$$

### 1.4 Teil 3: Gleichheitsfall $\rho^+ = 7$ und Übertragung in die echte Auswertung
Sei $\rho^+ = 7$. Dann ist $27 \le d + 21$, also $d \in \{6, 7\}$.
- Bei $d = 7$ ist $\dim T = 2 = \dim N_x^+$, also $N_x^+ = T$ für jedes generische $x$.
- Bei $d = 6$ ist $\dim T = 3$ und $(9 - 6) + 3(9 - 7) = 9 = \dim K_T$, sodass $K_T = v \otimes T \oplus \bigoplus_{i=1}^3 x_i \otimes N_{x_i}^+$. Für jedes $x = \alpha_0 v + \sum_{i=1}^3 \alpha_i x_i$ in der nichtleeren offenen (daher $X_k$ aufspannenden) Menge mit $\alpha_1 \alpha_2 \alpha_3 \ne 0$ und $p_t(x) \ne 0$ für alle aktiven $t$ liegt jedes $y \in N_x^+$ in $T$, somit $x \otimes y \in K_T$. Komponentenvergleich liefert $\alpha_i y \in N_{x_i}^+$, also $N_x^+ \subseteq N_{x_1}^+$. Wegen $\dim N_x^+ = 9 - \operatorname{rk} F_x^{+,v} \ge 2 = \dim N_{x_1}^+$ folgt $N_x^+ = N_{x_1}^+$.

In beiden Fällen gibt es einen konstanten zweidimensionalen Unterraum $N \subseteq T$ mit $p^+(x, N) \subseteq p^+(v, Y_k)$ auf einer $X_k$ aufspannenden Menge, nach Linearität also für alle $x \in X$. Wegen $\dim D^+(v) \le \dim N_{x_1}^+ = 2$ gilt $D^+(v) = N \subseteq T$, konstant der Dimension 2. Da $p^+$, $v$ und $D^+(v)$ über $k$ definiert sind und $p^+(v, -)$ nach SN bijektiv ist, ist die Hüllenrückkehr $E^+ : X \otimes D^+(v) \to Y$ eindeutig und konstant. Aus $E^+(\xi) = 0$ für $\xi \in X \otimes D^+(v)$ folgt $p^+(\xi) = p^+(v, E^+(\xi)) = 0$; wegen $D^+(v) \subseteq T$ und der Injektivität von $p^+|_{X \otimes T}$ (`HROOT`) ist $\xi = 0$.

Übertragung in die echte Auswertung: Wegen $\mathcal L^+ \subseteq \ker M$ gilt $\pi \circ p^+ = p$. Aus $p^+(x, y) = p^+(v, E^+_y x)$ folgt $p(x, y) = p(v, E^+_y x)$ für alle $x \in X$ und $y \in D^+(v)$. Damit gilt $D^+(v) \subseteq D(v)$, und nach Eindeutigkeit der echten Rückkehr (SN) stimmt $E^v$ auf $D^+(v)$ mit dem konstanten $E^+$ überein. Da $v$ generisch gewählt wurde, gilt $s = \dim D(v) \ge 2$, und bei $s = 2$ folgt $D(v) = D^+(v)$ konstant.

### 1.5 Container `(CT)` (§2.3)
Gilt $G_z \subseteq \mathfrak G$ für einen konstanten Raum $\mathfrak G \subseteq S_Z \otimes Y^*$, so enthält der konstante Raum $R^c + \mathfrak G$ den Raum $R_z = R^c + G_z$, also $R^+ \subseteq R^c + \mathfrak G$. Wegen $R^c \cap G_z \subseteq R^c \cap \mathfrak G \subseteq R^c \cap (S_Z \otimes Y^*) = G^c = R^c \cap G_z$ stimmen beide Schnitte überein, also
$$e = \dim R^+ - \dim R_z \le \dim(R^c + \mathfrak G) - \dim(R^c + G_z) = \dim \mathfrak G - \dim G_z = \dim \mathfrak G - g.$$
Alles trägt ohne Einschränkung, charakteristikfrei.

---

## 2. Prüfpunkt 2: `opus-rest-4m-m9.md` §3 — **GL**

**Urteil: trägt.** Erste Lücke: keine.

1. **Generisches konstantes Paar:** Die Bedingungen $\operatorname{rk}_F F_x^v = \rho$ und $\operatorname{rk}_k F_x^{+,v} = \rho^+$ sind auf $X_k \times X_k$ nichtleere Zariski-offene Bedingungen (die erste als Vereinigung der Nichtverschwindensorte der $z$-Koeffizienten der entsprechenden $(9+\rho)$-Minoren über $k(z)$). Ihr Schnitt $U \subseteq X_k \times X_k$ ist nichtleer, offen und besteht aus linear unabhängigen Paaren (wegen $\rho \ge 1$).
2. **Einschluss und Dualisierung:** Für $(v, x) \in U$ mit $\Pi = \operatorname{span}(v, x)$ erzwingt $\rho^+ = \rho + e$ in `(HR)` die Gleichheit $\dim(\operatorname{im} F_x^{+,v} \cap \bar K) = e = \dim \bar K$, also $\bar K \subseteq \operatorname{im} F_x^{+,v}$. Zurückziehen nach $P^+$ ergibt $K \subseteq p^+(\Pi, Y)$ (denn $p^+(v, Y) \subseteq p^+(\Pi, Y)$), und Zurückziehen nach $X \otimes Y$ ergibt $\ker M \subseteq \mathcal L^+ + (\Pi \otimes Y)$. Dualisieren in $(X \otimes Y)^* = X^* \otimes Y^*$ liefert
   $$(R^+ \otimes_k F) \cap (\Pi^\perp \otimes Y^*) = (\mathcal L^+ + (\Pi \otimes Y))^\perp \subseteq (\ker M)^\perp = R_z.$$
   Da $\Pi$ und $R^+$ über $k$ definiert sind, ist die linke Seite die Skalarerweiterung des $k$-Raums $R^+_k \cap (\Pi_k^\perp \otimes Y_k^*)$. Nach Maximalität von $R^c$ folgt $R^+_k \cap (\Pi_k^\perp \otimes Y_k^*) \subseteq R^c$, wegen $R^c \subseteq R^+_k$ also Gleichheit $R^+_k \cap (\Pi_k^\perp \otimes Y_k^*) = R^c \cap (\Pi_k^\perp \otimes Y_k^*)$.
3. **Dimension:** Der Kern der Restriktion $R^+_k \to (\Pi_k \otimes Y_k)^*$ ist $R^+_k \cap (\Pi_k^\perp \otimes Y_k^*)$, und ihr Bild ist kanonisch dual zu $p^+(\Pi_k, Y_k)$, das die Dimension $9 + \rho^+$ hat. Mit $\dim R^+_k = 9 + l + e$ und $\rho^+ = \rho + e$ ergibt sich
   $$\dim_k\big(R^c \cap (\Pi_k^\perp \otimes Y_k^*)\big) = (9 + l + e) - (9 + \rho^+) = l - \rho.$$
4. **Halbstetigkeit auf $\operatorname{Gr}(2, k^4)$:** In jeder Standardkarte von $\operatorname{Gr}(2, k^4)$ hat die Matrix der Restriktion $R^c \to (\Pi \otimes Y_k)^*$ Einträge, die linear in den Kartenkoordinaten sind. Die Bedingung $\dim(R^c \cap (\Pi^\perp \otimes Y_k^*)) \ge l - \rho$ ist äquivalent zu $\operatorname{rk}(R^c \to (\Pi \otimes Y_k)^*) \le \dim R^c - (l - \rho)$ und wird durch das Verschwinden der entsprechenden Minoren definiert, ist also Zariski-abgeschlossen (in jeder Charakteristik). Das Bild von $U$ unter der stetigen, surjektiven (und sogar offenen) Projektion $(v, x) \mapsto \operatorname{span}(v, x)$ auf die irreduzible Grassmann-Varietät $\operatorname{Gr}(2, k^4)$ ist dicht. Daher gilt die Ungleichung für jedes konstante $\Pi_0 \in \operatorname{Gr}(2, k^4)$.
5. **Folgerung:** Bei $q = \rho$ ist $\dim G_z = l - \rho$. Aus $\rho^+ = \rho + e$ folgt mit $\Pi_0 = Z$ sofort $\dim G^c \ge l - \rho = \dim G_z$, also $G^c = G_z$ und $R_z = R^c + G_z$ konstant, Widerspruch.

Alles trägt vollständig und charakteristikfrei.

---

## 3. Prüfpunkt 3: `opus-rest-4m-m9.md` §4 — **KZ**

**Urteil: trägt.** Erste Lücke: keine (kleine Darstellungsnotiz: in §4.7 wird implizit von $F$ nach $\overline F$ erweitert, wie in §4.3 vorbereitet).

### 3.1 Vorbereitung, Kommutationsbilanz `(BIL)` und §4.3 (§§4.2–4.3)
- `FR-konstant` liefert die Injektivität von $E : X \otimes C \to Y$, also $\dim Y_* = 8$. Wegen $a_t(x_0) \ne 0$ für alle $t$ ist $Q_D : V_2 = \operatorname{Sym}^2 X \otimes C \to \bar P$ wohldefiniert und symmetrisch (auch in Charakteristik 2 über die Monombasis $e_i^2, e_i e_j$).
- Wegen $Y = Y_* \oplus F y_e$ ist $U_e : X \to \bar P / P_D$ surjektiv, also $e_0 = 9 + l - d \le 4$.
- `CDIM` gibt $\dim \mathscr C = 27 + h = 32 + l$ (unabhängig von Konstanz von $R_z$).
- Die Exaktheit von $\Lambda^2 X \otimes S_1 \to X \otimes S_2 \xrightarrow{\Theta} S_3 \to 0$ gilt über $\mathbb Z$, also in jeder Charakteristik einschließlich Charakteristik 2; damit ist $\dim \ker \Theta = 80 - 40 = 40$, $\mathscr C_* = (1 \otimes Q_D)(\ker \Theta)$ und $\dim \mathscr C_* = 40 - \mathrm{syz}$ mit $\mathrm{syz} = \dim(\ker \Theta \cap (X \otimes K_Q))$.
- Für $\pi : X \otimes \bar P \to X \otimes (\bar P / P_D)$ verschwindet $\pi$ auf $Y_*$, und die äußere Abbildung $\Phi : \Lambda^2 X \to X \otimes (\bar P / P_D)$, $x \wedge x' \mapsto x \otimes U_e(x') - x' \otimes U_e(x)$, ist auch in Charakteristik 2 wohldefiniert. In einer an $\ker U_e$ angepassten Basis von $X$ liest man unmittelbar $\ker \Phi = \Lambda^2(\ker U_e)$ ab (unabhängig verifiziert über $\mathbb F_2, \mathbb F_3, \mathbb F_5$), also $r(e_0) = 6 - \binom{4 - e_0}{2} \in \{0, 3, 5, 6, 6\}$ für $e_0 = 0, \dots, 4$.
- Da $\mathscr C_* \subseteq \mathscr C \cap \ker \pi$, folgt $40 - \mathrm{syz} \le 32 + l - r(e_0)$ `(BIL)`.
- In §4.3 folgen (a), (b) unmittelbar aus SN und der Injektivität von $E$ (beide stabil unter Skalarerweiterung $F \to \overline F$); (c) folgt aus der Faktorialität von $\operatorname{Sym}^\bullet X$: eine lineare Syzygie vom Rang $\le 2$ reduziert sich auf $\ell_1 Q_1 + \ell_2 Q_2 = 0$ mit unabhängigen (also teilerfremden) $\ell_1, \ell_2$, was $Q_2 = \ell_1 L$ gegen (a) erzwingt. Bei $\dim K_Q \le 2$ hat jede nichttriviale Syzygie Rang $\le 2$, also $\mathrm{syz} = 0$.

### 3.2 Scheibeninjektivität (§4.4)
Die Behauptung $K_Q \cap V' = 0$ für $V' = (Z \cdot X) \otimes C$ ($\dim V' = 7 \cdot 2 = 14$) trägt sauber:
- Wähle eine konstante Basis $e_1, e_2 \in Z_k$, $e_3, e_4$ von $X_k$ und den konstanten Lift $\lambda : V_{2,k} \to X_k \otimes Y_k$, $\lambda(e_i e_j \otimes c) = e_i \otimes E_c e_j$ ($i \le j$). Dann gilt $Q_D = p \circ \lambda_F$.
- Jedes Basis-Monom von $V'_k$ hat $i \in \{1, 2\}$, also $\lambda(V'_k) \subseteq Z_k \otimes Y_k$.
- Aus CS-Z folgt $R_z = R^c + G_z \subseteq R^c + (Z_k^\perp \otimes Y_k^*) \otimes_k F$, also $R^+ \subseteq R^c + (Z_k^\perp \otimes Y_k^*)$.
- Jede Form in $Z_k^\perp \otimes Y_k^*$ verschwindet auf $\lambda(V'_k) \subseteq Z_k \otimes Y_k$. Daher stimmen die Bilder von $R^+$ und $R^c$ unter der Restriktion $r \mapsto r \circ \lambda|_{V'_k}$ nach $(V'_k)^*$ überein.
- `Q20-hull` (A9-2 §5.3, dessen Voraussetzungen $a_t(x_0) \ne 0$ für alle $t$, $C \subseteq D(x_0)$ konstant zweidimensional und $E$ konstant genau die von §4.1 sind) besagt, dass $V_{2,k} \to (R^+)^*$ injektiv ist. Also ist auch $V'_k \to (R^+)^*$ injektiv, dual $R^+ \to (V'_k)^*$ surjektiv, somit $R^c \to (V'_k)^*$ surjektiv über $k$.
- Skalarerweiterung nach $F$ erhält die Surjektivität: $R^c \otimes_k F \to (V')^*$ ist surjektiv, erst recht $R_z \to (V')^*$. Dualisieren über $F$ ergibt die Injektivität von $Q_D|_{V'} : V' \to R_z^* = \bar P$, d. h. $K_Q \cap V' = 0$.
- Folglich ist $K_Q \to \bar K \subseteq V_2/V' \cong \operatorname{Sym}^2(X/Z) \otimes C$ ein Isomorphismus.

### 3.3 Syzygienschranke und Bilanz (§§4.5–4.6)
Die Projektion $\rho : X \otimes K_Q \to (X/Z) \otimes \bar K$ bildet $\ker \Theta \cap (X \otimes K_Q)$ in $\ker \bar \Theta$ ab. Weil $K_Q \xrightarrow{\sim} \bar K$ ein Isomorphismus ist, ist $\ker \rho = Z \otimes K_Q$. Jedes Element von $Z \otimes K_Q$ hat wegen $\dim Z = 2$ Tensorrang $\le 2$, sodass $\ker \rho \cap \ker \Theta = 0$ nach §4.3(c). Daher gilt $\mathrm{syz} \le \dim \ker \bar \Theta$.

In zwei Variablen $u_1, u_2$ (Basis von $X/Z$) ist $\dim \ker \bar \Theta = 2k - \dim(u_1 \bar K + u_2 \bar K) = \dim(u_1 \bar K \cap u_2 \bar K)$. Aus $u_1 \bar Q_1 = u_2 \bar Q_2$ in dem freien $F[u_1, u_2]$-Modul $\operatorname{Sym}^\bullet(X/Z) \otimes C$ folgt wegen Teilerfremdheit $\bar Q_1 = u_2 L$, $\bar Q_2 = u_1 L$, also $\dim \ker \bar \Theta = \dim \Lambda =: \lambda$ mit $\Lambda = \{L \in (X/Z) \otimes C : u_1 L, u_2 L \in \bar K\}$. Wegen $u_1 \Lambda + u_2 \Lambda \subseteq \bar K$ folgt $2\lambda - \mu \le k$ mit $\mu = \dim(u_1 \Lambda \cap u_2 \Lambda) = \dim\{c \in C : u_1 c, u_2 c \in \Lambda\} \le 2$. Bei $\mu = 2$ wäre $\Lambda = (X/Z) \otimes C$ und $\bar K = \operatorname{Sym}^2(X/Z) \otimes C$, also $k = 6$. Für $k \in \{3, 4, 5\}$ ist daher $\mu \le 1$, somit $2\lambda - 1 \le k$, was $\lambda \le 2$ für $k = 3, 4$ und $\lambda \le 3$ für $k = 5$ ergibt. Dieser Beweis ist rein algebraisch, charakteristikfrei und unabhängig von der Rechenkontrolle in §6 (deren Werte über $\mathbb F_2$ ich zur Plausibilitätsprüfung ebenfalls nachgerechnet habe).

Die Tabelle in §4.6 ist rechnerisch korrekt: Wegen $e_0 \le 4$ gilt $d \ge 5 + l$ (also $k = 20 - d \le 4$ bei $l = 11$ und $k \le 5$ bei $l = 10$). Jeder Eintrag mit $k \ge 2$ widerspricht `(BIL)` zusammen mit §4.3(c) bzw. §4.5. Die Fälle $l = 11, d \in \{19, 20\}$ fallen nach A9-2 §7.2 (beide brauchen keine Stabilität $\gamma = 0$; bei $d = 19$ ist $\dim \ker U_e = 3$). Es bleibt nur $l = 10, d = 19$.

### 3.4 Der Fall $l = 10, d = 19$ (§4.7)
Nach Skalarerweiterung von $F$ auf $\overline F$ (vgl. §4.3):
- **Dimensionsformel:** Mit $\mathscr C = (1 \otimes Q_D)(W)$, $W = \ker \Theta + \operatorname{im} \tilde \Phi$, $\ker(1 \otimes Q_D) = X \otimes K_Q$ ($\dim 4$) und $\ker \Theta \subseteq W$ gilt
  $$\dim \mathscr C = \dim(W + X \otimes K_Q) - 4 = \dim \ker \Theta + \dim \Theta(W + X \otimes K_Q) - 4 = 40 + \dim(\Psi(\Lambda^2 X) + X Q_0) - 4 = 40 + \dim(\Psi(\Lambda^2 X) \bmod X Q_0).$$
  Aus $\dim \mathscr C = 42$ folgt $\dim K_\Lambda = 6 - 2 = 4$ für $K_\Lambda = \Psi^{-1}(X Q_0)$. Da $Q_0 \ne 0$, ist $\ell(\omega) \in X$ mit $\Psi(\omega) = \ell(\omega) Q_0$ eindeutig.
- **Schritt 1:** Für zerlegbares $0 \ne \omega = x \wedge x' \in K_\Lambda$ sind $x, x'$ unabhängig. Liegt $\ell(\omega) = \alpha x + \beta x' \in \operatorname{span}(x, x')$, ergibt $x(\tilde Q(x') - \alpha Q_0) = x'(\tilde Q(x) + \beta Q_0)$ durch Kürzen $\tilde Q(x) + \beta Q_0 = x L$, gegen §4.3(b). Andernfalls ist $\ell(\omega)$ modulo dem Primideal $(x, x')$ kein Nullteiler, sodass $\ell(\omega) Q_0 \in (x, x')$ komponentenweise $Q_0 \in (x, x')$ erzwingt.
- **Schritt 2 (Pfaff-Form, einschließlich Charakteristik 2):** Die quadratische Form $\operatorname{Pf}(\omega) = p_{12} p_{34} - p_{13} p_{24} + p_{14} p_{23}$ auf $\Lambda^2(\overline F^4)$ charakterisiert in jeder Charakteristik die zerlegbaren Bivektoren (bei $p_{12} = 1$ gilt $\omega = (e_1 - p_{23} e_3 - p_{24} e_4) \wedge (e_2 + p_{13} e_3 + p_{14} e_4) + \operatorname{Pf}(\omega) e_3 \wedge e_4$). Ihre Polarform $B(\omega, \omega') = \operatorname{Pf}(\omega + \omega') - \operatorname{Pf}(\omega) - \operatorname{Pf}(\omega')$ erfüllt über $\mathbb Z$ exakt $\omega \wedge \omega' = B(\omega, \omega')\, e_1 \wedge e_2 \wedge e_3 \wedge e_4$ (und in jeder Charakteristik $B(\omega, \omega) = 2\operatorname{Pf}(\omega)$). Auf dem 4-dimensionalen Raum $K_\Lambda$ über dem algebraisch abgeschlossenen Körper $\overline F$ existiert eine isotrope Gerade $\overline F v_1$ ($\operatorname{Pf}(v_1) = 0$); ihr Polar-Orthogonalraum $v_1^\perp = \{w \in K_\Lambda : B(v_1, w) = 0\}$ hat Dimension $\ge 3$ und enthält $v_1$ (auch in Charakteristik 2, denn $B(v_1, v_1) = 0$). Ein zu $\overline F v_1$ komplementärer Unterraum in $v_1^\perp$ hat Dimension $\ge 2$, enthält also eine 2-Ebene $W$ mit $v_1 \notin W$, auf der $\operatorname{Pf}|_W$ eine nichttriviale Nullstelle $v_2$ besitzt. Für alle $\alpha, \beta \in \overline F$ gilt $\operatorname{Pf}(\alpha v_1 + \beta v_2) = \alpha^2 \operatorname{Pf}(v_1) + \alpha \beta B(v_1, v_2) + \beta^2 \operatorname{Pf}(v_2) = 0$ — gültig für jede quadratische Form auf $\overline F^4$, auch entartet und auch in Charakteristik 2. Zwei unabhängige zerlegbare $a \wedge b, c \wedge d$ mit zerlegbarer Summe erfüllen $0 = B(a \wedge b, c \wedge d) = \det(a, b, c, d)$, sodass sich die beiden verschiedenen Ebenen $\operatorname{span}(a, b)$ und $\operatorname{span}(c, d)$ in einer eindeutigen Geraden $\overline F x_0$ schneiden. Somit gilt $\operatorname{span}(v_1, v_2) = x_0 \wedge U$ mit $\dim U = 2$, $x_0 \notin U$.
- **Schritt 3:** Nach Schritt 1 gilt $Q_0 \in (x_0, u)$ für alle $u \in U \setminus \{0\}$. Modulo $x_0$ ist jede Komponente von $Q_0$ eine quadratische Form in $\operatorname{Sym}^2(X_{\overline F}/\overline F x_0)$, die durch alle $\bar u \in \bar U \setminus \{0\}$ (insbesondere durch mehr als zwei paarweise nicht proportionale Linearformen) teilbar ist, also null. Folglich $Q_0 = x_0 L_0$, gegen §4.3(a).

**KZ** trägt vollständig und charakteristikfrei.

---

## 4. Prüfpunkt 4: `opus-rest-4m-m9.md` §5.1 — **AG9** (sowie Ausschlüsse §§5.2–5.5)

**Urteil: trägt.** Erste Lücke: keine.

### 4.1 Prüfung von **AG9** (§5.1)
Die Übertragung von `chatgpt-4210-schlupf-eins.md` §3.3 von $m = 10$ auf $m = 9$ ist in jedem Schritt zulässig:
1. Aus $\gamma = 1$ (beide Dualräume $D^\vee, H^\vee$ nicht stabil) und $\dim S = 1$ liefert 4210 Schlupf eins §3.1 (dimensionsunabhängig in $m$) für $V = S^\perp$ ($\dim V = 3$), dass $R_V = R_z|_{V \otimes Y} = R^c|_{V \otimes Y}$ konstant ist und $\dim(R_z \cap (S \otimes Y^*)) \ge \dim H_I^\vee \ge 2$. Mit $\dim R_z = 9 + l$ folgt $l_V = \dim R_V - 9 \le l - 2 \le 8$ (hier geht $l \le 10$ ein) und $\dim \mathcal L_V = 18 - l_V \ge 10 > 0$.
2. Das Lemma zur konstanten Scheibe (4210 Schlupf eins §2.1) überträgt sich wörtlich auf $m = 9, n' = 3$: Identisch auf $V$ verschwindende Zeilen tragen zu $W(CB)$ auf $\mathcal L_V \subseteq V \otimes Y$ nichts bei. Wegen $n' = 3 \ge 3$ und $\dim \mathcal L_V \ge 10 > 0$ ist die Ungleichung strikt:
   $$10 \le 18 - l_V < 2 d_V \le 2(\rho_V - \delta_V).$$
3. Auf $V$ ($\dim V = 3$) gibt es zwei Sterne $f_1, f_2$ auf $Y/D_V(v)$ ($\dim = k_V = 9 - s_V$) mit $\ker f_1 \cap \ker f_2 = 0$. Wegen der Maximalrang-Blockform ($D_2' = 0$) landet $f_2(\ker f_1)$ in $\operatorname{im} f_1$, und da $f_2|_{\ker f_1}$ injektiv ist, gilt exakt $\delta_V = \dim(\ker f_1) = k_V - \rho_V = j_V$.
4. Einsetzen gibt $10 < 2(2\rho_V - k_V)$, also $2\rho_V - k_V \ge 6$. Andererseits gilt $k_V \ge \rho_V$ und $\rho_V \le \rho = 6$, also $2\rho_V - k_V \le 6$. Folglich gelten die Gleichheiten $\rho_V = k_V = 6$, $j_V = 0$ und $s_V = 3$.
5. Für generische $v, v' \in V$ hat $F_{v'}^v$ daher den Kern $D_V(v)$ (Dimension $9 - 6 = 3$). Da $R_z \cap (S \otimes Y^*)$ auf $V \otimes Y$ verschwindet, liegt es in $\ker T_{v'}$. Anwendung von `VAR` mit Schlupf $\rho - \rho_V = 0$ ergibt $r(x, D_V(v)) = 0$ für alle $r \in R_z \cap (S \otimes Y^*)$, alle $x \in X$ und jedes generische $v \in V$.
6. Der Scheibentransport $D_V(w) = E^V_w(D_V(v))$ für generische konstante $v, w \in V_k$ trägt auch bei möglichen auf $V$ verschwindenden Originalzeilen (dort ist $a_t(x) = a_t(w) = 0$; auf den übrigen gilt $a_t(v) \ne 0$). Mit `FR-V` ist $E^V : V \otimes D_V(v) \to Y$ injektiv, und drei unabhängige generische $w_1, w_2, w_3 \in V_k$ spannen $E^V(V \otimes D_V(v))$ der Dimension $3 \cdot 3 = 9$, also ganz $Y$, auf. Somit gilt $r = 0$, im Widerspruch zu $\dim(R_z \cap (S \otimes Y^*)) \ge 2$.

### 4.2 Prüfung der übrigen Ausschlüsse in `opus-rest-4m-m9.md` (§§5.2–5.5)
- **§5.2: `(6,11,16,1,1)` und `(6,11,16,1,2)`, $q = 6$:** `VZ` gibt $G_z \subseteq S_Z \otimes J_0$ ($\dim 6$, $g = 5$), `(CT)` gibt $e = 1$ (Nichtkonstanz aus A9-2 §3.1), `HH9` gibt $\rho^+ = 7$. Damit fällt $s = 1$ an `HH9` Teil 3 ($s \ge 2$) und $s = 2$ an `HH9` Teil 3 + `KZ` ($l = 11$). Zusammen mit A9-2 §6.2 ($q = 5$) fallen beide Profile ganz. **trägt.**
- **§5.3: `(6,10,15,1,s)`, $s \in \{1, 2\}$, $q = 5$:** `G6` gibt $B_z = J(T_z)$ ($\dim 3, g = 5$). Bei $\gamma = 0$ erzwingt $\dim G^c = 4 > 2 = \dim(S_Z \otimes J_0)$ die Konstanz von $T_z$ und $B_z$ (Schnitt über zwei Transzendente); bei $\gamma = 1, \dim S = 2$ liefert `RP` die Konstanz von $B_z$; $\gamma = 1, \dim S = 1$ fällt nach `AG9`. In den ersten beiden Zweigen gibt `(CT)` mit $\mathfrak G = S_Z \otimes B_z$ sofort $e = 1$, `HH9` gibt $\rho^+ = 7$, und `HH9` Teil 3 bzw. `KZ` ($l = 10$, Fall $d = 19$) schließt beide $s$ aus. **trägt.**
- **§5.4: `(6,10,15,1,s)`, $s \in \{1, 2\}$, $q = 6$:** `VZ` gibt $G_z \subseteq S_Z \otimes J_0$ ($\dim 6, g = 4$), `(CT)` gibt $e \in \{1, 2\}$. Bei $\rho^+ = 7$ greifen `HH9` und `KZ`; bei $e = 2, \rho^+ = 8 = \rho + e$ gibt die Folgerung aus `GL` ($q = \rho$) einen Widerspruch zur Nichtkonstanz. Mit §5.3 fallen beide Profile ganz. **trägt.**
- **§5.5: `(7,11,16,0,2)`:** Bei $q = 7, \gamma = 1$ liefert `VZ`/`DC9` konstantes $D(v) = N_v$ ($\dim 2$) mit konstanter Rückkehr; wegen $q = \rho = 7$ und $j = 0$ transportiert `TR` (A9-2 §5.2, unabhängig von $\gamma$) an einen generischen konstanten Anker $x_0$, und `KZ` ($l = 11$) gibt den Widerspruch. **trägt.** Auch die fünf notwendigen Bedingungen für die offenen Zweige $q = 5, 6$ wurden nachgerechnet und tragen (insbesondere in Punkt 3 die Schurkomplement-Untergrenze $\rho_v \ge q + \dim B_x|_{N_v}$, die bei $\gamma = 1, \dim S = 2, q = 6$ wegen $\rho_v \le 6$ sofort $B_z \subseteq J_0$ erzwingt).

---

## 5. Prüfpunkt 5: `opus-rest-4m-runde2.md` §§4–5 — Einsatz von **SJ** und **PR**

**Urteil: trägt.** Erste Lücke: keine.

Die Lemmata `SJ` und `PR` aus §3 sind bereits in `antigravity-rest-4m-m8-rho6.md` §1 nachgerechnet. Die aus `SPEC-t` (1) abgeleiteten $t$-Werte in §2 ($t = 2$ mit $l - \rho = 4 = 2t$ für `(7,11,16,0,2)` und `(6,10,15,1,s)`; $t = 1$ mit $l - \rho = 2 = 2t$ für `(6,8,13,0,2)`; $t = 2$ ohne Gleichheit für `(6,9,14,0,2)`; $t \in \{2, 3\}$ für `(6,10,15,0,2)`) sind alle korrekt.

- **§4 (`(7,11,16,0,2)` bei $m = 9$):**
  - **$q = 5$ (Ausschluss):** $t = 2$, $l - \rho = 4 = 2t$, und nach `SLICE` (A9-2 §3.2) gilt $\dim J_0 = 2 \cdot 5 - 9 = 1$. `SJ` liefert $2 \le 1$, Widerspruch (unabhängig von $\gamma$ und $\dim S$). **$q = 5$ fällt.**
  - **$q = 6$ (Struktur):** $\dim J_0 = 3$; `PR` schließt $X^* \otimes J_0 \subseteq R_z$ wegen $2 \cdot 3 = 6 > 4$ aus. Im Fall (i) ($K_\Pi = K$ für alle generischen $\Pi$) spannen die $\Pi^\perp$ ganz $X^*$ auf (sonst lägen alle generischen $\Pi$ in einer echten Schubert-Untervarietät), also $X^* \otimes K \subseteq R_z$. Mit $H = K^\perp$ gilt $Y_0 \subseteq H$ und $D(v) \subseteq H$ (aus $x \otimes y - v \otimes y' \in \ker M \subseteq X \otimes H$). Gleichheit in `PR` macht $f_x|_H : H/D(v) \to L_H$ bijektiv ($\dim 5$). Die Projektion der Koszul-Abbildung auf $(Y/H)^3 \to ((X/Fv) \otimes (Y/H))^3$ ist in jeder Charakteristik injektiv (Rang 6), sodass $\operatorname{rk} \operatorname{Kos}_H = 16 - 6 = 10$, $\dim \ker \operatorname{Kos}_H = 5$ und $[A_2, A_3] = 0$ auf $H/D(v)$. **trägt.**
- **§5.1 (`(6,8,13,0,2)` bei $m = 8$):**
  - **$q = 4$ (Ausschluss):** $t = 1$, $l - \rho = 2 = 2t$, aber $\dim J_0 = 2 \cdot 4 - 8 = 0$ (A8-2 §3). `SJ` liefert $1 \le 0$, Widerspruch. **$q = 4$ fällt.**
  - **$q = 5$ (Struktur, offen):** *Kleine Präzisierung:* Wenn $K_\Pi = K$ nur als von $\Pi$ unabhängiger $F$-Raum verstanden wird, folgt zunächst $X^* \otimes K \subseteq R_z$; die Konstanz über $k$ (also $X^* \otimes K \subseteq R^c$) ergibt sich dann über $S \otimes K \subseteq G_z \cap (S \otimes J_0) = G^c = S \otimes \beta_S$ (aus `antigravity-rest-4m-m8.md` §4 Nr. 5), also $K = F\beta_S$. Kein Ausschluss betroffen.
- **§5.2 (`(6,9,14,0,2)` bei $m = 8$, nur Struktur):** Wegen $\Pi \cap Z = 0$ ist $\Pi^\perp \otimes K_\Pi \to Z^* \otimes K_\Pi$ ein Isomorphismus, also $\dim(Q \cap (Z^* \otimes K_\Pi)) \ge \dim G_\Pi = 3$. Bei $q = 4$ gilt $\mathcal L_Z = \Lambda^2 Z \otimes D_q$ (Dimension 4, in jeder Charakteristik), sodass $Q = \mathcal L_Z^\perp$ genau die Tensoren mit $\phi_{12} = \phi_{21}$ sind. Die Abbildung $(\kappa_1, \kappa_2) \mapsto \kappa_1(e_2) - \kappa_2(e_1)$ auf $K_\Pi^2$ hat Kern $\ge 3$, also Rang $\le 1$, was $K_\Pi = Z^* \otimes \ell_\Pi$ erzwingt. **trägt.**
- **§5.3 (`(6,10,15,1,0)` und `(6,10,15,1,1)` bei $m = 8$):**
  - **$q = 4$ (Ausschluss):** $t = 2$, $l - \rho = 4 = 2t$, aber $J_0 = 0$. `SJ` liefert $2 \le 0$, Widerspruch (beide $s$, beide $\gamma$, jedes $\dim S$). **$q = 4$ fällt in beiden Profilen.**
  - **$q = 5$ (Struktur):** $\dim J_0 = 2 = t$, also $K_\Pi = J_0$ für jede generische konstante Ebene $\Pi$, somit $X^* \otimes J_0 \subseteq R_z$, und da $J_0$ konstant ist, $X^* \otimes J_0 \subseteq R^c$ und $S_Z \otimes J_0 \subseteq G^c$ (bei $\gamma = 0$ sogar $G^c = S_Z \otimes J_0$ wegen $\dim G^c = 4$). **trägt.**
- **§5.4–§5.5:** Die Feststellung, dass `HH9`/`GL`/`KZ` bei $m = 8$, `(6,10,15,1,s)` ($s \le 1$) keinen Widerspruch liefern, ist korrekt (bei $m = 8$ erzwingt `HH` nur $\rho^+ \ge 6$ mit Zweikern bei $\rho^+ = 6$, was schon $e \ge 1$ ausschließt; `GL` liefert nur $\dim G^c \ge 4$, bereits durch $S_Z \otimes J_0$ erfüllt; `KZ` braucht $s \ge 2$).

---

## 6. Prüfpunkt 6: `opus-rest-4m-runde3.md` §§2–3 — **WZ**, **BT**, Hüllen-PR und Ausschlüsse bei $q = 6$

**Urteil: trägt.** Erste Lücke: keine (mit drei unten genannten Präzisierungs-/Korrekturanmerkungen).

### 6.1 Prüfung von §2 und Zähllemma **WZ** (§2.1)
- **Korrekturanmerkung zu §2, Schritt 3 (Faktor 2):** Opus' Anmerkung in §2 (Zeile 66), aus (B4) folge nur $W(2\dot\mu a(x)a(x')) = -2(x \otimes Ex' + x' \otimes Ex)$ und Antigravitys Fassung ohne Faktor 2 gelte nur in Charakteristik $\ne 2$, ist **unzutreffend**. Direktes Ableiten von $b(E_y x) = \mu_y a(x)$ (bei konstantem $E_y$) liefert $\dot b(E_y x) = \dot\mu_y a(x) + \mu_y \dot a(x)$; Multiplikation mit $a(x')$ und Ersetzen von $\mu_y a(x') = b(E_y x')$ ergibt ohne Symmetrisierung
  $$\dot\mu_y a(x) a(x') = a(x') \dot b(E_y x) - \dot a(x) b(E_y x'),$$
  und Anwenden von $W$ mit (B4) liefert unmittelbar
  $$W(\dot\mu_y a(x) a(x')) = -x' \otimes E_y x - x \otimes E_y x'$$
  ohne Faktor 2 in **jeder** Charakteristik (auch in Charakteristik 2, wo diese Fassung gerade nötig ist, um die Nichtdiagonaleinträge $y_{ij}$ für $i < j$ zu annullieren). Antigravitys Schritt 3 hatte an dieser Stelle also keine Lücke; Opus' Lemma `WZ` und §3 sind von dieser redaktionellen Fehlbemerkung nicht berührt.
- **Zähllemma WZ (§2.1):** Für konstantes $R$ (bzw. $R^+$) und einen generischen konstanten Anker $v$ mit Antigravitys Bedingungen 1 und 2 (für aktive Zeilen $C_t(v) \ne 0$, und verschiedene zweidimensionale linke Pencilebenen $L_t$ haben verschiedene Schnittgeraden $L_t \cap v^\perp$; über unendlichem $k$ stets erfüllbar) haben alle aktiven Zeilen derselben Wurzelgeraden $k p_i$ dieselbe Pencilebene $L_i = k p_i \oplus k \ell_i$. Für jede solche Zeile gilt nach `ROOT` (bzw. `HROOT`) $p_i \otimes d_t \in R$, also $d_t \in F_i := \{\gamma \in Y_k^* : p_i \otimes \gamma \in R\}$, und $g_t = C_t \otimes d_t \bmod R \in (L_i \otimes F_i) \bmod R$. Wegen $p_i \otimes F_i \subseteq R$ und $\ell_i \otimes J' \subseteq X^* \otimes J' \subseteq R$ (mit $J' \subseteq F_i$) faktorisiert die Surjektion $\ell_i \otimes F_i \to (L_i \otimes F_i) \bmod R$ über $F_i / J'$, sodass $\dim((L_i \otimes F_i) \bmod R) \le \dim(F_i / J') = f_{J'}(p_i)$. Summation über die verschiedenen Wurzelgeraden liefert mit $\operatorname{span}\{g_t\} = \mathcal L^*$ (bzw. $(\mathcal L^+)^*$) sofort $\dim \mathcal L \le \sum_i f_{J'}(p_i)$. **WZ trägt vollständig und charakteristikfrei.**

### 6.2 Trägerschluss **BT** (§3.1)
*Formulierungsanmerkung:* Im Wortlaut der Aussage steht „genau eins von beiden“; tatsächlich schließen sich die beiden Alternativen nicht aus (bei $X^* \otimes J_0 \subseteq V$ kann $K_W$ zugleich konstant sein). Richtig heißt es „mindestens eins von beiden“ (bzw. „$X^* \otimes J_0 \subseteq V$, oder $K_W$ ist auf einer dichten Teilmenge konstant mit $X^* \otimes K \subseteq V$“). Der Beweis zeigt exakt diese Disjunktion:

Ist $V' = \sum_{W \in \mathcal W} (W \otimes K_W) \ne X_k^* \otimes J_0$, so existiert $0 \ne T \in (X_k^* \otimes J_0)^* \cong \operatorname{Hom}_k(X_k^*, J_0^*)$ mit $T \perp V'$. Für jedes $W \in \mathcal W$ bedeutet $T \perp W \otimes K_W$ genau $T(W) \subseteq K_W^\perp = k \lambda_W$ (da $\dim J_0 = 3, \dim K_W = 2$), also $\dim T(W) \le 1$. Die Menge $Z_T = \{W \in \operatorname{Gr}(2, X_k^*) : \dim T(W) \le 1\}$ ist Zariski-abgeschlossen (Verschwinden der $2 \times 2$-Minoren). Bei $\operatorname{rk} T \ge 2$ wäre $Z_T$ echt in $\operatorname{Gr}(2, X_k^*)$ (wähle $W$ als Spann zweier Vektoren mit unabhängigen $T$-Bildern), im Widerspruch zur Dichte von $\mathcal W$. Also ist $\operatorname{rk} T = 1$ mit $T(X_k^*) = k \lambda_0$. Auf der nichtleeren offenen Menge $U_T = \{W : W \not\subseteq \ker T\}$ folgt für alle $W \in \mathcal W \cap U_T$ sofort $T(W) = k \lambda_0$, also $K_W = \ker \lambda_0 =: K$. Weil $\operatorname{Gr}(2, X_k^*)$ irreduzibel ist, ist $\mathcal W \cap U_T$ dicht; die Räume $W \in \mathcal W \cap U_T$ spannen ganz $X_k^*$ auf (sonst lägen sie in einer echten abgeschlossenen $\operatorname{Gr}(2, H)$), sodass $X_k^* \otimes K \subseteq V$. **BT trägt vollständig und charakteristikfrei.**

### 6.3 Zerlegung $\mathcal G = \mathcal G_k \cup \mathcal G_b$ und Anwendung (§3.2)
1. **Dichte einer der beiden Mengen:** Die generischen konstanten Ebenen $\Pi$ (mit $\Pi \cap Z = 0$) bilden eine nichtleere Zariski-offene, also dichte Teilmenge $\mathcal G \subseteq \operatorname{Gr}(2, X_k)$. Da $\operatorname{Gr}(2, X_k)$ (über dem unendlichen Körper $k$) im Zariski-Sinne irreduzibel ist, folgt für *jede* Zerlegung $\mathcal G = \mathcal G_k \cup \mathcal G_b$ (ohne Konstruierbarkeitsannahme) aus $\operatorname{Gr}(2, X_k) = \overline{\mathcal G} = \overline{\mathcal G_k} \cup \overline{\mathcal G_b}$ unmittelbar, dass mindestens eine der beiden Mengen $\mathcal G_k, \mathcal G_b$ Zariski-dicht ist.
2. **Hülle eines Tensorprodukts:** Für konstantes $X' \subseteq X_k^*$ und ein $F$-Unterraum $K \subseteq J_0 \otimes_k F$ gilt $\operatorname{Hülle}((X' \otimes_k F) \otimes_F K) = X' \otimes_k \operatorname{Hülle}(K)$. Begründung der nichttrivialen Inklusion ($\supseteq$): Enthält $H \otimes_k F$ (mit $k$-Raum $H$) den Raum $(X' \otimes_k F) \otimes_F K$, so gilt für jeden Basisvektor $\alpha_i$ von $X'$ über $k$ und $H_i := \{\beta \in Y_k^* : \alpha_i \otimes \beta \in H\}$ wegen $(H \otimes_k F) \cap (\alpha_i \otimes Y^*) = \alpha_i \otimes (H_i \otimes_k F)$ sofort $K \subseteq H_i \otimes_k F$, also $\operatorname{Hülle}(K) \subseteq H_i$ und $\alpha_i \otimes \operatorname{Hülle}(K) \subseteq H$.
3. **Zweig $\mathcal G_b$ dicht:** Für jedes $\Pi \in \mathcal G_b$ ist $K_\Pi$ zweidimensional und nicht über $k$ definiert, also $\operatorname{Hülle}(K_\Pi) \subseteq J_0$ echt größer als $\dim 2$, somit $\operatorname{Hülle}(K_\Pi) = J_0$. Aus $\Pi^\perp \otimes K_\Pi \subseteq R_z \subseteq R^+ \otimes_k F$ folgt $\Pi^\perp \otimes_k J_0 \subseteq R^+$. Da $\mathcal G_b$ dicht ist, spannen die $\Pi^\perp$ ($\Pi \in \mathcal G_b$) ganz $X_k^*$ auf, also $X_k^* \otimes_k J_0 \subseteq R^+$.
4. **Zweig $\mathcal G_k$ dicht:** Für jedes $\Pi \in \mathcal G_k$ ist $\Pi^\perp \otimes K_\Pi$ konstant und liegt in $R_z$, also in $R^c$. Anwendung von `BT` auf $V = R^c$ und $\mathcal W = \{\Pi^\perp : \Pi \in \mathcal G_k\}$ (dicht in $\operatorname{Gr}(2, X_k^*)$): Die erste Alternative $X^* \otimes J_0 \subseteq R^c \subseteq R_z$ widerspricht `PR` ($2 \cdot 3 = 6 > 4 = l - \rho$). Also tritt die zweite Alternative ein: $X^* \otimes K \subseteq R^c$ mit konstantem $K \subseteq J_0$, $\dim K = 2$. Wegen $\Pi^\perp \otimes K \subseteq G_\Pi = \Pi^\perp \otimes K_\Pi$ und Dimensionsgleichheit erzwingt dies sogar $K_\Pi = K$ für *alle* $\Pi \in \mathcal G$ — dies ist genau Fall (i) mit konstantem $K$, d. h. Lage (b). Die Fallteilung in Lage (a)/(b) ist damit erschöpfend (auch ein von $\Pi$ unabhängiges, aber in $z$ bewegtes $K$ fällt in $\mathcal G_b$ dicht und damit unter $X^* \otimes J_0 \subseteq R^+$).

### 6.4 Hüllen-PR ($e \ge 3$) und Ausschluss von $\gamma = 0$ sowie $\gamma = 1, \dim S = 2$ (§3.3)
1. **Hüllen-PR:** Für $X^* \otimes J \subseteq R^+$ und $H = J^\perp$ gilt $\mathcal L^+ \subseteq X \otimes H$ und nach SN $\dim p^+(v, Y) = 9$. Mit $L^+ = P^+/p^+(v, Y)$ ($\dim = l^+ = l + e$) und $L^+_H = (p^+(X \otimes H) + p^+(v, Y))/p^+(v, Y)$ gilt kanonisch $L^+/L^+_H \cong (X \otimes Y)/(X \otimes H + v \otimes Y) \cong (X/Fv) \otimes (Y/H)$ (Dimension $3\dim J$), also $\dim L^+_H = l^+ - 3\dim J$. Für generisches $x$ wirkt $F_x^+$ modulo $L^+_H$ als $y \mapsto \bar x \otimes \bar y$ mit Kern genau $H$, sodass $F_x^+(Y) \cap L^+_H = F_x^+(H)$ und $\rho^+ = \dim J + \operatorname{rk}(F_x^+|_H) \le l^+ - 2\dim J$. Für $J = J_0$ ($\dim 3$) und $l = 11$ ergibt sich
   $$\rho^+ \le (11 + e) - 6 = 5 + e.$$
2. **Schranke $e \ge 3$:** Nach `opus-rest-4m-m9.md` §5.5 Punkt 1 (oben unter Prüfpunkt 1 und 3 nachgerechnet) gilt bei `(7,11,16,0,2)` stets $\rho^+ \ge 8$. Zusammen folgt $e \ge 3$.
3. **Ausschluss von $\gamma = 0$:** Im stabilen Zweig gilt $R_z = R^c + F r_*(z)$ mit einer Produktzeile vom Grad $\le 2$ (A9-2 §3.1), also $e \le 2$, im Widerspruch zu $e \ge 3$.
4. **Ausschluss von $\gamma = 1, \dim S = 2$:** *Präzisierung zur Zitierbrücke:* `opus-rest-4m-runde3.md` §1.2 und §3.3 übernehmen „$e \le 1$ bei $\gamma = 1, \dim S = 2$“ direkt aus `opus-rest-4m-m9.md`. Dort steht in §5.5 Punkt 3 explizit nur $B_z \subseteq J_0$ (nachgerechnet in §4.2 oben); mit $g = 11 - 6 = 5$ und $\dim(S_Z \otimes J_0) = 6$ liefert `(CT)` (§2.3) aber unmittelbar in einer Zeile $e \le 6 - 5 = 1$, im Widerspruch zu $e \ge 3$.
5. **Zusatzstruktur für Lage (a) ($\gamma = 1, \dim S = 1$):** Jede konstante Zweierscheibe in $V = S^\perp$ hat Rang $q = 6$ ($q = 5$ fällt nach `SJ`, $q = 7$ nach `TR` + `KZ`), also $\rho_V = 6$. Mit $l_V \le l - 2 = 9$ liefert 4210 Schlupf eins §2.1 ($m = 9, n' = 3$, strikt wegen $18 - l_V \ge 9 > 0$) $9 \le 18 - l_V < 2(12 - k_V)$, also $k_V \in \{6, 7\}$ (und $l_V = 9$ bei $k_V = 7$). Auch diese Zusatzangabe trägt.

---

## 7. Tabelle der nach dieser Lesung geschlossenen Zustände

Alle Angaben gelten relativ zu den als übernommen und gegengelesen gekennzeichneten Eingängen (Normalform, SN, B4, Familie, 4210–4215, Pakete A8 und A9 samt Gegenlesungen) und über jedem Körper (einschließlich Charakteristik 2). Durchgehend gilt $\upsilon = 1, \Delta = 1, \eta_1 = \eta_2 = 0$.

| $m$ | Profil $(\rho,l,h,\delta,s)$ | Neu geschlossene Zustände | Quelle & Hauptwerkzeuge | Verbleibend offen (für dieses Profil) |
|---:|---|---|---|---|
| 9 | `(6,10,15,1,1)` | **alle** ($q \in \{5, 6\}$; $\gamma \in \{0, 1\}$; alle $\dim S$) | `opus-rest-4m-m9.md` §§5.1, 5.3, 5.4 (`G6`, `AG9`, `CT`, `HH9`, `GL`) | keiner (Profil ganz geschlossen) |
| 9 | `(6,10,15,1,2)` | **alle** ($q \in \{5, 6\}$; $\gamma \in \{0, 1\}$; alle $\dim S$) | `opus-rest-4m-m9.md` §§5.1, 5.3, 5.4 (`G6`, `AG9`, `CT`, `HH9`, `GL`, `KZ` $l=10, d=19$) | keiner (Profil ganz geschlossen) |
| 9 | `(6,11,16,1,1)` | **$q = 6$** ($\gamma \in \{0, 1\}$; mit A9-2 §6.2 für $q = 5$ **alle**) | `opus-rest-4m-m9.md` §5.2 (`VZ`, `CT`, `HH9`) | keiner (Profil ganz geschlossen) |
| 9 | `(6,11,16,1,2)` | **$q = 6$** ($\gamma \in \{0, 1\}$; mit A9-2 §6.2 für $q = 5$ **alle**) | `opus-rest-4m-m9.md` §5.2 (`VZ`, `CT`, `HH9`, `KZ` $l=11$) | keiner (Profil ganz geschlossen) |
| 9 | `(7,11,16,0,2)` | **$q = 7$, $\gamma = 1$** (mit A9-2 §7.2 für $\gamma = 0$: ganz $q = 7$) | `opus-rest-4m-m9.md` §5.5 (`VZ`, `DC9`, `TR`, `KZ` $l=11$) | — |
| 9 | `(7,11,16,0,2)` | **$q = 5$** ($\gamma \in \{0, 1\}$, alle $\dim S$) | `opus-rest-4m-runde2.md` §4 (`SPEC-t`, `SJ`) | — |
| 9 | `(7,11,16,0,2)` | **$q = 6$, Teilzweige:** (i) Fall (ii) mit $k$-definierten $K_\Pi$ (beide $\gamma$); (ii) Lage $X^* \otimes J_0 \subseteq R^+$ (insbes. $\mathcal G_b$ dicht) in $\gamma = 0$ und in $\gamma = 1, \dim S = 2$ | `opus-rest-4m-runde3.md` §§3.1–3.3 (`SJ`, `BT`, `PR`, Hüllen-PR, `HH9`+`KZ` $\rho^+ \ge 8$, `CT`) | $q = 6$: Lage (a) ($\gamma = 1, \dim S = 1, X^* \otimes J_0 \subseteq R^+, e \ge 3$) und Lage (b) ($X^* \otimes K \subseteq R^c$, $K \subseteq J_0$ konstant, $\dim K = 2$, $\gamma \in \{0, 1\}$) |
| 8 | `(6,8,13,0,2)` | **$q = 4$** ($\gamma \in \{0, 1\}$, alle $\dim S$) | `opus-rest-4m-runde2.md` §5.1 (`SPEC-t`, `SJ`) | $q = 5, \gamma = 0$ (vgl. `antigravity-rest-4m-m8.md`) |
| 8 | `(6,10,15,1,0)` | **$q = 4$** ($\gamma \in \{0, 1\}$, alle $\dim S$) | `opus-rest-4m-runde2.md` §5.3 (`SPEC-t`, `SJ`) | $q = 5$ (mit $X^* \otimes J_0 \subseteq R^c$) |
| 8 | `(6,10,15,1,1)` | **$q = 4$** ($\gamma \in \{0, 1\}$, alle $\dim S$) | `opus-rest-4m-runde2.md` §5.3 (`SPEC-t`, `SJ`) | $q = 5$ (mit $X^* \otimes J_0 \subseteq R^c$) |

---

## 8. Verbrauch und Offenlegung

- **Rechnen:** Eine kurze unabhängige Python-Kontrolle (unter 10 Sekunden, außerhalb des Repos ausgeführt) zur Plausibilitätsprüfung von $r(e_0)$ über $\mathbb F_2, \mathbb F_3, \mathbb F_5$, der erschöpfenden Syzygienzählung über $\mathbb F_2$ für $k = 2, \dots, 5$, der Pfaff-Polaridentität $\operatorname{Pf}(a \wedge b + c \wedge d) = \det(a, b, c, d)$ über $\mathbb Z$ sowie der `(BIL)`-Tabelle. Alle Urteile beruhen auf den ausgeschriebenen algebraischen Beweisen, nicht auf den Rechenstichproben.
- **Subagenten / Fremdmodelle:** keine.
- **Gelesene Dateien:** `CLAUDE.md`, `erkundung/n2n/auftrag-antigravity-gegenlesung-opus-rest-4m.md`, die drei gegengelesenen Berichte (`opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md`, `opus-rest-4m-runde3.md`) sowie die darin als Eingänge herangezogenen Dateien `chatgpt-4210-schlupf-eins.md`, `chatgpt-4m-paket-a9-2.md`, `chatgpt-4m-paket-a8-2.md`, `opus-gegenlesung-4m-m9.md` (§1–4), `antigravity-rest-4m-m8.md`, `antigravity-rest-4m-m8-konstant.md` und `antigravity-rest-4m-m8-rho6.md` (§1–3).
- **Nicht gelesen:** Keine Dateien mit dem Präfix `begleitchat-`, keine andere Gegenlesung der drei Opus-Berichte (insbesondere nicht `antigravity-gegenlesung-opus-rest-4m.md`), sowie weder `STATUS.md`, `LOG.md` noch `pruefvermerke/`. Keine Prüfurteile aus dem Projektgedächtnis waren eingeblendet.
