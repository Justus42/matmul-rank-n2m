Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A8-4 — neun Restprofile für ⟨4,2,8⟩ bei Länge 50

## 0. Ergebnis

**hergeleitet (relativ zu den bezeichneten Repo-Eingängen): Alle neun Profile des Pakets A8-4 sind ausgeschlossen, über jedem Körper.** Vier fallen durch die Bildebenen-/Konduktormethode aus 4212 §5 mit Rangblock 1 bzw. 2; vier weitere durch eine Verstärkung der Blockrangschranke gerade für $j=2,\delta=2$. Das letzte Profil $(5,8,12,0,3)$ fällt durch Anwendung der Zweikernbarriere auf einen zweidimensionalen Teilraum des Rückkehrkerns. Dieser letzte Schluss braucht weder die Sättigung noch die Klassifikation des Dualdefekts.

**offen (Prüfpflicht).** Dies ist eine neue Herleitung in Prosa, nicht unabhängig gegengelesen und nicht in Lean formalisiert. Die Vollständigkeit des übergebenen Profilfilters und die angegebenen allgemeinen Beweiseingänge werden übernommen. Aus A8-4 allein folgt noch nicht $R_K(\langle4,2,8\rangle)=51$; dafür müssen auch A8-1 bis A8-3 fallen. Diese Pakete werden hier nicht bearbeitet.

## 1. Lesestand, Quellen und Notation

**übernommen (GitHub).** Lesestand: [`d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6`](https://github.com/Justus42/matmul-rank-n2m/commit/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6), am 15.12.2026 über die Branch-Abfrage als Kopf von `main` ermittelt. Die maßgeblichen Dateien wurden an diesem Commit abgerufen. Nur lesender Zugriff; keine Änderung, Kontaktaufnahme oder Einreichung.

**übernommen (Quellen; alle Pfade unter `erkundung/n2n/` am angegebenen Commit).**

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/auftrag-chatgpt-4m-pakete.md), [Restlisten](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-restlisten-4m-klein.md) §§1, 4.1 und [Tabellen](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-restlisten-4m-klein-programme/tabellen.md), m=8: Paket, Zustände, Reichweite von G1 und QS.
- [Familie](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-familie-4m-einheitlich.md) §§1–3 und [Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-familie-4m.md): Sternnormalform, Schurkoeffizienten, SB, PZ+, Lemma 2; nicht die auf große m beschränkte Schlupfschranke.
- [4212](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4212-rest.md) §§1, 4.2, 5 und [Opus-Gegenlesung 4212](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-4212.md): SAT, DM, PW, UP, PL2, INV und Blocklemma. Vergleich mit 4211 §§1, 6 (anderer Rangblock); die Schlupf-1- und Geradenwerkzeuge aus 4211–4214 werden nicht benötigt.
- [n4-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-n4-beweisfassung.md) §§3.3–3.5: (C), (I1), (P7), (P_s), (HK), (QS); [4215](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4215-letztes-profil.md) §3 und [Gegenlesung 4215](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-4215.md): insbesondere der Quotientenrelationsraum und die beliebige Wahl eines Teilraums für P7.

**übernommen.** Angenommene Zerlegung der Länge $r=50=6m+2$ mit $m=8$. Wegen der vorhandenen Untergrenze `n4_rank_ge_six` ist sie minimal und nulltermfrei (Restlisten §1.1). Man erweitert zunächst den Konstantenkörper zum algebraischen Abschluss $k$ und arbeitet über $F=k(z)$. Ein Ausschluss über F schließt die ursprüngliche Zerlegung über K aus. Die Normalform liefert die ursprünglichen Produktpencils $a_i(z),b_i(z)$, den Ausgabekanal W und die vier Brent-Gleichungen (B4). Nach Normierung mit einer generischen Einheitsrichtung $x_0$ setze

$$u=a(x_0),\quad q_x=a(x)/u,\quad A=q_X,\quad B=b(Y),\quad P=AB\subseteq\mathcal K=\ker\widehat W,\quad \widehat W=W\operatorname{diag}(u).$$

