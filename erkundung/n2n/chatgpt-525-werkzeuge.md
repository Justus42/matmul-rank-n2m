Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨5,2,5⟩ bei Länge 38: Dualspalt, konstante Hüllen und Produktwachstum

## 0. Ergebnis zuerst

**hergeleitet.** Unter den bisherigen Beweiseingängen werden **28 der 47 noch offenen Sternprofile vollständig ausgeschlossen; 19 bleiben**. Damit fallen alle T3-Profile. Der entscheidende Transfer ist die Bilanz $\Delta+\eta_1+\eta_2=12+l-h$, zusammen mit einem Wurzelargument für konstante Produktdualräume und einem neuen Hüllenschluss bei $\Delta=1$. Bei den T-Profilen bewahrt die konstante Hülle in diesem Fall den generischen Sternrang 4 und mindestens den ursprünglichen Wert von $\delta$. Das erlaubt, die strikte Wurzelschranke auch auf die Hülle anzuwenden. Außerdem scheitert das frühere abstrakte Büschelmodell (Ex) für alle drei T-Gruppen bereits am elementaren Produktwachstum aus (SN).

**hergeleitet.** Die vollständige Restliste relativ zu den hier angewandten Filtern steht unten. Die ID ist die Endnummer der ursprünglichen ID `525-38-xx`; $\upsilon=12+l-h$. Für jeden aufgelisteten $\Delta$ bleiben zunächst die nichtnegativen Defektaufteilungen $\eta_1+\eta_2=\upsilon-\Delta$ offen. Die letzte Spalte ist ausdrücklich keine Realisierbarkeitsaussage.

| ID | Gruppe | $\rho$ | $l$ | $h$ | $\delta$ | $\upsilon$ | verbleibende $\Delta$ |
|---:|:---|---:|---:|---:|---:|---:|:---|
| 06 | T1 | 4 | 4 | 13 | 1 | 3 | 2, 3 |
| 07 | T1 | 4 | 4 | 14 | 1 | 2 | 2 |
| 10 | T2 | 4 | 4 | 14 | 2 | 2 | 2 |
| 21 | T1 | 4 | 5 | 15 | 1 | 2 | 2 |
| 35 | T1 | 4 | 6 | 16 | 1 | 2 | 2 |
| 48 | T1 | 4 | 7 | 16 | 1 | 3 | 1, 2, 3 |
| 49 | T1 | 4 | 7 | 17 | 1 | 2 | 1, 2 |
| 50 | T1 | 4 | 7 | 18 | 1 | 1 | 1 |
| 52 | T2 | 4 | 7 | 17 | 2 | 2 | 2 |
| 63 | T1 | 4 | 8 | 18 | 1 | 2 | 1, 2 |
| 64 | T1 | 4 | 8 | 19 | 1 | 1 | 1 |
| 71 | V | 5 | 5 | 15 | 0 | 2 | 2 |
| 75 | V | 5 | 6 | 17 | 0 | 1 | 0, 1 |
| 76 | V | 5 | 6 | 18 | 0 | 0 | 0 |
| 78 | V | 5 | 7 | 18 | 0 | 1 | 0, 1 |
| 79 | V | 5 | 7 | 19 | 0 | 0 | 0 |
| 80 | V | 5 | 8 | 18 | 0 | 2 | 0, 1, 2 |
| 81 | V | 5 | 8 | 19 | 0 | 1 | 0, 1 |
| 82 | V | 5 | 8 | 20 | 0 | 0 | 0 |

**hergeleitet.** Zusätzliche Verzweigungsbedingungen: Schreibe $\gamma=\dim AD^\vee-\dim D^\vee$ (also $0\le\gamma\le\Delta$). Bei IDs 06, 07, 10 und $\Delta=2$ fällt $\gamma=2$ durch die Block-Scheibe in §5. Bei ID 75 und $\Delta=1$ fällt $\gamma=1$ durch §3.4. Bei T1 mit $l=7$ oder 8 und $\Delta=1$ gelten die Hüllenbedingungen aus §3.6. Sie sind in der Restliste nicht als weitere ausgeschlossene Profile verbucht.

**hergeleitet.** Bilanz nach Gruppe und nach Schlupf:

| Gruppe | vorher | neu ausgeschlossen | Rest |
|:---|---:|---:|---:|
| T1 | 17 | 8 | 9 |
| T2 | 12 | 10 | 2 |
| T3 | 6 | 6 | 0 |
| V | 12 | 4 | 8 |
| Gesamt | 47 | 28 | 19 |

| $\upsilon$ | vorher | neu ausgeschlossen | Rest |
|---:|---:|---:|---:|
| 0 | 18 | 15 | 3 |
| 1 | 16 | 11 | 5 |
| 2 | 11 | 2 | 9 |
| 3 | 2 | 0 | 2 |

**offen.** Die Zielschranke $R_K(\langle5,2,5\rangle)\ge39$ ist nicht bewiesen. Insbesondere verbleiben drei V-Profile sogar bei vollständiger Sättigung. Das Ergebnis ist ein neuer, noch nicht unabhängig gegengelesener Teilausschluss und keine Prüfung nach Abschnitt 5. Kein Lean-Lauf, keine Verfahrenssuche, keine Änderung des Repos, keine Kontaktaufnahme, keine Einreichung.

