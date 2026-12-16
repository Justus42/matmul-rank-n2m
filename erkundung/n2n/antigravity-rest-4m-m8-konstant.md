Außerhalb der Stufen, ungeprüft, kein Status.

# Zweiter Restangriff ⟨4,2,8⟩, Länge 50: konstante Produktdualräume (Antigravity)

## 0. Ergebnisübersicht und Lesestand

**übernommen (GitHub / Repo).** Auftrag: `erkundung/n2n/auftrag-antigravity-rest-4m-m8-konstant.md` auf Zweig `main`. Lesestand ist Commit `6012fc8a24d910fb35499fdb94be3a37ded7d0e6` (Merge pull request #1323 from Justus42/begleitchat-rest-4m-runde2). Das ist der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält.

**übernommen (Eingänge).** Gelesen wurden `CLAUDE.md`, `versuche/` (einschließlich des neuen Eintrags `V-R4M9-schlupf-eins-rho7.md`), `erkundung/n2n/antigravity-rest-4m-m8.md`, `chatgpt-4m-paket-a8-1.md` (§§3–6), `opus-gegenlesung-4m-m8.md` (Prüfpunkte 1–3), `chatgpt-4m-paket-a9-1.md` (§4) und `chatgpt-4210-gesaettigt.md` (§§1–3). Da `antigravity-rest-4m-m8.md` noch nicht gegengelesen ist, werden alle daraus verwendeten Vorarbeiten für Nr. 1 (insbesondere $X^*\otimes \beta_0 \subseteq R_0$, $[A_2, A_3] = 0$ und die 12-dimensionale 3-Scheiben-Quadrikausfüllung) im folgenden Beweis vollständig und eigenständig hergeleitet, sodass das Ergebnis nicht unbesehen an dem ungeprüften ersten Bericht hängt.

**hergeleitet (Hauptergebnis, relativ zu den gegengelesenen Eingängen aus A8-1 und 4210 gesättigt).**
- **Nr. 1** `(7,9,15,0,1)`, $\Delta = 0$: **vollständig ausgeschlossen** über jedem Körper (einschließlich Charakteristik 2). Der neue Hebel koppelt die kommutierenden Sterne $(A_2, A_3)$ auf $H_0/D$ (Dimension 6) und die 3-Scheiben-Quadriken auf $Z_w \otimes H_0$ (Dimension 12) direkt mit den aktiven bewegten Originalzeilen aus `ROOT`: Jede Wurzelgerade $p_t \in v^\perp$ einer aktiven bewegten Zeile liefert einen gemeinsamen Eigenwert von $(A_2, A_3)$ mit eindimensionaler rechter Faser in $R_H$. Da $(A_2, A_3)$ höchstens sechs verschiedene gemeinsame Eigenwerte besitzen, spannen alle aktiven gemischten Klassen höchstens sechs Dimensionen von $\mathcal L^*$ auf — im Widerspruch zu $\dim \mathcal L^* = 15$ ($15 \le 6$).
- **Nr. 2** `(7,10,16,0,1)`, $\Delta = 0$: **bleibt offen.** Wir geben ein explizites algebraisches Konstant-$R$-Modell ($X \subset k[t]_{\le 5}$, $Y = k[t]_{\le 5} \oplus k[t]_{\le 1} y_0$, $\bar P = k[t]_{\le 10} \oplus k[t]_{\le 6} y_0$) an, das SN, Q10, $\rho = 7, l = 10, h = 16, \delta = 0, s = 1, t = 2$ sowie $R = \bigoplus_{\alpha=1}^{18}(p_\alpha \otimes v_\alpha)$ erfüllt. Kein rein auf $R$ operierendes Argument (ohne bewegte Zeilen / `ROOT` / B4) kann Nr. 2 ausschließen. Zwei direkte Ansätze über `SPEC-t` ($t = 2$) bzw. `ROOT`/WEDGE bei $d = 5$ scheiterten und sind gemäß Regel 7 in `versuche/V-R4M8-konstant-nr2.md` abgelegt.

**offen.** Von den beiden konstanten Zuständen bleibt **genau einer offen** (Nr. 2). Alle neuen Herleitungen dieses Berichts sind Prosa ohne unabhängige Gegenlesung und ohne Lean-Formalisierung. Insbesondere wird nicht $R_K(\langle 4,2,8\rangle) \ge 51$ behauptet.

---

## 1. Gemeinsame Grundlagen

**übernommen (A8-1 §§1, 3.1, 4, 5; 4210 gesättigt §§1–3; Opus-Gegenlesung Prüfpunkte 1–3).** Nach Erweiterung des Konstantenkörpers zum algebraischen Abschluss $k$ arbeiten wir über $F = k(z)$ mit $X = F^4$, $Y = F^8$, nulltermfreien linearen Pencils $a_t(z) = A_t + z C_t$, $b_t(z) = B_t + z J_t$ ($t = 1,\dots,50$) und konstanter Ausgabe $W : F^{50} \to X \otimes Y$ mit den vier Brent-Gleichungen (B4): $W(ab) = 0$, $W(\dot a b) = I$, $W(a \dot b) = -I$, $W(\dot a \dot b) = 0$. Bei $\Delta = 0$ ist $R = \mathcal L^\perp \subseteq X^* \otimes Y^*$ konstant (über $k$ definiert), $\dim R = 8 + l$, $\dim \mathcal L = 24 - l$. Die Quotientenabbildung $p : X\otimes Y \to \bar P = (X\otimes Y)/\mathcal L$ erfüllt SN.

In beiden Zuständen gelten $\rho = 7$, $\delta = 0$, $s = 1$, $j = 0$, $h = l + 6$. Der eindimensionale konstante Rückkehrkern $D = k d_0$ hat nach FR eine konstante injektive Rückkehr $E : X \otimes D \to Y$ mit $Y_* = E(X \otimes D)$ ($\dim Y_* = 4$) und nach Q10 (gültig in jeder Charakteristik einschließlich Charakteristik 2) $P_* = p(X \otimes Y_*) \cong \operatorname{Sym}^2 X \otimes D$ ($\dim P_* = 10$). Für generisches konstantes $v \in X_k$ mit $C_t(v) \ne 0$ an allen aktiven Zeilen ($g_t = C_t \otimes B_t \bmod R \ne 0$, beide Pencils bewegt) liefern die Wurzelauswertungen $z_t = -A_t(v)/C_t(v) \in k$, $p_t = a_t(z_t) \in v^\perp \setminus \{0\}$, $d_t = b_t(z_t) \in Y_k^* \setminus \{0\}$ die Relationen
$$p_t \otimes d_t \in R,\qquad g_t = C_t \otimes d_t \bmod R \ne 0,\qquad \operatorname{span}\{g_t : t \text{ aktiv}\} = \mathcal L^*.\tag{ROOT}$$

---

## 2. Zustand Nr. 1: $(\rho, l, h, \delta, s) = (7, 9, 15, 0, 1)$, $\Delta = 0$ — **ausgeschlossen**

**hergeleitet (ein geschlossener Ansatz: $t = 1$-Reduktion auf $H_0$, kommutierende Sterne, 3-Scheiben-Quadriken und `ROOT`-Widerspruch $15 \le 6$).** Wir schreiben alle Schritte einschließlich der Vorarbeit aus `antigravity-rest-4m-m8.md` §2 vollständig und charakteristikfrei aus.

### Schritt 1: $t = 1$ und voller linker Faserträger $X^* \otimes \beta_0 \subseteq R_0 \subseteq R$

**hergeleitet.** Setze $R_0 := R \cap (X^* \otimes Y_*^\perp)$. Da die Restriktion $R \to (X \otimes Y_*)^*$ das zehndimensionale Bild $P_*^* \cong \operatorname{Sym}^2 X^*$ hat, gilt $\dim R_0 = \dim R - 10 = 17 - 10 = 7$.

Für eine generische konstante Basis $v, x_1, x_2, x_3$ von $X_k$ sei $L = \bar P / p(v, Y)$ ($\dim L = 9$), $U = Y/D$ ($\dim U = 7$), $f_i : U \to L$ die Sterne, $I = \operatorname{im} f_1$ ($\dim I = 7$), $\bar f_2, \bar f_3 : U \to L/I$ ($\dim(L/I) = 2$), $M_* = \ker \bar f_2 \cap \ker \bar f_3$ und $t = \operatorname{codim}_U M_*$.
- Da $\bar f_2(U) + \bar f_3(U) = L/I$ über $U/M_*$ faktorisiert, gilt $2 = l - \rho \le 2t$, also $t \ge 1$.
- Auf der Koszul-Abbildung $\operatorname{Kos} : U^3 \to L^3$, $(u_1,u_2,u_3) \mapsto (f_2(u_3)-f_3(u_2),\, f_3(u_1)-f_1(u_3),\, f_1(u_2)-f_2(u_1))$, hat $\operatorname{Kos}(0, U, U)$ Dimension $2\rho = 14$ (da $f_1$ injektiv ist, $\ker f_1 = 0$), und modulo $L \oplus I \oplus I$ hat $\operatorname{Kos}(u_1, 0, 0) \equiv (0, \bar f_3(u_1), -\bar f_2(u_1))$ den Kern $M_*$, also Rang $t$. Somit $15 = h \ge 14 + t$, also $t = 1$.

Für jede generische Zweierscheibe $Z = \operatorname{span}\{v, x_1\} \subset X_k$ sei $H_Z := \pi^{-1}(M_*) \subset Y_k$ ($\pi : Y \to U$). Dann hat $H_Z$ Kodimension $t = 1$ in $Y_k$, also $H_Z^\perp = k \beta(Z)$ für ein $\beta(Z) \in Y_k^* \setminus \{0\}$. Aus $p(X, H_Z) \subseteq p(Z, Y)$ folgt, dass jedes Element von $G_Z := R \cap (Z^\perp \otimes Y^*)$ auf $X \otimes H_Z$ verschwindet, also $G_Z \subseteq Z^\perp \otimes k \beta(Z)$. Da $\dim p(Z, Y) = 8 + \rho = 15$, gilt $\dim G_Z = 17 - 15 = 2 = \dim(Z^\perp \otimes k \beta(Z))$, also $Z^\perp \otimes \beta(Z) \subseteq R$.

Wähle zwei linear unabhängige $\alpha_1, \alpha_2 \in Z^\perp$. Unter $Y_* \cong X$ (vermöge $E_{d_0}$) schränkt sich $\alpha_i \otimes \beta(Z) \in R$ auf die symmetrische Bilinearform $\alpha_i \otimes L$ auf $X \times X$ ein, wobei $L(x) := \beta(Z)(E_{d_0} x)$ unabhängig von $i$ ist. Eine Bilinearform $\alpha_i \otimes L$ ist genau dann symmetrisch, wenn $L \in k \alpha_i$ (auch in Charakteristik 2: Einsetzen eines $x$ mit $\alpha_i(x) = 1$ ergibt $L(x') = L(x)\alpha_i(x')$ für alle $x'$). Da $\alpha_1, \alpha_2$ linear unabhängig sind, folgt $L = 0$, also $\beta(Z) \in Y_*^\perp$. Somit liegt $Z^\perp \otimes \beta(Z)$ in $R_0 \subseteq X^* \otimes Y_*^\perp$ ($\dim Y_*^\perp = 4$).

Betrachte die abgeschlossene projektive Inzidenzvarietät
$$\mathcal I_0 := \big\{(W, [\beta]) \in \operatorname{Gr}(2, X_k^*) \times \mathbb P(Y_*^\perp) : W \otimes \beta \subseteq R_0\big\}.$$
Die erste Projektion $\pi_1 : \mathcal I_0 \to \operatorname{Gr}(2, X_k^*)$ ist dominant (sie trifft alle generischen $W = Z^\perp$), wegen der Projektivität von $\mathbb P(Y_*^\perp)$ also surjektiv. Wähle eine irreduzible Komponente $\mathcal I_0' \subseteq \mathcal I_0$, die $\operatorname{Gr}(2, X_k^*)$ dominiert ($\dim \mathcal I_0' \ge 4$), und setze $S_0 := \overline{\pi_2(\mathcal I_0')} \subseteq \mathbb P(Y_*^\perp)$ ($d_0' := \dim S_0 \le 3$). Für $\beta \in Y_*^\perp \setminus \{0\}$ definiere die linke Faser $L(\beta) := \{\alpha \in X_k^* : \alpha \otimes \beta \in R_0\}$. Nach dem Faserdimensionssatz gilt für generisches $[\beta] \in S_0$:
$$4 \le \dim \mathcal I_0' \le d_0' + \dim \operatorname{Gr}(2, L(\beta)).$$
- Wäre $\dim L(\beta) = 2$, so $\dim \operatorname{Gr}(2, L(\beta)) = 0$, also $4 \le d_0' \le 3$, Widerspruch.
- Wäre $\dim L(\beta) = 3$, so $\dim \operatorname{Gr}(2, L(\beta)) = 2$, also $d_0' \ge 2$. Dann ist $S_0 \subseteq \mathbb P^3$ in keiner projektiven Geraden enthalten und enthält drei linear unabhängige Vektoren $\beta_1, \beta_2, \beta_3 \in Y_*^\perp$. Die direkte Summe $\bigoplus_{i=1}^3 (L(\beta_i) \otimes \beta_i) \subseteq R_0$ hätte Dimension $3 + 3 + 3 = 9 > 7 = \dim R_0$, Widerspruch.

Folglich existiert ein festes (von $v$ unabhängiges) $\beta_0 \in Y_*^\perp \setminus \{0\}$ mit $\dim L(\beta_0) = 4$, also
$$X^* \otimes \beta_0 \subseteq R_0 \subseteq R.\tag{F1}$$

### Schritt 2: Reduktion auf $H_0 = \ker \beta_0$ und Kommutativität $[A_2, A_3] = 0$

**hergeleitet.** Setze $H_0 := \ker \beta_0 \subset Y_k$ ($\dim H_0 = 7$, $Y_* \subset H_0$), $P_0 := p(X \otimes H_0) \subset \bar P$ und $R_H := R / (X^* \otimes \beta_0) \subseteq X^* \otimes H_0^*$. Da $\ker(R \to (X\otimes H_0)^*) = R \cap (X^*\otimes k\beta_0) = X^*\otimes \beta_0$ Dimension 4 hat, gilt $\dim P_0 = \dim R_H = 17 - 4 = 13$.

Wähle nun eine konstante Basis $v, x_1, x_2, x_3$ von $X_k$ so generisch, dass zugleich gelten:
1. $a_t(v) \ne 0$ für alle 50 Originalzeilen $t$, und $C_t(v) \ne 0$ für alle aktiven bewegten Zeilen $t$;
2. je zwei verschiedene zweidimensionale linke Pencilebenen $L_t = \operatorname{span}\{A_t, C_t\}$ aktiver bewegter Zeilen haben verschiedene Schnittgeraden $L_t \cap v^\perp$ (vermeidet die endlich vielen Schnittebenen $L_t \cap L_{t'}$ der Dimension $\le 1$, wie in 4210 gesättigt §2.2);
3. für jede aktive bewegte Zeile $t$ gilt $p_t(x_1) \ne 0$ (wobei $p_t = a_t(z_t) \in L_t \cap v^\perp \setminus \{0\}$);
4. $v, x_1, x_2, x_3$ realisieren die generischen Profilzahlen ($\rho = 7, h = 15, s = 1$).

Da $k$ algebraisch abgeschlossen (unendlich) ist, ist der Schnitt dieser endlich vielen nichtleeren Zariski-offenen Bedingungen in $X_k^4$ nichtleer.

Aus (F1) folgt $p(v, Y) \cap P_0 = p(v, H_0)$ (Dimension 7): liegt $p(v, y)$ in $P_0$, so annulliert $X^* \otimes \beta_0$ den Tensor $v \otimes y$, also $\beta_0(y) = 0$ und $y \in H_0$. In $L = \bar P / p(v, Y)$ (Dimension 9) hat $L_0 := P_0 / p(v, H_0)$ Dimension $13 - 7 = 6$. Wähle $y_0 \in Y_k \setminus H_0$. Da $p(X, y_0)$ auf $\bar P / P_0 \cong X$ (Dimension 4) surjektiv abbildet, sind $F_1(y_0), F_2(y_0), F_3(y_0)$ linear unabhängig modulo $L_0$ und spannen $L / L_0$ (Dimension 3) auf. Wegen $\operatorname{rk}(F_i) = 7$ und $F_i(H_0) \subseteq L_0$ sind die Einschränkungen $F_1, F_2, F_3 : H_0/D \to L_0$ Isomorphismen sechsdimensionaler $k$-Vektorräume.

In der Koszul-Abbildung $\operatorname{Kos} : (Y/D)^3 \to L^3$ verschwindet $(H_0/D)^3$ nach Projektion auf $(L/L_0)^3$, während $(c_1[y_0], c_2[y_0], c_3[y_0])$ auf $(c_3 F_2(y_0) - c_2 F_3(y_0),\, c_1 F_3(y_0) - c_3 F_1(y_0),\, c_2 F_1(y_0) - c_1 F_2(y_0)) \bmod L_0^3$ abgebildet wird. Wegen der linearen Unabhängigkeit von $F_1(y_0), F_2(y_0), F_3(y_0)$ modulo $L_0$ verschwindet dieses Tripel genau für $c_1 = c_2 = c_3 = 0$ (auch in Charakteristik 2). Daher gilt $\ker(\operatorname{Kos}) \subseteq (H_0/D)^3$ und $\operatorname{rk}(\operatorname{Kos}|_{(H_0/D)^3}) = h - 3 = 12$. Definiere auf $H_0/D$ die Endomorphismen $A_2 := F_1^{-1} F_2$ und $A_3 := F_1^{-1} F_3$. Dann besteht $\ker(\operatorname{Kos}|_{(H_0/D)^3})$ genau aus allen $(h_1, A_2 h_1, A_3 h_1)$ mit $A_2 A_3 h_1 = A_3 A_2 h_1$ und hat Dimension $18 - 12 = 6 = \dim(H_0/D)$. Folglich
$$[A_2, A_3] = 0 \qquad \text{auf } H_0/D.\tag{KOMM}$$

### Schritt 3: Eindimensionale rechte Faser in $R_H$ an jedem gemeinsamen Eigenwert

**hergeleitet (charakteristikfrei, einschließlich Charakteristik 2).** Sei $(\lambda_2, \lambda_3) \in k^2$ ein beliebiger gemeinsamer Eigenwert des kommutierenden Paares $(A_2, A_3)$ auf $H_0/D$. Setze
$$Z_\lambda := \operatorname{span}\{v,\, x_2 - \lambda_2 x_1,\, x_3 - \lambda_3 x_1\} \subset X_k \quad (\dim Z_\lambda = 3),$$
und sei $\alpha_\lambda \in Z_\lambda^\perp \setminus \{0\}$ normiert durch $\alpha_\lambda(v) = 0$, $\alpha_\lambda(x_1) = 1$, $\alpha_\lambda(x_2) = \lambda_2$, $\alpha_\lambda(x_3) = \lambda_3$.

1. *Obere Schranke $\dim p(Z_\lambda \otimes H_0) \le 12$:* Auf dem nichttrivialen verallgemeinerten gemeinsamen Eigenraum $E_{\rm gen}(\lambda_2, \lambda_3) \subseteq H_0/D$ sind $A_2 - \lambda_2 I$ und $A_3 - \lambda_3 I$ kommutierende nilpotente Endomorphismen und lassen sich simultan strikt obere-dreiecksförmig darstellen; ihre Bildsumme ist daher ein echter Teilraum von $E_{\rm gen}(\lambda_2, \lambda_3)$. Somit ist $W_\lambda := \operatorname{im}(A_2 - \lambda_2 I) + \operatorname{im}(A_3 - \lambda_3 I)$ ein echter Teilraum von $H_0/D$ (Dimension $\le 5$). Da $p(Z_\lambda \otimes H_0) / p(v, H_0) = F_1(W_\lambda)$, folgt $\dim p(Z_\lambda \otimes H_0) = 7 + \dim W_\lambda \le 12$.
2. *Untere Schranke $\dim p(Z_\lambda \otimes H_0) \ge 12$ über 3-Scheiben-Quadriken:* Wähle einen gemeinsamen Eigenvektor $0 \ne w \in \ker(A_2 - \lambda_2 I) \cap \ker(A_3 - \lambda_3 I)$ und einen Vertreter $y_w \in H_0 \setminus D$. Dann liegt $D' := D \oplus k y_w \subset H_0$ ($\dim D' = 2$) im 3-Scheiben-Rückkehrkern $\{y \in H_0 : p(Z_\lambda, y) \subseteq p(v, H_0)\}$, mit konstanter 3-Scheiben-Rückkehr $E : Z_\lambda \otimes D' \to H_0$.
   - *Injektivität von $E$ (FR auf $Z_\lambda$):* Da $a_t(v) \ne 0$ für alle 50 Originalzeilen gilt (Bedingung 1), ist für konstantes $y \in D'$ und links bewegtes $t$ das Verhältnis $\mu_{y,t} = b_t(y)/a_t(v)$ konstant in $k$? **Prüfung:** Wähle für eine links bewegte Zeile $t$ zwei Vektoren in $Z_\lambda$! Da $\dim Z_\lambda = 3$ und $\ker A_t \cap \ker C_t$ Dimension 2 hat, ist die Abbildung $Z_\lambda \to k[z]_{\le 1}$, $z' \mapsto a_t(z)(z')$, surjektiv auf $k[z]_{\le 1}$ — **Ausnahme:** falls $L_t = \operatorname{span}\{A_t, C_t\}$ die Ebene $Z_\lambda^\perp$ enthält, d. h. $\alpha_\lambda \in L_t$!
   - **Präzisierung für den Fall $\alpha_\lambda \in L_t$ (wichtig!):** Ist $\alpha_\lambda \in L_t$, so verschwindet $\alpha_\lambda$ auf ganz $Z_\lambda$, und weil $a_t(v) \ne 0$, ist $a_t(z)|_{Z_\lambda}$ auf $Z_\lambda$ **statisch** (nämlich ein skalares Polynom $u_t(z)$ mal einer festen Linearform $q_t \in Z_\lambda^*$, da $L_t|_{Z_\lambda}$ eindimensional ist)!
   - **Prüfung beider Zeilentypen auf $Z_\lambda$:**
     - *Typ I ($L_t|_{Z_\lambda}$ zweidimensional):* Es gibt konstante Vektoren in $Z_\lambda$ mit Auswertungen $1$ und $z$; aus $b_t(E_y z') = \mu_{y,t} a_t(z')$ für $z' \in Z_\lambda$ folgt wie in FR8, dass $\mu_{y,t} \in k$ konstant ist ($\dot \mu_{y,t} = 0$).
     - *Typ II ($L_t|_{Z_\lambda}$ eindimensional — dazu gehören alle global statischen Zeilen sowie die bewegten Zeilen mit $\alpha_\lambda \in L_t$):* Auf $Z_\lambda$ gilt $a_t(z)|_{Z_\lambda} = u_t(z) q_t$ mit festem $q_t \in Z_\lambda^* \setminus \{0\}$ (denn $a_t(v) \ne 0$) und skalarem linearem Polynom $u_t(z) \ne 0$. Für jede konstante Relation $\zeta = \sum z_i \otimes y_i \in \ker E$ gilt auf einer solchen Zeile $0 = M_z(\zeta)_t = u_t(z) \sum q_t(z_i) b_t(y_i)$, also $\sum q_t(z_i) b_t(y_i) = 0$; Multiplikation mit $\dot u_t$ zeigt, dass auch $(\dot a_t b_t)(\zeta) = 0$ gilt! Da auf Typ-I-Zeilen $\mu_{y,t}$ konstant ist, gilt dort $(\dot a_t b_t)(\zeta) = \dot a_t(\sum z_i \mu_{y_i, t} a_t(v)) = 0$? Präziser: $b_t(y_i) = \mu_{y_i, t} a_t(v)$, also $\sum a_t(z_i) \mu_{y_i, t} = 0$ für alle $z$, und da $\mu_{y_i, t} \in k$ konstant ist, folgt durch Ableiten der linearen Polynome $a_t(z_i)$ sofort $\sum \dot a_t(z_i) \mu_{y_i, t} = 0$, also $(\dot a_t b_t)(\zeta) = a_t(v) \sum \dot a_t(z_i) \mu_{y_i, t} = 0$! Anwendung von $W(\dot a b) = I$ (B4) gibt $\zeta = 0$. Also ist $E : Z_\lambda \otimes D' \to H_0$ injektiv!
   - *Injektivität der 3-Scheiben-Quadrikabbildung $Q : \operatorname{Sym}^2 Z_\lambda \otimes D' \to p(Z_\lambda \otimes H_0)$:* $Q(z_1 z_2 \otimes y) = p(z_1, E_y z_2)$ ist wohldefiniert, symmetrisch (da $a_t(z_1) b_t(E_y z_2) = \mu_{y,t} a_t(z_1) a_t(z_2)$) und hat konstanten Kern. Sei $\sum_{i \le j} e_i e_j \otimes y_{ij}$ eine konstante Relation in $\ker Q$ (in einer konstanten Basis $e_1, e_2, e_3$ von $Z_\lambda$). Auf Typ-I-Zeilen gilt $\dot \mu_{y,t} = 0$; auf Typ-II-Zeilen teilt man durch $u_t(z)^2$ und differenziert nach $z$, sodass an allen 50 Zeilen $\sum_{i\le j} \dot \mu_{y_{ij}, t} a_t(e_i) a_t(e_j) = 0$ gilt. Die polare Identität aus (B4), $W(\dot \mu_y a(z_1) a(z_2)) = -z_1 \otimes E_y z_2 - z_2 \otimes E_y z_1$ (da $E$ konstant ist), und Zurückziehen über die injektive Abbildung $\operatorname{id}_{Z_\lambda} \otimes E$ ergeben $y_{ij} = 0$ ($i < j$) und $2 y_{ii} = 0$. In Charakteristik $\ne 2$ ist man fertig.
   - *Charakteristik 2:* Es bleibt $w_1^2 \otimes d_1 + w_2^2 \otimes d_2$ ($w_1, w_2 \in Z_\lambda$, $d_1, d_2$ Basis von $D'$). Die Einbettung $\Lambda^2 Z_\lambda \otimes D' \to \mathcal L$, $(z_1 \wedge z_2) \otimes y \mapsto z_1 \otimes E_y z_2 - z_2 \otimes E_y z_1$, ist wegen der Injektivität von $E$ injektiv (auch in Charakteristik 2). Nach $W(CB) = I$ spannen die Einschränkungen von $C_t \otimes B_t$ den gesamten Dualraum $(\Lambda^2 Z_\lambda \otimes D')^*$ (Dimension $3 \cdot 2 = 6$).
     - Auf **Typ-II-Zeilen** gilt $a_t|_{Z_\lambda} = u_t q_t$, also $A_t|_{Z_\lambda} = \lambda_t q_t$, $C_t|_{Z_\lambda} = \mu_t q_t$, und aus $b_t(E_y z') = \mu_{y,t} u_t q_t(z')$ folgt $B_t(E_y z') = \beta_t(y) q_t(z')$; daher verschwindet $C_t \otimes B_t$ auf $(z_1 \otimes E_y z_2 + z_2 \otimes E_y z_1)$ identisch!
     - Auf **Typ-I-Zeilen** gilt $\mu_{y,t} = \gamma_t(y) \in k$, also $B_t(E_y z') = \gamma_t(y) A_t(z')$, sodass sich $C_t \otimes B_t$ zu $(C_t|_{Z_\lambda} \wedge A_t|_{Z_\lambda}) \otimes \gamma_t$ einschränkt.
     Damit spannen die Typ-I-Funktionale ganz $(\Lambda^2 Z_\lambda \otimes D')^*$ (WEDGE auf $Z_\lambda$). Die Quadratrelation liefert auf jeder Typ-I-Zeile $\gamma_t(d_1) a_t(w_1)^2 + \gamma_t(d_2) a_t(w_2)^2 = 0$, was wie in Lemma 2(b) aus `antigravity-rest-4m-m8.md` (mit $\dim Z_\lambda = 3 \ge 2$) sowohl für unabhängige als auch für abhängige $w_1, w_2$ WEDGE widerspricht.
   - Somit ist $Q$ injektiv in jeder Charakteristik, also $\dim p(Z_\lambda \otimes H_0) \ge \dim(\operatorname{Sym}^2 Z_\lambda \otimes D') = 6 \cdot 2 = 12$.

Aus (1) und (2) folgt exakt $\dim p(Z_\lambda \otimes H_0) = 12$. Da $R_H = P_0^*$ Dimension 13 hat, ergibt sich für die rechte Faser über $\alpha_\lambda$:
$$\dim\big(R_H \cap (\alpha_\lambda \otimes H_0^*)\big) = 13 - 12 = 1.\tag{FIBER-1}$$

### Schritt 4: Kopplung mit `ROOT` — Widerspruch $15 \le 6$

**hergeleitet.** Betrachte eine beliebige aktive bewegte Zeile $t \in M$ mit Wurzeldaten $p_t \in L_t \cap v^\perp \setminus \{0\}$ und $d_t \in Y_k^* \setminus \{0\}$ gemäß (ROOT). Sei $\bar d_t := d_t|_{H_0} \in H_0^*$.
- Wäre $\bar d_t = 0$, so läge $d_t$ in $H_0^\perp = k \beta_0$, also $C_t \otimes d_t \in X^* \otimes \beta_0 \subseteq R$ nach (F1), im Widerspruch zu $g_t = C_t \otimes d_t \bmod R \ne 0$. Somit $\bar d_t \ne 0$, und $p_t \otimes \bar d_t \in R_H$ ist nichtnull.
- Nach Bedingung 3 gilt $p_t(x_1) \ne 0$; normiere $p_t$ so, dass $p_t(x_1) = 1$, und schreibe $\lambda_2^{(t)} := p_t(x_2)$, $\lambda_3^{(t)} := p_t(x_3)$. Dann gilt $\ker p_t = \operatorname{span}\{v,\, x_2 - \lambda_2^{(t)} x_1,\, x_3 - \lambda_3^{(t)} x_1\}$.
- Da $p_t \otimes \bar d_t \in R_H = P_0^*$ nichtnull ist und auf $p(\ker p_t \otimes H_0)$ verschwindet, ist $p(\ker p_t \otimes H_0)$ ein echter Teilraum von $P_0$, also ist $\operatorname{im}(A_2 - \lambda_2^{(t)} I) + \operatorname{im}(A_3 - \lambda_3^{(t)} I)$ ein echter Teilraum von $H_0/D$.
- Zerlege $H_0/D = \bigoplus E_{\rm gen}(\mu_2, \mu_3)$ in die gemeinsamen verallgemeinerten Eigenräume des kommutierenden Paares $(A_2, A_3)$. Auf jedem Block mit $(\mu_2, \mu_3) \ne (\lambda_2^{(t)}, \lambda_3^{(t)})$ ist mindestens einer der Operatoren $A_2 - \lambda_2^{(t)} I$ oder $A_3 - \lambda_3^{(t)} I$ invertierbar, sodass dieser Block ganz in der Bildsumme liegt. Folglich muss $E_{\rm gen}(\lambda_2^{(t)}, \lambda_3^{(t)}) \ne 0$ sein, d. h. $(\lambda_2^{(t)}, \lambda_3^{(t)})$ ist ein **gemeinsamer Eigenwert** von $(A_2, A_3)$.

Da $\dim(H_0/D) = 6$ ist, besitzt das kommutierende Paar $(A_2, A_3)$ höchstens $r \le 6$ verschiedene gemeinsame Eigenwerte $(\lambda_2^{(1)}, \lambda_3^{(1)}), \dots, (\lambda_2^{(r)}, \lambda_3^{(r)})$. Die Wurzelgeraden $\{k p_t : t \text{ aktiv}\}$ nehmen also höchstens $r \le 6$ verschiedene Werte $k p_1, \dots, k p_r$ an.

Nach Bedingung 2 haben alle aktiven Zeilen $t$ mit derselben Wurzelgeraden $k p_t = k p_i$ dieselbe zweidimensionale linke Pencilebene $L_i$. Nach (FIBER-1) ist $R_H \cap (k p_i \otimes H_0^*) = k (p_i \otimes \gamma_i)$ eindimensional (mit $\gamma_i \in H_0^* \setminus \{0\}$); folglich gilt $\bar d_t \in k \gamma_i$ für alle aktiven Zeilen $t$ dieser Gruppe. Wähle eine feste Fortsetzung $\tilde \gamma_i \in Y_k^*$ von $\gamma_i$. Dann liegt $d_t$ in $k \tilde \gamma_i + k \beta_0$. Wegen $X^* \otimes \beta_0 \subseteq R$ folgt:
- $p_i \otimes \tilde \gamma_i \in R$ (da $p_i \otimes \gamma_i \in R_H$ und $p_i \otimes \beta_0 \in R$),
- $g_t = C_t \otimes d_t \bmod R \in (L_i \otimes k \tilde \gamma_i) \bmod R$.

Der Quotientenraum $(L_i \otimes k \tilde \gamma_i) \bmod R$ hat höchstens Dimension $\dim(L_i \otimes k \tilde \gamma_i) - 1 = 2 - 1 = 1$. Summation über alle $r \le 6$ Gruppen liefert mit (ROOT):
$$15 = \dim \mathcal L^* = \dim \operatorname{span}\{g_t : t \text{ aktiv}\} \le \sum_{i=1}^r \dim\big((L_i \otimes k \tilde \gamma_i) \bmod R\big) \le r \le 6.$$
Widerspruch. Damit ist **Zustand Nr. 1 über jedem Körper (einschließlich Charakteristik 2) ausgeschlossen**. $\square$

---

## 3. Zustand Nr. 2: $(\rho, l, h, \delta, s) = (7, 10, 16, 0, 1)$, $\Delta = 0$ — **offen**

### 3.1 Algebraisches Konstant-$R$-Modell (strukturelle Grenze)

**hergeleitet.** Wähle einen generischen vierdimensionalen Unterraum $X \subset k[t]_{\le 5}$ mit $1 \in X$ (sodass $\dim(X \cdot X) = 10$, also Q10 gilt). Setze $Y := k[t]_{\le 5} \oplus k[t]_{\le 1} \cdot y_0$ ($\dim Y = 6 + 2 = 8$) und $\bar P := k[t]_{\le 10} \oplus k[t]_{\le 6} \cdot y_0$ ($\dim \bar P = 11 + 7 = 18$) mit der komponentenweisen Polynommultiplikation $p(x, h_1 + h_2 y_0) := (x \cdot h_1,\, (x \cdot h_2) y_0)$.
- *SN:* Da $k[t]$ ein Integritätsbereich ist, gilt $p(x, h_1 + h_2 y_0) = 0 \implies x \cdot h_1 = 0 \text{ und } x \cdot h_2 = 0 \implies x = 0 \text{ oder } h_1 = h_2 = 0$ (auch nach Körpererweiterung).
- *Profilzahlen:* $\dim \bar P = 18$ ($l = 10$), $s = 1$ ($D = k \cdot 1$), $\rho = 7$ (für generische $v, x \in X$ hat $p(v, Y) + p(x, Y)$ auf dem ersten Summanden Dimension $11$ und auf dem zweiten Dimension $4$, insgesamt $15 = 8 + 7$), $\delta = 0$, $j = 0$, $t = 2$, und die Kommutationsdimension ist $\dim \mathscr C = 24 + 16 = 40$, also $h = 16$, $\upsilon = 0$ (über $\mathbb F_{101}$ explizit verifiziert; auf dem ersten Summanden $k[t]_{\le 5}$ liefert die exakte Polynommultiplikation $h_1 = 11$, auf dem zweiten $h_2 = 5$, zusammen $h = 16$).
- *Statische Klassenzerlegung:* Auswertung des ersten Summanden an 11 und des zweiten an 7 verschiedenen Punkten in $k$ liefert $R = \bigoplus_{\alpha=1}^{18} (p_\alpha \otimes v_\alpha)$.

Dieses Modell zeigt, dass **kein rein auf der Algebra von $R$ (ohne bewegte Zeilen / `ROOT` / B4) basierender Schluss** Zustand Nr. 2 ausschließen kann. (Bemerkung: Im obigen konkreten Modell spannen die Rank-1-Tensoren in $R_v$ nur 5 Wurzelgeraden mit je Dimension 1 im ersten Summanden auf, sodass dieses Modell selbst keine 14 bewegten Zeilen tragen kann; für allgemeines Nr. 2 fehlt jedoch eine entsprechende Schranke an den Rank-1-Ort von $R_v$.)

### 3.2 Zwei gescheiterte Ausschlussansätze (abgelegt in `versuche/`)

**hergeleitet / offen.** Gemäß Regel 7 sind die beiden gescheiterten Ausschlussansätze zu Nr. 2 in `versuche/V-R4M8-konstant-nr2.md` dokumentiert:
1. *Ansatz 1 (`SPEC-t` für $t = 2$ und Rank-1-Ort in $R_v$):* Wegen $l - \rho = 3 < 4 = 2t$ erzwingt $G_Z \subset Z^\perp \otimes K(Z)$ weder $K(Z) \subseteq Y_*^\perp$ (Q10 erzwingt nur $K(Z) \perp E(Z \otimes D)$, und $\dim \operatorname{Gr}(2, 6) = 8 > 4 = \dim \operatorname{Gr}(2, 4)$) noch einen konstanten linken Faserträger wie in Nr. 1.
2. *Ansatz 2 (Wurzelspan-Rand $d = 5$ und WEDGE-Aufteilung $M = M_1 \sqcup M_0$):* Bei $d = 5$ ist $\dim R_* = 6 = d + 1$ mit $\dim \mathcal L = 14 < 15$ verträglich; ebenso sind $|M_1| \ge 6$ (WEDGE) und $|M_0| \le 8 = \dim((X^*\otimes Y_*^\perp)/R_0)$ sowie $\dim(p(X\otimes T) \cap P_*) \ge 4$ bei $d \in \{5, 6, 7\}$ widerspruchsfrei.

---

## 4. Prüfpflichten

**offen (Schwerpunkte für eine Gegenlesung von Nr. 1).**
1. *Schritt 1:* Unabhängigkeit von $\beta_0$ vom generischen Anker $v$; Inzidenzschluss $\dim L(\beta) = 3 \implies 3+3+3 = 9 > 7 = \dim R_0$.
2. *Schritt 2:* Simultane Wahl der generischen Basis $v, x_1, x_2, x_3$ (Bedingungen 1–4); Rang 3 der Projektion auf $(L/L_0)^3$ auch in Charakteristik 2; $[A_2, A_3] = 0$.
3. *Schritt 3:* Unterscheidung von Typ-I- und Typ-II-Zeilen auf der 3-Scheibe $Z_\lambda$ (insbesondere der Fall $\alpha_\lambda \in L_t$, bei dem eine global bewegte Zeile auf $Z_\lambda$ statisch wird!); Injektivität von $E$ und $Q$ einschließlich WEDGE auf $\Lambda^2 Z_\lambda \otimes D'$ in Charakteristik 2.
4. *Schritt 4:* Schluss $\bar d_t \ne 0$ wegen $X^* \otimes \beta_0 \subseteq R$; Schluss von $\operatorname{im}(A_2 - \lambda_2 I) + \operatorname{im}(A_3 - \lambda_3 I) \subsetneq H_0/D$ auf $E_{\rm gen}(\lambda_2, \lambda_3) \ne 0$; Dimensionszählung $\dim\mathcal L^* \le r \le 6$.

---

## 5. Tabelle der Zustände, die danach noch offen sind

Von den beiden beauftragten konstanten Zuständen ($\Delta = 0$) ist **Nr. 1 ausgeschlossen**; es bleibt **genau ein konstanter Zustand offen**:

| Nr. | Profil $(\rho,l,h,\delta,s)$ | Zustand | Verbleibende Restlage |
|---:|---|---|---|
| 2 | $(7,10,16,0,1)$ | $\Delta = 0$ | $R$ konstant, $d \in \{5,6,7\}$; $n_S = 36$, $n_M = n_{\rm aktiv} = 14$, alle statischen Klassen scharf, $\operatorname{im} M_z = \ker W$, $t = 2$; rein algebraisches Konstant-$R$-Modell existiert (§3.1) |

Keine weiteren Dateien geändert außer `versuche/V-R4M8-konstant-nr2.md`. Keine Mails, keine Posts, keine Einreichung.