Produkte von Räumen bezeichnen lineare Spanne der komponentenweisen Produkte in $F^{50}$. Es gelten $1\in A$, $\dim A=4$, $\dim B=8$, $\dim\mathcal K=18$, $\dim\mathcal N=32$ mit $\mathcal N=\mathcal K^\perp$. Die starke Normalisierung (SN) besagt $ab\ne0$ für alle $0\ne a\in A,0\ne b\in B$. Für Unterräume J,M bezeichne $(J:M)=\{v:Mv\subseteq J\}$.

**übernommen (Familie §1).** $D=\{y:Ab(y)\subseteq B\}$, $s=\dim D$, $U=Y/D$, $L=P/B$, $V=X/Fx_0$. Die Sterne $f_x:U\to L$ sind die Multiplikationen mit $q_x$ modulo B. Ihr gemeinsamer Kern ist null und ihre Bilder spannen L. Generischer Rang $\rho$, Kerndimension $j=8-s-\rho$, Bildspanne eines generischen Kerns $\delta$. Für eine generische Basis von V schreibe $f_i$, $I_i=\operatorname{im}f_i$, und

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3),\quad h=\operatorname{rk}H.$$

Es gelten $l=\dim L$, $\lambda=10-l$, $\upsilon=l+6-h$. Nach QS ist $D_0=0$ bei m=8. Der Ausschluss unten verwendet diese letzte Tatsache nicht zusätzlich.

## 2. Zustände und Ergebnistabelle

**übernommen (Familie §§3.1–3.4, Restlisten T3–T6).** Mit $D^\vee=(A\mathcal K)^\perp$, $D^\vee\subseteq AD^\vee\subseteq H^\vee$, $\dim H^\vee=m+l$, gilt

$$\Delta+\eta_1+\eta_2=\upsilon,\quad \Delta=\dim H^\vee-\dim D^\vee,\quad \gamma=\dim AD^\vee-\dim D^\vee.$$

Alle Defekte sind nichtnegative ganze Zahlen. $\eta_1,\eta_2$ sind die Verluste in den Multiplikationsbudgets $3l-h$ und $4\lambda$. Auf einer geeignet gewählten konstanten Zweierscheibe gilt

$$q+\epsilon\ge4,\qquad l-q\le4\rho-16+4\epsilon,\qquad q\le\rho,\qquad 0\le\epsilon\le\Delta-\gamma.$$

Bei $\Delta\le1$ ist $\epsilon=0$ erreichbar. Bei $\Delta=0$ ist der ganze Produktdualraum konstant und FR fordert $4s\le8$.

**hergeleitet.** Für alle neun Profile gilt $\upsilon=2$. Für die acht mit $\delta=2$ gilt $l>5\rho-16$ (rechte Seite −1 bzw. 4); folglich $\Delta=2$, $\eta_1=\eta_2=0$. Das liefert beide Sättigungen

$$AP/P\cong L^3/\operatorname{im}H,\qquad A\otimes(\mathcal K/P)\cong A\mathcal K/AP.\tag{SAT}$$

Die Multiplikationen sind surjektiv und annullieren im ersten Fall $\operatorname{im}H$; die Defekte null machen die induzierten Abbildungen zu Isomorphismen. Wenn $l>5\rho-12$, folgt auch $\epsilon=2,\gamma=0$. Bei $\rho=4,l=8$ ist dagegen $\epsilon=1$ möglich, und SAT genügt ohne weitere Verschärfung.

**hergeleitet (Zahlenspalten und Ergebnisse; Profile übernommen aus Restlisten §4.1).** T bedeutet $\Delta=2,\gamma=0,\epsilon=2$, beide $\eta_i=0$. T' bedeutet $\Delta=2,\eta_i=0$, und entweder $(\gamma,\epsilon)=(0,2)$ oder $\epsilon=1,\gamma\in\{0,1\}$. Die angegebenen q sind notwendige Möglichkeiten auf der gewählten Scheibe, keine Existenzbehauptung.