## 1. Lesestand, Eingänge und Normalform

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand [`b54f576bd0791a806de46537d7ff1f31fb8c650d`](https://github.com/Justus42/matmul-rank-n2m/commit/b54f576bd0791a806de46537d7ff1f31fb8c650d), Merge #1282. Die Commit-Dateiliste enthält die Auftragsdatei mit dem Neuanlage-Patch `@@ -0,0 +1,29 @@`; dies ist ihre Aufnahme auf main. Alle folgenden Repo-Quellen beziehen sich auf diesen Commit, Abruf 15.12.2026, ausschließlich lesend.

**übernommen (Quelle: Repo).** Auftragsdatei [auftrag-chatgpt-525-werkzeuge.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/auftrag-chatgpt-525-werkzeuge.md); [chatgpt-525-r38-sternprofile.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-525-r38-sternprofile.md), §§1–3; [chatgpt-moonshot-525.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-moonshot-525.md), insbesondere §§2–6; [opus-kette-4210-63.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/opus-kette-4210-63.md), §§0–1; [chatgpt-moonshot-4210.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-moonshot-4210.md), §§2–4 (DS/SB, Punktklassen); [chatgpt-4210-gesaettigt.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-4210-gesaettigt.md), §2 (ROOT, SV, STR); [chatgpt-4210-schlupf-eins.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-4210-schlupf-eins.md), §§2.1, 3.1–3.2; [chatgpt-4210-schlupf-zwei.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-4210-schlupf-zwei.md), §3 (RH, RP, BLOCK); [chatgpt-4210-rest6-kopplung.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-4210-rest6-kopplung.md), §§1–3, insbesondere §§2.3–2.8; [chatgpt-n4-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/b54f576bd0791a806de46537d7ff1f31fb8c650d/erkundung/n2n/chatgpt-n4-beweisfassung.md), §3. Die bisherigen 25 Q- und zehn T-Ausschlüsse werden übernommen. Die G-Kette für 4210 ist Orientierung, kein als Ganzes vorausgesetzter Satz für 525. Die externe Literatur (Yang, Mirandola–Zémor, Peng–Wu) wird über diese Repo-Eingänge benutzt, nicht neu erschöpfend geprüft.

**übernommen (Quelle: Sternprofile §1, Moonshot 4210 §§2–3).** Angenommen, eine Zerlegung von $\langle5,2,5\rangle$ der Länge 38 existiert. Nach Erweiterung des Konstantenkörpers zum algebraisch abgeschlossenen $k$ arbeite über $F=k(z)$. Es seien $X=Y=F^5$ in getrennten ursprünglichen konstanten Basen; $a_t(z)=A_t+z C_t\in X^*$, $b_t(z)=B_t+z J_t\in Y^*$ seien die echten linearen Pencils der Zerlegung, $W:F^{38}\to X\otimes Y$ der konstante Ausgabekanal. Nullterme sind wegen der übernommenen Untergrenze 38 ausgeschlossen. Die Produkte von Vektoren sind koordinatenweise; für Raumprodukte wird der lineare Spann genommen. Die vier Brent-Identitäten lauten (linear auf dem ganzen Tensorraum):

$$W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0.\tag{B4}$$

**übernommen (Quelle: dieselben Eingänge).** Die Punkte differenzieren die ursprünglichen Abbildungsmatrizen, nicht die Argumente. Insbesondere $W(CB)=I$. Die starke Normalisierung (SN) sagt $a(x)b(y)\ne0$ für alle $x\ne0,y\ne0$, auch nach der verwendeten Körpererweiterung. Sie gilt nur auf den echten Eingaberäumen, nicht automatisch auf erweiterten Konduktoren. $W$ ist surjektiv.

**hergeleitet.** Wähle eine generische konstante Richtung $x_0$ mit $u=a(x_0)$ koordinatenweise invertierbar. Setze

$$q_x=a(x)/u,\quad A=q_X,\quad B=b(Y),\quad P=AB,\quad \widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W.$$

**hergeleitet.** Dann gilt $1\in A$, $\dim A=\dim B=5$, $B\subseteq P\subseteq\mathcal K$, $\dim\mathcal K=13$, $Q=\mathcal K/B$ hat Dimension 8 und $L=P/B$ hat Dimension $l\le8$. Insbesondere $\dim P=5+l$, $\lambda=\dim(\mathcal K/P)=8-l$. Die Abbildung $M:X\otimes Y\to P$ ist $x\otimes y\mapsto q_xb(y)$. Ihr Kern $\mathcal L_z$ hängt nicht vom Nenner ab; der intrinsische Produktdualraum ist $R_z=\mathcal L_z^\perp=\operatorname{span}_F\{a_t(z)\otimes b_t(z)\}$, Dimension $5+l$. Der gemeinsame Rückkehrkern $D=\{y:Ab(y)\subseteq B\}$ ist in allen 47 Auftragsprofilen null. Wir unterscheiden ihn vom Dualkonduktor $D^\vee$.

**hergeleitet.** Auf $U=Y/D=Y$ seien $f_i(y)=[q_{x_i}b(y)]\in L$ für eine Ergänzung $x_1,\ldots,x_4$. Wir benutzen generische Wahl von Anker und maximalrangiger erster Sternrichtung. $\rho=\operatorname{rk}f_1$, $N=\ker f_1$, $\delta=\dim\sum_{i=2}^4 f_i(N)$. Der Koszulrang $h$ gehört jetzt zur Abbildung mit **sechs** Eingangsblöcken und **vier** Ausgabeblöcken:

$$\begin{aligned}
H:U^6&\longrightarrow L^4,\\
(v_{ij})_{1\le i<j\le4}&\longmapsto\left(\sum_{j>i}f_j(v_{ij})-\sum_{j<i}f_j(v_{ji})\right)_{i=1}^4.
\end{aligned}\tag{H4}$$

**hergeleitet.** Die Sternkanten 12,13,14 haben Bildrang $3\rho+\delta$. Die Projektion der restlichen drei Kanten auf die letzten drei Komponenten modulo $I=\operatorname{im}f_1$ hat Rang mindestens $l-\rho$. Somit $h\ge l+2\rho+\delta$. Dies ist der übernommene Sternfilter. In §2.3 wird derselbe Restprojektionsbeweis auch auf V angewandt. Die Vorzeichen in (H4) sind in Charakteristik zwei mit Nulldiagonale zu verstehen; nirgends wird durch 2 geteilt.

## 2. Ansatz I: DS/SB und die vorbereitende Koszulrechnung

### 2.1 Exakte Bilanz

**hergeleitet.** Die Multiplikation liefert die wohldefinierte Surjektion

$$\Theta:L^4\to AP/P,\qquad (v_i)\mapsto\sum_{i=1}^4 q_{x_i}\widetilde v_i\pmod P.$$

**hergeleitet.** Hebungen unterscheiden sich um Elemente von $B$, deren Produkte mit $A$ in $P$ liegen. Kommutativität gibt $\Theta H=0$. Daher

$$\dim(AP/P)\le4l-h,\qquad \dim AP\le5+5l-h.\tag{KW5}$$

**hergeleitet.** Ebenso ist $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ surjektiv. Definiere die nichtnegativen ganzen Defekte

$$\eta_1=4l-h-\dim(AP/P),\qquad \eta_2=5\lambda-\dim(A\mathcal K/AP).$$

**hergeleitet.** Setze $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M\widehat W)\simeq R_z$. Die Inklusion aus Moonshot 4210 §3.2 ist dimensionsunabhängig. Zur Kontrolle: Schreibe $c_x=\dot a(x)/u$ und $d_y=\dot b(y)$. Für $\zeta=\sum_i x_i\otimes y_i\in\ker M$ und generische invertierbare Richtung $q_v$ gilt

$$\sum_i(q_{x_i}/q_v)(c_vb(y_i)+q_vd_{y_i})=\sum_i q_{x_i}d_{y_i}.$$

**hergeleitet.** Die Klammern gehören nach (B4) zu $\mathcal K$, und die Ausgabe rechts unter $\widehat W$ ist $-\zeta$. Somit $\ker(M\widehat W)\subseteq(A\mathcal K)/q_v$; hier wird auch $\mathcal K\subseteq(A\mathcal K)/q_v$ benutzt. Dualisieren ergibt $q_vD^\vee\subseteq H^\vee$. Solche Richtungen spannen $X$, also

$$D^\vee\subseteq AD^\vee\subseteq H^\vee,\qquad \dim H^\vee=5+l.\tag{N5}$$

**hergeleitet.** Mit $\Delta=\dim H^\vee-\dim D^\vee\ge0$ folgt exakt

$$\begin{aligned}
\dim A\mathcal K&=(5+l)+(4l-h-\eta_1)+(5(8-l)-\eta_2)\\
&=45-h-\eta_1-\eta_2,\\
\Delta&=5+l-38+\dim A\mathcal K=12+l-h-\eta_1-\eta_2.
\end{aligned}$$

**hergeleitet.** Die gesuchte Bilanz ist damit

$$\boxed{\upsilon=12+l-h=\Delta+\eta_1+\eta_2,\qquad 0\le\Delta\le\upsilon.}\tag{DS5/SB5}$$

**hergeleitet.** Bei $\eta_1=0$ gilt exakt $\ker\Theta=\operatorname{im}H$, bei $\eta_2=0$ ist die zweite Surjektion injektiv. Bei $\Delta=0$ gilt $H^\vee=D^\vee=AH^\vee$. Die Zahl 12 ist nicht der alte Schlupf 6: Hier hat der Ausgabekern Dimension 13 und die Sternquotientendimension ist 8. Das neue Budget reproduziert Yangs $h-l\le12$.

### 2.2 Aufteilung der 47 nach Schlupf

**hergeleitet.** Der alte Filter ergibt Q (25, ausgeschlossen), T1 (20 vor Büschelfilter), T2 (15), T3 (10), V (12). Der alte T-Büschelfilter entfernt $q=l-4\in\{1,2,4\}$ bei $e=h-l-8-\delta=0$, außerdem T3 mit $q=4,e=1$. Das sind genau zehn. Von den übrigen 47 haben 18 den Schlupf 0, 16 den Schlupf 1, 11 den Schlupf 2 und 2 den Schlupf 3. Der Anhang erzeugt die alten IDs und die Aufteilungen aus den Intervallen, ohne Verfahren zu suchen.

### 2.3 Übersehener V-Filter: die projizierte Restaugmentation

