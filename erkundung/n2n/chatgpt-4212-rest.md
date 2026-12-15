Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,12⟩ bei Länge 74: die 13 Restprofile

## 0. Ergebnis und Tabelle

**hergeleitet — alle 13 Restprofile ausgeschlossen, relativ zu den unten bezeichneten Eingängen.** Unter der vollständigen Restliste und der vorhandenen Untergrenze $6m+2$ folgt über jedem Körper $K$

$$\boxed{R_K(\langle4,2,12\rangle)\ge75.}$$

**hergeleitet.** Neben dem Transfer der gekoppelten Konduktorkette sind zwei Schritte besonders wichtig: (i) der rechte Träger bei Schlupf eins und $q<\rho$, mit den neuen Zahlen $m=12,s=4$; (ii) die gemeinsame Bild**ebene** bei $\delta=2,j=3,4$, gefolgt von einem Konduktor in Kodimension zwei. Im zweiten Fall ist der Quotienten-Koszul-Kern null. Dies erzwingt einen invarianten Konduktor, nicht lediglich eine neue numerische Schranke.

**hergeleitet (Zustände und Ergebnisse; Profile übernommen aus der HK-Liste).** $j=12-s-\rho$, $\upsilon=l+6-h$. Die Zustände beziehen sich auf die geeignet gewählte konstante Scheibe der Familienfassung; $q$ ist deren Sternrang. Bei $\upsilon\le1$ wird eine Scheibe mit $\epsilon=0$ gewählt. Der Zustand $*$ bedeutet $(\Delta,\gamma,\epsilon)=(2,0,2)$, beide Multiplikationsbudgets gesättigt. Bei Schlupf eins bezeichnet $\mathcal S$ die Zustände $(0,0,0),(1,0,0),(1,1,0)$, wobei Konstanz des ganzen Produktdualraums sofort zum Ausschluss führt.

| Nr. | $(\rho,l,h,\delta,s)$ | $\upsilon$ | $j$ | Zustand; $q$ | Werkzeug | Ergebnis |
|---:|---|---:|---:|---|---|---|
| 1 | (5,9,13,1,5) | 2 | 2 | $*$; 5 | KL, SAT, PW, KQ, K7 + Koordinate, §4 | ausgeschlossen |
| 2 | (6,12,16,1,4) | 2 | 2 | $*$; 4–6 | KL, SAT, PW, KQ, K7, §4 | ausgeschlossen |
| 3 | (6,13,17,1,4) | 2 | 2 | $*$; 5–6 | KL, SAT, PW, erster Rückkehrschritt, §4 | ausgeschlossen |
| 4 | (6,13,17,1,5) | 2 | 1 | $*$; 5–6 | SL, Geradenfall wie Nr. 3 / Eigenvektor, §4.4 | ausgeschlossen |
| 5 | (6,14,18,1,4) | 2 | 2 | $*$; 6 | KL, injektiver Quotienten-Koszul-Operator, Mehrkernschranke, §4.1 | ausgeschlossen |
| 6 | (6,14,18,2,2) | 2 | 4 | $*$; 6 | gemeinsame Bildebene, SAT, PW, invariantes $E_1$, §5 | ausgeschlossen |
| 7 | (6,14,18,2,3) | 2 | 3 | $*$; 6 | wie Nr. 6, §5 | ausgeschlossen |
| 8 | (7,11,16,0,5) | 1 | 0 | $\mathcal S$; 7 | CS, Nullverlust, freie Rückkehr, §3.2 | ausgeschlossen |
| 9 | (8,13,19,0,4) | 0 | 0 | (0,0,0); 6–8 | globale Konstanz, freie Rückkehr, §2 | ausgeschlossen |
| 10 | (8,14,19,0,4) | 1 | 0 | $\mathcal S$; 6–8 | CS, RP, EXT, Trägerschnitt, freie Rückkehr, §3.3–3.5 | ausgeschlossen |
| 11 | (8,14,20,0,4) | 0 | 0 | (0,0,0); 6–8 | globale Konstanz, freie Rückkehr, §2 | ausgeschlossen |
| 12 | (8,14,20,1,2) | 0 | 2 | (0,0,0); 6–8 | Wurzelauswertung und Sternkernvariation, §2 | ausgeschlossen |
| 13 | (8,14,20,1,3) | 0 | 1 | (0,0,0); 6–8 | wie Nr. 12, §2 | ausgeschlossen |

**offen (Prüfpflicht).** Dies ist eine neue Prosa-Herleitung, keine unabhängige Gegenlesung und keine Lean-Formalisierung. Insbesondere §5 ist ein neuer Transfer, der nicht aus dem Urteil zu den alten sechs Restprofilen folgt. Die Vollständigkeit des Familienfilters und der HK-Teilraumliste wird als Eingang übernommen. Kein exakter Rang 75 behauptet. Keine Aussage über $m=11$; kein Statuswechsel.

## 1. Lesestand, Eingänge und Notation

**übernommen (GitHub).** Lesestand ist der abgefragte Kopf von `main` am 15.12.2026: [`0dc96c8ebe465925ffc2204741147298bdaf885c`](https://github.com/Justus42/matmul-rank-n2m/commit/0dc96c8ebe465925ffc2204741147298bdaf885c), Merge #1305 (20:04:44 UTC). Die Auftragsdatei wurde auch an diesem Commit abgerufen, Blob `caa8d8c0a1efd9fcdbdcd6f6129699f3130721f3`. [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/0dc96c8ebe465925ffc2204741147298bdaf885c/erkundung/n2n/auftrag-chatgpt-4212-rest.md). Nur lesender Zugriff.

**übernommen (Repo, Pfade relativ zu `erkundung/n2n/` an obigem Commit).** Tragende und konsultierte Quellen:

- `begleitchat-hk-teilraum/ausgabe.txt`, Abschnitt `m=12: 19 -> 13`, vollständige Liste für den Auftrag;
- `chatgpt-familie-4m-einheitlich.md`, §§1–3, insbesondere ZB, SB, RH, BLOCK, ENV und PZ+; `opus-gegenlesung-familie-4m.md`, Urteil trägt;
- `chatgpt-4215-letztes-profil.md` §3, `opus-gegenlesung-4215.md`, insbesondere Prüfpunkt 1–4 (HK und Mehrkernschranke sowie reproduzierte HK-Liste);
- `chatgpt-4213-rest.md` §§2–4 und `chatgpt-4214-rest.md` §§1–2: m-Transfer von freier Rückkehr und Konduktorkette. Diese beiden neuen Berichte sind am Lesestand laut Auftrag noch nicht gegengelesen. Der vorliegende Beweis wiederholt die benötigten Gleichungen, statt ihre Rangbehauptungen für m=13/14 als Eingang zu benutzen;
- `chatgpt-4210-gesaettigt.md` §2.3; `chatgpt-4210-schlupf-eins.md` §§2–3.4 und `opus-gegenlesung-4210-schlupf-eins.md` (Urteil trägt); `chatgpt-4210-rho7.md` §§2–3.3 und `opus-gegenlesung-4210-rho7.md` (Urteil trägt). Die entscheidenden Teile zu konstantem Anteil, RP, FR-proj und EXT wurden gelesen;
- `chatgpt-4210-rest6-kopplung.md` §§1–3, `opus-gegenlesung-4210-rest6.md` und `codex-astra-gegenlesung-4210-rest6.md` (Urteile zu den verwendeten Kernschritten tragen). Insbesondere KL, SL, R3, SAT, DM, PW*, KQ, W2, K7;
- `chatgpt-4210-schlupf-zwei.md` §3 (Hüllen-/Blockwerkzeuge); die gegengelesene Familienfassung ist der direkte Eingang hierfür.

**übernommen (Familie §1, G1).** Für $m\ge10$ gilt bereits $R_K(\langle4,2,m\rangle)\ge6m+2$. Eine angenommene Zerlegung der Länge 74 ist daher minimal und nulltermfrei. Nach Erweiterung der Konstanten zum algebraischen Abschluss $k$ und Übergang zu $F=k(z)$ gelten die ursprünglichen linearen Pencils $a_i(z)=A_i+zC_i$, $b_i(z)=B_i+zJ_i$, der konstante Ausgabekanal $W$ und die vier Brent-Gleichungen

$$ W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.\tag{B4} $$

**übernommen (Familie §§1,3.1; Rest6 §1).** Mit generischer Einheitsrichtung $x_0\in X=F^4$, $Y=F^{12}$, $u=a(x_0)$, $q_x=a(x)/u$ und komponentenweiser Multiplikation setzen wir

$$ A=q_X,\quad B=b(Y),\quad P=AB,\quad \widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W,\quad \mathcal N=\mathcal K^\perp.$$

Es gelten $1\in A$, $\dim A=4$, $\dim B=12$, $\dim P=12+l$, $P\subseteq\mathcal K$, $\dim\mathcal K=26$, $\dim\mathcal N=48$. (SN): $ab\ne0$ für alle $0\ne a\in A,0\ne b\in B$. Wir benutzen SN ausschließlich auf der echten Eingabeseite $B$, nicht auf erweiterten Konduktoren. Produkte von Räumen sind die linearen Spanne der komponentenweisen Produkte. $(J:M)=\{v:Mv\subseteq J\}$.

**übernommen (dieselben Quellen).** $D=\{y:Ab(y)\subseteq B\}$, $s=\dim D$, $U=Y/D$, $V=X/Fx_0$, $L=P/B$. Für $x\in V$ ist $f_x:U\to L$ der Stern $[y]\mapsto[q_xb(y)]$. Die Sterne haben gemeinsamen Kern null; die Bilder spannen $L$. Generisch hat $f_x$ Rang $\rho$, Kern der Dimension $j=12-s-\rho$, und $\dim f(V,\ker f_x)=\delta$. Für eine Basis $x_1,x_2,x_3$ von $V$, $q_i=q_{x_i}$, $f_i=f_{x_i}$, $I_i=\operatorname{im}f_i$, gilt

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3),\quad h=\operatorname{rk}H.$$

