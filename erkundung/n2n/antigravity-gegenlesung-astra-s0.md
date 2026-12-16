Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Astras Rechtecklemma (⟨5,2,5⟩, ⟨4,2,6⟩) und Opus’ Abkürzung zu Stapleton + 1 (Antigravity)

Auftrag: `erkundung/n2n/auftrag-antigravity-gegenlesung-astra-s0.md`.

## 0. Lesestand, Gelesenes und Gesamturteile

**Lesestand.** Erster Commit auf der ersten Elternlinie von `main`, der die Auftragsdatei `erkundung/n2n/auftrag-antigravity-gegenlesung-astra-s0.md` enthält, ist `f8c2c2d85ca4c5362a2a8de8c3c6457720799022` (`f8c2c2d`, Merge Pull Request #1368 von `Justus42/begleitchat-lesungen-s0-kdg`; darin eingemergter Anlage-Commit `9ca699a5a0556c3d6a0d41c5f5543720c31f1a84`). Der Arbeitszweig `antigravity-gegenlesung-astra-s0` zweigt von `f8c2c2d` ab.

**Gelesenes.**
- `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 12, 14) und die Auftragsdatei.
- Teil 1 (Gegenstand): `erkundung/n2n/codex-astra-werkzeug-s0.md` vollständig sowie die Dateien im Programmordner `erkundung/n2n/codex-astra-werkzeug-s0/` (`block.py`, `states.py`, `ausgabe.txt`).
- Teil 1 (Eingänge): `erkundung/n2n/opus-gegenlesung-525-rest-tv.md`, `erkundung/n2n/opus-werkzeuge-n2m-allgemein.md` samt `ausgabe.txt`, `erkundung/n2n/chatgpt-525-werkzeuge.md`, `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` (§§1–3), `erkundung/n2n/chatgpt-525-rest-t.md`, `erkundung/n2n/chatgpt-525-rest-v.md`, `erkundung/n2n/opus-gegenlesung-4m-m6-m7.md`, `erkundung/n2n/antigravity-rest-4m-m6-m7.md`, `erkundung/n2n/chatgpt-4m-paket-a9-1.md` (§4.2) und `erkundung/n2n/codex-astra-4m-m6-m7-paket-a.md` (§§4.2–5.2).
- Teil 2 (Gegenstand und Eingänge): `erkundung/format-npm/opus-buendelung-stapleton-yang.md` vollständig (Schwerpunkt §3.3), `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` vollständig, `lean/YangBounds/YangN4Haupt.lean` (Objekte, `SN1`, `SN2`, `lemma8`, `lemma8'`), `lean/YangBounds/YangN4Lemma13.lean` (`quotF`), `erkundung/n2n/lean/paket-n4/N4Quotient.lean` (`qF`, `stackMap`, `mSpace`, `tRank`, `qRank`) und `erkundung/n2n/lean/paket-n4/N4Relation.lean` (`range_G_zero_le_mSpace`, `coupling_bound`).

**Nicht gelesen.** Keine Datei mit dem Präfix `begleitchat-` und keine andere Gegenlesung der beiden Zielberichte. Keine Subagenten vergeben, keine Fremdmodell-Anfragen gestellt. Aus dem Projektgedächtnis wurden keine Prüfurteile eingeblendet.

### Gesamturteile

- **Teil 1 (`erkundung/n2n/codex-astra-werkzeug-s0.md`):** **trägt.** Alle fünf Prüfpunkte halten einer strengen Nachrechnung stand, auch in Charakteristik 2. Das Rechtecklemma (§2) nutzt nur $W(ab) = 0$, $W(Cb) = I$ und SN über $F = k(z)$ ohne Körpererweiterung. Alle Anwendungen bei $\langle 5,2,5\rangle$ (§3, Prüftabelle §7) und bei $\langle 4,2,6\rangle / \langle 4,2,7\rangle$ (§4) setzen die übernommenen Eingänge innerhalb ihrer Voraussetzungen ein. Das lokale Blockmodell (§5) zeigt sauber die Grenze rein lokaler Blockgleichungen, ohne eine Aussage für echte Zerlegungen zu beanspruchen. Beide Programme laufen ohne Änderung und reproduzieren `ausgabe.txt` byteweise. Relativ zur Restliste aus `opus-gegenlesung-525-rest-tv.md` §5 bleiben bei $\langle 5,2,5\rangle$ genau **drei** Zustände offen (in jeder Charakteristik).
- **Teil 2 (`erkundung/format-npm/opus-buendelung-stapleton-yang.md` §3.3):** **trägt.** Die Abkürzung über die schwache Fassung (7w) und `coupling_bound` schließt für $4 \le n \le m$ sämtliche Fälle ohne die Segre-Geometrie (7) (bis auf den strukturell in S1 §7.4 behandelten Fall $n = 4, p = 3, q = 3, t = 2$). Eine unabhängige ganzzahlige Aufzählung bestätigt Opus’ Kontrollrechnung vollständig. In Lean liefert `N4Relation.coupling_bound` exakt und unverändert die benutzte Ungleichung; `YangN4Haupt.lemma8` ist in seiner Signatur fest an `Fin 2` gebunden, sein Beweiskörper benutzt `Fin 2` jedoch an keiner Stelle und überträgt sich wörtlich auf `Matrix (Fin p) (Fin m) K` (mit trivialer Diagonalskalierung zwischen $A_{x_i}$ und $q_{x_i}$), genau wie von Opus in §§3.3 und 4.1–4.2 ausgewiesen.

---

## 1. Teil 1: `erkundung/n2n/codex-astra-werkzeug-s0.md`

### 1.1 Prüfpunkt 1: Das Rechtecklemma (§2.1–§2.2), einschließlich Charakteristik 2

**Urteil: trägt.** **Erste Lücke: keine.**

**Prüfung von §2.1 (Ableitung auf dem Produktkern und Projektivpunktzahl).**
Seien $U \subseteq X = F^n$ und $V \subseteq Y = F^m$ beliebige $F$-Unterräume ($F = k(z)$) mit Basismatrizen $E \in M_{n \times p}(F)$ und $G \in M_{m \times b}(F)$ von vollem Spaltenrang $p, b \ge 1$. Mit $a' = a E$, $b' = b G$ und $N = a' b' : F^p \otimes F^b \to F^r$ gilt für die formale Ableitung $\dot{(\cdot)} = \frac{d}{dz}$ in jeder Charakteristik (einschließlich Charakteristik 2, da $\dot z = 1 \ne 0$ und die Leibnizregel gilt):
$$\dot a' = \dot a E + a \dot E = C E + a \dot E.$$
Für Basisvektoren $e_\alpha \in F^p, f_\beta \in F^b$ ergibt Anwendung des konstanten $F$-linearen Kanals $W$ auf $(\dot a' b')(e_\alpha \otimes f_\beta) = (C E e_\alpha + a \dot E e_\alpha) \odot b(G f_\beta)$ wegen der $F$-bilinearen Identitäten $W(Cb) = I$ und $W(ab) = 0$ aus (B4):
$$W((\dot a' b')(e_\alpha \otimes f_\beta)) = (E e_\alpha) \otimes (G f_\beta) + 0 = (E \otimes G)(e_\alpha \otimes f_\beta).$$
Also gilt $W \circ (\dot a' b') = E \otimes G$ (injektiv) und $W \circ N = 0$. Aus $(\dot a' b')(\xi) \in \operatorname{im} N$ für $\xi \in \ker N$ folgt $(E \otimes G)(\xi) = W((\dot a' b')(\xi)) \in W(\operatorname{im} N) = \{0\}$, also $\xi = 0$. Die Abbildung $\ker N \to F^r / \operatorname{im} N$, $\xi \mapsto [(\dot a' b')(\xi)]$, ist injektiv; nirgends wird $\xi$ differenziert.

Bildet man mit einer Basis $\xi_1, \dots, \xi_c$ von $\ker N$ ($c = pb - \operatorname{rk} N$) die erweiterte Matrix $\widetilde N$ aus den Spalten von $N$ und den Spalten $(\dot a' b')(\xi_\ell)$, so hat $\widetilde N$ Rang $\operatorname{rk} N + c = pb$.
- Ist die $i$-te Produktzeile $a'_i \otimes b'_i = 0$ über dem Körper $F$, so ist $a'_i = 0$ (also auch $\dot a'_i = 0$) oder $b'_i = 0$; in beiden Fällen verschwindet $\dot a'_i \otimes b'_i$, sodass die gesamte $i$-te Zeile von $\widetilde N$ null ist.
- Sind zwei nichtverschwindende Produktzeilen $a'_j \otimes b'_j = \lambda (a'_i \otimes b'_i)$ ($\lambda \in F^\times$) projektiv gleich, so gilt $a'_j = \alpha a'_i$, $b'_j = \beta b'_i$ mit $\alpha, \beta \in F^\times$, $\alpha \beta = \lambda$. Ableiten liefert
  $$\dot a'_j \otimes b'_j = (\dot \alpha \beta)(a'_i \otimes b'_i) + \lambda (\dot a'_i \otimes b'_i).$$
  Da jeder Basisvektor $\xi_\ell \in \ker N$ von $a'_i \otimes b'_i$ annulliert wird, ist die gesamte $j$-te Zeile von $\widetilde N$ gleich $\lambda$ mal der $i$-ten Zeile.