**hergeleitet.** Dieser Teil ist eine Fortsetzung der alten Sternrechnung, keine zusätzliche Suche. Für V ist $\rho=5$ und $f_1:Y\to I$ injektiv. Schreibe $f_1=(1,0)$ und $f_i=(A_i',C_i')$ für $i=2,3,4$ in $I\oplus L/I$. Setze $q=l-5$, $\kappa=\max_g\operatorname{rk}(\sum_{i=2}^4g_i C_i')$. Für die projizierte Restaugmentation $H_C$ auf den drei Kanten 23,24,34 gilt genau wie in Moonshot 525 §3

$$h\ge15+t,\quad t=\operatorname{rk}H_C,\qquad t\ge2\kappa+\left\lceil(q-\kappa)/2\right\rceil.$$

**hergeleitet.** Der Beweis: Wähle $C_2'$ maximalrangig; Kanten 23,24 haben unabhängige Ausgaben in den letzten beiden Komponenten und liefern Rang mindestens $2\kappa$. Modulo $\operatorname{im}C_2'$ in diesen Komponenten liefert Kante 34 einen gestapelten Rang mindestens $\lceil(q-\kappa)/2\rceil$, da die beiden projizierten Bilder zusammen Dimension $q-\kappa$ haben. Außerdem $q\le3\kappa$. Das verlangt keinen Kern von $f_1$. Mit $h=l+10$ folgt $t\le q$. Für $q=1,2$ folgt dagegen $t\ge2,3$. Damit fallen die V-IDs 74 und 77, für sämtliche Defektaufteilungen. Für $q=3$ bleibt $\kappa=1$ zulässig; kein Schluss für ID 80.

## 3. Fortsetzung Ansatz I: Punktklassen und Wurzelargument für konstante Hüllen

### 3.1 Wurzelargument auf beliebiger konstanter Scheibe

**hergeleitet (Transfer und Verstärkung von ROOT/FR/SV/STR, 4210).** Sei $V\subseteq X$ ein über $k$ definierter Raum der Dimension $p\ge2$. Sei $R'$ ein konstanter Raum in $(V\otimes Y)^*$, der alle eingeschränkten ursprünglichen Produktzeilen enthält. Wir erlauben $R'=R_z|_{V\otimes Y}$, falls diese Restriktion konstant ist, oder ihre kleinste konstante Hülle. Im letzteren Fall ist $R'$ der konstante Spann aller Koeffizienten der polynomialen Produktzeilen. Setze $\mathcal L'=(R')^\perp$, $M'$ die Quotientenabbildung auf $(V\otimes Y)/\mathcal L'$, $l'=\dim R'-5$. Wegen (SN) ist $M'(v,-)$ für jedes $v\ne0$ injektiv. Sterne und Rückkehrkerne werden intrinsisch modulo $M'(v,Y)$ definiert. Schreibe $\rho',\delta'$ für ihre generischen Sternzahlen, $D'(v)$ für den gemeinsamen Kern. Die Hülle ist **keine** neue Zerlegung und nicht als Unterraum von $\mathcal K$ anzusehen.

**hergeleitet.** Weil die Zeilen in $R'$ liegen, liegen ihre drei Koeffizienten einzeln darin. Es spannen

$$g_t=C_t|_V\otimes B_t\pmod {R'}$$

**hergeleitet.** ganz $(\mathcal L')^*$: Ein Tensor in $\mathcal L'$, den alle $g_t$ annullieren, ist nach $W(CB)=I$ null. Aktiv heiße $g_t\ne0$. Ein aktiver Index hat sowohl einen links als auch einen rechts projektiv bewegten Pencil. Andernfalls kann der gemeinsame lineare Skalar der statischen Zeile gekürzt werden, und die jeweiligen Koeffizientenprodukte gehören einzeln zu $R'$; insbesondere $g_t=0$. Auf $V$ identisch verschwindende linke Zeilen sind inaktiv.

**hergeleitet.** Wähle $v\in V$ generisch konstant. Für aktive $t$ mit $C_t(v)\ne0$ setze

$$z_t=-A_t(v)/C_t(v),\qquad p_t=a_t(z_t)|_V,\qquad d_t=b_t(z_t).$$

**hergeleitet.** Es gilt $p_t\ne0$, $p_t(v)=0$, $d_t\ne0$, $p_t\otimes d_t\in R'_0:=R'\cap(v^\perp\otimes Y^*)$, sowie $g_t=C_t|_V\otimes d_t\pmod{R'}$. Dies sind Auswertungen der **ursprünglichen polynomialen** Zeilen an einer Wurzel, keine Auswertung einer normierten Zeile am Pol. Setze

$$D_*'=\operatorname{span}\{d_t:t\text{ aktiv}\},\quad d=\dim D_*',\quad T_0'=\operatorname{span}\{p_t\otimes d_t:t\text{ aktiv}\},\quad r_0=\dim T_0'.$$

**hergeleitet.** Für eine generische Richtung $x\in V$ kontrahiert man $R'_0$ mit $x$. Ihr Bild ist der Bildraum des dualen Sterns. Wegen $p_t(x)\ne0$ enthält es $D_*'$, also $D_*'\subseteq D'(v)^\perp$. Ferner $r_0\ge d$ durch Kontraktion der Wurzelprodukte. Der Spann der $g_t$ gibt

$$(V\otimes Y)^*=R'+V^*\otimes D_*',\qquad 5(p-1)-l'=pd-\dim(R'\cap(V^*\otimes D_*')).\tag{ROOT5}$$

**hergeleitet.** Einschränkung auf $V\otimes D'(v)$ zeigt, dass $R'$ auf dessen ganzen Dualraum surjiziert. Äquivalent ist $\mathcal L'\cap(V\otimes D'(v))=0$. Die Rückkehr $E_y$ ist definiert durch $M'(x,y)=M'(v,E_y x)$, $y\in D'(v)$; die lineare Abbildung $V\otimes D'(v)\to Y$ ist deshalb injektiv. Somit

$$p\dim D'(v)\le5.\tag{FR5}$$

**hergeleitet.** Stärker als $d\le\rho'$ gilt $d\le\rho'-\delta'$. In der üblichen maximalrangigen Sternblockform auf $Y/D'(v)$ ist $f_1=\operatorname{diag}(I_{\rho'},0)$ und $f_i=\left(\begin{smallmatrix}A_i'&B_i'\\C_i'&0\end{smallmatrix}\right)$. Der Nullblock folgt aus dem Schurkomplement bei $f_1+T f_i$. Dessen Kern ist über $F(T)$ der Graph $n\mapsto(-(I+TA_i')^{-1}TB_i'n,n)$. Die Formen $D_*'$ annullieren diesen Kern, denn sie liegen weiterhin im dualen Bild (die Wurzelfaktoren bleiben bei der formalen Variation generisch nichtnull). Vergleich des konstanten und linearen Koeffizienten zeigt, dass sie $N$ und alle $B_i'(N)$ in der ersten Eingabekomponente annullieren. Der Spann der letzteren hat Dimension $\delta'$; daher

$$d\le\rho'-\delta'.\tag{SV5}$$

**hergeleitet.** Eine für 525 nützliche Verstärkung des alten Striktheitsbeweises lautet

$$5(p-1)-l'>d\quad\Longrightarrow\quad r_0\ge d+1.\tag{ROOT+}$$

**hergeleitet (Beweis).** Angenommen $r_0=d$. Wähle unter den $d_t$ eine Basis $d_1,\ldots,d_d$; die zugehörigen $p_i\otimes d_i$ sind unabhängig und folglich Basis von $T_0'$. Schreibe ein beliebiges aktives $d_t=\sum_i\alpha_i d_i$. Koeffizientenvergleich von $p_t\otimes d_t$ in dieser Basis ergibt für $\alpha_i\ne0$, dass $p_t$ proportional zu $p_i$ ist. Wähle $v$ zusätzlich so generisch, dass zwei verschiedene feste aktive Pencilebenen $\langle A_t|_V,C_t|_V\rangle$ nicht dieselbe Schnittgerade mit $v^\perp$ haben. Das ist möglich: Ihr Schnitt hat höchstens Dimension eins, und die endlich vielen solchen nichtnull Geraden müssen nicht in $v^\perp$ liegen. Gruppierung nach Wurzelgeraden zerlegt nun $D_*'$ in die direkte Summe der jeweiligen rechten Spanne $D_\ell$, und $p_\ell\otimes D_\ell\subset R'$. Die $g_t$ einer Gruppe kommen aus $\ell\otimes D_\ell$ modulo $R'$, wo $\ell$ ihre feste zweidimensionale Pencilebene ist. Diese Gruppe kann höchstens $\dim D_\ell$ Dimensionen im Quotienten beitragen. Summation liefert $\dim\mathcal L'\le d$, entgegen der Voraussetzung. Für $p=2$ gibt es ohnehin keine zwei verschiedenen Pencilebenen; die Gruppierung bleibt gültig.

**hergeleitet.** Aus (ROOT5), $r_0\ge d$ und (ROOT+) folgt für $p\ge3$ und $\dim\mathcal L'>0$ die strikte Schranke

$$\boxed{5(p-1)-l'<(p-1)d\le(p-1)(\rho'-\delta').}\tag{STR5}$$

**hergeleitet.** Denn Gleichheit in der ersten nichtstrikten Schranke würde $\dim(R'\cap(V^*\otimes D_*'))=d$, also $r_0=d$ erzwingen; dabei wäre $\dim\mathcal L'=(p-1)d>d$ (und $d>0$). Ferner gilt aus Kontraktion von $R'_0$ auf einer generischen Richtung die zusätzliche Schranke

$$\rho'\le d+(l'-r_0).\tag{RK+}$$

**hergeleitet.** Die $r_0$ Wurzelprodukte tragen nämlich unter Kontraktion höchstens $d$ Dimensionen bei; die übrigen $l'-r_0$ Basisvektoren können den Rang um höchstens diese Zahl erhöhen. Die Unterscheidung zwischen dem eigentlichen Wurzelspann $T_0'$ und dem größeren Schnitt $R'\cap(V^*\otimes D_*')$ ist in (ROOT+) wesentlich. Alle Beweise benutzen Koeffizientenvergleich und keine aus verschwindender Ableitung gefolgerte Konstantheit.

### 3.2 Zwei Folgerungen für konstante Räume

**hergeleitet.** Ist der volle $R_z$ konstant ($p=5$), so gilt $20-l<4(\rho-\delta)$. Bei allen T-Profilen ist links mindestens 12, rechts höchstens 12, Widerspruch. Bei V und $l=5$ ist $\dim\mathcal L'=15>d\le5$. Nach (ROOT+) und (RK+) folgt $l\ge\rho+1=6$, ebenfalls Widerspruch. Also:

$$R_z\text{ konstant}\ \Longrightarrow\ \rho=5,\ l\ge6\quad\text{innerhalb der 47 Profile.}\tag{KON-F}$$

**hergeleitet.** Für jede konstante Dreierscheibe $Z\subseteq X$, deren tatsächlicher Produktdualraum $R_Z=R_z|_{Z\otimes Y}$ konstant ist, gilt

$$\boxed{l_Z:=\dim R_Z-5\ge5,\qquad \rho_Z\ge4.}\tag{Z3-525}$$

**hergeleitet (Beweis).** Wäre $l_Z\le4$, dann $\dim\mathcal L'=10-l_Z\ge6>d\le5$. (STR5) liefert $d\ge4$, (ROOT+) liefert $r_0\ge5$, obwohl $r_0\le l_Z\le4$. Für die zweite Aussage: (FR5) liefert $s_Z=\dim D_Z(v)\le1$. Da es hier genau zwei Ergänzungssterne gibt und ihr gemeinsamer Kern auf $Y/D_Z$ null ist, ist $\delta_Z=5-s_Z-\rho_Z$ (der zweite Stern ist injektiv auf dem Kern des ersten). Wäre $\rho_Z\le3$, folgte aus (SV5) $d\le2\rho_Z-5+s_Z\le2$. Außerdem $l_Z\le2\rho_Z\le6$. Somit $10-l_Z\ge4$, im Widerspruch zu $10-l_Z<2d\le4$. Insbesondere ist für eine solche Dreierscheibe in T stets $\rho_Z=4$, da die generische maximale Rangzahl auf dem vollen $X$ gleich 4 ist.

### 3.3 Punktklassen und der Ausschluss bei Dualspalt null

**hergeleitet (Transfer von Punktklassen/KON/ZS).** Für $h^\vee=\phi\widehat W\in H^\vee$ gilt eindeutig $\phi\in R_z$ und

$$\phi(x\otimes y)=\langle h^\vee,c_xb(y)\rangle=-\langle h^\vee,q_x\dot b(y)\rangle,\qquad h^\vee\perp P.\tag{F5}$$

**hergeleitet.** Gruppiere Indizes nach gleichen normierten linken Punkten $p_t=q_\cdot(t)\in X^*$. Ein nichtnull $h^\vee$ auf einer Einzelklasse ist nur bei statischer linker Klasse möglich: Sind die ursprünglichen proportionalen linearen Pencils projektiv bewegt, sind ihre Proportionalitätsfaktoren konstant (in geeigneten Koordinaten müssten $f(z)$ und $zf(z)$ beide vom Grad höchstens eins sein). Dann ist $c_x$ klassenkonstant und (F5) verschwindet wegen $h^\vee\perp B$. Das widerspricht $h^\vee\ne0$. Bei statischer Klasse gilt $\dot a_t(z)$ proportional zu $a_t(z)$.

**hergeleitet.** Bezeichne mit $R^c$ die Skalarerweiterung des konstanten gemeinsamen Anteils von $R_z$. Auf statischen Klassen getragene Funktionale $\phi$ gehören zu $R^c$: Vergleiche zwei unabhängige Schnitte $z,w$. Für $\zeta\in\ker M_z$ gilt $\zeta=W(\dot a(z)b(z))(\zeta)$. Auf den statischen Indizes verschwindet die letzte Produktevaluation, weil $\dot a_t$ proportional zu $a_t$ ist. Ein am Schnitt $w$ auf dieser Klasse getragenes $\phi_w\widehat W_w$ hat auch $\phi_w W$ auf dieser Klasse getragen (Diagonalnormierung ändert keinen Träger), also $\phi_w(\zeta)=0$. Koeffizientenvergleich an unabhängigen Variablen zeigt, dass $\phi_w$ zum über $k(w)$ erweiterten konstanten Anteil gehört. Präzise kann man eine rationale Basis der Syzygien mit Nennern multiplizieren und alle polynomialen Koeffizienten annullieren. Dies funktioniert in jeder Charakteristik.

**hergeleitet.** Ist $H^\vee$ unter $A$ stabil, zerfällt es durch Interpolation eines generischen Diagonaloperators nach Punktklassen. Daher werden alle seine Funktionale von solchen statischen Summanden aufgespannt und $R_z=R^c$. Bei $\Delta=0$ ist $H^\vee$ stabil nach (N5). (KON-F) schließt somit $\Delta=0$ in sämtlichen T-Profilen und in V mit $l=5$ aus, unabhängig davon, welcher Multiplikationsdefekt den Yang-Schlupf ausfüllt. Der volle Sättigungsfall ist in T erledigt; er ist in V bei $l=6,7,8$ noch offen.

### 3.4 Dualspalt eins: drei konstante Richtungen statt zwei

**hergeleitet (Transfer der Dualklassifikation aus Schlupf eins §§3.1–3.2).** Sei $\Delta=1$ und $R_z$ nichtkonstant. Ist $D^\vee$ stabil ($\gamma=0$), so liefert die Punktklassenzerlegung $\dim R^c\ge\dim R_z-1$, also Gleichheit. Ergänze $R^c$ mit einer originalen Produktzeile. Deren linker Koeffizientenspann $S\subseteq X_k^*$ hat Dimension höchstens zwei. Dann

$$R_z=R^c+(R_z\cap(S_F\otimes Y^*)).\tag{CS5}$$

**hergeleitet.** Ist $D^\vee$ nicht stabil ($\gamma=1$), so gilt $AD^\vee=H^\vee=D^\vee\oplus Fe$. $H^\vee$ kann nicht stabil sein, sonst wäre $R_z$ konstant. Schreibe $ad\equiv\ell_a(d)e\pmod{D^\vee}$. Kommutativität gibt $\ell_b(d)[ae]=\ell_a(d)[be]$ modulo $H^\vee$. Wähle $a$ mit $[ae]\ne0$; dann ist $\ell_a\ne0$ (sonst alle $\ell_b=0$) und alle $\ell_b$ sind proportional. Die gemeinsame Annullierungshyperebene $A_*\subset A$ hat nun Dimension **vier**, enthält 1 und erhält $D^\vee$ und $H^\vee=AD^\vee$. Beide zerfallen nach den festen Fasern gleicher $A_*$-Werte. Genau eine Faser wächst um eins, die übrigen sind $A$-stabil und zerfallen nach statischen Punktklassen. Die normierten Punkte der Ausnahmefaser liegen in einer affinen Geraden, denn vier unabhängige lineare Werte auf $X$ sind vorgegeben, darunter $p(x_0)=1$. Ihr linearer Spann $V_{I,z}$ hat Dimension zwei; Dimension eins könnte kein Wachstum erzeugen. Der Ausnahmeanteil $H_I^\vee=A D_I^\vee$ hat Dimension mindestens zwei.

**übernommen (Quelle: RP links in Schlupf zwei §3.4; Nachvollzug der Dimensionen).** Auf einer festen Indexmenge mit linkem Zeilenspann $V_{I,z}$ sind die zu auf ihr getragenen $h^\vee\in H^\vee$ gehörigen Funktionale im konstanten Teil $S_I=V_{I,z}\cap X_k^*$ (über $F$ erweitert) links getragen. Der Beweis gilt für beliebige linke Dimension: Modulo dem konstanten Teil wählt man eine Basis aus projizierten polynomialen Zeilen. Ihre führenden Koeffizienten sind unabhängig, ebenso ihre Werte an jeder endlichen Stelle (sonst ergäbe eine konstante Kombination nach Division durch $z-z_0$ einen konstanten Vektor). Jede weitere projizierte lineare Zeile ist eine rationale Linearkombination; sie kann keinen endlichen Pol haben, und Grad höchstens eins plus Unabhängigkeit der führenden Koeffizienten erzwingt konstante Koeffizienten. Man erhält einen Operator $T$ auf dem Argumentraum mit $\dot a_t-a_tT\in S_I$. Nach (F5) verschwindet der Anteil $a_tT$ in der Paarung, weil $h^\vee\perp P$. So folgt die Trägeraussage. Das Polargument setzt den algebraisch abgeschlossenen Konstantenkörper voraus, keine Separabilität.

**hergeleitet.** Für die Ausnahmefaser liefert dies (CS5) mit $S=S_I$, $\dim S\le2$. Die nichtausnahmsweise getragenen Funktionale gehören nach §3.3 zu $R^c$. Zudem enthält $R_z\cap(S_F\otimes Y^*)$ den Ausnahmeanteil von Dimension mindestens zwei. $\dim S=0$ ist damit ausgeschlossen. Die Indexmengen aller Fasern bleiben bei $z\mapsto w$ gleich, da die Gleichheitsrelationen der rationalen Werte unter Körperumbenennung erhalten bleiben.

**hergeleitet.** In beiden Fällen wähle eine **konstante Dreierscheibe** $Z\subseteq S^\perp$ (hier $\dim X=5$ statt 4). Dann $R_Z=R^c|_{Z\otimes Y}$ ist konstant. Für $G_z=R_z\cap(Z^\perp\otimes Y^*)$ gilt

$$g=\dim G_z=l-l_Z\ge1,\qquad \gamma=1\Longrightarrow g\ge2.\tag{G5}$$

**hergeleitet.** Bei $g=0$ würde (CS5) $R_z=R^c$ ergeben. Nach (Z3-525) ist $l_Z\ge5$. Daher ist jedes nichtkonstante Profil mit $\Delta=1,l\le5$ unmöglich; bei $\gamma=1$ sogar jedes mit $l\le6$. Zusammen mit (KON-F) fallen damit alle V-Profile mit $l=5$ und $\Delta\le1$, außerdem bei V mit $l=6,\Delta=1$ der Unterfall $\gamma=1$ (ID 75).

### 3.5 Neuer Hüllenschluss: Rang und Kernbild bleiben bei T erhalten

**hergeleitet.** Nehme im Folgenden $\rho=4$ (T) und $\Delta=1$ an. Der konstante Raum $R^c|_{Z\otimes Y}=R_Z$ hat nach (Z3-525) Sternrang 4. Es gibt also ein konstantes Paar in $Z$, auf dessen Zweierscheibe der Rang der Restriktion von $R^c$ gleich $5+4=9$ ist. Für ein generisches konstantes Paar $v,w\in X$ muss der Rang mindestens 9 sein (Nichtverschwinden eines entsprechenden Minors); er ist höchstens 9, weil $R^c\subseteq R_z$ und der generische maximale volle Sternrang 4 ist. Somit gilt auf jedem solchen generischen Paar

$$R_z|_{\langle v,w\rangle\otimes Y}=R^c|_{\langle v,w\rangle\otimes Y},\qquad\dim=9.\tag{PAIR}$$

**hergeleitet.** Definiere $R^+$ als die kleinste konstante Hülle des vollen $R_z$, $l^+=\dim R^+-5$. (PAIR) impliziert, dass für jedes generische konstante Paar die Restriktion aller Koeffizienten der originalen Produktzeilen bereits in der **konstanten** Restriktion von $R^c$ liegt. Also

$$R^+|_{\langle v,w\rangle\otimes Y}=R_z|_{\langle v,w\rangle\otimes Y},\quad \rho^+=4.\tag{PAIR+}$$

**hergeleitet.** Dies ist ein generischer Rangvergleich, nicht die Behauptung, $R_z$ sei selbst konstant. Der Hüllenproduktraum surjiziert auf den tatsächlichen Produktraum; wegen (PAIR+) ist diese Surjektion auf dem Produktbild einer generischen Zweierscheibe injektiv. Der Sternkern $N^+$ dieser Paarwahl ist daher genau $N$: Ein Element $y$ mit $M_z(w,y)\in M_z(v,Y)$ erfüllt dieselbe Gleichung im Hüllenproduktraum, denn die Differenz liegt im Bild der Paarprodukte und hat Nullbild im echten Raum. Die Summe der Bilder dieses gemeinsamen Kerns unter allen anderen Richtungen projiziert auf den alten Kernbildspann. Folglich

$$\delta^+\ge\delta.\tag{DELTA+}$$

**hergeleitet.** So wird die SV-Schärfe in (STR5) nicht beim Übergang zur Hülle verloren. Für die unten nachgewiesenen Hüllenobergrenzen $l^+\le12$ ist die Syzygie weiterhin nichtnull. Mit $p=5$ folgt

$$20-l^+<4(\rho^+-\delta^+)\le4(4-\delta),\quad\boxed{l^+>4+4\delta.}\tag{H-STR}$$

**hergeleitet.** Im stabilen Unterfall $\gamma=0$ ist $R_z=R^c+F(a_t(z)\otimes b_t(z))$ mit $\dim R^c=4+l$. Der ergänzende Pencilgrad ist höchstens zwei; seine drei Koeffizienten erweitern $R^c$ um höchstens drei Dimensionen. Daher $l^+\le l+2\le10$. Für $\delta\ge2$ ist das mit (H-STR) unvereinbar; für $\delta=1$ ist es unvereinbar, sobald $l\le6$.

**hergeleitet.** Im nichtstabilen Unterfall $\gamma=1$ gilt $g\ge2$ und damit $l_Z\le l-2$. Es gilt $R^+|_{Z\otimes Y}=R_Z$, denn diese Restriktion ist konstant. Setze $G^+=R^+\cap(Z^\perp\otimes Y^*)$, also $\dim G^+=l^+-l_Z$. Wähle ein generisches konstantes Paar $v,w\in Z$ mit Sternrang 4. Für den Hüllenproduktraum sind die Paar-Kernräume $N_v$ und $N_w$ je eindimensional, und sie sind unabhängig. Hierzu (FR5) auf der konstanten Zweierscheibe: Für $y\in N_v$ ist $M'(x,y)=M'(v,E_y x)$; Kommutativität der ursprünglichen Produkte gibt $M'(x,E_y w)=M'(w,E_y x)$ für $x\in\langle v,w\rangle$. Man kann diese Gleichheit zunächst in den tatsächlichen polynomialen Produkten zeigen, wo bei identisch auf der Scheibe verschwindenden linken Zeilen beide Seiten null sind und sonst $a_t(v)$ für generisches $v$ gekürzt werden darf. Die Paarrestriktion ist konstant, daher gilt die Gleichheit auch in ihrem Hüllenquotienten. Somit $E_y w\in N_w$, und die freie Rückkehr macht $N_v=E_{N_v}(v)$ und $N_w=E_{N_v}(w)$ zu einer direkten Summe. Kein Nenner muss außerhalb seines Trägers invertiert werden.

**hergeleitet.** Betrachte auf $R_0^+=R^+\cap(v^\perp\otimes Y^*)$ den dualen Stern $T_x:r\mapsto r(x,-)$. $T_w$ hat Rang 4 und Bild $N_v^\perp$. Wegen (PAIR+) hat $T_w+tT_x$ für jede Richtung $x$ generisch Rang höchstens 4. Das Schurkomplement bzw. (VAR) aus Schlupf eins §3.2 gibt damit $T_x(\ker T_w)\subseteq N_v^\perp$: Im Blockbild des maximalrangigen $T_w$ muss der untere rechte Block von $T_x$ null sein. Da $G^+\subseteq\ker T_w$, annulliert $r(x,-)$ für jedes $r\in G^+$ den Raum $N_v$. Vertauschung von $v,w$ liefert dasselbe für $N_w$. Folglich für jede Richtung $x$

$$\dim\{r(x,-):r\in G^+\}\le5-\dim(N_v+N_w)=3.$$

**hergeleitet.** Auswertung auf zwei Ergänzungsrichtungen zu $Z$ ist auf $G^+$ injektiv. Daher

$$\dim G^+\le6,\qquad l^+\le l_Z+6\le l+4\le12.\tag{H6}$$

**hergeleitet.** Auch hier ist $\delta\ge2$ durch (H-STR) ausgeschlossen. Für $l\le6$ war bereits (G5)/(Z3-525) widersprüchlich. Das Hüllenbudget (H6) wurde unabhängig von (H-STR) bewiesen, also nicht zirkulär. Es setzt nicht voraus, dass die Ausnahmefunktionale selbst konstant sind.

### 3.6 Vollständige Konsequenz bei $\Delta\le1$

**hergeleitet.** In den T-Gruppen ist damit $\Delta=1$ unmöglich, sobald $\delta\ge2$ oder $l\le6$. Bei V ist $\Delta=1,l=5$ unmöglich. Die stabilen Fälle waren schon in §3.3 ausgeschlossen. Das sind alle in der Zählung verwendeten Dualspalt-eins-Schlüsse.

**hergeleitet.** Für den T1-Rest bei $\Delta=1,l\in\{7,8\}$ bleiben zusätzliche notwendige Bedingungen: $l^+\ge9$; bei $\gamma=0$ zusätzlich $l^+\le l+2$, bei $\gamma=1$ die Bedingungen $5\le l_Z\le l-2$ und (H6). Im Fall $\dim S=1$ kann statt der Dreierscheibe die konstante Hyperebene $S^\perp$ benutzt werden. Ihr Produktdualraum ist konstant, und die entsprechende Hülle hat auf dieser Hyperebene dieselbe Restriktion. Der obige VAR-Schluss auf einem generischen Paar in ihr ergibt für den Kern der Hyperebenenrestriktion Dimension höchstens 3 (es gibt nur eine Ergänzungsrichtung). Der Hyperebenenrang ist höchstens $5+l-2$ bei $\gamma=1$. Insbesondere fällt dann T1 mit $l=7,\gamma=1,\dim S=1$, weil $l^+\le l-2+3=8$. Dies ist eine zusätzliche Verzweigungsbedingung, kein weiterer vollständiger Profilausschluss.

**offen.** Bei T1 mit $l=7,8$ lässt die Hüllenrechnung noch Fälle mit $\Delta=1$ zu. Bei V mit $l\ge6$ und $\Delta=0,1$ ist der vollständige Wurzelschluss allein nicht widersprüchlich. Für $\Delta\ge2$ ist die Annahme eines konstanten linken Trägers von Dimension zwei für den ganzen bewegten Anteil nicht mehr gerechtfertigt. Sie wird im folgenden zweiten Ansatz nicht vorausgesetzt.

## 4. Ansatz II: tatsächliches Produktwachstum und Konduktoren

### 4.1 Das abstrakte Büschelmodell ist nicht realisierbar

**hergeleitet.** Für nichtnull Unterräume $A'\subseteq A$, $B'\subseteq B$ gilt nach (SN) die elementare Wachstumsschranke

$$\dim(A'B')\ge\dim A'+\dim B'-1.\tag{W5}$$

**hergeleitet.** Beweis durch Induktion über $\dim A'$. Für Dimension eins ist die Multiplikation mit einem Nichtnullvektor auf $B'$ injektiv. Sonst wähle eine Koordinate, an der ein Produkt nichtnull ist. Die an dieser Koordinate verschwindenden Elemente von $A'$ bilden eine Hyperebene; deren Produkte mit $B'$ liegen im Kern der Koordinatenauswertung auf $A'B'$. Ein Produkt außerhalb dieses Kerns erhöht die induktive Schranke um mindestens eins. Das Argument benötigt keine Charakteristikannahme.

**hergeleitet.** Insbesondere: Wenn ein $d$-dimensionaler Richtungsraum im linken Sternquotienten und ein $b$-dimensionaler rechter Unterraum gemeinsam nur einen $c$-dimensionalen Raum in $L=P/B$ treffen, gilt $c\ge d+b-5$ (für $b>0$). Denn der linke Richtungsraum hat zusammen mit der Einheitsrichtung Dimension $d+1$, und sein Produkt mit dem rechten Unterraum liegt in einem Raum der Dimension höchstens $5+c$.

**übernommen (Quelle: 525-Sternprofile, abstraktes Büschelmodell (Ex), und Moonshot-525).** In (Ex) ist $Y=P_0\oplus Fp_*\oplus Fn_0$ mit $\dim P_0=3$. Die erste Richtung bildet den vierdimensionalen Teil $P_0\oplus Fp_*$ identisch ab, die drei anderen Richtungen sind von der Form $f_i(p,\eta n_0)=(\eta b_i,\varphi(p)w_i)$, wobei $\varphi(P_0)=0$. Entscheidend ist, dass alle drei letzten Sterne auf $P_0$ verschwinden, unabhängig von der Wahl der $b_i$ und $w_i$.

**hergeleitet.** Für eine tatsächliche Produktnormalform würde folglich $A'=\langle1,q_2,q_3,q_4\rangle$ mit $\dim A'=4$ und $B'=b(P_0)$ mit $\dim B'=3$ die Inklusion $A'B'\subseteq B$ erfüllen. (W5) fordert aber $\dim A'B'\ge6>5$. Damit ist (Ex) in sämtlichen drei T-Gruppen ausgeschlossen, auch in der Variante $C=0$. Das ist eine zusätzliche echte Produktbedingung, die von den abstrakten Büschelbedingungen nicht erfasst wurde. Es ist **kein Ausschluss aller Büschel mit denselben Profilwerten**: Insbesondere IDs 48 und 52 bleiben in der Liste, während ID 55 bereits durch den Dualspalt fällt.

### 4.2 Konduktorkette mit vier Ergänzungsrichtungen

**hergeleitet (Transfer der Rest6-Kopplung).** Setze $E_{-1}=P$, $E_0=(P:A)=\{v:Av\subseteq P\}$ und $E_{i+1}=(E_i:A)$, $c=\dim E_0-5$. Wegen $1\in A$ ist die Kette absteigend; $B\subseteq E_0\subseteq P$ und $AE_0=P$. Aus (W5) folgt für $d=\dim E_{i+1}>c$:

$$\dim E_i\ge\dim A(E_{i+1}\cap B)\ge d+4-c.\tag{W_{c}}$$

**hergeleitet.** Bei $c=1$ ergibt sich damit die Verschärfung der früheren W2-Bedingung zu $\dim E_i\ge d+3$ für $d\ge2$. Insbesondere hätte man $\dim E_1\le3$, $\dim E_2\le1$, sobald $\dim E_0=6$. Die Abschätzung $c=1$ selbst ist jedoch für die Restprofile noch nicht hergestellt.

**hergeleitet.** Auf $V_i=E_{i-1}/E_i$ definiere für $i\ge1$ die Sternabbildungen $g_{j,i}:V_i\to V_{i-1}$ durch Multiplikation mit $q_j$, $j=1,2,3,4$. Die Rückkehrabbildungen $G_j:E_i\to V_i$ sind die Multiplikationen mit $q_j$ modulo $E_i$. Es gilt $g_{j,i}G_k=g_{k,i}G_j$, und ihr gemeinsamer Kern ist $E_{i+1}$. Die Dimension des Raums der kompatiblen Vierertupel beschränkt somit $\dim E_i-\dim E_{i+1}$ nach oben. Ist eine Sternabbildung injektiv, ist das ganze Tupel durch seine zugehörige Komponente bestimmt; die Schranke ist dann $\dim V_i$. Ist zusätzlich ein Sternbild nicht im Bild dieses injektiven Sterns enthalten, fällt die Schranke um mindestens eins.

**offen.** Wichtig: Die Kompatibilitätsabbildung für vier Sterne hat Typ $U^4\to L^6$, die Profilaugmentation $H$ dagegen $U^6\to L^4$. Die Identifikation des Kompatibilitätsraums mit $\ker H$ aus dem Dreisternfall darf hier nicht übernommen werden. Deshalb ist die alte numerische Steuerung der Rückkehrkette durch $h$ nicht ohne weiteren Beweis verfügbar.

### 4.3 Sättigung und die Konduktorabschätzung

**hergeleitet.** Im Zweig $\eta_1=\eta_2=0$ sei $M_3=\langle1,q_1,q_2\rangle$, $r_{34}=\operatorname{rk}(\pi_{34}H)$, wobei $\pi_{34}:L^4\to L^2$ auf die letzten beiden Komponenten projiziert. Aus der ersten Sättigung folgt $\dim(AP/M_3P)=2l-r_{34}$: modulo $M_3P$ werden gerade die ersten beiden Komponenten des Präsentationsraums entfernt. Aus der zweiten Sättigung folgt $M_3\mathcal K\cap AP=M_3P$ und $\dim((M_3\mathcal K+AP)/AP)=3\lambda$, denn die Multiplikationsabbildung auf $A\otimes(\mathcal K/P)$ ist injektiv. Für $d_M=38-\dim M_3\mathcal K$ gilt daher exakt

$$d_M=(5+l-\Delta)+2(8-l)+2l-r_{34}=21+l-\Delta-r_{34}.\tag{DM5}$$

**hergeleitet.** Setze $\mathcal N=\mathcal K^\perp$ und $z_M=\dim(E_0:M_3)$. Die Räume $\mathcal K/E_0$ und $E_0^\perp/\mathcal N$ sind perfekt dual und haben Dimension $8-c$. Die beiden Rangabbildungen von $E_0$ bzw. $\mathcal N$ in je zwei Kopien dieser Quotienten, durch Multiplikation mit $q_1,q_2$, sind bezüglich der gekreuzten Paarung orthogonal, da $q_1q_2=q_2q_1$. Sie haben Kerne der Dimensionen $z_M$ bzw. $d_M$. Folglich

$$d_M+z_M\ge (5+c)+25-2(8-c)=14+3c.\tag{PW5}$$

**hergeleitet.** Für generisch maximalrangiges $q_1$ ist $z_M\le5-\rho+2c$: Der Schnitt des Kerns mit $B$ liegt im Urbild des $c$-dimensionalen Raums $E_0/B$ unter dem ersten Stern; außerhalb von $B$ kommen höchstens $c$ Dimensionen hinzu. Mithin im doppelt gesättigten Zweig

$$c\le d_M-9-\rho=12+l-\Delta-r_{34}-\rho.\tag{C5}$$

**offen.** Anders als in der früheren Rest6-Kette liefert das vorliegende Sternprofil keine exakte Bestimmung von $r_{34}$ und damit auch nicht automatisch $c=1$. Die obigen Konduktorformeln sind übertragbar, nicht aber ohne Weiteres der gesamte darauf aufbauende alte Ausschluss.

### 4.4 K7 wird zu K9; hier genügt sogar ein elementarer Schluss

**übernommen (Quelle: linearer Kneser, Mirandola–Zémor, Theorem 3.3, wie in den 4210-Dateien benutzt).** Für Unterräume der Koordinatenalgebra gilt $\dim UV\ge\dim U+\dim V-\dim\operatorname{Stab}(UV)$; der Stabilisator besteht aus den Multiplikatoren, die den Produktraum erhalten.

**hergeleitet.** Unter $\dim E_0=6$, $0\ne b\in B$ und $A^2b\subseteq E_0$ erhält man auf dem Träger von $b$ die K9-Analogie: $\dim A^2b\ge9$. Denn der auf diesen Träger eingeschränkte Raum $A_S$ hat nach (SN) Dimension fünf. Angenommen, $T=A_S^2$ hat Dimension höchstens acht. Kneser liefert einen Stabilisator mit Dimension mindestens zwei, also mindestens zwei Blöcke (Blockzerlegung wie in §5). Auf jedem Block $I$ gilt $\dim T_I\ge2\dim A_I-1$, daher $\dim A_I\le4$. Hätte ein Block $\dim T_I\ge2$, so träfe der von null fortgesetzte Raum $bT_I\subseteq E_0$ den kodimensionseins liegenden Raum $B$ nichttrivial; ein von null verschiedener Multiplikator aus $A$, der auf $I$ verschwindet, widerspräche (SN). Also haben alle Blockprodukte Dimension eins, und damit auch die eingeschränkten Multiplikatorräume. Nun liefert die Summe zweier solcher Blockprodukte wieder einen zweidimensionalen Raum in $E_0$ mit nichttrivialem Schnitt mit $B$; die Restriktion von $A$ auf diese zwei Blöcke hat Rang höchstens zwei. Das widerspricht erneut (SN).

**hergeleitet.** In den Dimensionen 5 und 6 ist Kneser an dieser Stelle gar nicht notwendig: $A^2b\subseteq E_0$ impliziert $Ab\subseteq E_0$; nach (SN) hat $Ab$ Dimension fünf. Also $\dim(Ab\cap B)\ge4$ und $\dim A(Ab\cap B)\ge8$ nach (W5), im Widerspruch zu $A(Ab\cap B)\subseteq A^2b\subseteq E_0$. Insbesondere wäre $E_2\cap B=0$, falls $c=1$.

**offen.** Das ist eine bedingte Konsequenz, kein neuer vollständiger Profilausschluss: Es fehlen sowohl die allgemeine erzwungene Kodimension eins als auch eine hinreichend große Rückkehrdimension in der verbleibenden Kette.

## 5. Fortsetzung von Ansatz II: BLOCK und konstante Scheiben

**hergeleitet (Transfer der Blockzerlegung).** Schreibe $T=AD^\vee$ und $\gamma=\dim T-\dim D^\vee$. Beschränke auf den gemeinsamen Träger von $T$ und $D^\vee$ (gleich, weil $1\in A$). Der Stabilisator von $T$ ist eine Unteralgebra der Koordinatenalgebra. Er zerfällt als Algebra blockweise konstanter Funktionen: Die Gleichheitsrelation der Koordinaten auf dieser Algebra definiert die Blöcke, und ein generisches trennendes Element liefert durch Interpolation ihre Indikatoren. Somit $T=\bigoplus_I T_I$. Sei $D_I$ die Projektion von $D^\vee$ auf Block $I$; dann $T_I=A_I D_I$ und der Stabilisator von $T_I$ ist skalar (sonst würde sich der Block weiter aufspalten). Kneser liefert $\dim T_I-\dim D_I\ge\dim A_I-1$. Da $\sum_I\dim D_I\ge\dim D^\vee$, folgt

$$\boxed{\sum_I(\dim A_I-1)\le\gamma\le\Delta.}\tag{BLOCK5}$$

**hergeleitet.** Die Projektionen $D_I$ müssen hierbei nicht in $D^\vee$ liegen; nur $T_I\subseteq T\subseteq H^\vee$ wird verwendet. Die Blöcke bleiben als Indexmengen unter Umbenennung der rationalen Variablen konstant. Schreibe $k_I=\dim A_I$, gleich der Dimension des linken ursprünglichen Zeilenspanns auf dem Block.

**hergeleitet.** Ein auf einem Block getragenes Funktional aus $H^\vee$ ist nach RP links (§3.4) auf dem konstanten Teil des linken Zeilenspanns getragen. Für einen nichtkonstanten Zeilenspann ist die Dimension dieses konstanten Teils höchstens $k_I-1$. Wir können deshalb zuerst alle solchen konstanten Teile durch Wahl eines konstanten linken Unterraums $Z_0$ annullieren, mit einem Dimensionsverlust von höchstens der Summe der entsprechenden $k_I-1$.

**hergeleitet.** Für die Blöcke mit konstantem linkem Zeilenspann wähle $v\in Z_0$ generisch konstant, sodass die Auswertung auf jedem nicht auf $Z_0$ verschwindenden Spann nichtnull ist. Erzwinge für jedes $w$ in einer weiteren Scheibe $Z\subseteq Z_0$, dass seine Auswertungen auf diesem Spann proportional zu denen von $v$ sind. Dies kostet je Block höchstens $k_I-1$ weitere lineare Bedingungen und bedeutet, dass alle linken Zeilen auf $Z$ entweder null oder projektiv statisch sind. Die Scheibe enthält weiterhin $v$. Auf jedem solchen Block sind die Restriktionen der zugehörigen Funktionale auf $Z\otimes Y$ konstant im Sinne des gemeinsamen Anteils von $R_Z$: Für $\zeta\in\ker M_z\cap(Z\otimes Y)$ verschwindet $(\dot a(z)b(z))(\zeta)$ auf dem Block wegen der statischen linken Restriktionen. Wie in §3.3 ergibt die Identität $\zeta=W(\dot a(z)b(z))(\zeta)$ beim unabhängigen Schnitt $w$ die Annullierung durch die entsprechenden Funktionale. Koeffizientenvergleich liefert den konstanten Anteil.

**hergeleitet.** Ergänze die zu $T$ gehörigen Funktionale zu $R_z$ durch $d=\Delta-\gamma$ originale Produktzeilen. Ihre linken Koeffizientenspanne haben Dimension höchstens zwei; derselbe Wahlvorgang kostet höchstens eine weitere Bedingung pro Zeile. Insgesamt existiert für $\Delta\le3$ eine konstante Scheibe der Dimension mindestens $5-\Delta$. Auf ihr sind die Blockfunktionale konstant oder null. Die ergänzenden Zeilen haben statische linke Restriktion; nach Kürzung des linken rationalen Skalars bleiben lineare Pencils in der rechten Restriktion. Ergänzen diese Zeilen den konstanten Anteil um $d_Z\le d$ unabhängige Dimensionen, braucht ihre konstante Hülle modulo diesem Anteil höchstens $2d_Z$ Dimensionen. Insgesamt erhält man

$$\dim Z\ge5-\Delta,\qquad \dim R_Z^+-\dim R_Z\le\Delta-\gamma.\tag{SHELL5}$$

**hergeleitet.** Insbesondere ist bei $\gamma=\Delta=2$ eine konstante Dreierscheibe vorhanden. Nach (Z3-525) hat ihr $l_Z$ mindestens fünf. Also fällt bei $l=4$ der Zweig $\Delta=\gamma=2$; dies betrifft die Rest-IDs 06, 07 und 10. Die anderen Zweige dieser Profile sind dadurch nicht ausgeschlossen. Bei $\Delta=3$ liefert (SHELL5) nur eine Zweierscheibe. Selbst wenn diese konstant ist, fehlt der stärkere Dreierscheibenschluss.

**offen.** Diese Version von BLOCK überträgt sich also, reicht aber bei den übrigen Zweigen noch nicht zu einem vollständigen Ausschluss. Ansatz II endet hier. Insbesondere wird kein dritter Ansatz und keine Suche nach einem 38er Verfahren begonnen.

## 6. Anhang: reproduzierbare Profilzählung

**hergeleitet.** Das folgende Python-3-Programm reproduziert die ursprünglichen IDs, den alten Filter und die hier zusätzlich bewiesenen Filter. Es durchsucht keine Verfahren, sondern lediglich ganzzahlige Profile und Dualspaltwerte.

```python
from collections import Counter

rows = []
for rho in (4, 5):
    for l in range(rho, 9):
        for delta in (range(4) if rho == 4 else (0,)):
            for h in range(l + 2*rho + delta, l + 13):
                rows.append((len(rows)+1, rho, l, h, delta))
assert len(rows) == 82

def group(row):
    _, rho, l, h, delta = row
    return 'V' if rho == 5 else ('Q' if delta == 0 else f'T{delta}')

def old_ok(row):
    _, rho, l, h, delta = row
    if group(row) == 'Q':
        return False
    if rho == 4:
        q = l-rho
        e = h-l-8-delta
        if e == 0 and q in (1, 2, 4):
            return False
        if delta == 3 and q == 4 and e == 1:
            return False
    return True

old = [row for row in rows if old_ok(row)]
assert len(old) == 47
assert Counter(map(group, old)) == {'T1':17,'T2':12,'T3':6,'V':12}

def allowed_gaps(row):
    _, rho, l, h, delta = row
    upsilon = 12+l-h
    # Section 2: residual augmentation for V
    if rho == 5 and l-rho in (1,2) and h-l == 10:
        return []
    gaps = list(range(upsilon+1))
    # Section 3.3: constant full product dual is impossible
    if rho == 4 or l == 5:
        gaps.remove(0)
    # Sections 3.4--3.6: constant slice and hull
    if 1 in gaps and ((rho == 4 and (l <= 6 or delta >= 2))
                      or (rho == 5 and l == 5)):
        gaps.remove(1)
    return gaps

def allowed_gammas(row, gap):
    _, rho, l, h, delta = row
    gammas = list(range(gap+1))
    if gap == 2 and l == 4:
        gammas.remove(2)  # Section 5, constant three-slice
    if gap == 1 and l == 6:
        gammas.remove(1)  # Section 3.4
    return gammas

rest = [row for row in old if allowed_gaps(row)]
excluded = [row for row in old if not allowed_gaps(row)]
assert len(rest) == 19 and len(excluded) == 28
assert [row[0] for row in rest] == [
    6,7,10,21,35,48,49,50,52,63,64,71,75,76,78,79,80,81,82]
assert Counter(map(group, rest)) == {'T1':9,'T2':2,'V':8}
print('Ausgeschlossen:', [row[0] for row in excluded])
for u in range(4):
    print('Schlupf', u,
          sum(12+r[2]-r[3]==u for r in old),
          sum(12+r[2]-r[3]==u for r in rest))
for row in rest:
    print(row, {d:allowed_gammas(row,d) for d in allowed_gaps(row)})
```

**hergeleitet.** Die Roh-Ausgabe des Programms wird nachstehend dokumentiert. Die Gamma-Listen sind nur die numerisch erfassten Verzweigungsbedingungen; die zusätzlichen Hüllenbedingungen aus §3.6 sind daneben einzuhalten.

```text
Ausgeschlossen: [8, 9, 11, 12, 13, 14, 22, 23, 25, 26, 28, 36, 37, 39, 40, 42, 51, 53, 54, 55, 56, 65, 67, 68, 72, 73, 74, 77]
Schlupf 0 18 3
Schlupf 1 16 5
Schlupf 2 11 9
Schlupf 3 2 2
(6, 4, 4, 13, 1) {2: [0, 1], 3: [0, 1, 2, 3]}
(7, 4, 4, 14, 1) {2: [0, 1]}
(10, 4, 4, 14, 2) {2: [0, 1]}
(21, 4, 5, 15, 1) {2: [0, 1, 2]}
(35, 4, 6, 16, 1) {2: [0, 1, 2]}
(48, 4, 7, 16, 1) {1: [0, 1], 2: [0, 1, 2], 3: [0, 1, 2, 3]}
(49, 4, 7, 17, 1) {1: [0, 1], 2: [0, 1, 2]}
(50, 4, 7, 18, 1) {1: [0, 1]}
(52, 4, 7, 17, 2) {2: [0, 1, 2]}
(63, 4, 8, 18, 1) {1: [0, 1], 2: [0, 1, 2]}
(64, 4, 8, 19, 1) {1: [0, 1]}
(71, 5, 5, 15, 0) {2: [0, 1, 2]}
(75, 5, 6, 17, 0) {0: [0], 1: [0]}
(76, 5, 6, 18, 0) {0: [0]}
(78, 5, 7, 18, 0) {0: [0], 1: [0, 1]}
(79, 5, 7, 19, 0) {0: [0]}
(80, 5, 8, 18, 0) {0: [0], 1: [0, 1], 2: [0, 1, 2]}
(81, 5, 8, 19, 0) {0: [0], 1: [0, 1]}
(82, 5, 8, 20, 0) {0: [0]}
```

## 7. Gezielte Gegenlesestellen

**offen.** Priorität 1: Prüfen, ob die Wurzelargumente (FR5), (SV5), (STR5) und (ROOT+) aus §3.1 tatsächlich in jeder Charakteristik für die konstante Hülle gelten, insbesondere die Gruppierung nach Wurzelgeraden, die Wahl einer gleichzeitig generischen Richtung und die Verwendung der gemischten Brent-Identität. Danach den Dreierscheibenschluss (Z3-525) unabhängig nachrechnen.

**offen.** Priorität 2: Die Dualklassifikation bei $\Delta=1$ (§3.4) einschließlich der Ausnahmefaser, der Konstanz der übrigen Anteile und der RP-Trägeraussage prüfen. Der wichtigste neue Schritt ist (PAIR+) mit (DELTA+): Auf der generischen Zweierscheibe müssen die Sternkerne der tatsächlichen Produktnormalform und ihrer konstanten Hülle genau übereinstimmen, nicht bloß dieselbe Dimension haben. Anschließend (H6) prüfen: freie Rückkehr auf der konstanten Zweierscheibe, Unabhängigkeit der beiden Kernlinien und Anwendung von VAR auf die dualen Sterne. Von diesen Schritten hängt insbesondere der Ausschluss der letzten T3-Profile ab.

**offen.** Priorität 3: Die exakte Bilanz (SB5), den zusätzlichen V-Filter aus §2 und die Anwendung der elementaren Wachstumsschranke auf (Ex) prüfen. Die Herkunft der Profilparameter und die Unterscheidung zwischen tatsächlicher Produktnormalform und abstraktem Büschel sind dabei wesentlich.

**offen.** Priorität 4: Die neue Scheibenwahl in (SHELL5) und die Blockprojektionen in (BLOCK5) unabhängig prüfen. Für einen Anschluss sind außerdem (DM5), (PW5), (C5) und die Typen der beiden Koszulabbildungen relevant. Es wäre nicht gerechtfertigt, den alten Dreistern-Rückkehrschluss allein anhand des Rangs $h$ auf vier Sterne zu übertragen.

**offen.** Das Zählprogramm wurde ausgeführt; eine unabhängige mathematische Gegenlesung oder Lean-Formalisierung der neuen Beweise liegt nicht vor. Die offenen Zweige der 19 Restprofile sind weder als realisierbar nachgewiesen noch ausgeschlossen. Die Untergrenze $R(\langle5,2,5\rangle)\ge39$ wird nicht behauptet. Keine Repo-Änderung, keine Einreichung, keine Kontaktaufnahme, keine Suche nach Verfahren.