**übernommen (Familie, SB).** $D^\vee=(A\mathcal K)^\perp$, $D^\vee\subseteq AD^\vee\subseteq H^\vee$, $\dim H^\vee=12+l$. Dabei ist $H^\vee$ über die Ausgabe mit dem Produktdualraum $R_z=(\ker M_z)^\perp$ der ursprünglichen Produkte $M_z=ab$ identifiziert. Schreibe $R^c$ für dessen maximalen konstanten Anteil. Mit $\Delta=\dim H^\vee-\dim D^\vee$, $\gamma=\dim AD^\vee-\dim D^\vee$, $\lambda=14-l$ gilt

$$\Delta+\eta_1+\eta_2=\upsilon=l+6-h.\tag{SB}$$

Alle Defekte sind nichtnegative ganze Zahlen; $\eta_1,\eta_2$ sind die Verluste gegenüber den Multiplikationsbudgets $3l-h$ und $4\lambda$.

**übernommen (Familie Lemma 2, PZ+_m).** Für $\Delta\le2$ gibt es eine konstante Zweierscheibe $Z\subset X$ mit $q=\dim R_Z-12$, Hüllenzuwachs $\epsilon=\dim R_Z^+-\dim R_Z$, so dass

$$q+\epsilon\ge6,\quad l-q\le4\rho-24+4\epsilon,\quad q\le\rho,\quad 0\le\epsilon\le\Delta-\gamma\le\upsilon.\tag{PZ12}$$

Bei $\Delta=0$ ist $R_z$ konstant; bei $\Delta\le1$ ist eine Scheibe mit $\epsilon=0$ verfügbar. Die zugrundeliegenden Hüllen-/Blockargumente sind m-frei und nehmen keinen Wert von $D_0$ an. Die PZ-Ungleichungen (ohne die besondere obere ENV-Schranke) gelten für jede konstante Zweierscheibe mit ihrem tatsächlichen Hüllenzuwachs.

**hergeleitet.** Die Zustände in §0 folgen durch Einsetzen in PZ12. Bei den sieben Schlupf-2-Profilen gilt jeweils $l>5\rho-24+4$. Damit ist $\epsilon\ge2$ erzwungen, also $\Delta=2,\gamma=0,\epsilon=2,\eta_1=\eta_2=0$. Das liefert exakt

$$AP/P\cong L^3/\operatorname{im}H,\qquad A\otimes(\mathcal K/P)\cong A\mathcal K/AP.\tag{SAT}$$

Denn die Multiplikationssurjektionen haben Kerne, die im ersten Fall $\operatorname{im}H$ enthalten und im zweiten Fall bei Defekt null verschwinden. Dimensionen erzwingen die angegebenen Isomorphismen. $\lambda=0$ ist erlaubt.

**übernommen (Beweisfassung, wie in Familie §2 und 4215 §3 gegengelesen).** Die echte Rückkehr $E_y$ für $y\in D$ ist durch $b(E_y x)=q_x b(y)$ definiert. Mit $G_i(y)=[E_y x_i]\in U$ gilt $f_iG_k=f_kG_i$. Ferner

$$p_*=\dim\sum_iG_i(D)=\dim Ab(D)-s\ge5\qquad(s\ge2).\tag{P5}$$

Die untere Schranke ist die Mehrkernschranke (P7) plus Koordinatenverkürzung, wie in der Familie und Gegenlesung 4215. Sie verlangt weder $D_0=0$ noch m=10. Alle 13 Profile haben $s\ge2$.

## 2. Schlupf null (Nr. 9, 11, 12, 13): ein Ansatz

**übernommen (Familie RH, Gesättigt §2.3, Schlupf eins §2.1).** Bei konstantem $R_z$ ist die volle Rückkehr frei, $4s\le m$, und die Wurzelauswertung mit Sternkernvariation liefert $3m-l\le3(\rho-\delta)$ (sogar strikt im nichttrivialen Gleichheitsfall). Zur m-Unabhängigkeit: Die aktiven Klassen der gemischten Ausgabe spannen $(X\otimes Y)^*/R_z$. Ihre rechten Wurzelfaktoren spannen einen Raum $J\subseteq Y^*$, der für generische Sternrichtungen den jeweiligen Kern annulliert. In der Blockform des maximalrangigen Sterns annulliert $J$ durch Vergleich der konstanten und linearen Koeffizienten des Graphen der variierten Kerne zusätzlich den $\delta$-dimensionalen Bildanteil im Rangblock. Folglich $\dim J\le\rho-\delta$ (SV). Außerdem $R_z+X^*\otimes J=(X\otimes Y)^*$ und $\dim(R_z\cap(X^*\otimes J))\ge\dim J$ durch generische Kontraktion der Wurzelprodukte. Dies gibt $3m-l\le3\dim J$. $J$ annulliert $D$, so ist die Einschränkung von $R_z$ auf $(X\otimes D)^*$ surjektiv und die Rückkehr injektiv. Weder der ursprüngliche Zahlenwert 30 noch die Modellannahme $D_0=0$ werden benötigt.

**hergeleitet.** Schlupf null bedeutet $\Delta=0$ und damit Konstanz. Nr. 9 und 11 haben $4s=16>12$. Nr. 12 und 13 haben $3m-l=36-14=22$ und $3(\rho-\delta)=21$. Widerspruch. Alle vier fallen, auch der Fall $s=3$, wo die freie Rückkehr allein noch Gleichheit zuließe. Kein zweiter Ansatz.

## 3. Schlupf eins (Nr. 8 und 10): konstante Scheiben und rechte Träger

### 3.1 Übertragbare Bausteine und Konstanz der vollen Rückkehr