Daher gibt es mindestens $\operatorname{rk} \widetilde N = pb$ verschiedene projektive Punkte unter den nichtverschwindenden Zeilen von $N$.

**Prüfung von §2.2 (Reduktion, Lage der Punkte, sieben Punkte, Hankel-Widerspruch).**
1. *Reduktion:* Solange $p > 1$ (bzw. $b > 1$), existiert nach SN eine nichtverschwindende Produktzeile $a'_i \otimes b'_i$. Übergang zu $U_1 = \ker(a'_i) \subset U$ ($\dim U_1 = p - 1$, über $F$ definiert) vererbt SN und senkt $\operatorname{rk} N$ um mindestens 1 (die $i$-te Koordinate verschwindet auf $U_1 \otimes V$, aber nicht auf $U \otimes V$). Reduktion auf $1 \times 1$ gibt $\operatorname{rk} N \ge p + b - 1$; für $p, b \ge 3$ reduziert sich $\operatorname{rk} N \ge p + b$ auf den Fall $p = b = 3$, $\operatorname{rk} N \ge 6$.
2. *Annahme $\operatorname{rk} N = 5$ bei $p = b = 3$:*
   - In jeder aus fünf Produktzeilen gebildeten Basis des Zeilenraums von $N$ sind je drei linke (und analog je drei rechte) Faktoren linear unabhängig: Andernfalls annulliert ein $x \in F^3 \setminus \{0\}$ drei linke Faktoren und ein $y \in F^3 \setminus \{0\}$ die beiden übrigen rechten Faktoren, sodass alle fünf Basiszeilen und damit $N(x \otimes y)$ verschwinden, gegen SN.
   - Zwei verschiedene projektive Produktpunkte sind linear unabhängig, lassen sich zu einer Fünferbasis ergänzen und haben daher auf beiden Seiten linear unabhängige Faktoren.
   - Drei verschiedene projektive Produktpunkte sind linear unabhängig, weil $c_1 (a_1 \otimes b_1) + c_2 (a_2 \otimes b_2)$ mit $c_1, c_2 \ne 0$ und beidseits unabhängigen Faktoren Matrixrang 2 hat. Sie lassen sich zu einer Basis ergänzen, sodass unter *allen* Produktpunkten je drei linke und je drei rechte Faktoren unabhängig sind.
   - Eine kürzeste lineare Relation $\sum_{i=1}^j \alpha_i (a_i \otimes b_i) = 0$ ($\alpha_i \in F^\times$) hat Länge $j \ge 4$. Für $j \in \{4, 5\}$ liefert die Matrixform $A_L \operatorname{diag}(\alpha_i) B_R = 0$ mit $\operatorname{rk}(A_L \operatorname{diag}(\alpha_i)) = 3$ (Kerndimension $j - 3 \le 2$) und $\operatorname{rk}(B_R) = 3$ (Bilddimension $3$) einen Widerspruch. Also sind je fünf verschiedene Produktpunkte linear unabhängig.
3. *Sieben Punkte:* Nach §2.1 gibt es mindestens $3 \cdot 3 = 9 \ge 7$ verschiedene projektive Produktpunkte. Wähle sieben davon. Ihr Relationsraum $R_{\mathrm{rel}} \subset F^7$ hat Dimension $7 - 5 = 2$. Je zwei Koordinatenfunktionale sind auf $R_{\mathrm{rel}}$ linear unabhängig (sonst gäbe es eine Relation der Länge $\le 5$). Über dem unendlichen Körper $F = k(z)$ vermeidet ein Vektor $(\lambda_i) \in R_{\mathrm{rel}}$ die sieben eindimensionalen Kerne der Koordinatenfunktionale ($\lambda_i \ne 0$ für alle $i$); ein unabhängiger zweiter Basisvektor $(\lambda_i t_i)$ hat paarweise verschiedene $t_i$ (bei $t_i = t_j$ verschwände ein Nichtnullvektor aus $R_{\mathrm{rel}}$ an den Stellen $i, j$).
   Mit den dreidimensionalen Spaltenräumen $L, B' \subset F^7$ der $7 \times 3$-Faktormatritzen und $T = \operatorname{diag}(t_i)$ besagen die beiden Relationen genau $L + TL \subseteq (\operatorname{diag}(\lambda_i) B')^\perp$, also $\dim(L + TL) \le 7 - 3 = 4$ (die Standardpaarung auf $F^7$ ist in jeder Charakteristik nicht ausgeartet).
4. *Vandermonde-Basis:* $L_1 = \{f \in L : Tf \in L\}$ ist Kern von $L \to (L + TL)/L$, hat also in $L$ Kodimension $\le 1$ ($\dim L_1 \ge 2$). Die Abbildung $L_1 \to L/L_1$, $f \mapsto Tf \bmod L_1$, hat daher einen nichttrivialen Kern (auch wenn ein $t_i = 0$ ist). Für $0 \ne f$ darin liegen $f, Tf, T^2 f$ in $L$. Da $f = (a_1(x), \dots, a_7(x))^T$ ($x \ne 0$) und je drei $a_i$ unabhängig sind, hat $f$ höchstens zwei Nullkoordinaten, also mindestens fünf Nichtnullkoordinaten. Ein Polynom vom Grad $\le 2$ mit $\ge 5$ verschiedenen Nullstellen ist null; daher bilden $f, Tf, T^2 f$ eine Basis von $L$. Da keine Zeile $a_i$ null ist, gilt $f_i \ne 0$ für alle $i = 1, \dots, 7$. Symmetrisch folgt dasselbe für $B'$ mit denselben $t_i$. Nach invertierbaren Basiswechseln über $F$ (die in §2.1 zulässig sind, da $E, G$ beliebige $F$-Basismatrizen sein dürfen) sind alle sieben Produktzeilen proportional zu $(1, t_i, t_i^2) \otimes (1, t_i, t_i^2)$.
5. *Hankel-Widerspruch (einschließlich Charakteristik 2):* Diese sieben Tensoren liegen im fünfdimensionalen Raum $H$ der $3 \times 3$-Hankel-Matrizen ($M_{\alpha,\beta}$ hängt nur von $\alpha + \beta$ ab) und spannen ihn wegen der Unabhängigkeit je fünf auf. Also liegen *alle* Zeilen von $N$ in $H$. Jede nichtverschwindende Rang-1-Matrix $a \otimes b \in H$ ist symmetrisch ($a_\alpha b_\beta = a_\beta b_\alpha$), also $b = \nu a$ mit $\nu \in F^\times$ (für ein $\alpha$ mit $a_\alpha \ne 0$ gilt $b_\alpha \ne 0$ und $\nu = b_\alpha/a_\alpha$, charakteristikfrei), und die verbleibende Hankel-Gleichung $a_0 b_2 = a_1 b_1$ ergibt $d_0 d_2 = d_1^2$ für $d = a$.
   Der konstante Tensor
   $$\xi = e_0 \otimes e_2 - 2 e_1 \otimes e_1 + e_2 \otimes e_0 \in F^3 \otimes F^3$$
   ist auch in Charakteristik 2 von null verschieden ($\xi = e_0 \otimes e_2 + e_2 \otimes e_0$) und annulliert $H$, also $\xi \in \ker N$. Für jede nichtverschwindende Zeile $i$ mit $b'_i = \nu_i d$ und $d_0 d_2 - d_1^2 = 0$ liefert formales Ableiten in $F = k(z)$
   $$\dot d_0 d_2 + d_0 \dot d_2 - 2 d_1 \dot d_1 = 0$$
   (in Charakteristik 2 entfällt der mittlere Term $2 d_1 \dot d_1 = 0$, und es bleibt $\dot d_0 d_2 + d_0 \dot d_2 = 0$). Somit gilt $((\dot a' b')(\xi))_i = \nu_i (\dot d_0 d_2 - 2 \dot d_1 d_1 + \dot d_2 d_0) = 0$ auf jeder nichtverschwindenden Zeile und trivial $0$ auf Nullzeilen. Also $(\dot a' b')(\xi) = 0$, im Widerspruch zu §2.1.