| Nr. | $(\rho,l,h,\delta,s)$ | j | $\lambda$ | Zustand; q | Werkzeug | Ergebnis |
|---:|---|---:|---:|---|---|---|
| 1 | (3,5,9,2,1) | 4 | 5 | T; 2–3 | Bildebene, DM/PW, INV, SN (§3) | ausgeschlossen |
| 2 | (3,5,9,2,2) | 3 | 5 | T; 2–3 | wie Nr. 1 (§3) | ausgeschlossen |
| 3 | (4,8,12,2,0) | 4 | 2 | T'; 4 bei ε=1, 2–4 bei ε=2 | Bildebene, DM/PW, INV, SN (§3) | ausgeschlossen |
| 4 | (4,8,12,2,1) | 3 | 2 | T'; wie Nr. 3 | wie Nr. 3 (§3) | ausgeschlossen |
| 5 | (3,6,10,2,3) | 2 | 4 | T; 2–3 | Rang-eins-Büschel, verschärfte G8 (§4) | ausgeschlossen |
| 6 | (3,7,11,2,3) | 2 | 3 | T; 3 | wie Nr. 5 (§4) | ausgeschlossen |
| 7 | (4,9,13,2,2) | 2 | 1 | T; 2–4 | wie Nr. 5 (§4) | ausgeschlossen |
| 8 | (4,10,14,2,2) | 2 | 0 | T; 2–4 | wie Nr. 5 (§4) | ausgeschlossen |
| 9 | (5,8,12,0,3) | 0 | 2 | Δ=1 oder 2; s.u. | Quotientenrelation, P7 auf Teilkern (§5) | ausgeschlossen |

**hergeleitet.** Für Nr. 9 entfällt Δ=0, da $4s=12>8$. Bei Δ=1 ist ε=0 wählbar, γ=0 oder 1, $q\in\{4,5\}$ und $\eta_1+\eta_2=1$. Bei Δ=2 gilt $\eta_1=\eta_2=0$ und $0\le\epsilon\le2-\gamma$; aus den angegebenen Scheibenschranken folgen q=4–5 bei ε=0, 3–5 bei ε=1, 2–5 bei ε=2. Keine dieser Möglichkeiten muss einzeln ausgeschlossen werden, da §5 nur Stern- und Rückkehrdaten verwendet.

## 3. Nr. 1–4: Bildebene auch bei Rangblock 1 und 2

### 3.1 Konstruktion der gemeinsamen Ebene

**übernommen (Familie §2, 4212 §5.1).** Wähle $f_1$ generisch maximalrangig. In Koordinaten $U=I\oplus N$, $L=I\oplus L_0$, mit $I=I_1$ und $N=\ker f_1$, haben die Sterne die Blockform

$$f_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A_i'&B_i'\\C_i'&0\end{pmatrix}\quad(i=2,3).$$

Der Rang des Sterns ist höchstens $\rho$. Über dem formalen Potenzreihenring kann der obere linke Block von $f_1+t f_i$ invertiert werden. Der untere rechte Block verschwindet nach Elimination, also liefern die ersten Schurkoeffizienten $C_i'B_i'=0$ und $C_i'A_i'B_i'=0$. Kein Dividieren durch 2 oder 3. Dies gilt für beliebige Richtungslinearkombinationen.

**hergeleitet.** $T=B_2'(N)+B_3'(N)$ hat Dimension 2. Das Paar $(B_2',B_3')$ hat gemeinsamen Kern null. Wegen $j=3$ oder 4 kann nicht jeder der beiden Ränge höchstens 1 sein. Zwei generische unabhängige Ergänzungsrichtungen besitzen daher beide Rang 2 und $\operatorname{im}B_i'=T$. Aus $C_i'B_i'=0$ folgt $T\subseteq\ker C_i'$. Die C-Bilder spannen $L_0$, da alle Sternbilder L spannen. Nun ist in allen vier Fällen