**übernommen (Schlupf eins §3.1, gegengelesen; Familie BLOCK).** Falls $\Delta=1$ und $R_z$ nicht konstant ist, gibt es einen konstanten linken Träger $S\subset X^*$, $1\le\dim S\le2$, so dass

$$R_z=R^c+(R_z\cap(S\otimes Y^*)).\tag{CS}$$

Im stabilen Fall $AD^\vee=D^\vee$ ist $\dim R_z/R^c=1$ und die Ergänzung kann aus einer ursprünglichen Produktzeile gewählt werden; $S$ ist deren konstante linke Koeffizientenspanne. Im nichtstabilen Fall $AD^\vee=H^\vee$ (wenn $H^\vee$ stabil wäre, wäre $R_z$ konstant) gibt es genau eine Ausnahmefaser $I_*$, deren ursprüngliche linke Pencils eine Ebene $V_z\subset X^*$ spannen. $S$ ist deren konstanter Anteil. $R_z=R^c+R_I$, wobei $R_I\subset S\otimes Y^*$ der zugehörige Funktionalraum ist. Für $\dim S=2$ liegen auch alle ursprünglichen linken Pencils auf $I_*$ in $S$. Diese Konstruktion benutzt die Kodimension eins, Diagonalinterpolation und die linearen Pencils, nicht die Dimension von Y oder $D_0$.

**hergeleitet.** Wähle eine konstante Zweierscheibe $Z\subset S^\perp$. Dann gilt die stärkere Konstanz $R_Z=R^c|_{Z\otimes Y}$ (nicht bloß $R_Z=R_Z^+$). Für jede konstante Richtung $0\ne v\in Z$ sind der Scheibenkern $N_v$ und die Scheibenrückkehr konstant. $\dim N_v=12-q$; der volle Kern $D(v)=\{y:M_z(X,y)\subseteq M_z(v,Y)\}$ liegt in $N_v$ und hat mindestens Dimension $s$ durch Maximalrang der generischen Sterne und SN für jede Nichtnullrichtung $v$. Diese Aussage benutzt keine Division durch möglicherweise verschwindende $a_t(v)$.

**hergeleitet (FR-konstant, m-Form von Rho7 §2.2 und 4213 §3.2).** Ist $D(v)$ konstant und stimmen die Restriktionen von $R^c$ und $R_z$ an $v$ überein, dann ist die volle Rückkehr auf $D(v)$ konstant: Die konstanten Gleichungen $r(x,y)=r(v,E_y^v x)$, $r\in R^c$, bestimmen die Rückkehr eindeutig, denn ihre Kontraktionen an $v$ spannen $Y^*$ (SN). Die Abbildung $X\otimes D(v)\to Y$ ist dann injektiv. Zum Nachweis sei $\zeta=\sum x_i\otimes y_i$ eine konstante Relation im Kern. Dann $M_z\zeta=0$. Auf einer ursprünglichen Zeile mit $a_t(v)\equiv0$ folgt $b_t(y_i)=0$ aus der Rückkehridentität und Nichtnullheit von $a_t$. Auf einer statischen linken Zeile ist $\dot a_t$ proportional zu $a_t$. In beiden Fällen verschwindet die gemischte Auswertung auf $\zeta$. Auf jeder anderen Zeile ist $b_t(y)/a_t(v)$ für konstantes $y\in D(v)$ konstant: $b_t(E_y^v x)=(b_t(y)/a_t(v))a_t(x)$ ist linear-polynomial für konstantes $x$, und bei bewegter linker Zeile kann man die Auswertungen $1,z$ wählen. Das Verhältnis und sein Produkt mit $z$ sind beide linear-polynomial, also ist das Verhältnis konstant. Aus $M_z\zeta=0$ folgt, dass der konstante Vektor $\sum_i(b_t(y_i)/a_t(v))x_i$ vom linken Pencil und von seiner Ableitung annulliert wird. Also verschwindet auch dort $(\dot a b)(\zeta)$. B4 erzwingt $\zeta=0$. Der Kern ist konstant und wird von solchen Relationen aufgespannt. Somit gilt $4\dim D(v)\le12$.

**hergeleitet.** Bei $\dim S\le1$ ist sogar eine konstante Dreierscheibe $Z_3\subset S^\perp$ verfügbar, und der Scheibenkern hat nach RH Dimension höchstens 4. Für Nr. 10 mit $s=4$ ist der volle Kern gleich diesem konstanten Scheibenkern, da er mindestens Dimension 4 hat. FR-konstant gibt $16\le12$, Widerspruch. Für Nr. 8 mit $s=5$ widerspricht schon die Scheibenrückkehr der Dimension. Dies ersetzt den m=10-spezifischen Ausschluss einer echt bewegten Ausnahmegerade. Kein zusätzlicher Rangfilter nötig.

### 3.2 Nr. 8: Nullverlust

**hergeleitet.** Bei $\Delta=0$ oder konstantem $R_z$ folgt $4s=20>12$. Sonst verwende CS, mit $\epsilon=0$. PZ12 gibt $11-q\le28-24=4$ und $q\le7$. Also $q=7=\rho$. Für jede konstante $v\in Z\setminus0$ gilt $\dim N_v=5=s$, damit $D(v)=N_v$. FR-konstant ergibt $20\le12$, Widerspruch. Ein Ansatz.

### 3.3 Nr. 10: gemeinsamer Rahmen für den echten Verlust

**hergeleitet.** Bei konstantem $R_z$ folgt $16\le12$. Andernfalls $\Delta=1$, CS. Der Fall $\dim S\le1$ fällt nach §3.1. Sei also $S$ zweidimensional, $Z=S^\perp$, und $q\in\{6,7,8\}$. Für $q=8$ ist $D(v)=N_v$ von Dimension vier und FR-konstant schließt sofort. Es bleiben $q=6,7$.

**übernommen (Rho7 §2.2, SLICE, DC, FR-proj).** Die freie konstante Scheibenrückkehr identifiziert einen konstanten Raum $Y_0\subseteq Y$ mit $Z\otimes D_q$, $\dim D_q=12-q$, so dass $N_v=v\otimes D_q$. Zum Nachvollzug: Für einen konstanten Ausgangsanker $v_0$ ist die Scheibenrückkehr $Z\otimes N_{v_0}\to Y$ injektiv (RH) und konstant. Durch Kommutativität liegt das Bild $v\otimes N_{v_0}$ im Scheibenkern zu $v$; gleiche Dimension erzwingt Gleichheit. Dies gilt auch für Richtungen über F. Setze

$$G_z=R_z\cap(S\otimes Y^*),\quad g=\dim G_z=l-q=14-q,$$
$$B_z=\operatorname{span}\{r(x,-):r\in G_z,\ x\in X\},\quad \bar B_z=B_z|_{Y_0}.$$

Wegen CS und $G_z(v,Y)=0$ ist $D(v)=D^c(v)\cap B_z^\perp$, wobei $D^c(v)$ der volle Rückkehrkern bezüglich des konstanten Quotienten $(X\otimes Y)/(R^c)^\perp$ ist. Er ist konstant, liegt in $N_v$ und hat eine eindeutige konstante Rückkehr bezüglich dieses Quotienten. Die Relation für $y\in D^c(v)$ ist auch eine Relation für $M_z$ genau dann, wenn $y$ den rechten Träger $B_z$ annulliert. Insbesondere würde die Konstanz von $\bar B_z$ für konstantes $v$ die Konstanz von $D(v)$ und damit nach FR-konstant $16\le12$ erzwingen. Diese Argumente sind unverändert m-frei.

### 3.4 Ansatz 1 für den nichtstabilen Fall: rechte Ableitung