**Voraussetzungen und Geltungsbereich.** Der Beweis bleibt vollständig über $F = k(z)$ ohne jede Körpererweiterung (daher auch keine Probleme mit inseparablen Parametrisierungen in Charakteristik 2). Gebraucht werden ausschließlich $W(ab) = 0$, $W(Cb) = I$ (konstantes $W$) und SN über $F$, weder $W(aJ) = -I$, $W(CJ) = 0$, $D = 0$ noch Konstanz von $R_z$ noch algebraische Abgeschlossenheit von $k$. Der Absatz zum Geltungsbereich (duale Projektion auf Annullatoren, Inklusion für Oberräume) stimmt ebenfalls.

---

### 1.2 Prüfpunkt 2: Anwendungen bei $\langle 5,2,5\rangle$ (§3 und Prüftabelle §7)

**Urteil: trägt.** **Erste Lücke: keine.**

Ausgangsbestand sind die 24 (Charakteristik $\ne 2$) bzw. 27 (Charakteristik 2) Zustände aus `opus-gegenlesung-525-rest-tv.md` §5.

**Zeile-für-Zeile-Prüfung der Prüftabelle §7 (Block `525`):**

1. **`10`, $D_2$, beide $\gamma \in \{0, 1\}$ (`fällt`, §3):**
   Hier ist $l = 4$, also $\dim R_z = 5 + 4 = 9$. Das Rechtecklemma auf $X \otimes Y$ ($p = b = 5 \ge 3$) liefert $\dim R_z \ge 5 + 5 = 10 > 9$. **Trägt** (2 Zustände fallen, charakteristikfrei).

2. **`21` (nur char 2) und `63`, $D_2$, alle $\gamma \in \{0, 1, 2\}$ (`fällt`, §3 mit SL5):**
   Nach `opus-gegenlesung-525-rest-tv.md` §5 haben 21 (char 2) und 63 (alle Charakteristiken) $\rho = 4, \delta = 1$ (Gruppe T1) und $c = 2$ (da $c = 1$ durch (CF) in allen Charakteristiken ausgeschlossen ist). Nach `chatgpt-525-rest-t.md` §2.2 (SL5, gegengelesen in `opus-gegenlesung-525-rest-tv.md` §1.2) existiert der rechte Unterraum $U_C = \langle N_x : x \text{ generisch}\rangle \subset Y$ der Dimension $c + 1 = 3$ und der linke Unterraum $A_0^X = (V_0^*)^\perp \subset X$ der Dimension $5 - 2 = 3$ mit $q_{A_0^X} b(U_C) \subseteq B$.
   *Rationalität über $F$:* Da $v \in X_k$ und die Sternfamilie $f_x : F^5 \to L$ über $F$ definiert sind, ist $N_x = \ker f_x$ für jedes $x$ aus der nichtleeren $F$-Zariski-offenen Menge in $F^5$ (über unendlichem $F$) ein eindimensionaler $F$-Unterraum von $Y = F^5$. Der $F$-Spann dieser Kernlinien stimmt wegen der Zariski-Dichte von $F^5$ in $\bar F^5$ mit $U_C$ überein; somit ist $U_C$ über $F$ definiert. Für jede $F$-Basis $y_1, y_2, y_3$ von $U_C$ ist $A_0^X = \bigcap_{i=1}^3 \{x \in F^5 : q_x b(y_i) \in B\}$ als Lösung eines linearen Gleichungssystems über $F$ ebenfalls ein dreidimensionaler $F$-Unterraum von $X$.
   *Rangwiderspruch:* Auf $A_0^X \otimes U_C$ ($p = b = 3$) liegt $a(A_0^X) b(U_C) = u \cdot q_{A_0^X} b(U_C)$ in $u B = \operatorname{diag}(u) B$, hat also Rang höchstens $\dim B = 5$ (da $u$ koordinatenweise invertierbar ist). Das Rechtecklemma (§2.2) verlangt Rang $\ge 3 + 3 = 6$. Widerspruch. Da nirgends über $F$ hinaus erweitert wird, entfällt bei ID 21 in Charakteristik 2 insbesondere die inseparable Hürde (INS). **Trägt** (3 Zustände von 21 in char 2, 3 Zustände von 63 in jeder Charakteristik fallen).