$$\dim L_0=l-\rho=2(\rho-2),\qquad \operatorname{rk}C_i'\le\rho-2.$$

Also sind beide C-Ränge genau $\rho-2$, ihre Bilder disjunkt und $\ker C_i'=T$. Aus $C_i'A_i'B_i'=0$ folgt $A_i'T\subseteq T$. Mit $U_C=T\oplus N$ und $C=T\subset I\subset L$ erhält man $f_x(U_C)\subseteq C$ für alle x, generisch sogar Gleichheit. Generisch gilt $f_x^{-1}(C)=U_C$ (Dimension $j+2$). Die Quotientensterne $f'_x:U/U_C\to L/C$ sind generisch injektiv.

**hergeleitet (Randfallrechnung).** Bei $\rho=3$ sind die beiden C-Blöcke vom Rang 1, bei $\rho=4$ vom Rang 2; der Schluss verwendet nirgends einen höheren Rang. Für die vier Profile ergeben sich:

| Nr. | dim U | dim N | dim $U_C$ | dim $L_0$ | dim $U/U_C$ | dim $L/C$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 4 | 6 | 2 | 1 | 3 |
| 2 | 6 | 3 | 5 | 2 | 1 | 3 |
| 3 | 8 | 4 | 6 | 4 | 2 | 6 |
| 4 | 7 | 3 | 5 | 4 | 2 | 6 |

### 3.2 Koszul-Kern auf dem Quotienten

**hergeleitet.** Die drei Quotientensternbilder spannen $L/C$ der Dimension $l-2=3(\rho-2)$. Jeder Stern hat Rang $\rho-2$ und ihre Summe ist direkt. In der ersten Komponente der Gleichung $H'(v_1,v_2,v_3)=0$ erzwingt die Direktsumme $v_1=v_2=0$, in der zweiten $v_3=0$. Also ist $H'$ injektiv, $\operatorname{rk}H'=3(\rho-2)$. Da $h=3\rho$, ist

$$\dim(\operatorname{im}H\cap C^3)=h-\operatorname{rk}H'=6=\dim C^3.$$

Folglich $C^3\subseteq\operatorname{im}H$. Ferner $\dim(I_1+I_2)=2+2(\rho-2)=2\rho-2$ und der Paarzuwachs ist $d_{\rm pair}=\rho-2$ (1 bzw. 2). Dies ist die m-Fassung von PL2; keine Annahme über $H$ nur auf $U_C^3$.

### 3.3 Konduktor und Paarungsbilanz

**hergeleitet (DM/PW aus 4212 §4.2 mit Zahlen für m=8).** Setze $E_0=(P:A)$, $c=\dim E_0-8$. Wegen SAT und $C^3\subseteq\operatorname{im}H$ liegt das ganze Urbild von C in E0. Also $B\subseteq E_0\subseteq P$ und $c\ge2$.

Sei $M=\langle1,q_1,q_2\rangle$ für ein generisches Paar und $d_M=\dim(\mathcal N:M)$. Wegen der zweiten SAT-Isomorphie hat $M\mathcal K$ modulo AP Dimension $3\lambda$, und sein Schnitt mit AP ist MP. Im ersten SAT-Quotienten hat MP/P Dimension $2l-h+\dim(I_1+I_2)$: Der Kern der Projektion von $\operatorname{im}H$ auf die dritte L-Komponente hat Dimension $h-\dim(I_1+I_2)$. Somit, durch Dualisieren der komponentenweisen Multiplikation,

$$d_M=50-\dim(M\mathcal K)=16+l-\rho-d_{\rm pair}.$$

Hier wurde $h=l+4$ benutzt. Insbesondere gibt es keinen Sonderfall für $\lambda=0$ und keine Verwendung von W2 in Kodimension 2.

**hergeleitet.** Setze $z_M=\dim(E_0:M)$. Die Räume $\mathcal K/E_0$ und $E_0^\perp/\mathcal N$ sind perfekt gepaart, beide von Dimension $10-c$. Die beiden Abbildungen