**übernommen (Rho7 §2.1, RP, gegengelesen).** Sei $J_z$ der rechte Spann einer Menge ursprünglicher linear-polynomialer Zeilen und $J_c$ sein konstanter Anteil. Es gibt einen Endomorphismus $T$ von Y über F, so dass $\dot b_t-b_tT\in J_c$ für alle diese Zeilen. Der Beweis quotientiert zuerst nach $J_c$, wählt dann eine Basis der projizierten linearen Pencils; unabhängige führende Koeffizienten und Unabhängigkeit an jeder endlichen Stelle erzwingen konstante Koeffizienten der übrigen projizierten Zeilen in dieser Basis. Auf den unabhängigen Lifts kann $T$ die Ableitung realisieren. Keine Dimension von Y wird vorausgesetzt, keine separabilitätsabhängige Ableitungsregel zur Konstanzerkennung.

**hergeleitet.** Bei $AD^\vee=H^\vee$ und $\dim S=2$ ist die Ausnahmeebene konstant (CS). Alle ursprünglichen Produktzeilen auf $I_*$ liegen in $G_z$, daher gehören ihre rechten Pencils zu $B_z$. Wende RP auf diese Pencils an; ihr konstanter Anteil $J_c$ ist Teilraum von $B_z$. Für $\phi\in R_I$ mit $h^\vee=\phi\widehat W$ auf $I_*$ getragen gilt (F) aus Schlupf eins §3.1:

$$\phi(x,y)=-\langle h^\vee,q_x\dot b(y)\rangle=-\langle h^\vee,q_x(\dot b-bT)(y)\rangle,$$

weil $h^\vee\perp P$. Daher $R_I\subset S\otimes J_c$. Wegen $G_z=(R^c\cap(S\otimes Y^*))+R_I$ ist der rechte Träger $B_z$ genau die Summe des konstanten rechten Trägers von $R^c\cap(S\otimes Y^*)$ und $J_c$. Die Rückinklusion folgt daraus, dass beide Summanden in $B_z$ liegen. Also ist $B_z$ konstant, insbesondere $\bar B_z$ konstant. Widerspruch nach §3.3. Beide q sind erledigt. Dies ist der übertragene RP-Zweig, nicht eine Behauptung, alle rechten Pencils seien statisch.

### 3.5 Ansatz 2 für den stabilen Fall: Extremalität des rechten Trägers

**hergeleitet.** Bei $AD^\vee=D^\vee$ und nichtkonstantem $R_z$ ist $G^c=R^c\cap(S\otimes Y^*)$ konstant von Dimension $g-1$. Sei $b_*=\dim B_z$, $p=\dim\bar B_z$, $J_0=Y_0^\perp$ (Dimension $2q-12$). Da $D(v)\subset N_v$ mindestens Dimension 4 hat und $B_z$ annulliert, gilt für jedes $0\ne v\in Z_F$

$$\dim\bar B_z|_{v\otimes D_q}\le (12-q)-4=8-q=:d.$$

Die Auswertungen an zwei unabhängigen Richtungen sind gemeinsam injektiv auf $\bar B_z$. Also

$$p\le2d,\qquad \lceil g/2\rceil\le b_*\le p+\dim J_0\le 2(8-q)+(2q-12)=4.\tag{TR12}$$

Da $g=8$ bzw. 7, ist $b_*=4$ in beiden Fällen und alle oberen Schranken sind scharf: $p=2d$, $J_0\subseteq B_z$.

**übernommen (EXT, Rho7 §3.1; m-frei).** Ein Raum $C\subset Z^*\otimes D_q^*$ mit $\dim C=2d$ und Auswertungsrang höchstens $d$ an jeder Richtung ist $Z^*\otimes T$ für einen Raum T der Dimension d. Auswertung an einer Basis gibt das volle direkte Produkt der beiden jeweils d-dimensionalen Bildräume. Auswertung an der Summe der beiden Richtungen erzwingt deren Gleichheit.

**hergeleitet.** Also $\bar B_z=Z^*\otimes T_z$, $\dim T_z=d$. Ist $T_z$ konstant, widerspricht §3.3. Andernfalls gilt an unabhängigen Transzendenten z,w (nach gemeinsamer Körpererweiterung) $\dim(T_z\cap T_w)\le d-1$. Denn Gleichheit der beiden Räume impliziert Konstanz, etwa durch Vergleich der eindeutig reduzierten Zeilenstufenform über $k(z)$ und $k(w)$. Folglich

$$\dim(B_z\cap B_w)\le (2q-12)+2(d-1)=2.$$

Da $G^c\subset(S\otimes B_z)\cap(S\otimes B_w)=S\otimes(B_z\cap B_w)$, folgt $g-1\le4$. Für $q=6$ ist aber $g-1=7$, für $q=7$ ist $g-1=6$. Widerspruch in beiden Fällen. Nr. 10 fällt vollständig. Der alte schwierige LAST-Fall bei m=10 entsteht hier gerade nicht. Der neue Zahlenhebel ist $b_*=4$ und $g\ge7$. Beide Zweige (§3.4 und §3.5) sind die höchstens zwei Ansätze für Nr. 10; die gemeinsamen Konstanz-/Nullverlustreduktionen sind Teil ihrer Vorbereitung.

## 4. Schlupf zwei, $\delta=1$ (Nr. 1–5)

### 4.1 Gemeinsame Bildgerade und Quotienten-Koszul-Rang

**übernommen (Rest6 §2.1, KL, gegengelesen in Opus Rest6).** Bei $\delta=1,j=2$ gibt es eine feste Gerade $C\subset L$ und $U_C\subset U$ von Dimension drei, mit $U_C=V^*\otimes C$ unter der injektiven Sternraumdarstellung $U\hookrightarrow V^*\otimes L$. Für generische x gilt $\ker f_x\subset U_C$, $f_x(U_C)=C$. Der Beweis: $\ker f_x=x^\perp\otimes C_x$; spannen die generischen $C_x$ einen Raum der Dimension c, so hat der Teil des Sternraums über diesem Raum nach generischer Auswertung Dimension $c+2$, enthält aber $2c$ unabhängige Dimensionen. Also $c\le2$. Bei $c=2$ wäre der Teilraum die direkte Summe zweier fester solcher Kerne; die Projektion eines weiteren generischen Kerns auf einen nichtnull Summanden würde zwei verschiedene Hyperebenen in $V^*$ gleichsetzen. Somit $c=1$. Dieser Beweis ist unabhängig von m und $D_0$.

**hergeleitet.** Auf $U'=U/U_C$, $L'=L/C$ sind generische Quotientensterne $f'_x$ injektiv (subtrahiere bei Bild in C einen Vektor aus $U_C$ mit gleichem Bild). Es gilt $\dim U'=\rho-1$ und $\dim L'=l-1$. Die Einschränkung von H auf $U_C^3$ erzeugt $C^3$, da die drei Sternfunktionale auf $U_C$ eine Basis des Dualraums bilden. Daher hat $H'$ Rang $h-3$ und

$$\kappa:=\dim\ker H'=3(\rho-1)-(h-3)=3\rho-h.$$

Diese Gleichung gilt ebenso im unten behandelten $j=1$-Geradenfall: Dort spannen die Sternfunktionale einen zweidimensionalen Raum, und zwei unabhängige Funktionale reichen aus, die ersten zwei Komponenten von $C^3$ über $v_1$ zu erzeugen; die dritte über $v_2$ nach Korrektur der ersten (oder über $v_3$). In einer geeigneten Basis der Richtungen ist der dritte Stern auf $U_C$ null; dann sind die drei erzeugten Komponenten unmittelbar sichtbar. Der Rang ist basisunabhängig.

**hergeleitet (direkter Ausschluss Nr. 5).** Hier $\kappa=18-18=0$. Die echte Rückkehrkopplung $f_iG_k=f_kG_i$ ergibt modulo $U_C,C$ ein Lösungstupel im Kern von $H'$ (Umordnung $(G_3,-G_2,G_1)$). Also liegen alle $G_i(D)$ in $U_C$, dessen Dimension drei ist. Dies widerspricht $p_*\ge5$ aus (P5). Damit fällt Nr. 5 ohne Dreiebenenbilanz; gerade hier fallen die beiden äußeren Grenzen von (R3) nicht zusammen, und man darf $d_{\rm pair}=l-2\rho+3$ nicht aus den alten Tabellen übernehmen.