3. **Lemma §3.1 (Gemeinsamer rechter Faktor bei $d = l - \rho \ge 2$, $\kappa = 1$):**
   Nachgeprüft:
   - $R_{v,x} = R_z \cap (\langle v, x \rangle^\perp \otimes Y^*)$ ist kanonisch dual zu $P / (B + q_x B)$, hat also für ein generisches Paar $(v, x)$ Dimension $(5 + l) - (5 + \rho) = l - \rho = d$.
   - Die Auswertung $ev_w : R_{v,x} \to Y^*$, $r \mapsto r(w, -)$, ist exakt die duale Abbildung zum projizierten Stern $C_w^{\mathrm{pr}} : Y \to P/(B + q_x B) = L/I$ (auch bei $\rho = 4, \delta = 2$, d. h. nichtinjektivem $f_1$, da nur $\ker(X \otimes Y \to P) = R_z^\perp$ eingeht). Ihr Maximalrang über $w \in X$ ist daher exakt $\kappa$ und zugleich gleich $\max_w \dim(R_z|_{\langle v, x, w \rangle \otimes Y}) - (5 + \rho)$, also intrinsisch und symmetrisch in den Richtungen.
   - Bei $\kappa = 1$ bildet $\{ev_w : w \in X\}$ einen linearen Raum von Abbildungen $R_{v,x} \to Y^*$ vom Rang $\le 1$. Ein solcher Raum hat charakteristikfrei entweder eine gemeinsame Bildgerade $F \beta_{v,x} \subset Y^*$ oder ein gemeinsames Funktional $\alpha_0 \in R_{v,x}^*$ (andernfalls hätte die Summe zweier passender Elemente Rang 2). Ein gemeinsames Funktional gäbe wegen $d \ge 2$ einen nichttrivialen gemeinsamen Kern $\ker \alpha_0 \subseteq R_{v,x}$ der Dimension $d - 1 \ge 1$, während $r(w, -) = 0$ für alle $w \in X$ sofort $r = 0$ erzwingt. Also gilt $R_{v,x} \subseteq X^* \otimes F \beta_{v,x}$.
   - Für jedes Tripel $(v, x, y)$ mit generischen Paaren $(v, x)$ und $(x, y)$ hat $R_{v,x,y} = \ker(ev_y|_{R_{v,x}})$ Dimension mindestens $d - 1 \ge 1$. Ein Nichtnullelement liegt in $(X^* \otimes F \beta_{v,x}) \cap (X^* \otimes F \beta_{x,y})$, also $F \beta_{v,x} = F \beta_{x,y}$. Über eine Zwischenrichtung $y$ (bzw. für vier generische Richtungen $(v, x, v', x')$) folgt die Unabhängigkeit der Geraden $F\beta \subset Y^*$ von der Paarwahl; insbesondere ist $F\beta$ über $F$ definiert.
   - Für $P_\beta = \{p \in X^* : p \otimes \beta \in R_z\}$ gilt $R_{v,x} = (P_\beta \cap \langle v, x \rangle^\perp) \otimes F\beta$ für alle generischen Paare $(v, x)$. Da $\dim P_\beta \ge d \ge 2$, sind die Auswertungen an einem generischen Paar $(v, x)$ auf $P_\beta$ surjektiv auf $F^2$, also $\dim P_\beta = d + 2$.
   - Einschränkung auf $X \otimes \ker \beta$ ($p = 5, b = 4$) liefert nach dem Rechtecklemma Rang $\ge 5 + 4 = 9$, während Abzug von $P_\beta \otimes F\beta$ höchstens $(5 + l) - (l - \rho + 2) = 3 + \rho$ lässt.

   Anwendung auf die einzelnen Tabellenzeilen:
   - **`52`, $D_2$, alle $\gamma \in \{0, 1, 2\}$ (`fällt`, §3.1):** $(\rho, l, \delta) = (4, 7, 2)$, $\kappa = 1$, $d = 3 \ge 2$. Obergrenze $3 + 4 = 7 < 9$ (sogar $< 8$). **Trägt** (3 Zustände fallen).
   - **`78`, $D_1$, beide $\gamma \in \{0, 1\}$ (`fällt`, §3.1):** $(\rho, l, \delta) = (5, 7, 0)$, $\kappa = 1$, $d = 2 \ge 2$. Obergrenze $3 + 5 = 8 < 9$. **Trägt** (2 Zustände fallen).
   - **`80`, $D_0, D_1, D_2$, und `81`, $D_0, D_1$, alle $\gamma$ (`fällt`, §3.1):** $(\rho, l, \delta) = (5, 8, 0)$, $\kappa = 1$, $d = 3 \ge 2$. Obergrenze $3 + 5 = 8 < 9$. Dies schließt alle 6 Zustände von 80 und alle 3 Zustände von 81 unabhängig von ZF aus. **Trägt** (9 Zustände fallen).
   - **`82`, $D_0$ (`bedingt`, §3.1 für $\kappa = 1$, offen für $\kappa = 2$):** $(\rho, l, \delta) = (5, 8, 0)$. Für den Zweig $\kappa = 1$ gilt $d = 3 \ge 2$, Obergrenze $8 < 9$, fällt; der Zweig $\kappa = 2$ bleibt offen. **Trägt.**

4. **`71`, $D_2$, $g_1, g_2$ (`fällt`, §3.2) und `71`, $D_2 g_0$, sowie `75`, $D_1 g_0$ (`fällt nicht`, §3.2):**
   Nachprüfung von §3.2 bei ID 71 ($\dim R_z = 5 + 5 = 10$, $\Delta = 2$, $T = AD^\vee$ von Kodimension $2 - \gamma$ in $H^\vee$):
   - *Unabhängigkeit kleiner Punktgruppen:* Zwei verschiedene Produktpunkte mit gleichem linken Faktor ergäben auf dem Annullator dieses Faktors ($4 \times 5$) Rang $\le 10 - 2 = 8 < 9$ (Rechtecklemma), rechts analog. Daher sind je drei verschiedene Produktpunkte linear unabhängig (Matrixrang-2-Argument). Wären drei linke Faktoren abhängig (Spann Dimension 2), bliebe auf deren Annullator ($3 \times 5$) Rang $\le 10 - 3 = 7 < 8$ (Rechtecklemma), rechts analog. Daraus folgt wie in §2.2 per Rangungleichung ($3 + 3 - j > 0$ für $j = 4, 5$), dass je höchstens fünf verschiedene Produktpunkte linear unabhängig sind.
   - *Blockrang $\le 4$:* Nach BLOCK5 (`chatgpt-525-werkzeuge.md` §5) zerfällt $T = \bigoplus_I T_I$ mit linkem Zeilenspann der Dimension $k_I = \dim A_I \le 1 + \gamma \le 3$ auf jedem Block $I$. Ergänzung des linken Blockträgers auf Dimension 3 und Übergang zum Annullator ($2 \times 5$) lässt nach SN Rang $\ge 2 + 5 - 1 = 6$, sodass der Produktrang auf Block $I$ höchstens $10 - 6 = 4$ ist. Da je fünf verschiedene Produktpunkte unabhängig sind, trägt Block $I$ höchstens vier verschiedene projektive Produktpunkte, und diese sind linear unabhängig.
   - *Gruppenweise Auswertung von (F5):* In $0 = \sum_{i \in I} h_i (a_i/u_i) \otimes b_i$ verschwindet die Summe daher auf jeder Produktpunkt-Gruppe $I_P$ einzeln; da $a_i/u_i$ auf $I_P$ konstant ist, gilt $\sum_{i \in I_P} h_i b_i = 0$. Bei projektiv bewegtem linken Pencil sind die $a_i$ auf $I_P$ konstante Vielfache voneinander (Gradschluss: $\deg(\alpha) \le 1$ und $\deg(z\alpha) \le 1 \implies \alpha \in k^\times$), sodass $C_i/u_i$ gruppenkonstant ist und die erste (F5)-Summe auf $I_P$ verschwindet; bei statischem linken Pencil ist ihr Beitrag ein Vielfaches des Produktpunkts $P$. Symmetrisch sind bei bewegtem rechten Pencil die $b_i = \beta_i b_{i_0}$ konstante Vielfache, also erzwingt $\sum_{i \in I_P} h_i b_i = 0$ sofort $\sum h_i \beta_i = 0$ und damit $\sum_{i \in I_P} h_i J_i = 0$ in der zweiten (F5)-Summe; bei statischem rechten Pencil ist der Beitrag wieder ein Vielfaches von $P$. Die Unabhängigkeit der Produktpunkte auf $I$ identifiziert beide (F5)-Darstellungen gruppenweise. Somit bleiben nur beidseits statische Gruppen, deren Produktpunkte (nach Division durch den nichtverschwindenden skalaren Faktor) in $R^c$ liegen.
   - *Hüllenschranke gegen (CONE):* Ganz $T$ liegt also in $R^c$, daher $\dim R_z - \dim R^c \le 2 - \gamma$. Ergänzen von $R^c$ um $s \le 2 - \gamma$ originale Produktzeilen (je höchstens drei Koeffizienten) liefert einen konstanten Oberraum von $R_z$ der Dimension $\le (10 - s) + 3s = 10 + 2s \le 10 + 2(2 - \gamma)$. (CONE) aus `chatgpt-525-rest-v.md` §2.2 verlangt mindestens 13 (charakteristikfrei). Damit fallen $\gamma = 1$ ($\le 12$) und $\gamma = 2$ ($\le 10$). Bei 71 mit $\gamma = 0$ ($\le 14$) und bei 75 mit $\Delta = 1, \gamma = 0$ ($\dim R^+ = 13$) ergibt sich kein Widerspruch; beide bleiben zu Recht offen. **Trägt** (2 Zustände von 71 fallen; 71/$D_2 g_0$ und 75/$D_1 g_0$ bleiben offen).