$$E_0\longrightarrow(\mathcal K/E_0)^2,\quad t\longmapsto(q_1t,q_2t)\bmod E_0,$$
$$\mathcal N\longrightarrow(E_0^\perp/\mathcal N)^2,\quad n\longmapsto(q_1n,q_2n)\bmod\mathcal N$$

sind wohldefiniert ($ME_0\subseteq P\subseteq\mathcal K$). Ihre Bilder sind bezüglich der perfekten alternierenden Kreuzpaarung orthogonal, da $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$. Die Rangsumme ist höchstens $2(10-c)$. Folglich

$$d_M+z_M\ge20+3c.\tag{PW8}$$

Auch in Charakteristik 2 ist diese Kreuzpaarung perfekt.

**hergeleitet.** Für generisches x sei $Z_x=\{t\in E_0:q_xt\in E_0\}$. Sein Schnitt mit B hat Dimension höchstens $8-\rho+c$: das Urbild von $E_0/B$ unter dem Stern vom Rang $\rho$. Weil $\dim E_0/B=c$, gilt $z_M\le\dim Z_x\le8-\rho+2c$. Die expliziten Zahlen lauten:

| Nr. | $d_{\rm pair}$ | $\lambda$ | dim P | dim MP/P | dim $M\mathcal K$ | $d_M$ | PW8 und UP |
|---|---:|---:|---:|---:|---:|---:|---|
| 1,2 | 1 | 5 | 13 | $10-9+4=5$ | $13+5+15=33$ | 17 | $20+3c\le22+2c$ |
| 3,4 | 2 | 2 | 16 | $16-12+6=10$ | $16+10+6=32$ | 18 | $20+3c\le22+2c$ |

Somit $c\le2$, also exakt $c=2$ und $E_0/B=C$. Alle Schranken sind scharf. Bei Nr. 1,2 ist $z_M=26-17=9$, bei Nr. 3,4 ist $z_M=26-18=8$. Für generische Paare x,w ist $Z_x\cap Z_w=(E_0:\langle1,q_x,q_w\rangle)$ von genau dieser Dimension, also sind beide Einzelräume gleich. Fixiere generisches x und variiere w in einer dichten offenen Menge zulässiger Richtungen. Durch Linearität erhält man $E_1=(E_0:A)=Z_x$.

**hergeleitet.** Da C in jedem generischen Sternbild liegt, hat $E_1\cap B$ exakt Dimension $8-\rho+2$. Damit $E_0=B+E_1$ (Dimension 10). Die Zahlen:

| Nr. | dim $E_0$ | dim $E_1$ | dim $(E_1\cap B)$ | dim $E_0/E_1$ | dim $P/E_0$ |
|---|---:|---:|---:|---:|---:|
| 1,2 | 10 | 9 | 7 | 1 | 3 |
| 3,4 | 10 | 8 | 6 | 2 | 6 |

Da $f_x^{-1}(C)=U_C$ für generisches x, identifiziert sich $E_0/E_1$ mit $U/U_C$ über B und $P/E_0$ mit $L/C$. Unter diesen Identifikationen sind die induzierten Multiplikationen mit $q_i$ genau $f'_i$.

### 3.4 Invarianz und SN-Widerspruch

**hergeleitet.** Für jedes $t\in E_1$ liegen $q_i t$ in $E_0$. Die Restklassen modulo $E_1$ erfüllen die drei Kommutativitätsgleichungen bezüglich $f'_i$, denn $q_iq_jt=q_jq_it$. Der Lösungsraum ist nach §3.2 null (die Umordnung mit Vorzeichen ist dieselbe wie bei H). Also $q_it\in E_1$, mithin $AE_1\subseteq E_1$.