### 4.2 Gemeinsame dimensionsallgemeine Konduktorbilanz

**hergeleitet (R3 aus Rest6 §2.2).** Für Nr. 1–3 und den Geradenfall von Nr. 4 seien $d_{\rm pair}=\operatorname{rk}(f'_2\bmod I'_1)$ und $\tau=\operatorname{rk}(f'_2\bmod I'_1,f'_3\bmod I'_1)$ für eine generische Basis, $I'_1=\operatorname{im}f'_1$. Die beiden generischen Paarverluste sind gleich. Die drei Bilder spannen $L'$, also $l-\rho\le2d_{\rm pair}$. Weil $f'_1$ injektiv ist, bestimmt die dritte Komponente eines Kerntupels von $H'$ die ersten zwei eindeutig und liegt selbst im Kern der gestapelten Abbildung. Folglich

$$\lceil(l-\rho)/2\rceil\le d_{\rm pair}\le\tau\le h-3-2(\rho-1)=l-2\rho+3.\tag{R3}$$

Für die vier genannten Fälle stimmen die äußeren Grenzen überein. Es ist $\dim(I_1+I_2)=\rho+d_{\rm pair}$, da die gemeinsame Gerade C in beiden Bildern liegt.

**hergeleitet (DM in m-Form, geeignet auch für §5).** Mit $M=\langle1,q_1,q_2\rangle$ folgt aus beiden SAT-Isomorphismen

$$ M\mathcal K\cap AP=MP,\qquad \dim((M\mathcal K+AP)/AP)=3\lambda,$$
$$AP/MP\cong L/(I_1+I_2).$$

Beim ersten Schnitt muss ein Tensorursprung in $M\otimes(\mathcal K/P)$ wegen der Injektivität der Multiplikation null sein; beim dritten Quotienten werden die ersten beiden L-Komponenten in $L^3/\operatorname{im}H$ getötet, die dritte Projektion von $\operatorname{im}H$ ist $I_1+I_2$. Daher ist

$$d_M:=\dim(\mathcal N:M)=(m+l-2)+\lambda+l-\rho-d_{\rm pair}=2m+l-\rho-d_{\rm pair}.\tag{DM}$$

In der Geradenanwendung mit Gleichheit in R3 also $d_M=2m+\rho-3=21+\rho$. Dies ist nicht der alte Ausdruck $17+\rho$ bei m=10. Der Beweis setzt weder m=10 noch $D_0=0$ voraus.

**hergeleitet (PW in m-Form, auch für Kodimension zwei).** Setze $E_0=(P:A)$, $c=\dim E_0-m$; $B\subseteq E_0\subseteq P$. Aus $C^3\subset\operatorname{im}H=\ker\Theta$ (mit $\Theta:L^3\to AP/P$) folgt $Ag\subseteq P$ für jeden Lift g von C, also $c\ge1$. Für die Dreiebene M setze $z_M=\dim(E_0:M)$. Die Räume $J=\mathcal K/E_0$ und $J'=E_0^\perp/\mathcal N$ sind perfekt gepaart, Dimension $m+2-c$. Die Abbildungen

$$E_0\to J^2,\quad t\mapsto(q_1t,q_2t)\bmod E_0,$$
$$\mathcal N\to(J')^2,\quad n\mapsto(q_1n,q_2n)\bmod\mathcal N$$

sind wohldefiniert, weil $ME_0\subset P\subset\mathcal K$ und daher $M\mathcal N\subset E_0^\perp$. Ihre Bilder sind bezüglich der perfekten Kreuzpaarung orthogonal: $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$. Ihre Kerne sind $(E_0:M)$ und $(\mathcal N:M)$. Die Rangsumme ist höchstens $2(m+2-c)$, folglich

$$d_M+z_M\ge3m-4+3c=32+3c.\tag{PW12}$$

Die Paarung ist auch in Charakteristik 2 perfekt. Es wird kein SN für $E_0$ benutzt.

**hergeleitet.** Für generisches x sei $Z_x=\{t\in E_0:q_xt\in E_0\}$. Da $Z_x\cap B$ dem Urbild von $E_0/B$ unter einem Stern vom Rang $\rho$ entspricht,

$$\dim(Z_x\cap B)\le m-\rho+c,\qquad z_M\le\dim Z_x\le m-\rho+2c.\tag{UP}$$

Mit $d_M=2m+\rho-3$ ergibt PW12 $32+3c\le33+2c$, also $c=1$ und Gleichheit überall. Für generische Paare x,w hat $Z_x\cap Z_w=(E_0:\langle1,q_x,q_w\rangle)$ Dimension $n=m+2-\rho$, ebenso beide einzelnen Räume. Sie sind also gleich. Fixiere generisches x mit dichter offener Menge zulässiger w; Linearität in w ergibt $Z_x=E_1:=(E_0:A)$. Es folgt

$$\dim E_0=m+1=13,\quad \dim E_1=n=14-\rho,\quad \dim(E_1\cap B)=n-1.$$

Denn das Urbild von $E_0/B=C\subset I_x$ auf B hat genau Dimension $m-\rho+1$. Also $E_0=B+E_1$, $E_1\cap B$ ist das Urbild von $U_C$, und die drei Multiplikationsabbildungen $E_0/E_1\to P/E_0$ identifizieren sich mit $f'_i$. Dies gilt auch bei $j=1$ im Geradenfall. Kein Rückgriff auf den ursprünglichen 238er-Filter.

### 4.3 Kette und Endwidersprüche für Nr. 1–3

**übernommen (Rest6 §§2.5–2.8, gegengelesen; 4213/4214 als Vergleich).** Setze $E_{-1}=P$, $E_{i+1}=(E_i:A)$ für $i\ge0$, $V_i=E_{i-1}/E_i$ für $i\ge1$. Die Multiplikationen mit $q_j$ induzieren $g_{j,i}:V_i\to V_{i-1}$ mit gemeinsamem Kern null. Ihre Bilder spannen $AE_{i-1}/E_{i-1}$. Auf $E_i$ ist die Rückkehrabbildung $t\mapsto(q_jt\bmod E_i)_j$ vom Kern $E_{i+1}$. Kommutativität gibt $g_{j,i}G_k=g_{k,i}G_j$. Für deren Lösungsraum $\mathcal S_i$ gilt somit

$$\dim E_i-\dim E_{i+1}\le\dim\mathcal S_i.\tag{KQ}$$

Bei injektiver Richtungsabbildung ist $\dim\mathcal S_i\le\dim V_i$, da die zugehörige Komponente alle anderen bestimmt. Für $i=1$ ist $\dim\mathcal S_1=\kappa$. Diese Argumente sind m-frei, auch bei vergrößerter Kodimension von $E_0/B$; der folgende Wachstumsschritt W2 dagegen verwendet genau Kodimension eins.

**übernommen (Rest6 W).** Für $0\ne B'\subseteq B$ folgt $\dim AB'\ge\dim B'+3$ aus SN. Der elementare Beweis induziert über die Dimension des Multiplikatorraums, schneidet dessen Hyperebene mit einer Koordinatenauswertung ab und gewinnt durch diese Auswertung eine zusätzliche Produktdimension; SN liefert im eindimensionalen Ausgangsfall die Injektivität. Damit folgt bei $\dim E_{i+1}=d\ge2$ und $\dim E_0/B=1$:

$$\dim E_i\ge\dim A(E_{i+1}\cap B)\ge d+2.\tag{W2}$$

Bei Gleichheit ist $\dim(E_{i+1}\cap B)=d-1$ und $AE_{i+1}=E_i$. Es ist nicht zulässig, auf $E_{i+1}\cap B$ pauschal die Mehrkernschranke für echte Rückkehrvektoren anzuwenden; diese Menge muss nicht in $b(D)$ liegen.

**hergeleitet.** Die Zahlen für die Geradenfälle sind:

| Nr. | $d_{\rm pair}$ | $d_M$ | $n=\dim E_1$ | $\kappa$ |
|---:|---:|---:|---:|---:|
| 1 | 2 | 26 | 9 | 2 |
| 2 | 3 | 27 | 8 | 2 |
| 3 | 4 | 27 | 8 | 1 |
| 4 (Geradenfall) | 4 | 27 | 8 | 1 |

Nr. 3 und der Geradenfall von Nr. 4 fallen bereits durch $\dim E_2\ge n-1=7$ nach KQ gegenüber $\dim E_2\le n-2=6$ nach W2.

**hergeleitet.** Bei Nr. 1,2 gilt $\kappa=2$, also $\dim E_2\ge n-2$ und W2 erzwingt Gleichheit. $V_2$ ist zweidimensional. Der Spann der Bilder von $g_{j,2}$ ist mindestens zweidimensional, denn $\dim(E_1\cap B)=n-1$, daher $\dim AE_1\ge n+2$ nach W. Die Abbildungen haben gemeinsamen Kern null. Ein linearer Raum von Rang-eins-Abbildungen (einschließlich null) hat eine gemeinsame Bildgerade oder einen gemeinsamen Kern von Kodimension höchstens eins: Zwei Rang-eins-Tensoren, deren beide Faktoren jeweils unabhängig sind, haben eine Summe vom Rang zwei; Vergleich mit einem festen nichtnullen Rang-eins-Tensor ergibt die Behauptung. Folglich besitzt unser Sternraum auf $V_2$ eine injektive generische Richtungsabbildung. Daher $\dim\mathcal S_2\le2$ und $\dim E_3\ge n-4\ge4$. W2 erzwingt Gleichheit, $AE_3=E_2$. Nun $V_3=E_2/E_3$ zweidimensional und die Bilder der nächsten Sterne spannen $AE_2/E_2=E_1/E_2$, ebenfalls zweidimensional. Dasselbe Rang-eins-Lemma liefert wieder eine injektive Richtungsabbildung und damit $\dim E_4\ge n-6\ge2$. W2 erzwingt Gleichheit und $\dim(E_4\cap B)=n-7$.

**hergeleitet.** Die Ketten sind damit tatsächlich erzwungen, nicht extrapoliert:

| Nr. | $\dim E_0$ | $\dim E_1$ | $\dim E_2$ | $\dim E_3$ | $\dim E_4$ | $\dim(E_4\cap B)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 13 | 9 | 7 | 5 | 3 | 2 |
| 2 | 13 | 8 | 6 | 4 | 2 | 1 |

**übernommen (K7, Rest6 §2.8, Opus und Codex-Astra Gegenlesung).** Bei $\dim E_0/B=1$ und $0\ne b\in B$, $A^2b\subset E_0$, gilt $\dim A^2b\ge7$. Externer Eingang ist der lineare Kneser-Satz für den komponentenweisen Produktraum in einer gespaltenen Koordinatenalgebra (Mirandola–Zémor, Thm. 3.3, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2)). Zur Reichweite: Auf dem Träger von b hat A Rang 4 (SN). Hätte das Quadrat $T=A|_{\operatorname{supp} b}^2$ Dimension höchstens sechs, so hätte sein Stabilisator nach Kneser mindestens Dimension zwei. Die Stabilisatorblöcke zerlegen T direkt in Räume $T_I$ mit skalarem Stabilisator; Kneser gibt $\dim T_I\ge2\dim A|_I-1$, also $\dim A|_I\le3$. Sobald $\dim T_I\ge2$, trifft $bT_I\subset E_0$ den Raum B nichttrivial, und ein nichtnulles a aus A, das auf I verschwindet, widerspricht SN. Also sind alle $T_I$ und damit alle $A|_I$ eindimensional. Zwei Blöcke geben einen zweidimensionalen Raum in $E_0$, der B nichttrivial trifft und dessen Träger auf A Rang höchstens zwei hat. Wieder Widerspruch. Der Beweis verlangt keine SN auf $E_0$, keinen besonderen m-Wert, keinen inneren Kernwert. Der externe Satz wird aus den gegengelesenen Vorarbeiten übernommen, nicht neu extern bewiesen.

