Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung ⟨4,2,8⟩, Länge 50: Pakete A8-1 bis A8-4

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4m-m8.md`.
Lesestand: `3ec4ac620603c2f5143c1fea20c5d726b20598fb` (Merge #1316). Das ist der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält. Angelegt wurde die Datei in `5488d21` („Ablage Pakete A9-2, A8-1, A8-2, A10-Hilfstensoren; Gegenlesungsauftraege je m“). Bis zum Abzweig hat sich auf `main` nichts mehr geändert.

Gelesen: die vier Berichte `chatgpt-4m-paket-a8-1.md` bis `-a8-4.md` vollständig. Dazu `opus-restlisten-4m-klein.md` (§§1, 2.4 für m = 8, 4.1), `chatgpt-familie-4m-einheitlich.md` §§1–3, `chatgpt-4210-gesaettigt.md` §§1–3.1, `chatgpt-4m-paket-a9-1.md` §§3–4.1, `chatgpt-4m-paket-a9-2.md` §5 und `chatgpt-n4-beweisfassung.md` (I1, P7). Ich rechne Folgendes als Eingang, ohne es neu zu lesen: Familie (SB, Lemma 2, PZ+, VAR, RH, BLOCK, RP links, statische Restriktion), 4210 gesättigt (KON, ROOT, SV, STR, CDIM), 4211 (VZ, RP, stabiler Zweig), 4212 (CS, EXT, DM, PW, UP, Bildebene), 4213/4214 (CS-Z, KQ), Rest6 (KL, H′, R3, W, W2, K7, SL), n4-Beweisfassung (QS, I1, P7) und den linearen Kneser-Satz über K7.

## 0. Gesamturteil

**hergeleitet (Lesung).** Alle Ausschlüsse der vier Berichte tragen, relativ zu den genannten Eingängen. Ich finde in keinem der zehn Prüfpunkte eine Lücke, die einen behaupteten Ausschluss kippt. Bei einigen Punkten notiere ich Unschärfen in der Darstellung. Keine davon betrifft einen Schluss.

- A8-1: 13 von 15 Zuständen mit Δ = 0 fallen. Offen bleiben (7,9,15,0,1) und (7,10,16,0,1). Die Zeilenzählung in §6 ist richtig gerechnet und behauptet keinen Ausschluss.
- A8-2: 11 von 18 Zuständen mit Δ = 1 fallen. Offen bleiben Nr. 8, 12, 14, 15, 16, 17 und 18. Die Restliste in §2 stimmt.
- A8-3: alle 12 Profile fallen, bei (5,9,13,1,1) beide Zustände Δ = 1 und Δ = 2.
- A8-4: alle 9 Profile fallen.

**hergeleitet (Abdeckung, Prüfpunkt 10).** Die vier Tabellen zusammen decken alle 49 Profile aus Restlisten §4.1 ab, jeweils mit allen Δ-Zweigen, die die Zahlentests übrig lassen. Dazu gehören die fünf Δ = 1-Zweige, die nachträglich A8-2 zugeteilt wurden. Nach meiner Lesung bleiben **neun Zustände offen**: zwei mit Δ = 0 und sieben mit Δ = 1. Kein Zustand mit Schlupf 2 bleibt offen (Tabelle in §4).

**offen.** Daraus folgt nicht $R(\langle4,2,8\rangle)\ge51$. Das Ergebnis hängt an den übernommenen Eingängen und an der Vollständigkeit des Profilfilters. Diese habe ich nicht erneut geprüft.

**Bausteine aus den m = 9-Paketen.** Der Auftrag lässt sie als Eingang zu. Ich habe sie bei m = 8 jeweils selbst nachgerechnet. Mein Urteil hängt deshalb nicht an der Gegenlesung für m = 9.

| Baustein | Quelle | verwendet in | nachgerechnet hier |
|---|---|---|---|
| Wurzel-Starrheit WS1–WS3 | A9-1 §3 | A8-1 §3.2 (als WS8), A8-2 §5.1 (Hüllenfassung) | Prüfpunkte 1, 4 |
| Q20-Transfer, Char. 2 über WEDGE | A9-1 §4.1 | A8-1 §4, A8-2 §5.1 und §5.2 | Prüfpunkte 2, 4, 5 |
| Teilkern mit P7 | A9-4 §6 | A8-4 §5; A8-2 §7.2 (über A8-4 §5) | Prüfpunkt 9; Zahlen von A8-2 §7.2 unter Prüfpunkt 10 |

## 1. Prüfpunkte

### Prüfpunkt 1: A8-1 §§3.2–3.3, WS8 und die sechs Ausschlüsse mit δ = 1

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (nachgerechnet).** Bei Δ = 0 ist R konstant (Familie, Lemma 2). Das gilt auch für die beiden Zustände mit Schlupf 1 (Nr. 14, 15), weil Lemma 2 die Defekte η nicht benutzt.

Zuerst ROOT. Wegen $W(CB)=I$ gilt $\xi=\sum_t g_t(\xi)O_t$ für alle $\xi$, also spannen die $g_t$ ganz $\mathcal L^*$. Ist ein Index aktiv, sind beide Pencils bewegt. Bei einer statischen Seite kürzt man den skalaren Faktor und erhält $C_t\otimes B_t\in R$. An aktiven Indizes ist $d_t\ne0\ne p_t$, und $p_t\otimes d_t$ liegt in R, weil R konstant ist und $z_t\in k$. Daraus folgt $(X\otimes Y)^*=R+X^*\otimes J_*$, also ist p auf $X\otimes T$ injektiv.

Dann NT. Für $y\in N_x$ gilt $x\otimes y-v\otimes y'\in\mathcal L$. Anwenden von $p_t\otimes d_t$ ergibt $p_t(x)d_t(y)=0$, also $N_x\subseteq T$ für generisches x.

Jetzt WS8. $K_T$ bettet sich injektiv in $p(v,Y)$ ein, das nach SN die Dimension 8 hat. Die vier Summanden $v\otimes T$ und $x_i\otimes N_{x_i}$ liegen in verschiedenen linken Komponenten, ihre Summe ist also direkt. Daraus folgt $8-d+3c\le8$.

Der Punkt „voller Sternkern, nicht j“ stimmt. $N_x=\ker(F_x:Y\to L)$ enthält D und hat die Dimension $s+j=8-\rho$. Bei ρ = 6 ist das 2, ob s = 0 oder s = 1. Mit WS8 folgt $d\ge6$. SV (4210 gesättigt §2.3) gibt $d\le\rho-\delta=5$. Die Wurzelformen annullieren dort N und $B_i'(N)$ in U, zusammen $j+\delta$ Dimensionen. Das ist ein Widerspruch für Nr. 4, 5, 7, 8 (A8-1) und für die Δ = 0-Zweige von (6,10,15,1,0) und (6,10,15,1,1).

**Unschärfen.**
1. Der Gleichheitszusatz von WS8 (bei Gleichheit ist s = c) wird für die sechs Ausschlüsse nicht gebraucht. A8-1 sagt das selbst.
2. Bei Nr. 4 und 5 (l = 9) verletzt schon die strikte Wurzelschranke STR den Zustand Δ = 0: 15 < 15 ist falsch. Diese beiden Profile stehen nur deshalb in der Restliste, weil T6 dort die nicht strikte Form SV benutzt. Das ist harmlos.
3. Querprobe: HH aus A8-2 §5.1 gibt mit e = 0 (R konstant) bei l ≤ 10 sofort ρ ≥ 7. Das trifft auf alle 13 ausgeschlossenen A8-1-Zustände zu (alle haben ρ = 6). Es ist dasselbe Material (WS und Q20), nur anders zusammengesetzt. Die Ergebnisse stimmen überein.

### Prüfpunkt 2: A8-1 §4, Q20 und Q10 bei konstantem R ohne Sättigung

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (nachgerechnet).**
- **FR.** Wegen $D\subseteq N_x\subseteq T$ ist p auf $X\otimes D$ injektiv, also auch E. Damit $4s\le8$.
- **Symmetrie.** Sie folgt aus $b(E_yx)=\mu_ya(x)$ mit $\mu_y=b(y)/a(v)$. Dafür braucht man $a_t(v)\ne0$ an jeder Zeile. Das gilt, weil die Zerlegung nulltermfrei und v generisch ist.
- **Konstanter Kern.** p und E sind über k definiert.
- **Bewegte Zeilen.** Dort ist μ konstant: Man wählt konstante Argumente mit den Auswertungen 1 und z, dann sind μ und zμ linear in z.
- **Statische Zeilen.** Dort teilt man durch $u_t^2$ und differenziert.
- **Polare Identität.** Aus $\dot b(E_yx)=\dot\mu_ya(x)+\mu_y\dot a(x)$ folgt nach Multiplikation mit $a(x')$ und mit B4: $W(\dot\mu_ya(x)a(x'))=-x'\otimes E_yx-x\otimes E_yx'$. Zurückziehen über $\mathrm{id}\otimes E$ gibt $y_{ij}=0$ für $i<j$ und $2y_{ii}=0$.
- **Charakteristik 2.** $\Lambda^2X\to X\otimes X$ ist auch dort injektiv: Das Bild von $e_i\wedge e_j$ ist $e_i\otimes e_j+e_j\otimes e_i$. Bei konstantem R ist an statischen Zeilen $g_t=0$. An bewegten Zeilen ist die Einschränkung von $g_t$ gleich $\gamma_t(y)(C_t\wedge A_t)$, denn $B_t(E_yx)=\gamma_tA_t(x)$. Es gilt $c_1f^2+c_2g^2=(\sqrt{c_1}f+\sqrt{c_2}g)^2$. Deshalb erzwingt die Quadratrelation, dass die beiden Linearformen in z abhängig sind, also $(C_t\wedge A_t)(w_1,w_2)=0$. Im abhängigen Fall annullieren alle Funktionale $(w\wedge x)\otimes d'$. Beides widerspricht WEDGE.

Nirgends wird ein Sättigungsdefekt benutzt. Der Randfall 4s = m = 8 bei s = 2 macht E zum Isomorphismus. Dann ist $\bar P$ das Bild von Q20. Die Injektivität gibt $20\le8+l\le18$, ein Widerspruch für Nr. 1, 2, 3, 6, 11, 12, 13. Q10 bei s = 1 ist der Fall $w^2\otimes d'$ desselben Schlusses.

**Unschärfe.** Ohne Injektivität gäbe der Isomorphismus E nur $\dim\bar P\le20$, keinen Widerspruch. Die Injektivität ist also wirklich nötig. A8-1 sagt „schon die Injektivität allein genügt“, das ist richtig.

### Prüfpunkt 3: A8-1 §6, Zeilenzählung

**Urteil: Alle Zahlen stimmen. Keine Lücke gefunden. Ein Ausschluss wird nicht behauptet und folgt auch nicht.**

**hergeleitet (nachgerechnet).**
- **Klassenzerlegung.** Bei Δ = 0 ist $H^\vee=AH^\vee$. Die Klassenprojektoren sind Polynome in einem generischen Element von A, sie zerlegen also $H^\vee$ nach Klassen.
- **Bewegte Klassen.** Dort sind die Pencils k-Vielfache voneinander, also ist $c_x$ auf der Klasse konstant. Für ein dort getragenes $h^\vee$ folgt $\phi(x,y)=c\langle h^\vee,b(y)\rangle=0$, weil $h^\vee\perp P\supseteq B$. Daraus folgen $O_t\in\mathcal L$ für jede bewegte Zeile und (MC).
- **Die beiden Gleichungen.** $\bar W_IM_I=0$ folgt aus $W(ab)=0$, weil die bewegten Spalten von $\bar W$ null sind. $\bar W_I(\dot ab)_I=p$ folgt aus $W(\dot ab)=I$. Auf statischen Zeilen ist $\dot a_t=(\dot u_t/u_t)a_t$. Daraus folgt $\operatorname{rk}M_I\ge\operatorname{rk}p=8+l$, und zwar auch dann, wenn Diagonaleinträge null sind. Mit $\operatorname{im}M_I\subseteq\ker\bar W_I$ folgt (SC): $n_S\ge2(8+l)$.
- **(ROW).** $50-2(8+l)-(24-l)=10-l=\lambda$.
- **(SC-CLASS).** Auf einer statischen Klasse ist $c_x(t)=p_\alpha(x)\kappa_t$, also $R_\alpha\subseteq p_\alpha\otimes Y^*$. Ein statischer Ausgabefaktor der Klasse α wird von allen anderen Klassenfunktionalen annulliert. Damit zerfallen beide Gleichungen nach Klassen, und es folgt $n_\alpha\ge2d_\alpha$. Die Schärfeaussagen (Zeilenraum gleich $R_\alpha$, Bild konstant) folgen durch Dimensionsvergleich.
- **Kopplung mit Q10.** Eine symmetrische Form $p_\alpha\otimes L$ ist null, oder L ist proportional zu $p_\alpha$. Das gilt auch in Charakteristik 2, also sind mindestens zehn statische Klassen nötig. Die sechs Zeilen aus WEDGE sind bewegt. Die Zeilentypen sind getrennt.

Zahlen: Für Nr. 9 gibt es genau zwei Lagen, 34/16 und 35/15. Für Nr. 10 ist $n_S=36$ und $n_M=n_{\rm aktiv}=14$. Die gemischten Klassen und die Ausgabefaktoren sind zueinander dual, und $\operatorname{im}M_z=\ker W$ hat die Dimension 18. Alles stimmt.

**Nebenbefund (§5, außerhalb des Prüfpunkts).** Die Aussage $T\cap Y_*=D$ samt Rang 3 der Einschränkung $J_*\to Y_*^*$ habe ich nachgerechnet. Sie folgt aus $d_t(E_{d_0}x)=\gamma_t(d_0)p_t(x)$, aus $p_t(x)\,C_t(v)=\pm(C_t\wedge A_t)(v,x)$ und aus WEDGE. Auch die d-Bereiche der Tabelle in §5 stimmen: {6, 7} bei Nr. 9 und {5, 6, 7} bei Nr. 10.

### Prüfpunkt 4: A8-2 §5.1, (HH)

**Urteil: trägt. Keine Lücke gefunden.** Für 8 + l + e < 20 folgt ρ + e ≥ 7.

**hergeleitet (nachgerechnet).**
- **(HR).** $\mathcal L^+\subseteq\ker M_z$ gibt SN für $p^+$. $\bar P^+\to\bar P$ ist surjektiv mit Kern der Dimension e. Dieser Kern trifft $p^+(v,Y)$ nicht, denn $p^+(v,Y)\to p(v,Y)$ ist ein Isomorphismus der Dimension 8. Der induzierte Quotient hat also ebenfalls einen Kern der Dimension e. Daraus folgt $\rho\le\rho^+\le\rho+e$, wobei beide Ränge bei generischem Anker gemeint sind.
- **ROOT auf $\mathcal L^+$.** $W(CB)=I$ gilt auf ganz $X\otimes Y$, also spannen die Einschränkungen der $g_t$ den Raum $(\mathcal L^+)^*$ auf. Dass aktive Zeilen beidseitig bewegt sind, folgt wie oben. $R^+$ ist ein konstanter F-Raum, deshalb liegen die Koeffizienten von $p_t\otimes b_t(z)$ einzeln in $R^+$. Ebenso ist $p_t\otimes d_t\in R^+$, weil $z_t\in k$.
- **WS auf der Hülle.** $N_x^+\subseteq T$ gibt $d\le\rho^+$, und $K_T^+$ gibt $d\ge3(8-\rho^+)$. Also $\rho^+\ge6$. Bei $\rho^+=6$ ist d = 6 und dim T = 2, also $N_x^+=T$ für generisches x. Nach Linearität in x ist $D^+=T$. E ist konstant und nach HROOT injektiv, also ein Isomorphismus $X\otimes D^+\to Y$. Wegen $\mathcal L^+\subseteq\ker M_z$ gilt die Rückkehr in der echten Auswertung.
- **Q20 auf der Hülle.** Die Symmetrie in $p^+$ gilt, weil ein konstanter Tensor in $\ker M_z$ von allen Koeffizienten der polynomialen Erzeuger von $R_z$ annulliert wird, also in $\mathcal L^+$ liegt. Der weitere Beweis läuft wie in Prüfpunkt 2. Er benutzt nur die echte Rückkehr, B4 und die Injektivität von E. In WEDGE verschwindet an statischen Zeilen die Einschränkung auf $\Lambda^2X\otimes D^+$ direkt: Dort ist $B_t(E_yx)=c\,p_t(x)$ und $C_t=\beta p_t$. Dafür muss $g_t$ nicht global null sein. Ergebnis: $\dim R^+\ge20$, also $8+l+e\ge20$.

**Anwendungen, nachgerechnet.**
- Im stabilen Zweig ist e ≤ 2, und e ≤ 1, wenn ein Pencil statisch ist.
- §6.1: Mit $G_z\subseteq S_Z\otimes B_z$ und konstantem $B_z$ ist $e\le4-g$. Das folgt aus $\dim R^+\le\dim R^c+4-\dim(R^c\cap S_Z\otimes B_z)$ und $R^c\cap G_z\subseteq R^c\cap S_Z\otimes B_z$.
- §6.2: Bei Nr. 10/11 und q = 5 gilt dasselbe mit $S_Z\otimes J_0$.

**Unschärfe.** In §5.1 steht „ihre Koeffizienten gelten deshalb in p⁺“. Gemeint ist der obige Schluss, dass konstante Elemente von $\ker M_z$ in $\mathcal L^+$ liegen. Das sollte man ausschreiben. Es ist richtig.

**Unterschiede zu A9-2 §5.3 (Q20-hull).** Der Kern beider Schlüsse ist derselbe: Eine konstante Quadrikenrelation wird über B4, die polare Identität und WEDGE ausgeschlossen.
1. *Herkunft des zweidimensionalen konstanten Kerns.* HH gewinnt ihn aus der Gleichheit in WS auf der Hülle ($\rho^+=6\Rightarrow D^+=T$), und zwar direkt am generischen Anker. A9-2 gewinnt ihn an einem speziellen Scheibenanker und transportiert ihn mit (TR) zum generischen Anker.
2. *Symmetrie.* HH zeigt die Symmetrie in $p^+$ ausdrücklich. A9-2 umgeht sie, indem Monome über eine feste Basis geliftet werden. Beides ist gleichwertig.
3. *Ziel.* HH ist als Schranke an $\rho^+$ formuliert und gilt für jedes e. A9-2 schließt direkt $\dim R^+\ge20$ und braucht die obere Hüllenschranke HULL aus dem stabilen Zweig.
4. *Dimension.* Bei m = 8 ist E ein Isomorphismus und das Bild von Q ganz $\bar P^+$. Bei m = 9 (4·2 < 9) gilt nur die Ungleichung.

Einen sachlichen Widerspruch zwischen beiden Fassungen finde ich nicht.

### Prüfpunkt 5: A8-2 §5.2, (QZ)

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (nachgerechnet).**
- **Q ist wohldefiniert.** Für $w,w'\in Z_*$ gilt $a_t(w)b_t(E_yw')=a_t(w)a_t(w')b_t(y)/a_t(v)$ an Zeilen mit $a_t(v)\ne0$. An den anderen Zeilen ist $a_t|_{Z_*}=0$; dafür muss v in $Z_*$ generisch sein.
- **Konstanter Kern.** Q faktorisiert über die konstante Abbildung $wx\otimes y\mapsto w\otimes E_yx$ und den konstanten Kern $\mathcal L_{Z_*}=R_{Z_*}^\perp$.
- **POL-Z.** An annullierten Zeilen sind beide Seiten null: links wegen $a_t(w)=0$, rechts wegen $\mu_t:=0$ und $\dot a_t(x)b_t(E_yw)=0$. Der letzte Term braucht AZ. Ohne AZ bleibt dort $\dot a_t(x)b_t(E_yw)$ stehen, denn $a_t$ verschwindet zwar auf $Z_*$, aber nicht auf X. AZ ist also wirklich nötig, wie der Bericht sagt.
- **Koeffizientenvergleich.** In einer an $Z_*$ angepassten Basis tritt jedes gemischte $e_i\otimes e_j$ ($i\le a$, $i<j$) nur aus dem Monom $e_ie_j$ auf.
- **Charakteristik 2.** Die Einschränkungen von $C_t\otimes B_t$ spannen den Dual jedes Teilraums von $X\otimes Y$, also auch den von $\Lambda^2Z_*\otimes D'$. An statischen Zeilen und an annullierten Zeilen sind sie null, an bewegten gleich $\mu_t\otimes(C_t\wedge A_t)$. Im abhängigen Fall braucht man ein w′ in $Z_*$, das von w unabhängig ist; dafür ist a ≥ 2 nötig.
- **Dimensionen.** $\dim K_{Z_*}=10-(4-a)(5-a)/2$ ergibt 7, 9 und 10 für a = 2, 3, 4. Die Schranken sind also 14, 18 und 20.

**Die beiden AZ-Fälle, nachgerechnet.**
1. *q = ρ auf der CS-Scheibe.* Mit $B_z\subseteq J_0$ und $D^c(v)\subseteq N_v\subseteq Y_0$ folgt $D(v)=D^c(v)$, also ist D(v) konstant. Die Rückkehr ist konstant, weil $R^c(v,-)=Y^*$. Eine Zeile mit $a_t|_Z=0$ liegt in $G_z$, also ist $b_t\in B_z\subseteq J_0$. Die Scheibenrückkehr bildet $N_v$ nach $N_w\subseteq Y_0$ ab, denn $M(v,E_yw)=M(w,y)$ und $M(w,E_yw)\in M(w,Y)$. Damit gilt AZ.
2. *dim S ≤ 1 und s ≥ 2.* Auf $Z_3$ ist $R_{Z_3}=R^c|_{Z_3}$. RH gibt dort eine Kerndimension ≤ 2, also ist D(v) gleich dem Dreierscheibenkern, und das ist konstant. Der Transport $N_v^{(3)}\to N_w^{(3)}=D(w)$ ist richtig: An Zeilen mit $a_t|_{Z_3}=0$ sind beide Seiten null. Eine Zeile, die auf $Z_3$ annulliert ist, verschwindet auf D(w), weil dort $a_t(w)=0$ und $a_t\ne0$. Der Restriktionskern auf $Z_3$ enthält $R_z\cap(S\otimes Y^*)\ne0$. Also ist $\dim R_{Z_3}\le8+l-1\le17<18$.

### Prüfpunkt 6: A8-2 §6.1, Rang-eins-VAR auf $H_v$ und Konstanz von $T_z$

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (nachgerechnet).** Fasse die Elemente von $H_v$ als Abbildungen $X/Z\to N_v^*$ auf. Hat eine davon Rang 2, ist jede punktweise abhängige Abbildung ein skalares Vielfaches. Man wertet dazu an $e_1$, $e_2$ und $e_1+e_2$ aus. Dann ist $\dim H_v=1$. Haben alle Rang ≤ 1 und zwei davon verschiedene Bildgeraden, sind die Bilder an generischem x unabhängig, gegen VAR. Also gilt: $\dim H_v\le2$, und bei $\dim H_v=2$ gibt es eine gemeinsame Bildgerade.

$G_z\to H_v\oplus H_w$ ist injektiv, weil $Y=N_v\oplus N_w$ bei q = 4. Daraus folgt $\dim H_v=2$ generisch, $b_*=p_*\le2$, und mit TR8 $b_*=2$. EXT folgt aus der Richtung v + w: Dort hat die Einschränkung ebenfalls Rang ≤ 1, weil $\dim H_{v+w}\le2$ und v + w generisch ist. Die Rangbedingung erzwingt $\tau_v\parallel\tau_w$.

Konstanz von $T_z$:
- γ = 0: $G^c$ hat Dimension ≥ g − 1 ≥ 2. Bei bewegtem $T_z$ ist $T_z\cap T_w=0$ für zwei unabhängige Transzendente z, w, also auch $B_z\cap B_w=0$. Mit $G^c\subseteq S_Z\otimes(B_z\cap B_w)$ ist das ein Widerspruch. Schon $G^c\ne0$ würde reichen.
- γ = 1, dim S = 2: RP aus 4211 (Eingang).
- γ = 1, dim S ≤ 1: Mit Z ⊆ S^⊥ ist S ⊆ S_Z. Aus CS folgt $G_z=G^c+H$ mit $H=R_z\cap(S\otimes Y^*)\subseteq S\otimes B_z$ und dim H ≤ 2. Aus g ≥ 3 folgt $G^c\ne0$. Danach greift derselbe Schnittschluss. RP für einen bewegten Zweierblock wird hier zu Recht nicht benutzt.

Dann ist $e\le4-g$ (Prüfpunkt 4). g = 4 heißt R konstant, das widerspricht SV und HH. g = 3 heißt e ≤ 1 und 8 + l + e ≤ 17, also müsste HH ρ + e ≥ 7 liefern, gegen ρ + e ≤ 6. Der q = 4-Zweig fällt damit bei Nr. 8–11.

**Unschärfe.** Der Satz „Durch Rangminoren gilt dies an allen v“ wird nicht gebraucht. Für $b_*\le2$ und EXT genügen die generischen Richtungen v, w und v + w.

### Prüfpunkt 7: A8-2 §6.3, Nr. 13 und die Grenze bei Nr. 12

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (Nr. 13, (5,6,11,0,3)).** Bei q = 5 ist D(v) nach VZ konstant, und FR8 gibt 12 ≤ 8. Bei dim S ≤ 1 gibt RH auf $Z_3$ 9 ≤ 8. Bleibt q = 4 mit dim S = 2. Dort ist $d_s=1$, also $\dim B_z|_{N_v}\le1$, weil D(v) in $N_v$ mindestens drei Dimensionen hat und von $B_z$ annulliert wird (DC). Bei γ = 1 gibt RP konstantes $B_z$.

Bei γ = 0 ist g = 2, also $G^c\ne0$:
- $b_*=1$: Dann ist $G_z=S_Z\otimes B_z$, und jedes Element hat die Form $\sigma\otimes\beta(z)$. Ein konstantes Element ungleich null liefert durch Kontraktion einen konstanten Erzeuger von $B_z$.
- $b_*=2$: EXT gibt $T_z$ eindimensional. Bei bewegtem $T_z$ wäre $B_z\cap B_w=0$, gegen $G^c\ne0$.

In jedem Fall ist $B_z$ konstant. Mit DC und FR8 folgt 12 ≤ 8, ein Widerspruch.

Bei Nr. 12 ist g = 1. Im stabilen Zweig kann $G^c=0$ sein, und dann besteht $G_z$ nur aus der einen Ergänzungszeile. Der Schnittschluss hat dann keine konstante Gerade. Die Grenze ist also richtig gezogen. Der Rest nach HH ist der stabile Zweig mit q = 4, g = 1, e = 2 und $\rho^+=7$, und 8 + 5 + 2 = 15 < 20 ist mit ρ + e = 7 verträglich. Auch die Begründung, warum QZ auf dem konstanten Anteil hier nicht gerechtfertigt ist, stimmt: AZ verlangt $b_t(E_yw)=0$. Die Kommutativität, die das liefern würde, setzt dasselbe an den Zeilen mit $a_t|_Z=0$ voraus. Das ist ein Zirkel.

### Prüfpunkt 8: A8-3 §6, Nr. 12 (5,9,13,1,1)

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (§6.1, Δ = 1).**
- γ = 0: R_T ist konstant und hat Kodimension 1. Man ergänzt um eine Originalzeile und wählt Z im Annulator ihrer linken Koeffizienten.
- γ = 1: Es gibt höchstens einen Zweierblock. Seine Funktionale liegen nach RP links in $S_I\otimes Y^*$, und man wählt $Z\subseteq S_I^\perp$.

In beiden Fällen gilt $R_z=R^c+G_z$ mit ε = 0. Benutzt werden nur BLOCK, RP links und die statische Restriktion, kein η. PZ8 gibt q = 5 = ρ. VAR mit ρ − q = 0 an v und w gibt $B_z\subseteq J_0$. Aus $\dim G_z=4=\dim(Z^\perp\otimes J_0)$ folgt $G_z$ konstant, also R konstant, und STR verlangt 15 < 12.

**hergeleitet (§6.2, Δ = 2, Kurzkettenbarriere).**
- *Kettenanfang.* Mit SAT, R3 scharf (2 = 2), DM8 = 18, PW8 mit UP8 und c = 1 ist dim E₁ = 5, dim(E₁ ∩ B) = 4 und κ = 2. KQ und W2 geben dim E₂ = 3, dim(E₂ ∩ B) = 2 und AE₂ = E₁. Für V₂ gilt: Der gemeinsame Kern ist null, und das Bild hat Dimension ≥ 7 − 5 = 2. Also gibt es eine injektive Richtung, und KQ gibt dim E₃ ≥ 1.
- *Schritt 1.* Ist b ∈ E₃ ∩ B, dann ist Ab ⊆ E₂ mit dim Ab = 4. Also ist E₃ ∩ B = 0 und dim E₃ = 1. Wäre dim Ae ≥ 2, dann gäbe es b ≠ 0 in Ae ∩ B mit Träger in I = supp(e). Wegen dim A|_I = dim Ae ≤ 3 gibt es dann a ≠ 0 mit a|_I = 0, und es folgt ab = 0.
- *Schritt 2.* $A_0$ hat Dimension 3. W gibt $\dim A_0B'\ge4$. $A_0B'$ liegt in E₁ und verschwindet auf I, e liegt in E₁ mit Träger in I. Also $E_1=Fe\oplus A_0B'$, und die Einschränkung auf I hat Rang 1.
- *Schritt 3.* B′ enthält ein b ≠ 0 mit b|_I = 0. Dann ist Ab = T. Für w ∈ L₂ ist Aw ⊆ T = Ab, also w = tb mit t|_S nicht konstant. Daraus folgt $A_St|_S\subseteq A_S$.
- *Schritt 4.* Die Wertklassen von t|_S geben Lagrange-Projektoren, die $A_S$ erhalten. Damit zerfällt T = ⊕ T_i, und es gibt mindestens zwei Blöcke der Dimension ≤ 3. Beide SN-Schnitte (ein Block mit dim T_i ≥ 2, oder zwei Blöcke der Dimension 1) wenden SN nur auf echte Paare aus A × B an.

Den Endschritt prüfe ich auch für W2 bei Dimension eins: Er wird nirgends benutzt.

### Prüfpunkt 9: A8-4

**Urteil: trägt. Keine Lücke gefunden.**

**hergeleitet (§3, Bildebene bei Rangblock 1 und 2).** Wegen j ≥ 3 und der gemeinsamen Injektivität von $(B_2',B_3')$ auf N hat das Büschel ein Element vom Rang 2. Die Schurkoeffizienten gelten für jede Richtungskombination. Aus l − ρ = 2(ρ − 2) folgt: Die Ränge von $C_i'$ sind ρ − 2, die Bilder sind direkt, $\ker C_i'=T$ und $A_i'T\subseteq T$. Die Tabelle der Dimensionen stimmt. H′ ist injektiv, weil die drei Quotientensterne eine direkte Summe aus injektiven Abbildungen bilden. Daraus folgt $\dim(\operatorname{im}H\cap C^3)=3\rho-3(\rho-2)=6$.

Die Zahlen in DM, PW und UP habe ich mit Formeln nachgerechnet:
- $\dim MP/P=2l-h+\dim(I_1+I_2)$,
- $\dim M\mathcal K=\dim MP+3\lambda$,
- $d_M=16+l-\rho-d_{\rm pair}$, das ergibt 17 bzw. 18,
- PW8 und UP8 ergeben 20 + 3c ≤ 22 + 2c, also c = 2 und z_M = 9 bzw. 8.

Daraus folgen E₁ = Z_x, die Identifikation von $E_0/E_1$ mit $U/U_C$ und die A-Invarianz. Für den Endschritt: Drei blockgetragene Basisvektoren spannen einen Raum, der B trifft, weil $E_1\cap B$ in $E_1$ Kodimension 2 hat. Auf den höchstens drei Punktklassen ist A höchstens dreidimensional. Der Zustand ε = 1 bei Nr. 3 und 4 stört nicht, weil Δ = υ = 2 für SAT genügt.

**hergeleitet (§4, G8-22).** Wäre jedes Element des Büschels vom Rang ≤ 1, dann hätten zwei Elemente mit unabhängigen Bildern proportionale Kernformen, und das Büschel hätte einen gemeinsamen Kern. Das widerspricht der gemeinsamen Injektivität. Also gibt es ein Element vom Rang 2, also $\ker C_i'\supseteq T$ und $l-\rho\le2(\rho-2)$. Das Argument ist charakteristikfrei. Die Einsetzungen 3 > 2, 4 > 2, 5 > 4 und 6 > 4 stimmen.

**hergeleitet (§5, P7 auf einem Teilkern).** t = 2 ist erzwungen, und $\mathscr R$ ist eindimensional, weil $T^2\to L/I$ den Rang 3 hat. Aus (C) folgen $G_1(D)\subseteq M_*$ und $c_3g_2=c_2g_3$. Auf dem zweidimensionalen Kern D′ liegen alle $G_i(y)$ in $M_*$, und $E_yx_0=y\in D$. Daraus folgt $Ab(D')\subseteq b(\pi^{-1}(M_*))$ mit Dimension 6. P7 ist in der n4-Beweisfassung für **jeden** zweidimensionalen Teilraum von D formuliert, über I1 für zwei unabhängige y′, y″. Das ergibt 7 ≤ 6. Δ = 0 entfällt wegen FR (12 > 8).

### Prüfpunkt 10: übrige Zeilen, Zahlen und Abdeckung

**Urteil: Die Zahlen stimmen, die Abdeckung ist vollständig, und die Restliste in A8-2 §2 stimmt.**

**gerechnet.** Ich habe die Zustände unabhängig vom Restlisten-Programm nachgezählt; das Programm steht in §5. Kriterien:
- Δ = 0 nur bei FR und strikter STR.
- Δ = 1 nur, wenn es eine Scheibe mit ε = 0 gibt, also bei l ≤ 5ρ − 16.
- Δ = 2 nach PZ8.
- Dazu die η-Bilanz.

Ergebnis:
- Die vier Paketlisten sind zusammen genau die 49 Profile aus Restlisten §4.1, ohne Doppelung.
- Schlupf 0: zehn Profile, nur Δ = 0, alle in A8-1. Nr. 4 und 5 haben bei strikter STR gar keinen Zustand (Prüfpunkt 1).
- Schlupf 1: 18 Profile. Bei 13 davon ist nur Δ = 1 möglich (A8-2 Nr. 1–13; A8-2 §3.2 schließt Δ = 0 mit FR oder SV aus, nachgerechnet). Bei den fünf Profilen (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2), (6,10,15,1,0) und (6,10,15,1,1) sind Δ ∈ {0, 1} möglich. Δ = 0 steht in A8-1, Δ = 1 in A8-2.
- Schlupf 2: 21 Profile, Δ = 2 außer bei (5,8,12,0,3) und (5,9,13,1,1) mit Δ ∈ {1, 2}. Beide Zweige werden behandelt: in A8-4 §5 zugleich, in A8-3 §6 getrennt.

Nachgerechnet sind außerdem:
- in A8-2 §2 die Spalten j, die q-Mengen nach PZ8 und g = l − q,
- in A8-2 §7.1 die beiden Trägertabellen ($d_s=8-q-s$, $p_*\le2d_s$, $\lceil g/2\rceil\le b_*\le\min(p_*+2q-8,\,8-2s)$, bei q = 6 = ρ $p_*=0$),
- in A8-2 §7.2 die Teilkerntabelle (t aus $l-\rho\le2t$ und $h\ge2\rho+\delta+t$, $r_{\rm rel}=2t-(l-\rho)$, $\dim\pi^{-1}(M_*)=8-t$),
- in A8-3 die Tabellen in §§2–5 (j, λ, κ, R3-Grenzen, DM8 = 13 + ρ, n = 10 − ρ, die Ketten [9,7,5,3] und [9,6,4,2], die W2-Widersprüche und die SL-Zeilen),
- in A8-4 §2 die Zustände.

Ausgeschlossen in A8-2 sind genau Nr. 1–7, 9–11 und 13, das sind elf. Offen sind Nr. 8, 12 und 14–18, das sind sieben.

## 2. Was die Lesung nicht leistet

1. Die übernommenen Eingänge (Liste vor §0) habe ich nicht erneut gelesen. Besonders tragend sind: RP rechts aus 4211 §4.2 (γ = 1, dim S = 2, macht $B_z$ konstant), VAR und PZ+ aus der Familie, KQ, W2 und K7 aus Rest6 sowie I1 und P7 aus der n4-Beweisfassung.
2. Die Vollständigkeit des Profilfilters übernehme ich aus der Restliste und der Gegenlesung #1295.
3. Kein Lean-Lauf.

## 3. Unschärfen in der Darstellung (keine Lücken)

| Ort | Unschärfe | Folge |
|---|---|---|
| A8-1 §3.2 | Der Gleichheitszusatz von WS8 wird für die Ausschlüsse nicht gebraucht. | keine |
| A8-1 §2 / Restliste T6 | Bei strikter STR haben Nr. 4, 5 gar keinen Zustand. | keine |
| A8-2 §5.1 | Die Symmetrie in $p^+$ sollte über „konstante Elemente von $\ker M_z$ liegen in $\mathcal L^+$“ begründet werden. | keine |
| A8-2 §6.1 | „Durch Rangminoren an allen v“ wird nicht gebraucht. | keine |

## 4. Zustände, die nach meiner Lesung offen sind

| Paket, Nr. | Profil (ρ,l,h,δ,s) | υ | Zustand | Restlage laut Bericht (nachgerechnet) |
|---|---|---:|---|---|
| A8-1 Nr. 9 | (7,9,15,0,1) | 0 | Δ = 0 | R konstant, $d\in\{6,7\}$, $T\cap Y_*=D$; Zeilen 34/16 oder 35/15; mindestens zehn statische Klassen, die auf Q10 wirken |
| A8-1 Nr. 10 | (7,10,16,0,1) | 0 | Δ = 0 | R konstant, $d\in\{5,6,7\}$; $n_S=36$, $n_M=n_{\rm aktiv}=14$, alle statischen Klassen scharf, $\operatorname{im}M_z=\ker W$ |
| A8-2 Nr. 8 | (5,7,12,1,1) | 1 | Δ = 1 | nur q = 5, g = 2, e = 2, $\rho^+=7$, dim S = 2, $B_z=J_0$, dim D(v) = 1; γ = 0 und γ = 1 |
| A8-2 Nr. 12 | (5,5,10,0,3) | 1 | Δ = 1 | nur q = 4, γ = 0, g = 1, e = 2, $\rho^+=7$; Ergänzungszeile beidseitig bewegt, rechte Koeffizienten auf jedem $N_v$ vom Rang 2 |
| A8-2 Nr. 14 | (6,8,13,0,2) | 1 | Δ = 1 | dim S = 2, q ∈ {4,5,6}, t = 1, $\dim Ab(D)=7$ |
| A8-2 Nr. 15 | (6,9,14,0,2) | 1 | Δ = 1 | dim S = 2, q ∈ {4,5,6}, t = 2, Teilkern genau eindimensional |
| A8-2 Nr. 16 | (6,10,15,0,2) | 1 | Δ = 1 | dim S = 2, t = 3 (t = 2 fällt); bei q = 4 nur $b_*=3$ mit konstantem $B_z$ |
| A8-2 Nr. 17 | (6,10,15,1,0) | 1 | Δ = 1 | q ∈ {4,5,6}, t = 2, s = 0 |
| A8-2 Nr. 18 | (6,10,15,1,1) | 1 | Δ = 1 | q ∈ {4,5,6}, t = 2, s = 1 |

Summe: neun Zustände in neun Profilen. Die Zustände Δ = 0 von Nr. 14–18 sind in A8-1 ausgeschlossen. A8-3 und A8-4 haben keinen offenen Zustand.

## 5. Rechnung

Ein Rechenblock, unter fünf Minuten. Python-Skript im Scratchpad, nicht im Repo. Der Kern:

```python
def deltas(P):          # P = (rho, l, h, delta, s), m = 8
    r,l,h,d,s = P; u = l+6-h; lam = 10-l; out = []
    for D in range(u+1):
        if u-D > (3*l-h)+4*lam: continue
        if D == 0 and not (4*s <= 8 and 24-l < 3*(r-d)): continue          # FR, STR
        if D == 1 and not any(4 <= q <= r and l-q <= 4*r-16 for q in range(r+1)): continue
        if D >= 2 and not any(q+e >= 4 and q <= r and 0 <= l-q <= 4*r-16+4*e
                              for e in range(D+1) for q in range(r+1)): continue
        out.append(D)
    return out
```

Ich habe es auf die 49 Profile angewandt und mit der Paketzuteilung verglichen (A8-1: Δ = 0; A8-2: Δ = 1; A8-3 und A8-4: alle Zweige). Ergebnis: keine Abweichung, Vereinigung = 49 Profile.

## Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen, ein Rechenblock. Gelesen habe ich `CLAUDE.md`, den Auftrag und die Quellen aus dem Kopf dieser Datei. `STATUS.md`, `LOG.md`, `pruefvermerke/` und die Begleitchat-Lesenotizen habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.