**übernommen und in den Zahlen angewendet (4212 §5.4, Blocklemma).** Zerlege die Koordinaten nach Gleichheit der Auswertungen aller Elemente von A. Über F gibt es ein Element aus A, dessen Werte verschiedene Klassen trennen. Polynominterpolation seiner diagonalen Multiplikation liefert die Blockprojektoren; sie erhalten $E_1$ wegen der A-Invarianz. Also besitzt $E_1$ eine blockgestützte Basis. Wähle drei unabhängige Basisvektoren (nicht notwendig aus drei verschiedenen Blöcken). Ihr Spann trifft B nichttrivial, da $\operatorname{codim}_{E_1}(E_1\cap B)=2$. Ein solcher Nichtnullvektor $b\in B$ ist auf höchstens drei Punktklassen gestützt. Da $\dim A=4$, existiert ein nichtnulles $a\in A$, das auf diesen Klassen verschwindet. Dann $ab=0$, entgegen SN. Beide möglichen Dimensionen von $E_1$, 8 und 9, sind mindestens drei. SN wurde ausschließlich für den echten Eingabecode B angewandt.

**hergeleitet.** Nr. 1–4 fallen. Je Profil ein Ansatz, kein W2, Kneser oder P5 erforderlich. Insbesondere ist $s=0$ in Nr. 3 unproblematisch, und $\epsilon=1$ in Nr. 3,4 ist nicht fälschlich ausgeschlossen worden.

## 4. Nr. 5–8: neue Verstärkung für j=2, δ=2

**hergeleitet (Lemma).** Für ein generisches $f_1$ und die obige maximale Blockform gilt auch bei $j=2,\delta=2$ die stärkere notwendige Schranke

$$\boxed{l-\rho\le 2(\rho-2).}\tag{G8-22}$$

**Beweis (hergeleitet).** $N$ und $T=B_2'(N)+B_3'(N)$ sind beide zweidimensional. Der Büschel $\langle B_2',B_3'\rangle\subseteq\operatorname{Hom}(N,T)$ hat keinen gemeinsamen Nichtnullkern, und seine Bildsumme ist T. Behauptung: Er enthält einen Rang-zwei-Operator.

Angenommen, alle Operatoren haben Rang höchstens eins. Wegen der zweidimensionalen Bildsumme gibt es zwei Rang-eins-Operatoren mit unabhängigen Bildvektoren $v,w\in T$, also $v\alpha$ und $w\beta$ mit nichtnullen Funktionalen $\alpha,\beta\in N^*$. Hätten $\alpha,\beta$ unabhängige Richtungen, wäre ihre Summe vom Rang zwei. Folglich sind sie proportional. Da die zwei Operatoren wegen der unabhängigen Bildvektoren linear unabhängig sind, bilden sie eine Basis des Büschels (dessen Dimension höchstens zwei ist). Ihre gemeinsame Kerngerade wäre der Kern des gesamten Büschels, Widerspruch. Das Argument gilt auch in Charakteristik 2.

Daher können zwei unabhängige generische Richtungen im Ergänzungsraum so gewählt werden, dass beide B-Blöcke Rang 2 besitzen. Dies nutzt nur eine nichtleere offene Rangbedingung über dem unendlichen F, nicht die ursprüngliche Körpergröße. Die Änderung der Ergänzungsbasis ändert weder N noch T. Aus den Schurkoeffizienten $C_i'B_i'=0$ folgt dann $T\subseteq\ker C_i'$, also $\operatorname{rk}C_i'\le\rho-2$. Da die beiden Bilder modulo I ganz $L/I$ aufspannen, folgt G8-22. □

**hergeleitet (Einsetzen).**

| Nr. | $\rho$ | $l$ | $l-\rho$ | $2(\rho-2)$ | Widerspruch |
|---:|---:|---:|---:|---:|---|
| 5 | 3 | 6 | 3 | 2 | 3>2 |
| 6 | 3 | 7 | 4 | 2 | 4>2 |
| 7 | 4 | 9 | 5 | 4 | 5>4 |
| 8 | 4 | 10 | 6 | 4 | 6>4 |