**hergeleitet.** Für jedes $b\in E_4\cap B$ ist $A^2b\subseteq E_2\subseteq E_0$. Bei Nr. 2 gibt ein nichtnulles solches b sofort $7\le\dim A^2b\le6$, Widerspruch. Bei Nr. 1 erzwingt K7 für jedes nichtnull b im zweidimensionalen $E_4\cap B$ die Gleichheit $A^2b=E_2$ (Dimension 7). Wähle eine Koordinate, an der $E_2$ nicht identisch verschwindet, und ein nichtnull b in $E_4\cap B$, das an ihr null ist. Dann verschwindet ganz $A^2b$ an dieser Koordinate, Widerspruch zur Gleichheit. Beide Profile fallen. Ein Konduktoransatz je Profil.

### 4.4 Nr. 4 ($j=1$): die beiden Kernlinienfälle

**übernommen (SL, Rest6 §3.1, gegengelesen; m-frei).** Für $j=1,\delta=1$ ist der generische Kern ein reiner Tensor $\phi_x\otimes c_x$ im Sternraum $U\subseteq V^*\otimes L$. Setze $C'=\langle c_x\rangle$, $c'=\dim C'$ und $U_C=\langle\ker f_x:x\text{ generisch}\rangle$. Generische Auswertung ist auf diesem Raum surjektiv nach $C'$, mit eindimensionalem Kern, also $\dim U_C=c'+1$. Dasselbe gilt für $U\cap(V^*\otimes C')$, also ist dieser Raum gleich $U_C$. Die Familie der generischen Kernlinien hat irreduziblen Abschluss (rational durch Minoren parametrisiert). Wähle eine Basis aus $c'+1$ ihrer reinen Tensoren. Ein weiteres Element der Familie hat in dieser Basis alle Koeffizienten nichtnull. Seine Rang-eins-Eigenschaft und die Sylvester-Rangungleichung zeigen, dass der Spann der ersten Faktoren höchstens zweidimensional ist, denn der Spann der zweiten Faktoren hat Dimension $c'$. Die erste Dimension ist nicht eins (ein festes Funktional kann nicht an jeder generischen Richtung verschwinden), also genau zwei. Insbesondere gibt es $0\ne w_0\in V$ mit $f_{w_0}(U_C)=0$. Die generischen Quotientensterne $U/U_C\to L/C'$ sind injektiv wie zuvor. Diese Klassifikation benutzt nur j, δ und die Sternraumdimensionen, nicht den ursprünglichen Wert von m.

**hergeleitet.** Bei Nr. 4 ist $\dim U=7$, $l-\rho=7$. Der Quotient hat Dimension $6-c'$ und die beiden weiteren Sternbilder modulo dem ersten spannen sieben Dimensionen. Also $7\le2(6-c')$ und $1\le c'\le2$. Ist $c'=1$, so ist $U_C$ ein zweidimensionaler Raum von Funktionalen mit Werten in C, auf dem die Sternfunktionale einen zweidimensionalen Raum erzeugen. Das ist genau der Geradenfall von §§4.1–4.3; dort $\kappa=1$ und der erste Rückkehrschritt widerspricht W2.