---

### 1.3 Prüfpunkt 3: Anwendung bei $\langle 4,2,6\rangle$ auf `(5,8,12,0,1)` mit $\Delta = 1, \gamma = 0$, und Zweige mit vollem Faserbild (§4)

**Urteil: trägt.** **Erste Lücke: keine.**

**1. Zweige mit vollem Faserbild $P_T$ ($\operatorname{rk} T = 4$, §4):**
In `opus-gegenlesung-4m-m6-m7.md` §7 und `antigravity-rest-4m-m6-m7.md` §§3.3, 4.1, 6 sind genau die vier genannten Zustände bei $t = 2, l - \rho = 3, \Delta = 1, \gamma = 0$ auf die Alternative $X^* \otimes K_1 \subset R_z$ (konstantes $K_1$) oder exaktes konstantes $P_T = \langle p \otimes Tp \rangle \subset R_z$ mit $\operatorname{rk} T = 4$ reduziert:
- $m = 6$: `(5,8,13,1,0)`, `(5,8,12,0,1)`, `(5,8,13,0,1)` (je bei $q = 4$, beim dritten zusätzlich $t = 3$ offen);
- $m = 7$: `(6,9,14,0,1)` (bei $q = 5$).

Für injektives $T : X^* \to Y^*$ ($\dim X^* = 4$) hat $P_T$ charakteristikfrei Dimension $10$ (vier Diagonalprodukte $e_i^* \otimes T e_i^*$ und sechs Summen $e_i^* \otimes T e_j^* + e_j^* \otimes T e_i^*$, ohne Faktor 2). Einschränkung von $R_z$ auf $X \otimes (\operatorname{im} T)^\perp$ verliert $P_T \subseteq X^* \otimes \operatorname{im} T$:
- Bei $m = 6, l = 8$ ($\dim R_z = 14$): auf $4 \times 2$ bleibt Rang $\le 14 - 10 = 4 < 5 = 4 + 2 - 1$ (schon nach SN).
- Bei $m = 7, l = 9$ ($\dim R_z = 16$): auf $4 \times 3$ bleibt Rang $\le 16 - 10 = 6 < 7 = 4 + 3$ (Rechtecklemma §2.2).

Damit fällt der $P_T$-Zweig mit $\operatorname{rk} T = 4$ in allen vier Zuständen.

**2. Kommutationsrechnung nach Abzug einer Geraden (§4.1: $n = 4, m = 6, l = 8, s \ge 1, X^* \otimes F\beta \subset R_z \implies h \ge 13$):**
Alle Teilschritte wurden vollständig nachgerechnet:
- *Dimension auf $H = \ker \beta$:* Da $X^* \otimes F\beta \subseteq R_z$ den gesamten Kern der Einschränkung von $R_z$ auf $X \otimes H$ ausschöpft (Dimension 4), gilt $\dim p(X, H) = (6 + 8) - 4 = 10$.
- *Rückkehr im Hyperraum $H$:* Für $0 \ne d \in D$ über $F$ und seine eindeutige Rückkehr $E : X \to Y$ mit $p(x, d) = p(v, E(x))$ liegt $x \otimes d - v \otimes E(x)$ in $R_z^\perp$. Paarung mit $\alpha \otimes \beta \in R_z$ für alle $\alpha \in X^*$ gibt $x \beta(d) = v \beta(E(x))$ für alle $x \in X$. Ein zu $v$ unabhängiges $x$ erzwingt $\beta(d) = 0$ und $\beta(E(x)) = 0$, also $d \in H$ und $E(X) \subseteq H$. Nach SN ist $E$ injektiv ($\dim E(X) = 4$).
- *Identifikation $\operatorname{Sym}^2 X \xrightarrow{\sim} p(X, H)$:* Mit $\mu = b(d)/u$ gilt $b(E(x)) = \mu a(x)$ und $u \cdot p(x, E(y)) = \mu a(x) a(y)$. Ableiten für konstante Basisvektoren $e_i$, Multiplikation mit $a(e_j)$ und Anwendung von $W$ geben mittels (B4) wie in (PR) aus `chatgpt-525-rest-t.md` §2.1:
  $$W(\dot \mu a(e_i) a(e_j)) = -e_j \otimes E(e_i) - e_i \otimes E(e_j)$$
  (der Term mit $\dot E(e_i)$ verschwindet unter $W(ab) = 0$, auch für rationales $E$). Jede Relation $\sum_{i \le j} c_{ij} \mu a(e_i) a(e_j) = 0$ mit $c_{ij} \in F$ impliziert koordinatenweise $\sum_{i \le j} c_{ij} \dot \mu a(e_i) a(e_j) = 0$ (ohne Differentiation der $c_{ij}$). Anwenden von $W$ und die Injektivität von $E$ liefern $c_{ij} = 0$ für $i < j$ und $2 c_{ii} = 0$. In Charakteristik 2 ergibt Erweiterung erst *nach* der Ableitung auf $\bar F$ mit $\alpha_i^2 = c_{ii}$ und $w = \sum \alpha_i e_i$ die Gleichung $p(w, E(w)) = 0$ über $\bar F$, also $w = 0$ nach SN über $\bar F$. Da $\dim \operatorname{Sym}^2 X = 10 = \dim p(X, H)$, ist $x y \mapsto p(x, E(y))$ ein Isomorphismus $\operatorname{Sym}^2 X \xrightarrow{\sim} p(X, H)$.
- *Kommutationszählung:* Der Raum $\mathscr C = \operatorname{span}\{x \otimes p(y, b_0) - y \otimes p(x, b_0)\} \subset X \otimes P$ hat nach CDIM (`chatgpt-4m-paket-a9-1.md` §4.2, gültig unabhängig von Sättigung und Konstanz von $R_z$) Dimension $3m + h = 18 + h$ (nachgerechnet über die auf $\mathscr C$ injektive Projektion nach $P^3$, mit $B^3$ der Dimension 18 und Koszulbild in $L^3$ vom Rang $h$).
  1. Für $b_0 \in E(X) \subset H$ spannen die Kommutationen in $X \otimes \operatorname{Sym}^2 X$ exakt $\ker(X \otimes \operatorname{Sym}^2 X \to \operatorname{Sym}^3 X)$ auf (Dimension $40 - 20 = 20$, charakteristikfrei).
  2. Für $b_1 \in H \setminus E(X)$ sei $Q(x) \in \operatorname{Sym}^2 X$ das Urbild von $p(x, b_1)$. Die zugehörige Abbildung $\mathscr B : \Lambda^2 X \to \operatorname{Sym}^3 X$, $x \wedge y \mapsto x Q(y) - y Q(x)$ (wohldefiniert auch in Charakteristik 2), hat über $\bar F$ keinen zerlegbaren Nichtnullbivektor im Kern: Aus $x Q(y) = y Q(x)$ mit unabhängigen $x, y$ folgt im Polynomring $Q(x) = xL$, also $p(x, b_1 - E(L)) = 0$ gegen SN über $\bar F$ (da $b_1 \notin E(X_{\bar F})$). Das Klein-Quadrik-Kriterium $p_{12} p_{34} - p_{13} p_{24} + p_{14} p_{23} = 0$ (`chatgpt-4m-paket-a9-1.md` §4.2, auch in Charakteristik 2) liefert $\dim \ker \mathscr B \le 1$, also $\operatorname{rk} \mathscr B \ge 5$. Zusammen $\dim(\mathscr C \cap (X \otimes p(X, H))) \ge 25$.
  3. Für $b_2 \notin H$ ($\beta(b_2) \ne 0$) induziert $x \mapsto p(x, b_2) \bmod p(X, H)$ einen Isomorphismus $\psi : X \xrightarrow{\sim} P/p(X, H)$ (da der Annulator von $p(X, H)$ genau $X^* \otimes F\beta$ ist). Im Quotienten $X \otimes (P/p(X, H)) \cong X \otimes X$ liefern die Kommutationen mit $b_2$ die sechs Tensoren $e_i \otimes e_j - e_j \otimes e_i$ ($1 \le i < j \le 4$), die auch in Charakteristik 2 linear unabhängig sind.
  4. Insgesamt $18 + h = \dim \mathscr C \ge 20 + 5 + 6 = 31$, also $h \ge 13$.