**hergeleitet.** Nr. 5–8 fallen bereits auf Ebene der Sterne; es ist keine Bildebenen-Existenz oder Konduktorinvarianz zu beweisen. Keine Sättigung, kein Mehrkernargument nötig. Dies ist genau der fehlende $j=2$-Fall der alten G8-/Bildebenen-Rangschranke: Die alte Begründung aus $j\ge3$ darf nicht unverändert übernommen werden; sie wird durch das obige Rang-eins-Büschelargument ersetzt. Je Profil ein Ansatz.

## 5. Nr. 9: $(5,8,12,0,3)$ — P7 auf einem Teilkern statt Dualklassifikation

### 5.1 Der nur eindimensionale Quotientenrelationsraum

**übernommen (Familie §2, Beweisfassung §3.3, 4215 §3.1).** Wähle eine generische Sternbasis. Setze $I=I_1$, $q_0=l-\rho$, $M_* =\ker\bar f_2\cap\ker\bar f_3\subseteq U$, wobei der Balken Projektion modulo I bezeichnet. Schreibe $t=\operatorname{codim}_U M_*$. Die allgemeinen Sternschranken sind $q_0\le2t$ und $h\ge2\rho+\delta+t$.

**hergeleitet.** In Nr. 9 gilt $\dim U=8-3=5$, $\rho=5$ (generische Injektivität), $\dim L=8$, $q_0=3$, $h=12$, $\delta=0$. Daraus

$$3\le2t,\qquad12\ge10+t\quad\Longrightarrow\quad t=2.$$

Somit $\dim M_*=3$. Setze $T=U/M_*$, Dimension 2, und $c_i:T\to L/I$ für die induzierten Abbildungen der beiden Sterne ($i=2,3$). Ihr gemeinsamer Bildspann ist $L/I$ der Dimension 3. Daher ist der Raum

$$\mathscr R=\{(v,w)\in T^2:c_3v=c_2w\}$$

exakt eindimensional: Die Abbildung $(v,w)\mapsto c_3v-c_2w$ hat Rang 3 auf einem vierdimensionalen Raum. Keine Annahme über die Einzelränge oder die Projektionen der Relationsgerade ist erforderlich.

### 5.2 Neues Teilkernargument

**übernommen (Beweisfassung §3.3, 4215 §3.1).** Für $y\in D$ sei die echte Rückkehr $E_y:X\to Y$ durch $b(E_y x)=q_x b(y)$ definiert. Mit $G_i(y)=[E_y x_i]\in U$ gilt aufgrund der komponentenweisen Kommutativität

$$f_iG_j=f_jG_i.\tag{C}$$

Insbesondere $G_1(D)\subseteq M_*$ (projiziere die beiden Gleichungen mit f1 modulo I). Schreiben wir $g_i$ für die Projektion von $G_i$ nach T, so gilt ferner $c_3g_2=c_2g_3$.

**hergeleitet.** Damit ist $y\mapsto(g_2(y),g_3(y))$ eine lineare Abbildung $D\to\mathscr R$. Da $\dim D=3$ und $\dim\mathscr R=1$, hat ihr Kern mindestens Dimension 2. Wähle einen zweidimensionalen Teilraum $D'\subseteq D$ in diesem Kern. Für jeden $y\in D'$ gilt

$$G_1(y),G_2(y),G_3(y)\in M_*.$$

Auch die Einheitsrückkehr $E_yx_0=y$ liegt in D. Weil die vier Richtungen eine Basis von X bilden, folgt $E_y(X)\subseteq \pi^{-1}(M_*)$ mit $\pi:Y\to Y/D=U$. Dieser feste Raum (fest bezüglich y und x, nicht notwendigerweise bezüglich z) hat Dimension $3+3=6$. Äquivalent

$$A b(D')\subseteq b(\pi^{-1}(M_*)),\qquad\dim A b(D')\le6.\tag{TK}$$