**hergeleitet.** Ist $c'=2$, haben die generisch injektiven Quotientensterne Eingabedimension vier und Ausgabedimension elf. Der gestapelte Rang der letzten zwei Sterne modulo dem ersten Bild beträgt mindestens $\lceil7/2\rceil=4$; er ist also vier. Ein Kerntupel des Quotienten-H ist dann null, weil die dritte Komponente im Kern der gestapelten Abbildung liegen müsste und die ersten beiden durch die injektive erste Abbildung bestimmt sind. Aus der Rückkehrkopplung folgt $G_x(D)\subseteq U_C$ für alle Richtungen x. Also $f_xG_{w_0}=f_{w_0}G_x=0$ für alle x, somit $G_{w_0}=0$ wegen gemeinsamen Sternkerns null. Das bedeutet $q_{w_0}b(D)\subseteq b(D)$. Auf diesem nichtnullen Raum gibt es einen nichtnullen Eigenvektor (gegebenenfalls nach Körpererweiterung; tatsächlich ist der diagonal induzierte Operator bereits über F gespalten). Für seinen Eigenwert $\mu$ ist $q_{w_0}-\mu1\ne0$ in A, weil $w_0\ne0$ im Richtungsquotienten. SN wird verletzt. Alternativ reicht hier schon $p_*\le\dim U_C=3<5$ nach P5; die Eigenvektorform ist unabhängig von dieser zusätzlichen Schranke. Beide Kernlinienfälle fallen. Keine weiteren Ansätze.

## 5. Schlupf zwei, $\delta=2$ (Nr. 6 und 7): neuer Konduktor in Kodimension zwei

**hergeleitet (Ziel des gemeinsamen Ansatzes).** Die beiden Fälle unterscheiden sich nur in der generischen Kerndimension j=4 bzw. 3. Die Ausgangsdaten $\rho=6,l=14,h=18$ sind gleich. Statt KL für δ=1 unzulässig zu verallgemeinern, wird aus der maximalrangigen Blockform eine feste Bildebene explizit konstruiert. Die Sättigungen SAT sind nach §1 in beiden Fällen erzwungen, $\lambda=0$; es wird nicht angenommen, dass ein Polynommodell vorliegt oder $D_0=0$.

### 5.1 Gemeinsame Bildebene aus der maximalrangigen Blockform

**übernommen (Familie §2, Blockform und gemischte Schurkoeffizienten; gegengelesen).** Wähle eine generische Basis von V und identifiziere den Rangblock von $f_1$ mit $I=I_1\subset L$, $\dim I=6$. Schreibe $U=I\oplus N$, $N=\ker f_1$ (die Identifikation des ersten Summanden mit I geschieht über $f_1$), und $L=I\oplus L_0$, $\dim L_0=8$. Dann

$$ f_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A_i'&B_i'\\C_i'&0\end{pmatrix}\quad(i=2,3).$$

Die maximalen Rangminoren von $f_1+t f_i$ liefern den verschwindenden unteren rechten Block sowie $C_i' B_i'=0$ und $C_i'A_i'B_i'=0$. Konkret entwickelt man den Schurkomplement-Ausdruck mit $(1+t A_i')^{-1}$ formal; seine Koeffizienten der Grade 2 und 3 sind die genannten Produkte. Diese Koeffizientenauswertung gilt in jeder Charakteristik. Der Wert von m tritt nicht auf.

**hergeleitet.** Sei $T=B_2'(N)+B_3'(N)\subset I$. Wegen δ=2 gilt $\dim T=2$. Die Abbildung $(B_2',B_3')$ auf N ist injektiv, da der gemeinsame Sternkern null ist. Da $j\ge3$, kann nicht jeder der beiden Ränge höchstens eins sein. Bei generischer Wahl der ergänzenden Richtungen haben beide Rang zwei: Der Maximalrang im Ergänzungsraum ist mindestens zwei, die Bedingung ist offen, und die Bilder liegen in T. (Für festes generisches $f_1$ ändert ein Zusatzvielfaches von $f_1$ die B-Blöcke nicht.) Also $\operatorname{im}B_i'=T$.

**hergeleitet.** Aus $C_i'B_i'=0$ folgt $T\subseteq\ker C_i'$, somit $\operatorname{rk}C_i'\le4$. Weil die drei Sternbilder L aufspannen, spannen die beiden Bilder der C-Blöcke ganz $L_0$ (Dimension acht). Daher haben beide Rang genau vier, $\ker C_i'=T$, und ihre Bilder sind disjunkt. Jetzt liefert $C_i'A_i'B_i'=0$ die Invarianz $A_i'T\subseteq T$. Setze

$$U_C=T\oplus N\subset U,\qquad C=T\subset I\subset L.$$

Für alle x gilt $f_x(U_C)\subseteq C$, für generische x sogar Gleichheit (schon $f_1$ surjiziert auf C). Dies ist die gesuchte feste Bildebene. Für generische x gilt $f_x^{-1}(C)=U_C$: Die Dimension des Urbilds beträgt $j+2$, genau die Dimension von $U_C$. Insbesondere sind die induzierten Sterne generisch injektiv.

### 5.2 Der Quotienten-Koszul-Kern verschwindet

**hergeleitet.** Auf $U'=U/U_C$ und $L'=L/C$ gilt unabhängig von j

$$\dim U'=4,\qquad \dim L'=12.$$

Die drei Quotientensternbilder spannen $L'$, also sind sie vierdimensional und ihre Summe ist direkt. Daraus folgt unmittelbar $\ker H'=0$: In der ersten Komponente $f'_2v_1+f'_3v_2=0$ erzwingt der direkte Bildschnitt $v_1=v_2=0$; aus der zweiten Komponente folgt $v_3=0$. Folglich $\operatorname{rk}H'=12$. Das Bild von H projiziert auf das Bild von H' und hat Dimension 18. Sein Schnitt mit $C^3$ hat also Dimension sechs, genau $\dim C^3$. Somit

$$C^3\subseteq\operatorname{im}H,\qquad \dim(I_1+I_2)=2+4+4=10.\tag{PL2}$$

Das Argument zeigt die volle Inklusion $C^3\subset\operatorname{im}H$, nicht bloß eine dimensionsmäßige Vermutung über die Einschränkung von H auf $U_C^3$.

### 5.3 Exakte Konduktordimension in Kodimension zwei

**hergeleitet.** Aus der ersten SAT-Gleichheit und PL2 folgt für jeden Lift von C nach P, dass sein Produkt mit A in P liegt. Somit enthält $E_0=(P:A)$ das ganze Urbild von C (Dimension $m+2=14$); $c=\dim E_0-m\ge2$. In DM aus §4.2 ist jetzt $d_{\rm pair}=4$ (die Quotientensterne haben disjunkte Bilder). Also

$$d_M=2m+l-\rho-4=24+14-6-4=28.$$

**hergeleitet.** PW12 und UP aus §4.2 sind für beliebige c bewiesen; hier wird bewusst nicht W2 verwendet. Es folgt

$$32+3c\le d_M+z_M\le28+12-6+2c=34+2c,$$

also $c\le2$. Somit exakt $c=2$, $E_0/B=C$, $\dim E_0=14$, und $z_M=10$ (untere und obere Schranke fallen zusammen). Für generische x,w hat $Z_x\cap Z_w$ Dimension zehn; die Einzelräume haben höchstens Dimension zehn. Daher sind sie gleich und wie in §4.2 folgt durch Variation der Richtung

$$E_1=(E_0:A)=Z_x,\quad\dim E_1=10,\quad\dim(E_1\cap B)=12-6+2=8.$$

Die letzte Gleichheit benutzt $C\subset I_x$ und das Urbild unter dem generischen Rang-sechs-Stern. Damit $E_0=B+E_1$, und $E_1\cap B$ ist das Urbild von $U_C$ unter $B\to U$, weil $f_x^{-1}(C)=U_C$. Folglich identifiziert sich $E_0/E_1$ mit $U'$ (Dimension vier) und $P/E_0$ mit $L'$ (Dimension zwölf); die Multiplikationen mit $q_i$ sind unter diesen Identifikationen exakt $f'_i$. Alle Gleichheiten beruhen auf den zwei Sättigungen, der Bildebene und den Paarungsverlusten; sie sind unabhängig von der inneren Rückkehr.

### 5.4 Die invarianten zehn Dimensionen sind unmöglich