Für `m = 6, (5,8,12,0,1)` mit $\Delta = 1, \gamma = 0$ ($h = 12$) sind damit beide Restzweige ($K_1$ und $P_T$ vom Rang 4) ausgeschlossen; der Zustand fällt ganz. Die übrigen $\langle 4,2,6\rangle$- und $\langle 4,2,7\rangle$-Zeilen der Prüftabelle §7 stimmen mit `opus-gegenlesung-4m-m6-m7.md` §7 überein.

---

### 1.4 Prüfpunkt 4: Das lokale Blockmodell zur Frage $e \le 1$ (§5)

**Urteil: trägt.** **Erste Lücke: keine.**

**Rechnerische Nachprüfung (§§5.1–5.2).** Über $\mathbb F_8(z)$ (Charakteristik 2) wurden alle Formeln über dem Funktionenkörper symbolisch nachgerechnet:
- Die 64 Zeilen ($s' \in \{2, 5\}$, Gruppen I/II, $d \in \{0, 1\}$, $t \in \mathbb F_8$) bestehen aus echten linearen Pencils in $z$ mit $a = u(1, Q)$ und $b = \lambda(z, Q)$ je Kopie.
- In jeder Kopie spannen die normierten Produkte $(z, Q, zQ, Q^2)$ den Dreiraum $\{M_{21} = z M_{12}\}$, während die drei Koeffizienten der Originalprodukte den ganzen Viererraum aufspannen; somit $g = 6$, $\dim G^+ = 8$, $e = 2$, linker und rechter Träger konstant und voll.
- Die per Vandermonde definierten Gewichte $w_i$ erfüllen in Charakteristik 2 exakt $M_j = 0$, $R_j = L_j = [j = s']$ ($0 \le j \le 7$, über $\dot\lambda/\lambda = \frac{1}{z(1+dz)} = \frac{1}{z} + \frac{d}{1+dz}$ in Gruppe I) und $\sum_i w_i Q_i^j \dot Q_i = 0$ ($0 \le j \le 6$; auch im Randfall $j = 5$, bei dem in (F5) der Eintrag $Q_i^{j+1} \dot Q_i = Q_i^6 \dot Q_i$ mit dem Moment der Ordnung 7 auftritt).
- Für $h_j = (w_i Q_i^j / \lambda_i)_i$ ($0 \le j \le 5$) gelten $h_j \perp P$ sowie übereinstimmend beide (F5)-Formeln mit der angegebenen Basis $\phi_0, \dots, \phi_5$ von $G_z$.
- Auf den sieben Zeilen $t \in \mathbb F_8^\times$ von Gruppe I, $d = 1, s' = 2$ lösen $w_t = (1 + z) f^{-2} t^5$ ($w_0 = 0$) eindeutig das Momentsystem; alle sieben Gewichte sind nichtnull und die $Q_t = t z/(1+z)$ paarweise verschieden, sodass $h_0, \dots, h_6$ linear unabhängig sind. Damit gilt $D^\vee = \langle h_0, \dots, h_4 \rangle$, $A D^\vee = H^\vee = \langle h_0, \dots, h_5 \rangle$, also lokal $\Delta = \gamma = 1$.
- *Fehlende Konstanz von $W$:* Wäre $h_j = \phi_j W \operatorname{diag}(u)$ mit konstantem $W$, so folgte $(\phi_5 W)_i = Q_i^5 (\phi_0 W)_i$ auf den sieben genannten Zeilen mit $(\phi_0 W)_i \ne 0$. Da $\phi_0$ konstant (also $(\phi_0 W)_i$ konstant) und $\phi_5$ linear in $z$ ist, hätte die rechte Seite bei $z = 1$ einen Pol fünfter Ordnung, während die linke Seite polynomial ist. Widerspruch.

**Was das Modell zeigt:**
- Die lokalen Blockaxiome aus Paket A §5.1 — also Produktdarstellung von $G_z$ mit $\dim S = 2$ und konstantem rechtem Träger, $H^\vee \perp P$, beide Paarungsformeln (F5) als Isomorphismus $H^\vee \xrightarrow{\sim} G_z$ sowie das lokale Wachstum $D^\vee \subset A D^\vee = H^\vee$ um eins ($\Delta = \gamma = 1$) — **erzwingen $e \le 1$ nicht** (das Modell hat $g = 6$, $e = 2$). Jeder künftige Beweis von $e \le 1$ bei $\Delta = \gamma = 1, \dim S = 2$ muss daher über diese lokalen Blockgleichungen hinausgehen (etwa die Konstanz von $W$, globale (B4)-Identitäten, SN oder die Einbettung in den Gesamtraum verwenden).

**Was das Modell nicht zeigt:**
- Es widerlegt $e \le 1$ für echte Bilinearzerlegungen von $\langle 4,2,m\rangle$ **nicht** (es besitzt kein konstantes $W$, prüft weder SN noch globale (B4)-Identitäten noch die Verknüpfung mit dem Restraum).
- Es ist zudem spezifisch in Charakteristik 2 konstruiert. Astra grenzt Reichweite und Grenzen in §§0 und 5 präzise und zutreffend ab.

---

### 1.5 Prüfpunkt 5: Die Programme (`block.py`, `states.py`, `ausgabe.txt`)

**Urteil: trägt.** **Erste Lücke: keine.**

**Ausführung.** Der Lauf `(python3 -I block.py && python3 -I states.py) | diff -u ausgabe.txt -` im Ordner `erkundung/n2n/codex-astra-werkzeug-s0/` terminiert in unter einer Sekunde mit Exit-Code 0; die Ausgabe ist **byteweise identisch** mit `ausgabe.txt`.

**Was die Programme tatsächlich testen:**
- `block.py` implementiert $\mathbb F_8 = \mathbb F_2[T]/(T^3 + T + 1)$ und wertet das lokale Blockmodell aus §5 an allen sechs polfreien endlichen Stellen $z \in \mathbb F_8 \setminus \{0, 1\}$ aus. Es prüft an jeder dieser sechs Stellen: `rank(chain) == 7` (Unabhängigkeit von $h_0, \dots, h_6$), `rank(p) == 6` ($\dim G_z = 6$), `rank(ab + cj + mid) == 8` (da $\operatorname{span}(a \otimes b, C \otimes J, C \otimes B + A \otimes J) = \operatorname{span}(A \otimes B, C \otimes B + A \otimes J, C \otimes J)$ in Charakteristik 2, ist dies exakt $\dim G^+ = 8$), $h_j \perp P$, Gleichheit beider (F5)-Paarungen, Übereinstimmung mit der Zielmatrix $\phi_j$ und $\operatorname{rk}(\phi_0, \dots, \phi_5) = \operatorname{rk}(P + \langle \phi_j \rangle) = 6$. Es testet *nur* endliche Spezialisierungen, nicht symbolisch über $\mathbb F_8(z)$ (das steht im Text in §5).
- `states.py` ist ein reines Buchhaltungs- und Zählskript (wie auch im Docstring vermerkt: *„No geometric claims are tested here.“*). Es liest die 13 `ID`-Blöcke (24 bzw. 27 Zustände) aus `opus-werkzeuge-n2m-allgemein/ausgabe.txt` und die 17 offenen Zeilen aus `opus-gegenlesung-4m-m6-m7.md` §7 ein, prüft die arithmetischen Ungleichungen (`5 < 6`, `r - loss < 9`, `4 < 5`, `6 < 7`, `30 < 31`) und wendet die als Fallregeln fest codierten Ausschlüsse (IDs 21/63 für SL5, ID 71 für §3.2, $\kappa = 1$-Zweige für §3.1, vier Profile bei $m = 6, 7$) auf die Zustandslisten an. Die geometrischen Lemmata und Eingänge selbst werden nicht durch `states.py` geprüft. Das stimmt genau mit Astras Beschreibung in §6 überein.

---

## 2. Teil 2: `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §3.3

### 2.1 Prüfpunkt 1: Trägt die Abkürzung aus §3.3 für $4 \le n \le m$?

**Urteil: trägt.** **Erste Lücke: keine.**

Wir prüfen die vier Bestandteile von §3.3 gegen `chatgpt-stapleton-plus-eins.md` (im Folgenden S1; $a = p - 1 \ge 2$, $d = n - 1 \ge 3$, $b = am$, $4 \le n \le m \implies m \ge d + 1$):

1. **Herleitung der schwachen Fassung (7w): $j + B_* \ge m + d$.**
   Sei $\iota_1 : X \otimes Y \hookrightarrow X \otimes U$ die Einbettung $x \otimes y \mapsto x \otimes (y, 0, \dots, 0)$ auf die erste Scheibe.
   - Da $\operatorname{row} M = \operatorname{im}(M^* : P^* \to (X \otimes U)^*)$ gilt, folgt aus $(M \circ \iota_1)^* = \iota_1^* \circ M^*$ exakt $\iota_1^*(\operatorname{row} M) = \operatorname{row}(M \circ \iota_1)$. Dessen Dimension ist $\operatorname{rk}(M \circ \iota_1) = \dim \sum_{i=0}^d q_{x_i} B(S_1)$ mit $S_1 = \{(y, 0, \dots, 0) : y \in Y\} \subseteq U$, $\dim S_1 = m$.
     *(Kleiner Notationshinweis ohne mathematische Folge: In §3.3 Z. 110 schreibt Opus $S_1 = \{B_{(y,0,\dots,0)}\}$ und zugleich $q_{x_i} B(S_1)$; korrekt ist $S_1 = \{(y, 0, \dots, 0) : y \in Y\} \subseteq U$ bzw. $\{v_1 y^T : y \in Y\} \subseteq M_{p \times m}(F)$ und Bildraum $\sum_{i=0}^d q_{x_i} B(S_1)$.)*
   - Aus S1 (5) gilt $R^{\oplus a} \subseteq \operatorname{row} M \subseteq (X \otimes Y)^{*\oplus a}$ mit $\dim R = j$ und $\dim(\operatorname{row} M) = aj + B_*$, also $\operatorname{row} M = R^{\oplus a} \oplus C$ mit $\dim C = B_*$. Unter der Dualprojektion $\iota_1^* : (X \otimes Y)^{*\oplus a} \to (X \otimes Y)^*$ auf die erste Komponente gilt $\iota_1^*(R^{\oplus a}) = R$, mithin
     $$\dim \iota_1^*(\operatorname{row} M) = \dim(R + \iota_1^*(C)) \le \dim R + \dim C = j + B_*.$$
   - Lemma 8 für allgemeine innere Dimension $p$ (siehe §2.2 unten) liefert mit $\dim S_1 = m \ge 1$ über SN auf $F$ (ohne algebraischen Abschluss)
     $$\dim \sum_{i=0}^d q_{x_i} B(S_1) = \dim \sum_{i=0}^d A_{x_i} B(S_1) \ge \dim S_1 + d = m + d.$$
   - Zusammen folgt (7w): $j + B_* \ge m + d$ — und zwar **unbedingt für jedes $j$**, ohne Fallunterscheidung nach $j \le m + d - 1$ und ohne Segre-Geometrie.

2. **Allgemeiner Fall: $(d, a) \ne (3, 2)$, $4 \le n \le m$.**
   Unter $r \le (n + p)m + n - 2$ ($e \le d - 1$) gilt $b = am \ge 2(d + 1) > d$, also (1) $\rho \ge d$. Wie in S1 §6 erzwingt (12) zunächst $e = d - 1$ (wegen $a \ge 2$) und außerhalb von $(d, a) = (3, 2)$ wegen $a(d - 1) - 1 > d$ weiter $\rho = d$.
   S1 (8) gilt unbedingt aus (4) und $B_* = am + l - aj$:
   $$j + B_* \le m + l + (a - 1)(de - h).$$
   Einsetzen von $l = d + q$, $e = d - 1$ und (2) $h \ge (d - 1)d + \delta + \frac{d-2}{2} q$ gibt exakt
   $$j + B_* \le m + d + \left(1 - \frac{(a - 1)(d - 2)}{2}\right) q - (a - 1)\delta.$$
   Vergleich mit (7w) liefert $(a - 1)\delta \le \bigl(1 - \frac{(a - 1)(d - 2)}{2}\bigr) q$. Für $d \ge 3, a \ge 2, (d, a) \ne (3, 2)$ gilt stets $(a - 1)(d - 2) \ge 2$, sodass die rechte Seite $\le 0$ ist. Mit $a - 1 \ge 1$ folgt $\delta = 0$, aus (1) also $k \le \rho = d$. Wegen $n \le m$ gilt $s = am - k \ge 2(d + 1) - d = d + 2 \ge 2$, womit die Zweikernbarriere (10) $k \ge 2d - 1 > d$ erzwingt. Widerspruch.

3. **Ausnahmefall $n = 4, p = 3$ ($d = 3, a = 2, m \ge 4$).**
   - S1 (14) folgt ohne (7) direkt aus (1), (2), (6) und (10) (mit $b = 2m \ge 8 \implies s \ge 3 \ge 2$): $e = 2$, $\rho = 3$, $\delta = 1$, $k = 5$, $\mathcal A B(D_R) = B$. Insbesondere spannen die Rückkehrabbildungen $G_1, G_2, G_3 : D_R \to U' = U/D_R$ den ganzen Raum $U'$ auf ($\dim U_* = \dim U' = k = 5$) und erfüllen (11) $f_i G_j = f_j G_i$.
   - S1 §7.1 (ebenfalls ohne (7)) liefert $t = \lceil q/2 \rceil \le 2$ (da $C_i(T) = 0$ auf der Geraden $T \subset U_0$), $q \le 4$ und $h \ge 7 + t$.
   - Kombination von (7w) und (8) ergibt $m + 3 \le j + B_* \le m + (3 + q) + (6 - (7 + t)) = m + 2 + q - t$, also $q \ge t + 1$. Mit $t = \lceil q/2 \rceil \le 2$ entfallen $q = 0, 1$, und es bleiben $(q, t) \in \{(2, 1), (3, 2), (4, 2)\}$.
   - Die Kopplungsschranke $\dim U_* + 2q \le 3t + \dim U'$ liefert wegen $\dim U_* = \dim U' = 5$ sofort $2q \le 3t$. Dies schließt $(q, t) = (2, 1)$ ($4 > 3$) und $(q, t) = (4, 2)$ ($8 > 6$) aus. Übrig bleibt allein $(q, t) = (3, 2)$, das in S1 §7.4 ohne (7) ausgeschlossen wird.

4. **Unabhängige ganzzahlige Gegenprobe.** Eine eigene Python-Aufzählung im Bereich $n \in [4, 12], p \in [3, 5], m \in [4, 12]$ reproduziert alle Angaben in Opus §3.3 exakt: Für $n \le m$ überlebt mit (7w) und `coupling_bound` einzig $(n, p, e, \rho, \delta, q, k, t) = (4, 3, 2, 3, 1, 3, 5, 2)$; ohne `coupling_bound` kommen genau $q = 2$ ($t = 1$) und (ab $m \ge 5$) $q = 4$ ($t = 2$) hinzu; für $n > m$ überleben genau Profile mit $(p - 1)m \in \{n - 1, n\}$ (z. B. $\langle 8,3,4\rangle, \langle 9,3,4\rangle$).

---

### 2.2 Prüfpunkt 2: Liefern die Lean-Fassungen von `lemma8` und `coupling_bound` genau das Benutzte?

**Urteil: trägt.** **Erste Lücke: keine.**

Eine direkte Prüfung der beiden Lean-Dateien ergibt ein differenziertes Bild, das mit Opus’ eigener Einordnung in §§3.3 und 4.1–4.2 genau übereinstimmt:

1. **`coupling_bound` (`erkundung/n2n/lean/paket-n4/N4Relation.lean`, Zeilen 72–159): liefert exakt und unverändert das Benutzte.**
   Die Signatur lautet:
   ```lean
   theorem coupling_bound
     {K U Q Dv} [Field K] [AddCommGroup U] [Module K U] [FiniteDimensional K U]
     [AddCommGroup Q] [Module K Q] [AddCommGroup Dv] [Module K Dv]
     (f : Fin 3 → U →ₗ[K] Q) (G : Fin 3 → Dv →ₗ[K] U)
     (hC : ∀ i j y, f i (G j y) = f j (G i y)) :
     finrank K (⨆ j, LinearMap.range (G j) : Submodule K U) + 2 * qRank f
       ≤ 3 * tRank f + finrank K U
   ```
   - Der Satz ist **vollständig abstrakt** (kein `BilinearAlgorithm`, kein `Fin 2`, kein `FiniteDimensional K Q`, kein `kerD f = ⊥`, keine Charakteristikeinschränkung).
   - Einzige inhaltliche Voraussetzung ist `hC`, also wörtlich die Kopplungsidentität (11) $f_i G_j = f_j G_i$ auf `U := U' = U/D_R`, `Q := P/B` (oder `F^r/B`), `Dv := D_R`.
   - Die Definitionen passen exakt zu S1 §7.1: `quotF f` (`YangN4Lemma13.lean` Z. 340) sind die Abbildungen $\bar f_2, \bar f_3 : U' \to Q / \operatorname{im} f_1$; `qRank f` (`N4Quotient.lean` Z. 229) ist $\dim(\operatorname{im} \bar f_2 + \operatorname{im} \bar f_3) = q$; `tRank f` (`N4Quotient.lean` Z. 225) ist $\operatorname{rk}(u \mapsto (\bar f_2(u), \bar f_3(u)))$. Da in S1 §7.1 der erste Schur-Koeffizient $D_f = 0$ erzwingt, verschwinden $\bar f_2, \bar f_3$ auf $N = \ker f_1$, sodass `tRank f` exakt mit $t = \operatorname{rk}(C_2, C_3)$ aus S1 §7.1 übereinstimmt.
   - Der Beweis in `N4Relation.lean` Z. 92–159 enthält kein `sorry` und verwendet nur Standard-Lineare-Algebra (`P1`, `P2`, `mSpace f`, `range_G_zero_le_mSpace`).

2. **`lemma8` (`lean/YangBounds/YangN4Haupt.lean`, Zeilen 702–782): im Typ an `Fin 2` gebunden, im Beweiskörper `Fin 2`-frei und wörtlich auf `Fin p` übertragbar.**
   Die vorhandene Signatur lautet:
   ```lean
   theorem lemma8 {d m r : ℕ} (alg : BilinearAlgorithm K (d + 1) 2 m r)
     (h1 : SN1 alg) (h2 : SN2 alg) (S : Submodule K (Matrix (Fin 2) (Fin m) K))
     (hS : S ≠ ⊥) :
     finrank K S + d ≤ finrank K (⨆ i, S.map (fv alg i) : Submodule K (Fin r → K))
   ```
   - *Abgrenzung:* Als existierendes Lean-Theorem in `YangN4Haupt.lean` ist `lemma8` typmäßig auf `p = 2` festgelegt und kann daher für $p \ge 3$ **nicht direkt ohne Anpassung aufgerufen** werden. Opus weist genau darauf in §3.3 (Z. 114), §4.1 (Z. 140) und §4.2 (Etappe E1: `angepasst`) ausdrücklich hin.
   - *Wörtliche Übertragbarkeit:* Die Zeilen 709–782 von `YangN4Haupt.lean` verwenden `Fin 2` an keiner einzigen Stelle. Sie nutzen allein (i) `G5` (Injektivität von `fv alg 0`, folgend aus `SN1` und der Injektivität von `bvec`), (ii) `SN1` ($\forall k, (A_{x_0})_k \ne 0$, in Z. 766), (iii) `SN2` ($\forall v \ne 0$, lineare Unabhängigkeit der $d + 1$ Vektoren `fv alg i v`, in Z. 758) und (iv) das Fahnenargument `YangN3Teil3.flag j₀` in `Fin r → K`. Derselbe Beweis gilt wörtlich für `Matrix (Fin p) (Fin m) K` (oder noch allgemeiner für einen abstrakten Vektorraum `V` mit injektivem `bvec : V →ₗ[K] (Fin r → K)` und `a : Fin (d + 1) → Fin r → K` unter `SN1`/`SN2`).
   - *Normierungsdetail:* `YangN4Haupt.lemma8` misst $\dim \sum_{i=0}^d A_{x_i} B(S)$ (unnormiert), während S1 (7w) $\dim \sum_{i=0}^d q_{x_i} B(S_1)$ mit $q_{x_i} = A_{x_i}/u$ benutzt. Wegen `SN1` ($u_k \ne 0$ für alle $k$) ist koordinatenweise Multiplikation mit $u^{-1}$ ein Automorphismus von `Fin r → F`, sodass beide Dimensionen gleich sind.

---

## 3. Offene Zustände von $\langle 5,2,5\rangle$ (Länge 38) nach dieser Lesung

Relativ zu den Eingängen aus `opus-gegenlesung-525-rest-tv.md` §5 (24 Zustände bei Charakteristik $\ne 2$, 27 Zustände bei Charakteristik 2) fallen durch Teil 1 über jedem Körper 21 bzw. 24 Zustände (einschließlich ID 21 in Charakteristik 2 und der zuvor über das ungeprüfte ZF behandelten $\Delta = 0$-Zustände von 80 und 81 sowie des Zweigs $\kappa = 1$ von 82). Es verbleiben in **jeder Charakteristik** genau die folgenden **drei Zustände**:

| ID | Gruppe | $(\rho, l, h, \delta)$ | $\Delta$ | $\gamma$ | $(\eta_1, \eta_2)$ | Offener Zweig / Zusatzbedingungen | Körperbedingung |
|---:|:---|:---|---:|---:|:---|:---|:---|
| 71 | V | $(5, 5, 15, 0)$ | 2 | 0 | $(0, 0)$ | $\kappa = t = 0$, Konduktor $c = 0$; nach §3.2 gilt $\dim R^c \ge 8$, $\dim R^+ \le 14$ | jeder Körper |
| 75 | V | $(5, 6, 17, 0)$ | 1 | 0 | $(0, 0)$ | $\kappa = 1, t = 2, c = 0$, $R_z$ nichtkonstant, $\dim R^c = 10$, $\dim R^+ = 13$ | jeder Körper |
| 82 | V | $(5, 8, 20, 0)$ | 0 | 0 | $(0, 0)$ | nur Zweig $\kappa = 2, t = 5, c = 0$; $R_z$ konstant ($\dim = 13$), (STATIC38) | jeder Körper |

---

## 4. Abgrenzung

Diese Gegenlesung liegt außerhalb der Projektstufen, ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status. Geändert wurde ausschließlich diese Datei. Keine Mails, keine Posts, keine Einreichung.