**übernommen (P7, n4-Beweisfassung §3.4, bestätigt auch in Gegenlesung 4215).** Für *jeden* zweidimensionalen Teilraum $D'\subseteq D$ gilt $\dim A b(D')\ge7$. Der Grund: Für unabhängige $y',y''$ in D sind die beiden Rückkehrbilder $E_{y'}(X),E_{y''}(X)$ je vierdimensional (SN), und ihr Schnitt hat Dimension höchstens eins (I1 aus quadratischer Separation QS und SN). Ihr Bild unter b ist $A b(D')$. P7 verlangt nicht, dass D' durch Koordinatenverkürzung entstanden ist; die Verkürzung ist erst ein separater Schritt im Beweis von $P_s$.

**hergeleitet.** TK und P7 ergeben $7\le\dim A b(D')\le6$, Widerspruch. Nr. 9 fällt mit einem Ansatz. Insbesondere sind alle Δ=1- und Δ=2-Zustände gleichzeitig ausgeschlossen. Weder $D'=D_0$ noch $D_0\ne0$ wurde behauptet; $D_0=0$ ist mit der Konstruktion des Teilraums zunächst vereinbar. Der Teilkern annulliert nur die Projektionen nach T, nicht sämtliche Rückkehrabbildungen.

**hergeleitet (isolierter wiederverwendbarer Zahlenhebel).** In der gleichen Sternnormalform gilt allgemein: Sind $s\ge2$, $a=\dim M_*$ und $e=2t-(l-\rho)$, so erzwingen

$$s-e\ge2,\qquad s+a\le6$$

den Ausschluss. Denn der Quotientenrelationsraum hat Dimension e, ein zweidimensionaler Teilraum des Kerns hat sämtliche Rückkehrbilder modulo D in $M_*$, und P7 fordert mindestens sieben Produktdimensionen. Die stärkere Aussage $\dim A b(D'')\ge\dim D''+5$ für $\dim D''\ge2$ wäre ebenfalls verwendbar (dieselbe Koordinatenverkürzung wie in $P_s$), wird hier aber nicht gebraucht. Im vorliegenden Paket sind $s=3,a=3,e=1$; beide Bedingungen sind erfüllt. Keine Auswertung anderer Pakete in diesem Bericht.

## 6. Bilanz und gezielte Prüfpflicht

**hergeleitet.** 4 Ausschlüsse durch Bildebene/Konduktor, 4 durch das neue Rang-eins-Büschelargument, 1 durch den Quotientenrelations-Teilkern. Summe 9/9. Die Abbruchregel ist eingehalten: genau ein tragender Ansatz je Profil. Keine offenen Restzustände in A8-4 relativ zu den übernommenen Eingängen.

**offen (unabhängige Prüfung erwünscht).**

1. §3: Kontrolle der kleinen Rangblöcke und der m-Zahlen in DM/PW/UP, insbesondere $\rho=4,l=8,\epsilon=1$. Die Rechnung setzt nur die beiden Sättigungen voraus. Die Koeffizienten von H' sowie die Identifikation $E_0/E_1=U/U_C$ sind die tragenden Brücken zur Invarianz.
2. §4: Kontrolle, dass die generischen Ergänzungsrichtungen für das B-Büschel unabhängig wählbar sind und dass seine Bildsumme T und der gemeinsame Kern unter diesem Wechsel erhalten bleiben. Das Büschelargument ist elementar und hat keine endliche-Körper-Ausnahme nach der zulässigen Körpererweiterung.
3. §5: Kontrolle des Relationsraums und insbesondere des Übergangs von $G_i(D')\subseteq M_*$ zur gemeinsamen sechsdimensionalen Schranke für *alle* Produkte $Ab(D')$. P7 ist für beliebige zweidimensionale Teilräume von D formuliert; hier wird bewusst nicht $P_s$ für den ganzen Kern oder eine Aussage über $D_0$ als Ersatz benutzt.
4. Die Lean-Untergrenze 50, die Eingangsnormalform, die Vollständigkeit des Restfilters und die bereits gegengelesenen allgemeinen Lemmata sind übernommen, nicht erneut formalisiert oder vollständig neu bewiesen. Die drei lokalen Ausschlüsse sind neu ausgearbeitet. Kein Statuswechsel, kein Anspruch auf den exakten Rang aus diesem Paket allein.