**hergeleitet.** Setze $E_2=(E_1:A)$. Für $t\in E_1$ ist das Tupel $(q_i t\bmod E_1)_i$ ein kommutierendes Lösungstupel für die drei Abbildungen $E_0/E_1\to P/E_0$. Denn die Produkte $q_iq_jt$ sind identisch bei Vertauschung. Nach §5.2 ist der Lösungsraum null. Daher liegt $q_i t\in E_1$ für alle i, also $E_2=E_1$ und

$$AE_1\subseteq E_1.\tag{INV}$$

Die Gleichheit folgt allein aus der Kopplung; sie verlangt weder die Kodimension-eins-Schranke W2 noch Kneser für ein erweitertes B.

**hergeleitet (neuer elementarer Endschritt, allgemeiner Formulierung).** Ist $1\in A\subset F^r$, $\dim A=4$, und ein Raum J ist A-invariant, dann kann J nicht zugleich $\dim J\ge3$ und $\operatorname{codim}_J(J\cap B)\le2$ besitzen, sofern SN gilt. Beweis: Zerlege die Koordinaten in Punktklassen, indem i und j äquivalent sind, wenn alle $a\in A$ dort dieselben Werte besitzen. Da F unendlich ist, gibt es ein $a_0\in A$, dessen Werte die verschiedenen Klassen trennen (endlich viele zu vermeidende Hyperebenen). Durch Polynominterpolation in der diagonalen Multiplikation mit $a_0$ erhält man die Projektoren auf die einzelnen Klassen. Diese erhalten J wegen A-Invarianz, somit ist J die direkte Summe der blockgestützten Teilräume. Wähle drei linear unabhängige Vektoren aus blockgestützten Basen von J (nicht notwendig drei verschiedene Blöcke). Ihr dreidimensionaler Spann hat wegen der Kodimension höchstens zwei einen nichtnullen Schnittvektor $b\in B$. Dieser Vektor ist auf höchstens drei Punktklassen gestützt. Die Restriktion von A auf diesen Träger hat Rang höchstens drei, also gibt es ein nichtnulles $a\in A$ mit $ab=0$. Das widerspricht SN. □

**hergeleitet.** Wende dieses Lemma auf $J=E_1$ an. INV liefert die Invarianz, $\dim J=10$, $\dim(J\cap B)=8$. Also entsteht der Widerspruch in beiden Fällen Nr. 6 und 7. Insbesondere wird nicht versucht, einen beliebigen Eigenvektor von $E_1$ direkt als echten Eingabevektor zu behandeln; erst der Schnitt des dreidimensionalen blockgestützten Raums mit B macht SN anwendbar.

**hergeleitet.** Damit fallen beide δ=2-Profile in einem Ansatz. Die neue Bildebenenherleitung §§5.1–5.2 und der Invarianzschluss §§5.3–5.4 sind die entscheidenden zusätzlichen Bausteine. Die beiden Werte von j werden vollständig gemeinsam behandelt; kein zusätzlicher Rang- oder Profilfilter und kein Veronese-Argument.

## 6. Reichweite, Prüfpflicht und Abbruch

**hergeleitet (Reichweitentabelle).**

| Werkzeug | Voraussetzung im vorliegenden Beweis | m-/D₀-Abhängigkeit |
|---|---|---|
| RH, FR, SV, SB, PZ | Normalform, SN/B4, Konstanz/Hülle gemäß Dualdefekt | dimensionsallgemein; kein D₀-Wert |
| CS, RP, FR-proj, EXT | Δ=1, nichtkonstanter Dualraum, Ausnahmefaser oder stabile Kodimension eins | dimensionallgemein; Trägerzahlen in §3 neu gerechnet |
| KL, SL, H' | δ=1, j=2 bzw. 1, dim V=3 | kein m-Wert, kein D₀-Wert |
| DM, PW, UP | beide Sättigungen; M Dreiebene; E₀=(P:A) | in m-Form neu gerechnet; gilt auch für c=2 |
| KQ | Kommutativität und Konduktorkette | keine SN auf erweitertem Code, kein D₀-Wert |
| W2, K7 | ausdrücklich c=1; echte b in B | m-frei, nicht auf c=2 übertragen |
| P5 | s≥2, Rückkehrkopplung und Mehrkernschranke | gegengelesen ohne D₀=0 |
| PL2, INV | δ=2, j≥3, ρ=6, l=14, h=18; SAT | neu hergeleitet, verwendet die konkreten Profilwerte, keine alte m=10-Annahme |

**offen (gezielte Gegenlesung).** Besonders zu prüfen:

1. §3: CS muss die Restriktionsgleichheit mit $R^c$ liefern, nicht bloß eine konstante Hülle. Bei der neuen Dreierscheibe ist die volle Rückkehr nur dann konstant, wenn $D(v)$ wirklich gleich dem Scheibenkern ist und die Kontraktion von $R^c$ an v ganz $Y^*$ erreicht. Beide Bedingungen sind oben hergeleitet. Im stabilen Zweig ist das Trägerschnittargument mit unabhängigen z,w zu prüfen; der nichtstabile Zweig verwendet RP genau auf ursprünglichen rechten Pencils.
2. §4: Numerische Sättigungen und die m-Werte in DM/PW/KQ, vor allem Nr. 5, bei dem R3 nicht exakt ist und daher der direkte P5-Schluss gewählt wurde. Die beiden Endschritte in der Kette bei n=8,9 sind relativ zu K7 und W2. Bei Nr. 4 gilt die Identifikation nur nach der getrennten SL-Analyse.
3. §5.1: Generisch beide B-Blöcke vom Rang zwei, beide C-Blöcke vom Rang vier und die Invarianz der Bildebene aus dem dritten Schurkoeffizienten. Es ist wichtig, dass die beiden Quotientenbildräume nicht nur paarweise, sondern alle drei direkt summieren (Gesamtdimension zwölf). §5.2 folgert $C^3\subseteq\operatorname{im}H$ aus der Differenz 18−12.
4. §§5.3–5.4: Der Konduktor c=2 und die exakte Identifizierung $E_0/E_1\cong U/U_C$; die KQ-Abbildung besitzt tatsächlich Kern $E_2$ und trivialen Lösungsraum, daher Invarianz. Anschließend SN nur auf dem echten b im Schnitt mit B anwenden. Dies ist der neue Ausschluss der δ=2-Profile, nicht bereits Gegenstand der alten Gegenlesung Rest6.
5. Vollständigkeit der 13er-Restliste: Der Bericht übernimmt die in der Familiengegenlesung und Gegenlesung 4215 dokumentierten Filter samt HK-Teilraumliste. Die alte 238er-Liste für m=10 ist hierfür kein Eingang. Der externe Kneser-Satz und die Lean-Untergrenze G1 wurden hier nicht erneut extern bzw. formal geprüft.

**hergeleitet (Schluss relativ zu Eingängen).** Alle 13 Profile fallen. Damit ist eine minimale Zerlegung der Länge 74 ausgeschlossen. Zusammen mit G1 folgt $R_K(\langle4,2,12\rangle)\ge75$ über jedem Körper. Zusammen mit den getrennten (noch nicht gegengelesenen) Berichten zu m=13/14, dem gegengelesenen m=15-Bericht und der Familie ab m=16 ergäbe sich eine durchgehende Schwelle m=12 für Yang + 2. Die Schlussfolgerung für die Familie hängt von den jeweiligen unabhängigen Berichten ab; sie ist nicht ein neuer geprüfter Gesamtstatus.

**hergeleitet (Abbruch und Offenlegung).** Alle Profile sind mit höchstens zwei Ansätzen behandelt (Nr. 10 stabile/nichtstabile Zweige, Nr. 4 die beiden Kernlinienfälle; sonst je ein Ansatz). Keine Programmsuche, kein Lean-Lauf, keine neue Enumeration; die Zahlen sind als ganzzahlige Dimensionsrechnungen angegeben. Die Arbeit endet hier. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Statuswechsel.
